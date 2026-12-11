//! QA-ROSTER-NOTES probe for mutant X-9 (not a lane file): one version removes two entries.
mod common;
mod deputy_common;
mod prop_common;

use coagent_roster::{IntakeError, ProposalIntake, Role, RosterChain, SignedProposal};
use common::*;
use deputy_common::*;
use prop_common::*;

#[test]
fn qa_x9_both_entries_removed_in_one_version_are_recorded() {
    let v = ids(12);
    let s = session(231);
    let r1 = genesis_at(&v[0], s, 8);
    let r2 = next(&v[0], &r1, |b| {
        add(b, &v[1], Role::Guest, 1);
        add(b, &v[2], Role::Guest, 2);
        add(b, &v[3], Role::Guest, 3);
    });
    // ONE version removes v1 first, then v3.
    let r3 = next(&v[0], &r2, |b| {
        remove(b, &v[1]);
        remove(b, &v[3]);
    });
    let mut c = RosterChain::start(&v[0].verified(), s, &v[0].key_id(), &r1).unwrap();
    c.apply(&r2).unwrap();
    c.apply(&r3).unwrap();
    let vr = c.current().clone();
    let mut got = Vec::new();
    let mut id = 0u8;
    for (gone, fresh) in [(1usize, 9usize), (3, 10)] {
        for cand in [twin(&v[gone], &v[fresh]), twin(&v[fresh], &v[gone])] {
            id += 1;
            let mut i = ProposalIntake::new(&vr, &v[0].key_id()).unwrap();
            let p: SignedProposal = proposal(&v[2], vr.signed(), &cand, Role::Guest, id);
            let r = i.receive(&vr, &v[2].key_id(), &p.encode().unwrap(), t0());
            println!("QA-X9 removed v{gone} twin#{id}: {:?}", r);
            got.push(r);
        }
    }
    for (n, r) in got.iter().enumerate() {
        assert_eq!(r, &Err(IntakeError::CandidateRemoved), "QA-X9 twin #{} came back", n + 1);
    }
}
