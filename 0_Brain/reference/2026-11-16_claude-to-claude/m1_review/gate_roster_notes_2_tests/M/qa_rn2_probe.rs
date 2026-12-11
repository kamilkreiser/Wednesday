//! QA-ROSTER-NOTES-2 probe (not a lane file). Every removed device's two twins at the three deciders.
mod common;
mod deputy_common;
mod prop_common;

use coagent_crypto::identity::DeviceIdentity;
use coagent_roster::{propose, DeputyIntake, ProposalIntake, Role, RosterChain, SignedRoster};
use common::*;
use deputy_common::*;
use prop_common::*;

fn chain(v: &[DeviceIdentity], me: usize, rs: &[SignedRoster]) -> RosterChain {
    let k = v[me].key_id();
    let at = rs
        .iter()
        .position(|r| r.body.members.iter().any(|m| m.key_id == k))
        .unwrap();
    let mut c = RosterChain::start(&v[0].verified(), rs[0].body.session_id, &k, &rs[at]).unwrap();
    for r in &rs[at + 1..] {
        c.apply(r).unwrap();
    }
    c
}

/// `rs`: every version; the LAST one grants seats to v1. `gone`: indexes of the removed devices.
fn table(tag: &str, v: &[DeviceIdentity], rs: &[SignedRoster], gone: &[usize]) {
    let last = rs.len() - 1;
    let mut back = Vec::new();
    let (mut id, mut asked) = (0u8, 0);
    let vr = chain(v, 0, &rs[..last]).current().clone();
    let top = rs[last].clone();
    let dep = session_at(&v[0], &v[1], &rs[0], &rs[1..]);
    let pc = chain(v, 2, &rs[..last]);
    let spare = v.len() - 1 - gone.len();
    for (n, g) in gone.iter().enumerate() {
        for (key, cand) in [
            ("signing", twin(&v[*g], &v[spare + n])),
            ("Noise", twin(&v[spare + n], &v[*g])),
        ] {
            id += 1;
            let mut i = ProposalIntake::new(&vr, &v[0].key_id()).unwrap();
            let p = proposal(&v[2], vr.signed(), &cand, Role::Guest, id);
            let a = i.receive(&vr, &v[2].key_id(), &p.encode().unwrap(), t0());
            let mut di = DeputyIntake::new(dep.view(), &v[1].key_id()).unwrap();
            let p = proposal(&v[2], &top, &cand, Role::Guest, id + 50);
            let b = di.receive(dep.view(), &v[2].key_id(), &p.encode().unwrap(), t0());
            let c = propose(&v[2], pc.current(), &cand.public_keys(), Role::Guest, pid(id + 100));
            let c = c.map(|_| "SIGNED");
            for (who, r) in [
                ("starter", format!("{a:?}")),
                ("deputy", format!("{b:?}")),
                ("propose", format!("{c:?}")),
            ] {
                asked += 1;
                println!("QA2 {tag} removed#{} {key} {who}: {r}", n + 1);
                if r != "Err(CandidateRemoved)" {
                    back.push(format!("removed#{} {key} {who}", n + 1));
                }
            }
        }
    }
    // Control: a candidate that shares no key is accepted by all three.
    let f = twin(&v[v.len() - 1], &v[v.len() - 1 - gone.len() - 1]);
    let mut i = ProposalIntake::new(&vr, &v[0].key_id()).unwrap();
    let p = proposal(&v[2], vr.signed(), &f, Role::Guest, 200);
    assert!(i.receive(&vr, &v[2].key_id(), &p.encode().unwrap(), t0()).is_ok(), "fresh, starter");
    let mut di = DeputyIntake::new(dep.view(), &v[1].key_id()).unwrap();
    let p = proposal(&v[2], &top, &f, Role::Guest, 201);
    assert!(di.receive(dep.view(), &v[2].key_id(), &p.encode().unwrap(), t0()).is_ok(), "fresh, deputy");
    assert!(
        propose(&v[2], pc.current(), &f.public_keys(), Role::Guest, pid(202)).is_ok(),
        "fresh, propose"
    );
    println!("QA2 {tag} asked {asked} back {}", back.len());
    assert!(back.is_empty(), "QA2 {tag} came back: {back:?}");
}

fn base(v: &[DeviceIdentity], s: u8, n: usize, role3: Role) -> Vec<SignedRoster> {
    let r1 = genesis_at(&v[0], session(s), 8);
    let r2 = next(&v[0], &r1, |b| {
        for i in 1..=n {
            let role = if i == 3 { role3 } else { Role::Guest };
            add(b, &v[i], role, i as u8);
        }
    });
    vec![r1, r2]
}

#[test]
fn qa2_three_in_one_version_not_in_key_order() {
    let v = ids(16);
    let mut rs = base(&v, 221, 5, Role::Guest);
    let r = next(&v[0], &rs[1], |b| {
        remove(b, &v[5]);
        remove(b, &v[3]);
        remove(b, &v[4]);
    });
    rs.push(r);
    let r = next(&v[0], &rs[2], |b| grant(b, &v[1], &[6, 7]));
    rs.push(r);
    table("three", &v, &rs, &[5, 3, 4]);
}

#[test]
fn qa2_two_versions_remove_one_each() {
    let v = ids(16);
    let mut rs = base(&v, 222, 4, Role::Guest);
    for g in [3usize, 4] {
        let r = next(&v[0], rs.last().unwrap(), |b| remove(b, &v[g]));
        rs.push(r);
    }
    let r = next(&v[0], rs.last().unwrap(), |b| grant(b, &v[1], &[6, 7]));
    rs.push(r);
    table("two-versions", &v, &rs, &[3, 4]);
}

#[test]
fn qa2_a_removed_observer() {
    let v = ids(16);
    let mut rs = base(&v, 223, 3, Role::Observer);
    let r = next(&v[0], &rs[1], |b| remove(b, &v[3]));
    rs.push(r);
    let r = next(&v[0], &rs[2], |b| grant(b, &v[1], &[6, 7]));
    rs.push(r);
    table("observer", &v, &rs, &[3]);
}

#[test]
fn qa2_one_version_removes_and_adds() {
    let v = ids(16);
    let mut rs = base(&v, 224, 4, Role::Guest);
    let r = next(&v[0], &rs[1], |b| {
        remove(b, &v[4]);
        remove(b, &v[3]);
        add(b, &v[5], Role::Guest, 5);
    });
    rs.push(r);
    let r = next(&v[0], &rs[2], |b| grant(b, &v[1], &[6, 7]));
    rs.push(r);
    table("remove+add", &v, &rs, &[4, 3]);
}
