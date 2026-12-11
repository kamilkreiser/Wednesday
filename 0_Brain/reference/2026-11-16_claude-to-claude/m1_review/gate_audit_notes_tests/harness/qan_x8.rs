//! QA-AUDIT-NOTES scratch probe (never committed): a cross-check record holding two forks, with a store
//! whose k-th write fails ONCE and later writes succeed. Prints the answer and the evidence records stored.
mod common;
use std::cell::Cell;
use std::rc::Rc;
use coagent_audit::budget::Table;
use coagent_audit::chain::{AuthorChain, EventInput};
use coagent_audit::redact::PatternRedactor;
use coagent_audit::session::SessionAudit;
use coagent_audit::store::{MemStore, Part, Store, StoreError, StoreKey};
use coagent_proto::bytes::SessionId;
use common::*;
#[derive(Clone)]
struct OneShot { inner: MemStore, n: Rc<Cell<usize>>, fail_at: Rc<Cell<usize>> }
impl Store for OneShot {
    fn put(&mut self, s: &SessionId, k: &StoreKey, r: &[u8]) -> Result<(), StoreError> {
        let n = self.n.get() + 1; self.n.set(n);
        if n == self.fail_at.get() { return Err(StoreError::Unavailable("qan-x8: one write fails")); }
        self.inner.put(s, k, r)
    }
    fn remove(&mut self, s: &SessionId, k: &StoreKey) -> Result<(), StoreError> { self.inner.remove(s, k) }
    fn list(&self, s: &SessionId) -> Result<Vec<(StoreKey, Vec<u8>)>, StoreError> { self.inner.list(s) }
}
fn ch(w: &World, i: usize, kind: &'static str, n: u64) -> (AuthorChain, coagent_audit::checkpoint::SignedHead) {
    let mut a = AuthorChain::new(&w.ids[i], w.s, every(1_000), Box::new(PatternRedactor), t(0));
    for k in 1..=n { a.append(&w.ids[i], EventInput { kind, summary: None, full: None }, t(k)).unwrap(); }
    let h = a.checkpoint_now(&w.ids[i], &w.valid(1), t(50)).unwrap();
    (a, h)
}
#[test]
fn qan_x8_one_shot_failure_in_a_two_fork_cross_check() {
    let mut w = World::new(0xC1, 6, 4);
    w.add(4, 4);
    let (ma, hma) = ch(&w, 2, "x", 3);
    let (mc, hmc) = ch(&w, 3, "x", 3);
    let (fa, hfa) = ch(&w, 2, "other", 3);
    let (fc, hfc) = ch(&w, 3, "other", 3);
    let mut d = w.audit_from(4, 2, every(1_000));
    for k in 1..=3 { d.receive(&w.ids[4], fa.event(k).unwrap(), t(10)).unwrap(); d.receive(&w.ids[4], fc.event(k).unwrap(), t(10)).unwrap(); }
    d.receive_head(&w.ids[4], &hfa).unwrap();
    d.receive_head(&w.ids[4], &hfc).unwrap();
    let hs = d.heads_seen(&w.ids[4]).unwrap();
    for fail_at in 1..=4usize {
        let n = Rc::new(Cell::new(0)); let fa_ = Rc::new(Cell::new(usize::MAX));
        let mut v = SessionAudit::start(OneShot { inner: MemStore::new(), n: n.clone(), fail_at: fa_.clone() }, &w.ids[1], &w.ids[0].verified(), &w.rosters[0], every(1_000), Box::new(PatternRedactor), t(0)).unwrap();
        v.apply_roster(&w.rosters[1]).unwrap();
        for k in 1..=3 { v.receive(&w.ids[1], ma.event(k).unwrap(), t(20)).unwrap(); v.receive(&w.ids[1], mc.event(k).unwrap(), t(20)).unwrap(); }
        v.receive_head(&w.ids[1], &hma).unwrap();
        v.receive_head(&w.ids[1], &hmc).unwrap();
        n.set(0); fa_.set(fail_at);
        let r = v.receive_heads_seen(&hs);
        fa_.set(usize::MAX);
        let ev = v.store().list(&w.s).unwrap().iter().filter(|(k, _)| k.part == Part::Fixed(Table::Evidence)).count();
        let hsn = v.store().list(&w.s).unwrap().iter().filter(|(k, _)| k.part == Part::Fixed(Table::HeadsSeen)).count();
        println!("QAN-X8 fail_at={fail_at}: answer {} (found {}), evidence records {ev}, heads-seen records {hsn}, writes attempted {}",
            if r.is_ok() { "Ok" } else { "Err" }, r.as_ref().map_or(0, |v| v.len()), n.get());
    }
}
