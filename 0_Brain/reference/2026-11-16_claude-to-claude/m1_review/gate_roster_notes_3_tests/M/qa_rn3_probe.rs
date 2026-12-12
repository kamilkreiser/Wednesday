//! QA-ROSTER-NOTES-3 probe (not a lane file). Each removed device's two twins at the three deciders.
mod common;
mod deputy_common;
mod prop_common;

use coagent_crypto::identity::{DeviceIdentity, SignDomain};
use coagent_proto::handshake::DeviceKeys;
use coagent_roster::{
    propose, Candidate, DeputyIntake, ProposalBody, ProposalIntake, Role, RosterChain,
    SignedProposal, SignedRoster,
};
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

fn prop_keys(p: &DeviceIdentity, at: &SignedRoster, c: &DeviceKeys, id: u8) -> Vec<u8> {
    let b = ProposalBody {
        session_id: at.body.session_id,
        proposal_id: pid(id),
        proposer: p.key_id(),
        at_version: at.body.version,
        at_hash: hash_of(at),
        candidate: Candidate::new(c),
        role: Role::Guest,
    };
    SignedProposal::sign(p, b).unwrap().encode().unwrap()
}

/// The three answers for one candidate: starter's intake and `propose` without the last version,
/// the deputy's intake with it.
fn ask(v: &[DeviceIdentity], rs: &[SignedRoster], c: &DeviceKeys) -> [String; 3] {
    let last = rs.len() - 1;
    let vr = chain(v, 0, &rs[..last]).current().clone();
    let mut i = ProposalIntake::new(&vr, &v[0].key_id()).unwrap();
    let a = i.receive(&vr, &v[2].key_id(), &prop_keys(&v[2], vr.signed(), c, 1), t0());
    let dep = session_at(&v[0], &v[1], &rs[0], &rs[1..]);
    let mut di = DeputyIntake::new(dep.view(), &v[1].key_id()).unwrap();
    let b = di.receive(dep.view(), &v[2].key_id(), &prop_keys(&v[2], &rs[last], c, 2), t0());
    let pc = chain(v, 2, &rs[..last]);
    let d = propose(&v[2], pc.current(), c, Role::Guest, pid(3)).map(|_| "SIGNED");
    [format!("{a:?}"), format!("{b:?}"), format!("{d:?}")]
}

const WHO: [&str; 3] = ["starter", "deputy", "propose"];

/// `gone`: indexes of the removed devices. The last version of `rs` grants seats to v1.
fn table(tag: &str, v: &[DeviceIdentity], rs: &[SignedRoster], gone: &[usize]) {
    let spare = &v[v.len() - 1];
    let (mut back, mut asked) = (Vec::new(), 0);
    for g in gone {
        for (key, cand) in [("signing", twin(&v[*g], spare)), ("Noise", twin(spare, &v[*g]))] {
            for (who, r) in WHO.iter().zip(ask(v, rs, &cand.public_keys())) {
                asked += 1;
                println!("QA3 {tag} v{g} {key} {who}: {r}");
                if r != "Err(CandidateRemoved)" {
                    back.push(format!("v{g} {key} {who}"));
                }
            }
        }
    }
    // Control: a candidate no version lists is accepted by all three.
    let fresh = twin(&v[v.len() - 2], spare).public_keys();
    for (who, r) in WHO.iter().zip(ask(v, rs, &fresh)) {
        assert!(r.starts_with("Ok("), "QA3 {tag} fresh refused at {who}: {r}");
    }
    println!("QA3 {tag} asked {asked} back {}", back.len());
    assert!(back.is_empty(), "QA3 {tag} came back: {back:?}");
}

/// r1 the starter; r2 adds v1..=vn (slot = index; v3 with `role3`).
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

fn step(
    v: &[DeviceIdentity],
    rs: &mut Vec<SignedRoster>,
    f: impl FnOnce(&mut coagent_roster::RosterBody),
) {
    let r = next(&v[0], rs.last().unwrap(), f);
    rs.push(r);
}

#[test]
fn p01_a_quiet_version_between_two_removals() {
    let v = ids(16);
    let mut rs = base(&v, 231, 4, Role::Guest);
    step(&v, &mut rs, |b| remove(b, &v[3]));
    step(&v, &mut rs, |b| add(b, &v[5], Role::Guest, 5));
    step(&v, &mut rs, |b| remove(b, &v[4]));
    step(&v, &mut rs, |b| grant(b, &v[1], &[6, 7]));
    table("quiet-between", &v, &rs, &[3, 4]);
}

#[test]
fn p02_a_guest_then_an_observer() {
    let v = ids(16);
    let mut rs = base(&v, 232, 4, Role::Observer);
    step(&v, &mut rs, |b| remove(b, &v[4]));
    step(&v, &mut rs, |b| remove(b, &v[3]));
    step(&v, &mut rs, |b| grant(b, &v[1], &[6, 7]));
    table("guest-then-observer", &v, &rs, &[4, 3]);
}

#[test]
fn p03_four_in_one_version_not_in_key_order() {
    let v = ids(16);
    let mut rs = base(&v, 233, 6, Role::Guest);
    step(&v, &mut rs, |b| {
        for g in [6usize, 3, 5, 4] {
            remove(b, &v[g]);
        }
    });
    step(&v, &mut rs, |b| grant(b, &v[1], &[6, 7]));
    table("four-in-one", &v, &rs, &[6, 3, 5, 4]);
}

#[test]
fn p04_one_then_two_in_one_version() {
    let v = ids(16);
    let mut rs = base(&v, 234, 5, Role::Guest);
    step(&v, &mut rs, |b| remove(b, &v[3]));
    step(&v, &mut rs, |b| {
        remove(b, &v[5]);
        remove(b, &v[4]);
    });
    step(&v, &mut rs, |b| grant(b, &v[1], &[6, 7]));
    table("one-then-two", &v, &rs, &[3, 5, 4]);
}

#[test]
fn p05_a_removal_beside_an_addition() {
    let v = ids(16);
    let mut rs = base(&v, 235, 3, Role::Guest);
    step(&v, &mut rs, |b| {
        remove(b, &v[3]);
        add(b, &v[5], Role::Guest, 5);
    });
    step(&v, &mut rs, |b| grant(b, &v[1], &[6, 7]));
    table("beside-addition", &v, &rs, &[3]);
}

#[test]
fn p06_four_versions_remove_one_each() {
    let v = ids(16);
    let mut rs = base(&v, 236, 6, Role::Guest);
    for g in [6usize, 3, 5, 4] {
        step(&v, &mut rs, |b| remove(b, &v[g]));
    }
    step(&v, &mut rs, |b| grant(b, &v[1], &[6, 7]));
    table("four-versions", &v, &rs, &[6, 3, 5, 4]);
}

#[test]
fn p07_a_removal_beside_a_role_change() {
    let v = ids(16);
    let mut rs = base(&v, 237, 4, Role::Guest);
    step(&v, &mut rs, |b| {
        remove(b, &v[3]);
        let k = v[4].key_id();
        b.members.iter_mut().find(|m| m.key_id == k).unwrap().role = Role::Observer;
    });
    step(&v, &mut rs, |b| grant(b, &v[1], &[6, 7]));
    table("beside-role-change", &v, &rs, &[3]);
}

#[test]
fn p08_two_removals_beside_a_limit_change() {
    let v = ids(16);
    let mut rs = base(&v, 238, 4, Role::Guest);
    step(&v, &mut rs, |b| {
        remove(b, &v[4]);
        remove(b, &v[3]);
        b.cap = 4;
    });
    step(&v, &mut rs, |b| grant(b, &v[1], &[3]));
    table("beside-limit-change", &v, &rs, &[4, 3]);
}

#[test]
fn p09_the_removed_grant_holder() {
    let v = ids(16);
    let mut rs = base(&v, 239, 2, Role::Guest);
    step(&v, &mut rs, |b| add(b, &v[5], Role::Guest, 7));
    step(&v, &mut rs, |b| grant(b, &v[5], &[6]));
    step(&v, &mut rs, |b| remove(b, &v[5]));
    step(&v, &mut rs, |b| grant(b, &v[1], &[6, 7]));
    table("removed-deputy-slot-7", &v, &rs, &[5]);
}

#[test]
fn p10_removed_reinvited_and_removed_again() {
    let v = ids(16);
    let mut rs = base(&v, 240, 3, Role::Guest);
    step(&v, &mut rs, |b| remove(b, &v[3]));
    step(&v, &mut rs, |b| add(b, &v[3], Role::Guest, 4));
    step(&v, &mut rs, |b| remove(b, &v[3]));
    step(&v, &mut rs, |b| grant(b, &v[1], &[6, 7]));
    table("removed-twice", &v, &rs, &[3]);
}

#[test]
fn p11_five_then_five_more() {
    let v = ids(20);
    let mut rs = base(&v, 241, 7, Role::Observer);
    step(&v, &mut rs, |b| {
        for g in [7usize, 3, 5, 4, 6] {
            remove(b, &v[g]);
        }
    });
    step(&v, &mut rs, |b| {
        for i in 0..5usize {
            add(b, &v[8 + i], Role::Guest, 3 + i as u8);
        }
    });
    step(&v, &mut rs, |b| {
        for g in [12usize, 8, 10, 9, 11] {
            remove(b, &v[g]);
        }
    });
    step(&v, &mut rs, |b| grant(b, &v[1], &[6, 7]));
    table("five-then-five", &v, &rs, &[7, 3, 5, 4, 6, 12, 8, 10, 9, 11]);
}

/// A chain that starts AFTER one removal and sees another (the stated limit, then the rule).
#[test]
fn p12_a_chain_that_starts_between_two_removals() {
    let v = ids(16);
    let mut rs = base(&v, 242, 4, Role::Guest);
    step(&v, &mut rs, |b| remove(b, &v[3]));
    step(&v, &mut rs, |b| remove(b, &v[4]));
    let s = rs[0].body.session_id;
    let mut c = RosterChain::start(&v[0].verified(), s, &v[2].key_id(), &rs[2]).unwrap();
    c.apply(&rs[3]).unwrap();
    for g in [3usize, 4] {
        for (key, cand) in [("signing", twin(&v[g], &v[15])), ("Noise", twin(&v[15], &v[g]))] {
            let r = propose(&v[2], c.current(), &cand.public_keys(), Role::Guest, pid(3));
            let r = format!("{:?}", r.map(|_| "SIGNED"));
            println!("QA3 starts-between v{g} {key} propose: {r}");
            if g == 4 {
                assert_eq!(r, "Err(CandidateRemoved)", "the removal this chain SAW");
            }
        }
    }
}

/// A removed device's key offered in the OTHER key's place. Prints; grades nothing.
#[test]
fn p13_a_removed_key_in_the_other_keys_place() {
    let v = ids(16);
    let mut rs = base(&v, 243, 3, Role::Guest);
    step(&v, &mut rs, |b| remove(b, &v[3]));
    step(&v, &mut rs, |b| grant(b, &v[1], &[6, 7]));
    let (g, x) = (v[3].public_keys(), &v[15]);
    // The removed SIGNING key as the Noise key, bound by a stranger's own signing key.
    let as_noise = DeviceKeys {
        noise_static: g.sign_pub,
        sign_pub: x.public_keys().sign_pub,
        binding_sig: x.sign(SignDomain::Binding, g.sign_pub.as_bytes()),
    };
    // The removed NOISE key as the signing key: nobody holds a signing secret for it.
    let as_sign = DeviceKeys {
        noise_static: x.public_keys().noise_static,
        sign_pub: g.noise_static,
        binding_sig: junk_sig(),
    };
    for (what, c) in [("signing-as-Noise", &as_noise), ("Noise-as-signing", &as_sign)] {
        for (who, r) in WHO.iter().zip(ask(&v, &rs, c)) {
            println!("QA3 other-place {what} {who}: {r}");
        }
    }
}
