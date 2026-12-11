//! QA-AUDIT-NOTES scratch harness (never committed): session differential.
//! QAN_SD_OUT (file), QAN_SD_SEED, QAN_SD_N (schedules), QAN_SD_STEPS, QAN_SD_MODE (strict|comp),
//! QAN_SD_SKIP (optional file of "sched step" lines: those steps are drawn but not executed),
//! QAN_SD_JOBS (optional file of "sched step" lines: each runs that one schedule with that one step
//! skipped, output prefixed "J<k>"). One line per step:
//! sched TAB step TAB op TAB fail TAB answer(Debug) TAB state.
mod common;

use std::cell::Cell;
use std::collections::{BTreeMap, BTreeSet};
use std::hash::{Hash, Hasher};
use std::io::Write;
use std::rc::Rc;

use coagent_audit::chain::{AuditEvent, AuthorChain, EventInput};
use coagent_audit::checkpoint::SignedHead;
use coagent_audit::redact::PatternRedactor;
use coagent_audit::session::{SessionAudit, StoreLimits};
use coagent_audit::store::{MemStore, Store, StoreError, StoreKey};
use coagent_proto::bytes::{Digest32, SessionId};
use coagent_roster::{sign, SignedRoster};
use common::*;

const V: usize = 1;
const A: usize = 2;
const C: usize = 3;
const D4: usize = 4;
const OUT: usize = 5;

#[derive(Clone)]
struct Failing {
    inner: MemStore,
    ok_puts: Rc<Cell<usize>>,
}
impl Store for Failing {
    fn put(&mut self, s: &SessionId, k: &StoreKey, r: &[u8]) -> Result<(), StoreError> {
        let n = self.ok_puts.get();
        if n == 0 {
            return Err(StoreError::Unavailable("qan-sd: injected"));
        }
        self.ok_puts.set(n.saturating_sub(1));
        self.inner.put(s, k, r)
    }
    fn remove(&mut self, s: &SessionId, k: &StoreKey) -> Result<(), StoreError> {
        if self.ok_puts.get() == 0 {
            return Err(StoreError::Unavailable("qan-sd: injected"));
        }
        self.inner.remove(s, k)
    }
    fn list(&self, s: &SessionId) -> Result<Vec<(StoreKey, Vec<u8>)>, StoreError> {
        self.inner.list(s)
    }
}
const HEALED: usize = usize::MAX;

fn tiny(kind: &'static str) -> EventInput<'static> {
    EventInput { kind, summary: None, full: None }
}

struct Pool {
    ev: Vec<(String, AuditEvent)>,
    heads: Vec<(String, SignedHead)>,
    anchors: Vec<(String, SignedHead)>,
    hs: Vec<(String, coagent_audit::equivocation::SignedHeadsSeen)>,
    rfork: SignedRoster,
}

fn chain_with_heads(w: &World, i: usize, kind: &'static str, plan: &[u64]) -> (AuthorChain, Vec<SignedHead>) {
    let mut a = AuthorChain::new(&w.ids[i], w.s, every(1_000), Box::new(PatternRedactor), t(0));
    let mut heads = Vec::new();
    let mut k = 0u64;
    for &n in plan {
        for _ in 0..n {
            k += 1;
            a.append(&w.ids[i], tiny(kind), t(k)).unwrap();
        }
        k += 1;
        heads.push(a.checkpoint_now(&w.ids[i], &w.valid(1), t(k)).unwrap());
    }
    (a, heads)
}

fn pool(w: &World) -> Pool {
    let mut ev = Vec::new();
    let mut heads = Vec::new();
    let mut anchors = Vec::new();
    let (ma, ha) = chain_with_heads(w, A, "x", &[2, 2, 2]);
    let (mc, hc) = chain_with_heads(w, C, "x", &[2, 2, 2]);
    let (fa, hfa) = chain_with_heads(w, A, "other", &[3]);
    let (fc, hfc) = chain_with_heads(w, C, "other", &[3]);
    for (name, ch, n) in [("mainA", &ma, 6u64), ("mainC", &mc, 6), ("forkA", &fa, 3), ("forkC", &fc, 3)] {
        for k in 1..=n {
            ev.push((format!("ev {name} {k}"), ch.event(k).unwrap().clone()));
        }
    }
    let mut bad = ma.event(1).unwrap().clone();
    bad.header.ts.push('0');
    ev.push(("ev badsig A1".into(), bad));
    let mut bad2 = ma.event(2).unwrap().clone();
    bad2.header.ts.push('0');
    ev.push(("ev badsig A2".into(), bad2));
    let other = {
        let mut o = AuthorChain::new(&w.ids[A], session(0xB7), every(1_000), Box::new(PatternRedactor), t(0));
        o.append(&w.ids[A], tiny("x"), t(1)).unwrap();
        o.event(1).unwrap().clone()
    };
    ev.push(("ev othersession A1".into(), other));
    let own = chain_with_heads(w, V, "x", &[1]).0;
    ev.push(("ev own V1 (wrong author)".into(), own.event(1).unwrap().clone()));
    let outsider = chain_with_heads(w, OUT, "x", &[1]).0;
    ev.push(("ev outsider 1".into(), outsider.event(1).unwrap().clone()));
    for (name, hh) in [("mainA", &ha), ("mainC", &hc), ("forkA", &hfa), ("forkC", &hfc)] {
        for (k, h) in hh.iter().enumerate() {
            heads.push((format!("head {name} {k}"), h.clone()));
        }
    }
    let mut badh = ha[0].clone();
    badh.hash = Digest32([7; 32]);
    heads.push(("head badsig A0".into(), badh));
    for (name, hh) in [("A", &ha), ("C", &hc)] {
        for (k, h) in hh.iter().enumerate() {
            anchors.push((format!("join {name} {k}"), h.clone()));
        }
    }
    // cross-check records
    let mut hs = Vec::new();
    let mut c1 = w.audit(C, every(1_000));
    for k in 1..=3 {
        c1.receive(&w.ids[C], fa.event(k).unwrap(), t(10)).unwrap();
    }
    c1.receive_head(&w.ids[C], &hfa[0]).unwrap();
    hs.push(("hs C holds forkA".to_string(), c1.heads_seen(&w.ids[C]).unwrap()));
    let mut c2 = w.audit(C, every(1_000));
    for k in 1..=2 {
        c2.receive(&w.ids[C], ma.event(k).unwrap(), t(10)).unwrap();
    }
    c2.receive_head(&w.ids[C], &ha[0]).unwrap();
    hs.push(("hs C holds mainA".to_string(), c2.heads_seen(&w.ids[C]).unwrap()));
    let mut d = w.audit_from(D4, 2, every(1_000));
    for k in 1..=3 {
        d.receive(&w.ids[D4], fa.event(k).unwrap(), t(10)).unwrap();
        d.receive(&w.ids[D4], fc.event(k).unwrap(), t(10)).unwrap();
    }
    d.receive_head(&w.ids[D4], &hfa[0]).unwrap();
    d.receive_head(&w.ids[D4], &hfc[0]).unwrap();
    hs.push(("hs D4 holds forkA+forkC".to_string(), d.heads_seen(&w.ids[D4]).unwrap()));
    let mut b = w.rosters[1].body.clone();
    b.prev_hash = Digest32([0xA5; 32]);
    let rfork = sign(&w.ids[0], b).unwrap();
    Pool { ev, heads, anchors, hs, rfork }
}

struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 {
        self.0 = self.0.wrapping_add(0x9E3779B97F4A7C15);
        let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58476D1CE4E5B9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94D049BB133111EB);
        z ^ (z >> 31)
    }
    fn below(&mut self, n: u64) -> u64 {
        self.next() % n
    }
}

#[derive(Clone, Copy)]
enum Op {
    Ev(usize),
    Head(usize),
    Join(usize),
    Hs(usize),
    RFork,
}

struct Sched {
    tiny_seat: bool,
    steps: Vec<(Op, u8)>,
}

fn draw(p: &Pool, seed: u64, i: u64, n_steps: usize, strict: bool) -> Sched {
    let mut r = Rng(seed.wrapping_mul(1_000_003).wrapping_add(i));
    let tiny_seat = r.below(7) == 0;
    let fail_at = if strict { if i % 5 == 4 { usize::MAX } else { r.below(n_steps as u64) as usize } } else { usize::MAX };
    let strict_mode = if r.below(3) == 0 { 2 } else { 1 };
    let mut steps = Vec::new();
    for s in 0..n_steps {
        let k = r.below(100);
        let op = if k < 45 {
            Op::Ev(r.below(p.ev.len() as u64) as usize)
        } else if k < 62 {
            Op::Head(r.below(p.heads.len() as u64) as usize)
        } else if k < 74 {
            Op::Join(r.below(p.anchors.len() as u64) as usize)
        } else if k < 90 {
            Op::Hs(r.below(p.hs.len() as u64) as usize)
        } else {
            Op::RFork
        };
        let f = r.below(8);
        let fail = if strict {
            if s == fail_at { strict_mode } else { 0 }
        } else if f < 2 {
            1
        } else if f < 3 {
            2
        } else {
            0
        };
        steps.push((op, fail));
    }
    Sched { tiny_seat, steps }
}

fn state(w: &World, v: &SessionAudit<Failing>) -> String {
    let peers: Vec<String> = [A, C, D4, OUT]
        .iter()
        .map(|&i| {
            format!(
                "{:?}",
                v.peer(&w.key(i)).map(|c| (c.top_event_seq(), c.top_head(), c.log_len(), c.anchor().map(|h| h.author_seq)))
            )
        })
        .collect();
    let list = v.store().list(&w.s).unwrap();
    let mut parts: BTreeMap<String, usize> = BTreeMap::new();
    let mut hsh = std::collections::hash_map::DefaultHasher::new();
    let mut sorted: Vec<_> = list.iter().map(|(k, b)| (format!("{k:?}"), b.clone())).collect();
    sorted.sort();
    for (k, b) in &sorted {
        *parts.entry(k.split(',').next().unwrap_or("").to_string()).or_default() += 1;
        k.hash(&mut hsh);
        b.hash(&mut hsh);
    }
    format!("peers={peers:?};parts={parts:?};n={};digest={:016x}", sorted.len(), hsh.finish())
}

fn op_name(p: &Pool, op: Op) -> String {
    match op {
        Op::Ev(i) => p.ev[i].0.clone(),
        Op::Head(i) => p.heads[i].0.clone(),
        Op::Join(i) => p.anchors[i].0.clone(),
        Op::Hs(i) => p.hs[i].0.clone(),
        Op::RFork => "roster fork v2".into(),
    }
}

fn run_one(w: &World, p: &Pool, i: u64, sc: &Sched, skip: &BTreeSet<(u64, usize)>, tag: &str, out: &mut impl Write) {
    let ok = Rc::new(Cell::new(HEALED));
    let mut v = SessionAudit::start(
        Failing { inner: MemStore::new(), ok_puts: ok.clone() },
        &w.ids[V],
        &w.ids[0].verified(),
        &w.rosters[0],
        every(1_000),
        Box::new(PatternRedactor),
        t(0),
    )
    .unwrap();
    v.apply_roster(&w.rosters[1]).unwrap();
    if sc.tiny_seat {
        v.set_limits(StoreLimits { bytes: 8 * 64, records: 8 * 64 });
    }
    writeln!(out, "{tag}{i}\t-1\tstart tiny_seat={}\t0\tOk\t{}", sc.tiny_seat, state(w, &v)).unwrap();
    for (s, &(op, fail)) in sc.steps.iter().enumerate() {
        let name = op_name(p, op);
        if skip.contains(&(i, s)) {
            writeln!(out, "{tag}{i}\t{s}\t{name}\t{fail}\tSKIPPED\t{}", state(w, &v)).unwrap();
            continue;
        }
        ok.set(match fail { 1 => 0, 2 => 1, _ => HEALED });
        let now = t(1_000 + s as u64);
        let ans = match op {
            Op::Ev(k) => format!("{:?}", v.receive(&w.ids[V], &p.ev[k].1, now)),
            Op::Head(k) => format!("{:?}", v.receive_head(&w.ids[V], &p.heads[k].1)),
            Op::Join(k) => format!("{:?}", v.join_author(&p.anchors[k].1)),
            Op::Hs(k) => format!("{:?}", v.receive_heads_seen(&p.hs[k].1)),
            Op::RFork => format!("{:?}", v.apply_roster(&p.rfork)),
        };
        ok.set(HEALED);
        let ans = ans.replace(['\t', '\n'], " ");
        writeln!(out, "{tag}{i}\t{s}\t{name}\t{fail}\t{ans}\t{}", state(w, &v)).unwrap();
    }
}

fn read_pairs(var: &str) -> Vec<(u64, usize)> {
    match std::env::var(var) {
        Ok(f) => std::fs::read_to_string(f)
            .unwrap()
            .lines()
            .filter(|l| !l.trim().is_empty())
            .map(|l| {
                let mut it = l.split_whitespace();
                (it.next().unwrap().parse().unwrap(), it.next().unwrap().parse().unwrap())
            })
            .collect(),
        Err(_) => Vec::new(),
    }
}

#[test]
fn qan_sd_run() {
    let Ok(outp) = std::env::var("QAN_SD_OUT") else {
        eprintln!("qan_sd: QAN_SD_OUT unset, nothing run");
        return;
    };
    let seed: u64 = std::env::var("QAN_SD_SEED").unwrap().parse().unwrap();
    let n: u64 = std::env::var("QAN_SD_N").unwrap().parse().unwrap();
    let n_steps: usize = std::env::var("QAN_SD_STEPS").map(|s| s.parse().unwrap()).unwrap_or(14);
    let strict = std::env::var("QAN_SD_MODE").unwrap() == "strict";
    let mut w = World::new(0xC1, 6, 4);
    w.add(D4, 4);
    let p = pool(&w);
    let mut out = std::io::BufWriter::new(std::fs::File::create(&outp).unwrap());
    let skip: BTreeSet<(u64, usize)> = read_pairs("QAN_SD_SKIP").into_iter().collect();
    let jobs = read_pairs("QAN_SD_JOBS");
    if jobs.is_empty() {
        for i in 0..n {
            let sc = draw(&p, seed, i, n_steps, strict);
            run_one(&w, &p, i, &sc, &skip, "", &mut out);
        }
    } else {
        for (k, (i, s)) in jobs.iter().enumerate() {
            let sc = draw(&p, seed, *i, n_steps, strict);
            let one: BTreeSet<(u64, usize)> = [(*i, *s)].into_iter().collect();
            run_one(&w, &p, *i, &sc, &one, &format!("J{k}:"), &mut out);
        }
    }
    out.flush().unwrap();
    eprintln!("qan_sd: seed {seed} schedules {n} steps {n_steps} strict {strict} skip {} jobs {} -> {outp}", skip.len(), jobs.len());
}
