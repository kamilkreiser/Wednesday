# CoAgent BACKLOG sort, 2026-12-11 (reader for the coordinator; General / Claude to Claude, no client)

- Read at main `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (`git ls-remote origin main` printed this SHA at the time of reading; it is the same SHA as the base in the commission). The file was read as `git show <sha>:BACKLOG.md`: 2267 lines, 426 922 bytes.
- Counts: `/usr/bin/grep -c -i '^- \[ \]'` gives **356 open**; `'^- \[x\]'` gives **89 closed**; 445 checkbox lines in all. There are no indented checkboxes (`'^\s\+- \['` gives 0).
- **Other entry forms:** 27 top-level lines start with `- ` but carry no checkbox (472 top-level `- ` lines minus 445). They are 23 "Correction (...)" lines (10 for named lanes, mostly GATE-BIND and GATE-BIND-B; 5 POLICY-C; 4 POLICY-B fix round; 3 PAIR-CODE; 1 PAIR-RESTART), 3 "Note (...)" lines (SERVICES x2, APP-SHELL x1) and 1 "The owner's ruling (2026-11-27)" line. The counts come from `awk '{print $2,$3}' | sort | uniq -c` over the non-checkbox top-level lines. Each amends an entry above it. They are not placed as entries. Where one changes an open entry, the sorter used it when placing that entry.
- Method: six readers each read one line range whole (3-364, 365-750, 751-1171, 1172-1540, 1541-1948, 1949-2267) and placed every open entry from its body. They opened code at the SHA only where the placement turned on it, using `git show` and `git grep`. The coordinator's reader merged the six. The range reader for 365-750 omitted 8 entries (365 to 410); those were read and placed here directly. Two line numbers were corrected by comparison with the grep list: chunk 1 printed "60" for line 3, and chunk 5 printed 1772 for 1771.
- **Placements used:** the lane names of the commission. **VIEWER (G37)** is written as "VIEWER". **MEASURE** is an extra placement for entries that ask for a live Claude Code run or a measurement-rig fix. No lane of note 33 holds them; note 25's MEASURE-2 has merged as `measure-2b`, according to note 33.
- **Table rows: 356. Open entries: 356.** The two match. The command is in the Totals section.
- "Quote" in a reason is the entry's own words. A `path:line` is at the SHA above. A LIKELY DONE row closes nothing.

| Line | First words | Placement | Reason |
|---|---|---|---|
| 3 | Verify-words give no protection on introduced pairs | VERIFY-COMMIT | "until a commit-then-reveal ceremony exists"; the lane's own subject |
| 8 | `spake2` 0.4 is not RFC 9382 | LIKELY DONE | key confirmation is built: crates/coagent-crypto/src/pairing.rs:148 confirm_mac, test :517; only the design wording "RFC 9382" is left |
| 13 | ConfigChange hook is load-bearing and does not | LIKELY DONE | crates/coagent-daemon/src/gate.rs:326 blocks every ConfigChange (tests/p1p_configchange.rs); a user_settings edit is still untested, and managed policy cannot be blocked |
| 18 | Skill-frontmatter hooks are lost on --resume | NO ACTION | "not a defect in our code; recorded so nobody adopts skill placement later" |
| 23 | Plugin shim cannot see CLAUDE_PLUGIN_DATA | COLLABORATE | "needs a live --plugin-dir test with the shim invoked by the skill" |
| 28 | Search recogniser: about half of real search | LIKELY DONE | moot: the entry's body says "the recogniser was removed (addendum 3)"; crates/coagent-policy/src/shell/ holds only mod.rs |
| 33 | Elicitation can be auto-answered by an Elicitation hook | UNPLACED | "M2 design detail"; no "elicitation" in crates/ (git grep); needs a ruling on whether elicitation is used at all, or a USER-DOCS disclosure |
| 38 | Not run in M0: Linux halves, LAN half of C1 | PACKAGING/RELEASE | Linux halves go to PACKAGING; C2 tunnels to CONNECTION-CHOICE; W1-W6 to the W lanes; one entry spans several lanes |
| 42 | webpki-roots is CDLA-Permissive-2.0 | OWNER | "the owner decides: allow CDLA-Permissive-2.0, or use the platform verifier" |
| 47 | Remove the cargo::unused_dependencies allow | PACKAGING/RELEASE | still at root Cargo.toml:67-68 and in crates/coagent-policy/Cargo.toml [lints.cargo]; a pre-publication tidy |
| 52 | Two versions of some crates pinned side | LIKELY DONE | crates/coagent-roster/Cargo.toml:14 uses the workspace sha2 (root Cargo.toml:36); Cargo.lock still holds sha2 0.11.1 and rand_core 0.10.1 (who pulls them: NOT ESTABLISHED) |
| 57 | coagent-policy: Windows normaliser and Windows pattern counterparts UNTESTED | W-TESTS | "no Windows machine (spike W4 is the place to run them)" |
| 62 | coagent-policy: with default exclusions every recursive search | POLICY leftovers | recursive search; "Design question 1 in STATUS_M2_POLICY.md" |
| 67 | coagent-policy: edit cards carry the tool input | UNPLACED | needs the daemon to read the file and show the real diff on the card; no diff code in crates/coagent-daemon/src |
| 77 | coagent-policy: no cargo-fuzz target for hook-JSON parser | PACKAGING/RELEASE | fuzz; "cargo-fuzz needs a nightly toolchain and a new install" |
| 83 | coagent-policy: an execute naming more than 160 | POLICY leftovers | the 160-word bound; "a release-build measurement could justify a higher bound (owner decision)" |
| 94 | coagent-policy: Grep glob field not checked | POLICY leftovers | action.rs:346 handles Glob only; "needs the owner to remove the default exclusions to reach" |
| 99 | coagent-policy: T3 reason-line word lists miss some | POLICY leftovers | send-pack/crontab not in policy src; "a list decision for the next round" |
| 104 | coagent-policy: test fixtures land in worktrees/tools/tmp | POLICY leftovers | tests/common/mod.rs still walks up to the first tools/tmp |
| 109 | coagent-policy: no guard stops a build enabling red | POLICY leftovers | no compile_error guard in src/lib.rs; red_* features still listed in Cargo.toml |
| 114 | coagent-policy: Reason::NotRecognised never constructed | POLICY leftovers | still at crates/coagent-policy/src/engine.rs:73 |
| 119 | coagent-policy: Skill can run shell lines | MEASURE | "Still open: the measurement"; "needs a model run" |
| 137 | coagent-policy: crate carries its own copy of workspace lints | POLICY leftovers | its own [lints.cargo] is still in crates/coagent-policy/Cargo.toml; "needs a ruling on that line" |
| 142 | coagent-policy: no red-control row targets timing | POLICY leftovers | no timing row in the policy red-controls.sh |
| 153 | Slow-reader WRITE-timeout path has no integration test | RELAY-NOTES | the lane's named item |
| 158 | Relay per-address limits keyed on TCP peer address | CONNECTION-CHOICE | "needs measuring with real tunnels" |
| 163 | WIN-IPC: Windows named pipe: no caller-identity check | WIN-SECURITY | "WRITTEN AND TYPE-CHECKED, NEVER RUN" |
| 168 | cargo fuzz target defined but never run | PACKAGING/RELEASE | fuzz, plus the Windows cross-check of the relay crate |
| 172 | snow 0.10.0 does not zeroize handshake keys | UNPLACED | "needs an upstream change or a wrapper"; no crypto lane exists |
| 182 | Verify-ceremony attempt counts live in memory only | LIKELY DONE | the daemon persists them: crates/coagent-daemon/src/store.rs:240 attempts_used |
| 187 | Pinned-contact check against roster keys and direction | GROUPS-WIRE | needs a contact store; no pinned-contact code in daemon or roster src |
| 191 | Workspace warns unused workspace dependency rand_core | OWNER | "owner of the scaffold decides"; root Cargo.toml:38 (duplicates 2110) |
| 196 | spake2 0.4.0 never wipes the code words | UNPLACED | "needs an upstream change or a different PAKE crate"; no crypto lane |
| 201 | What a verify HARD STOP means for convener | OWNER | "design owner's decision (distrust the convener's later re-adds, alarm, end the session)" |
| 206 | Verify-ceremony bound is 5 x 2^-31 per pair | OWNER | "design owner's decision (STATUS_M1_CORE.md ADDENDUM 2, DECISIONS FOR THE OWNER)" |
| 211 | ChannelMap::open without a time argument | UNPLACED | still at crates/coagent-crypto/src/channel_map.rs:243; the daemon calls only open_at (engine.rs:3636); no crypto lane |
| 216 | Slot record is inherited only at insert | GROUPS-WIRE | "daemon wiring (slot lifecycle) decides" |
| 221 | decline reveals press status to the peer | OWNER | "owner decision on the decline step (A1.6-2)" |
| 225 | No test exercises a self-consistent small-order ephemeral | UNPLACED | "needs a hand-rolled Noise peer"; a crypto test with no lane |
| 229 | A removed member's device keys may reappear | ROSTER-NOTES | removed keys; "candidate: also refuse keys of removed entries" |
| 238 | coagent-daemon on Windows: compiles now; data-folder access | WIN-SECURITY | "Still open: ... the data-folder owner and access-list check" |
| 244 | Unread peer text is stored in clear | UNPLACED | "03 §4.3 later work"; at-rest encryption has no lane. Same subject as 1177 (OWNER) and note 33 E-12 |
| 249 | No application-level keep-alive | UNPLACED | "addendum 4 forbids a heartbeat"; needs a ruling on the 03 §4.5 grace period (note 25 listed it as no action) |
| 254 | ChannelMap cannot be seeded with persisted attempts | DAEMON leftovers | "needs a coagent-crypto API (REQUEST R2)"; no seed fn in channel_map.rs |
| 259 | Integration tests need workspace binaries built first | DAEMON leftovers | "cargo has no stable artifact dependency" |
| 264 | G10: mailbox open/join and relay start inside | DAEMON leftovers | "no safety impact"; whether DAEMON-NOTES fixed it: NOT ESTABLISHED |
| 269 | G12: peer audience and re are not | DAEMON leftovers | "is a design decision"; a daemon item pending a ruling |
| 274 | G14: a relay.moved line is unsigned | DAEMON leftovers | "needs a new SignDomain (REQUEST R7)" |
| 280 | G16: MCP answers wrong argument types; batch | NO ACTION | half done at abc4536; "a batch is still unanswered (unchanged, as ruled)" |
| 286 | G17: no anti-rollback for state files | NO ACTION | "same-user attacker is out of scope (design 9.1 D)" |
| 296 | R2-8: a page whose call is cancelled | OWNER | "changes the agent-facing contract of inbox_read/wait; needs the design owner's word" |
| 311 | Gate r2 §1: four builder round-1 edits | DAEMON leftovers | "a test-only change for a later pass" |
| 322 | gate_c timed out once at its 60 | DAEMON leftovers | "not reproduced; watched in every later whole-suite run" |
| 327 | coagent-daemon: a local client holding all 64 | DAEMON leftovers | still #[ignore] at crates/coagent-daemon/tests/gate/gr3.rs:730 |
| 332 | coagent-daemon R4-9: a hostile peer can cause a false loss | DAEMON leftovers | "a Note of gate round 4"; measured, not fixed |
| 337 | coagent-daemon R4-10: reserved relay ceiling above NUMBER_LIMIT | DAEMON leftovers | "reachable only from a planted file"; could be NO ACTION |
| 345 | Envelope.sig doc says over the canonical encoding | ROSTER-NOTES | doc unchanged at crates/coagent-proto/src/envelope.rs:50 |
| 350 | Full capture (D12 opt-in per session) not built | AUDIT-NOTES | "full capture is still not built"; the owner's yes or no is note 33 E-11 |
| 355 | An exporter can drop the unattested tail | NO ACTION | "stated limit of the construction (docs/AUDIT.md §2)" |
| 360 | Received-chain state rebuilt only from the store | LIKELY DONE | crates/coagent-audit/src/session.rs:334 resume and :627 resume_with_anchor rebuild from the store |
| 365 | Pattern redaction misses credentials that do not look | AUDIT-NOTES | redaction (G04); "inherent to pattern matching"; email-rule growth notes appended |
| 375 | No re-anchor path for a joiner (QA gate M3 A-m6) | AUDIT-NOTES | audit design item; "candidate: allow re-anchoring to a later author-signed head" |
| 380 | A full audit log is a hard stop (LogFull) | AUDIT-NEXT-B | "the daemon must end or pause it"; note 33 B8 "a full log handled"; segmented export "is the design owner's choice" |
| 385 | Receipt headers still reveal to a nothing-level member | OWNER | "design owner: coarsen receipt timestamps and batch receipts, or accept and disclose"; note 33 E-11 |
| 390 | Signed share-level statements must be delivered by the daemon | AUDIT-NEXT-B | "transport is the daemon's job"; no share_level in crates/coagent-daemon/src (control: 17 hits in coagent-audit/src/session.rs) |
| 400 | Redaction: new misses and over-masking (delta gate R2-m4) | AUDIT-NOTES | redaction (G04); "record and bound, do not redesign" |
| 406 | Small notes from the delta gate (R2-n2, R2-n3, R2-n4) | AUDIT-NOTES | "the daemon must resend ahead records ... the others are cheap follow-ups" |
| 410 | D3: who limits message RATE | AUDIT-NEXT-B | rate limits; "a written precondition of wiring the daemon"; no rate limiter in crates/coagent-daemon/src (the only "D3" hits are PAIR-RESTART, engine.rs:103) |
| 415 | D5: daemon must record every non-local event with record_for | LIKELY DONE | causer is Member(peer) for a reply, else local: crates/coagent-daemon/src/audit.rs:823-824 |
| 421 | D7: total across sessions a peer shares | AUDIT-NEXT-B | "not this crate's; daemon lane" |
| 431 | Re-anchoring a released key that is re-added | AUDIT-NOTES | "needs a rule for replacing an anchor that a member already holds" (A-m6) |
| 436 | One release-only gate measurement no longer runs | AUDIT-NOTES | gate_r3 (c) #[ignore]; "STATUS DESIGN QUESTIONS for [the coordinator's] ruling" |
| 441 | Resume does not rebuild non-stored diagnostic state | AUDIT-NOTES | "persisting a diagnostic watermark would add a store record kind" |
| 446 | archive_and_release is several store writes | AUDIT-NOTES | "still several writes, not all-or-nothing: this entry stays open" |
| 452 | For the daemon lane and design owner: full | AUDIT-NOTES | "recorded, not built" |
| 471 | coagent-audit (gate r5 N1): member re-added into | OWNER | "whether it is fixed before the beta is the owner's decision" (same state as 490) |
| 475 | coagent-audit (gate r5 N2): failed store write leaves | AUDIT-NOTES | small fault: an empty chain is left in chain_for |
| 479 | coagent-audit (gate r5 N8): largest-version figure | AUDIT-NOTES | test item: PROPOSAL_FIELD_BOUND margin assumed |
| 490 | coagent-audit: seat cap of own seat refuses | OWNER | "a remedy ... is the design owner's decision" |
| 510 | QA-n4: edited R5-m1 gate test prints refused | AUDIT-NOTES | test item; "no assertion is affected" |
| 515 | coagent-audit: roster fork whose conflict-slot write fails | AUDIT-NOTES | small fault: answers Store, not Fork |
| 520 | A removed person can be re-proposed under | ROSTER-NOTES | removed keys; keep removed keys, or refuse at intake |
| 525 | Proposals are signed in the Roster domain | ROSTER-NOTES | crates/coagent-roster/src/proposal.rs:159 returns SignDomain::Roster; Proposal domain is "a REQUEST to coagent-crypto" (G54 lists it under GROUPS-WIRE) |
| 530 | The relay's TLS key is not wiped | RELAY-NOTES | TLS key wipe (G23) |
| 535 | --identity-file on Windows is refused | RELAY-NOTES | "needs the owner's Windows machine"; could be W-LIFECYCLE |
| 540 | Identity-file owner check not run against a | RELAY-NOTES | "needs a second account and elevated rights" |
| 545 | Identity-file directories above the parent are not | RELAY-NOTES | walk up to / as ssh does |
| 550 | Creating an identity file needs a filesystem | RELAY-NOTES | "needs unsafe or a new dependency" |
| 555 | Identity-file leftover cleanup compares names case-sensitively | RELAY-NOTES | needs the file system's own name comparison |
| 560 | Equivalent or cosmetic survivors of the second | RELAY-NOTES | "no security effect" |
| 565 | Help text describes an access-control entry as | RELAY-NOTES | still at crates/coagent-cli/src/args.rs:20 |
| 570 | coagent-policy: product's own MCP tools other than | KNOWN-TOOLS | "strict ... until it is given its own entry" |
| 575 | coagent-policy: named subagent calls are strict until | NO ACTION | "[the coordinator] ruled 2026-11-18 that it stands as built and the cost is accepted for now" |
| 580 | coagent-policy: no isolation field means local reads | OWNER | "owner's decision: treat every helper call with a custom agent type as strict, or accept" |
| 588 | coagent-audit QA3-n1: store filled under an older | AUDIT-NOTES | "decide before any release that could meet a store from an older build" |
| 593 | coagent-audit QA3-n2: grid test starts at 8 | AUDIT-NOTES | "Extend the grid in a later round" |
| 598 | coagent-audit QA3-n3: pin's name still describes old | AUDIT-NOTES | "a rename was not ruled" |
| 603 | D-S1: daemon seal policy driven only by owner | AUDIT-NEXT-B | owner's command wired; "due() and the other triggers not wired (DQ-S1)" |
| 611 | D-S2: no other mutating call between seal_export | LIKELY DONE | the daemon seals only through AuditHost::seal in one step: crates/coagent-daemon/src/audit.rs:18-22, :932 |
| 618 | D-S3: persist plan.bundle durably and pending anchor | LIKELY DONE | built in the host; daemon calls host.seal (audit.rs:932); entry's note "wired by AUDIT-WIRE" |
| 625 | DQ-S2: archive retention of sealed segment files | OWNER | "daemon lane and the owner (ruling R3)" |
| 630 | DQ-S1: the daemon's default seal policy | OWNER | "open question, for the owner"; "a product choice" |
| 635 | DQ-S5: should single-file verify refuse unlinked format-3 | OWNER | "the design owner's choice" |
| 640 | DQ-S6: re-anchoring (A-m6) and seals | OWNER | "open question, for the design owner" |
| 645 | coagent-audit: seal_commit rebuild fails after commit put | NO ACTION | "recorded, not reachable" |
| 657 | coagent-daemon R6-3: row 54's clock counted as | DAEMON leftovers | both clocks call resync("T-RTO") at crates/coagent-daemon/src/recovery.rs:2232, :2239 |
| 662 | coagent-daemon R6-4: cost of row 54's clock | NO ACTION | "no action asked; recorded so the cost is known" |
| 674 | coagent-daemon tests: gr2 bulky audience test can | DAEMON leftovers | flaky under load; "for the check to make or rule on" |
| 679 | coagent-roster M3 DEPUTY: admit_view repeats admit's observer | ROSTER-NOTES | two copies of the observer list |
| 694 | coagent-roster D-3: fork evidence about deputy kept | ROSTER-NOTES | "a per-epoch or per-holder split is a design choice" |
| 700 | coagent-daemon D-7: daemon must use admit_view | GROUPS-WIRE | still admit(...) at crates/coagent-daemon/src/engine.rs:3488 |
| 705 | coagent-policy: KNOWN_TOOLS entries owed for inbox_read and wait | KNOWN-TOOLS | no inbox_read/wait entry in crates/coagent-policy/src/known.rs |
| 710 | The hook client is a separate binary | COLLABORATE | `coagent hook`; "a packaging change for M5" |
| 715 | The liveness witness is bound by tool name | LIKELY DONE | witness bound to tool_use_id: crates/coagent-daemon/src/gate.rs:14-18, :26-28 (a same-user program naming a known id is the remaining limit, entry 1939) |
| 720 | A tool call whose gate request is over | DAEMON leftovers | hook still denies at TOO_LARGE, crates/coagent-hook/src/main.rs:39, :96, :114; "needs a design decision" |
| 725 | Gate mode gates every Claude Code session | COLLABORATE | "the /collaborate skill and ${CLAUDE_SESSION_ID} binding are not in the preview"; GATE-BIND may have closed part of it (NOT ESTABLISHED) |
| 730 | A relative --exclude glob covers the whole workspace | POLICY leftovers | demo half done at 4039f96; policy dialect question left |
| 736 | The daemon does not learn the owner's answer | RESULT-CAPTURE | "needs a PermissionRequest hook or PostToolUse capture" (G43); no PostToolUse in crates/coagent-daemon/src |
| 741 | The red-controls row format cannot carry cargo features | DAEMON leftovers | scripts/red-controls-daemon.sh:179 says so |
| 746 | Gate mode: witness from another Claude Code session | LIKELY DONE | a read must name the same tool_use_id: crates/coagent-daemon/src/gate.rs:17-19 |
| 751 | Gate mode: the ask reason shown carries | OWNER | "whether the terminal prompt should show a shorter summary than the console card is a design question" (note 33 E-3) |
| 756 | DOCUMENTED LIMIT: whoever copies relay-identity.key | NO ACTION | "by design (design 06 §4.4 ...)" |
| 761 | DOCUMENTED LIMIT: any same-user program can read relay-identity.key | NO ACTION | "Accept it for the beta and say so plainly" |
| 766 | DOCUMENTED LIMIT: killed daemon leaves .relay-identity.key tmp | NO ACTION | documented limit, "the same class as every other state file's temporary copy" |
| 789 | Host daemon restart before old relay releases port | DAEMON leftovers | "a short wait for the saved port is a design choice not in the rulings" |
| 794 | TlsIdentity and IdentityBlob do not wipe key bytes | RELAY-NOTES | crates/coagent-relay/src/tls.rs:84, :143; no wipe/zeroize in coagent-relay/src |
| 799 | Saved identity opened by path after its checks | DAEMON leftovers | "needs libc constants (a new dependency) or unsafe" |
| 810 | Red control quarantine_overwrite can miss its break | DAEMON leftovers | "make the test retry ... (or inject the clock)" |
| 815 | rr_refused_bytes_shard_2 failed once at finish() wait | DAEMON leftovers | "not reproduced, so the entry stays open" |
| 823 | coagent-audit: a stronger I2 in seal_props | AUDIT-NOTES | test item; "the check ruled the current form acceptable" |
| 828 | a3_props.rs kind_max has no Record::Segment arm | AUDIT-NOTES | "an omitted permitted edit, ruled acceptable" |
| 833 | seal_commit stop indices 4+ reached only by unit | AUDIT-NOTES | test coverage item |
| 838 | restore_from takes Segment own start without checking | AUDIT-NOTES | "the stated limit of plain resume (R4-m3)" |
| 843 | verify_segments holds every file the caller passes | AUDIT-NOTES | a streaming form would hold two files at a time |
| 848 | Windows pipe name: one folder, two spellings | NO ACTION | "by design of P-2 ... recorded as a limit, not a fault" |
| 858 | Windows caller check: process id reused | NO ACTION | "inherent to process-id lookups; stated in the module notes" |
| 863 | Windows caller and server checks have no run-time red control | WIN-SECURITY | needs a Windows machine |
| 874 | Windows listener: caller check rests on client process number | WIN-SECURITY | fix via impersonation; "README W3 item 16 measures it first" |
| 879 | Windows caller check admits restricted or deny-only token | WIN-SECURITY | "Same account; recorded only" |
| 884 | Windows is_name_taken reads any PermissionDenied as in-use | WIN-SECURITY | misleading message in coagent-ipc windows.rs |
| 895 | Windows kit: the built programs have NEVER been run | W-TESTS | coagentd has run on the PC since; no record of coagent.exe, coagent-hook.exe, coagent-mcp.exe started |
| 900 | Windows kit: Microsoft cache in ONE folder | NO ACTION | "the owner granted it on the card" |
| 905 | Windows kit: cargo-xwin case-sensitive volume | NO ACTION | "it is a limit of the tool; the script works around it" |
| 910 | Windows kit: licence step rests on owner's card answer | OWNER | "reading the terms is a human step before any use beyond this Mac" |
| 915 | Windows kit: hosted Windows build machine is the other | OWNER | "a spend and a new place for secrets and code, the owner's call" |
| 920 | coagent-roster: a kept entry could now carry its proposal | ROSTER-NOTES | "a decision for the coordinator (design note C-3)" |
| 925 | coagent-daemon: what SessionReport grant_change and dropped mean | GROUPS-WIRE | "the daemon does not carry admissions yet" |
| 930 | coagent-roster tests: item13 builds a body settle could not | ROSTER-NOTES | "hides no product behaviour" |
| 935 | Design note 14 §4.10: example cannot be constructed | NO ACTION | the note is outside the repo; "The note's conclusion ... stands" |
| 940 | ROSTER-SETTLE: items the independent check listed NOT TESTED | GROUPS-WIRE | "(1) and (2) are later lanes"; (3)/(4) optional re-checks |
| 945 | Windows listener: no test catches removal of yield_now | W-TESTS | "no Windows machine" |
| 950 | coagent-policy: own inbox_read and wait stay untaught | KNOWN-TOOLS | known.rs:60-61 list only share/send |
| 955 | coagent-policy: mode value buildable from any crate | DAEMON-MODE | "belongs to the lane that switches the mode on" |
| 960 | BYPASS_REFUSED_WORDS docs row checked by t21 not t12_docs | POLICY leftovers | "a small change for a later lane that owns that file" |
| 965 | mode on: relative hook cwd shell command allowed | DAEMON-MODE | "Owner of the fix: the lane that switches the mode on" |
| 970 | two fetch shapes for the switch-on lane to weigh | DAEMON-MODE | "for the lane that switches the mode on (and the owner)"; note 33 E-5 |
| 975 | AUDIT-HOST: non-Unix branch not compiled for Windows | LIKELY DONE | its body says "RESOLVED 2026-11-24 by lane AUDIT-HOST-FIX (FR-8 = a), as a TYPE-CHECK only" |
| 981 | AUDIT-HOST: seal window queue shared by every sender | AUDIT-NEXT-B | "a per-sender share, and message rate limits (D3), are the daemon's" |
| 987 | AUDIT-HOST: timer trigger last seal kept in memory | AUDIT-NEXT-B | "timer not wired"; follows DQ-S1 (630) |
| 993 | AUDIT-HOST N-2: lock file opened create(true) before check | LIKELY DONE | body RESOLVED by FR-3; crates/coagent-audit-host/tests/fix2_lock.rs exists |
| 999 | AUDIT-HOST N-3: poisoned store breaks status/export | LIKELY DONE | body RESOLVED by FR-4; crates/coagent-audit-host/src/tests/fix2.rs exists |
| 1005 | AUDIT-HOST N-4: no test reads unreadable anchor file | LIKELY DONE | body RESOLVED by FR-5; crates/coagent-audit-host/tests/fix2_anchor.rs exists |
| 1011 | AUDIT-HOST N-5: leftover temporary files accumulate | NO ACTION | "by design (P-5)" |
| 1016 | AUDIT-HOST P-r2-1: landed record answered with error | LIKELY DONE | body RESOLVED by FR-1/FR-2; src/tests/fix2.rs g01_* |
| 1023 | AUDIT-HOST N-r2-2: release Ok branch early return | LIKELY DONE | body RESOLVED by FR-6; src/tests/fix2.rs nr22_* |
| 1029 | Windows data folder: owner and access list not enforced | WIN-SECURITY | "OWED before any Windows build goes to another person"; crates/coagent-daemon/src/datadir.rs:481 notice still says not checked |
| 1034 | Windows: USERPROFILE is trusted as found | WIN-SECURITY | "part of the owed access check above" |
| 1039 | Windows: no folder sync, no atomicity claim | W-LIFECYCLE | "needs a design decision and Microsoft's own pages read" |
| 1044 | Windows: console close, logoff, Ctrl-Break end daemon | W-LIFECYCLE | daemon uses ctrl_c only (engine.rs:598-634); no ctrl_close/ctrl_break in daemon src |
| 1049 | Windows: hosting a relay is not ported | W-LIFECYCLE | daemon refuses with WINDOWS_NO_HOST_TEXT |
| 1055 | Windows: gate mode is refused | W-GATE-ON | "depends on spike W1 and the policy crate's Windows path rules being run" |
| 1060 | Windows: daemon test files and src unit tests not compiled | W-TESTS | "a Windows test support layer is the W-TESTS lane" |
| 1071 | Windows: same-user program can open further pipe instance | WIN-SECURITY | "for that crate's owner" |
| 1100 | Windows: one Ctrl-C test ended daemon with no stop line | W-LIFECYCLE | "Stays open as observed once" |
| 1123 | Windows: second Ctrl-C during shutdown | W-LIFECYCLE | "keep a listener alive until run returns" |
| 1128 | Windows: --gate refused by program only; read check-then-follow | WIN-SECURITY | "the Windows read half is WIN-SECURITY's and stays open" |
| 1134 | Windows: policy crate reserved-name list lacks CLOCK$ | POLICY leftovers | winrules.rs:20 has CONIN$/CONOUT$; no CLOCK (control: CONIN hit in the same file) |
| 1157 | .gitattributes would rewrite future CRLF fixture or .bat | NO ACTION | "nothing to protect yet ... BACKLOG only, no attribute line now" |
| 1162 | Windows: four shapes win_guards text guards do not see | W-TESTS | "A real fix is a Windows run of the behaviour" |
| 1167 | Old Windows checkout silently keeps CRLF | W-TESTS | a detector is new work (could go to a `coagent doctor` line) |
| 1172 | A hand send passes the gate | OWNER | "a design question, not decided here"; note 33 E-4 |
| 1177 | Unread peer text sits in clear | OWNER | "is that acceptable under the gate's claim: the owner's call"; note 33 E-12 |
| 1188 | A lost invitation blocks a new one until | DAEMON leftovers | "a behaviour question for the owner / a design round"; note 33 E-9 is the decision |
| 1193 | preview/make-plugin.sh and pvpaths.py do not know Windows | PREVIEW-TIDY-WIN | plugin maker on Windows (G11) |
| 1204 | preview/demo/setup.sh writes COMMANDS.txt with mode 644 | PREVIEW-TIDY-WIN | still at preview/demo/setup.sh:93 (tee), no chmod/umask in the file |
| 1209 | A sheet's mkdir root before setup.sh collides | PREVIEW-TIDY-WIN | words done at 4039f96; the code half "stays open for the setup.sh code lane" |
| 1215 | A guest's first chan.open right after joining | DAEMON leftovers | diagnosed (tests/dn_g28.rs); "whether to wait or log it more quietly is for a ruling" |
| 1228 | Older Windows text in docs/DAEMON.md predates | DAEMON leftovers | docs/DAEMON.md:644 "Everything else is NEVER RUN" still there |
| 1233 | A command run by the agent's Bash | DAEMON-MODE | "a typed terminal confirmation must not be counted as agent-proof"; note 33 E-1 |
| 1238 | Result capture must register PostToolUseFailure as well | RESULT-CAPTURE | no PostToolUseFailure in crates/ |
| 1243 | An owner-only line via hook systemMessage | NO ACTION | measured record; no systemMessage in crates/ |
| 1248 | Claude Code's own pane does not keep | NO ACTION | MEASURED fact; the viewer already shows the whole command |
| 1253 | Fresh interactive sessions start in auto mode | MEASURE | "whether it outranks the server-side reviewer is unmeasured" |
| 1264 | A hook ask for a Write in | DAEMON-MODE | "in APPROVE the owner cannot count on seeing the gate's card ... for file edits" |
| 1269 | Commit 379ceaa of branch allow-measure holds | PACKAGING/RELEASE | "To be covered by the sweep before any publication" |
| 1274 | C3b needs: W1 run on the owner's | OWNER | "needs a machine or an owner's choice"; note 33 E-13 |
| 1279 | C3b needs: coagentd --gate is refused on | W-GATE-ON | crates/coagent-daemon/src/engine.rs:108-114 WINDOWS_GATE_REFUSED_TEXT |
| 1284 | C3b needs: gate mode reads HOME | W-GATE-ON | crates/coagent-daemon/src/main.rs:256 |
| 1289 | C3b needs: the gate fixes the Unix | W-GATE-ON | crates/coagent-daemon/src/gate.rs:34, :257, :373, :412 PosixNormaliser |
| 1294 | C3b needs: the Windows path normaliser is | W-GATE-ON | WindowsNormaliser not named in daemon src (control: PosixNormaliser hits) |
| 1299 | C3b needs: the plugin maker's forbidden-folder check | PREVIEW-TIDY-WIN | os.sep, USERPROFILE, the Windows template (G12) |
| 1304 | C3b needs: a gated agent run headless | DAEMON-MODE | "a design and owner question for C3b (the owner's two modes)" |
| 1309 | Before any publication of this repository, the | PACKAGING/RELEASE | pre-publication history sweep; "no history rewrite now" |
| 1316 | W1 has not been run on a | OWNER | "needs Git for Windows removed from a PC, which is the owner's hands" |
| 1321 | W1 runner: in the look-alike set-up | W-TESTS | "the judge must FAIL such a case" |
| 1326 | W1 runner: no witness that the hook | W-TESTS | runner change for a future W1 run |
| 1331 | coagent-policy: a hard link inside the workspace | POLICY leftovers | "a known limit of path canonicalisation" |
| 1336 | ALLOW-MEASURE r3 M-1: RESULT's line scan_bytes.py | PREVIEW-TIDY-WIN | spike words; "stays words only, by ruling; open" |
| 1348 | ALLOW-MEASURE r3 N-c: lines outside M9 | NO ACTION | "The runner comment in run.sh stays (a runner file; ruling), so open" |
| 1372 | ALLOW-MEASURE r3 N-g: 88 lines in 35 | PACKAGING/RELEASE | "the pre-publication sweep decides" |
| 1377 | The local activity viewer's terminal can be | CONSOLE | "a fix needs a surface the agent cannot write to" (G39) |
| 1388 | Local activity times are shown in UTC | VIEWER | still UTC: crates/coagent-daemon/src/watch.rs:50, :195 |
| 1399 | W-GATE-TEST r2 n2: raw/README.md:1 Empty until | NO ACTION | "Left by ruling ... the stale word stays" |
| 1405 | W-GATE-TEST r2 n3: the lane's history-sweep | PACKAGING/RELEASE | adds two uuids to the sweep |
| 1411 | W-GATE-TEST r2 n4: the 14 raw | PACKAGING/RELEASE | "the pre-publication sweep weighs it" |
| 1416 | W-GATE-TEST r2 n5: counts of older session | PACKAGING/RELEASE | record for the sweep |
| 1421 | VIEWER-NOTES (FR-B3): wrap at a space | OWNER | "the owner to be shown both screens" |
| 1426 | VIEWER-NOTES record (N-D, no action under FR-3) | NO ACTION | "recorded only" |
| 1431 | VIEWER-NOTES record (N-G, no action): two restarts | NO ACTION | "none needed ... recorded only" |
| 1442 | Which characters real Claude Code can put | MEASURE | "needs a documentation read cited by URL or a model run" |
| 1447 | coagent-policy (POLICY-OWNER-MODE, FR-A2): the owner's ALLOW texts | DAEMON-MODE | placeholders at crates/coagent-policy/src/engine.rs:181, :250; note 33 E-2 |
| 1452 | coagent-policy (FR-A7): t27_owner_dark fails BY DESIGN | DAEMON-MODE | no OwnerAllow call in crates/coagent-daemon |
| 1457 | coagent-policy (FR-A8): M-1b, n-B and n-C | DAEMON-MODE | "fix in L5 ... weigh n-B/n-C with the owner" |
| 1462 | coagent-policy (FR-A3 measurement): what the refused list | DAEMON-MODE | "the coordinator weighs widening ... before L5" |
| 1467 | coagent-policy (POLICY-OWNER-MODE): this product's own inbox_read | KNOWN-TOOLS | known.rs:60-61 hold only share/send (control: KNOWN_TOOLS hits) |
| 1472 | Secret scanner over-flags everyday text | OWNER | "loosening ... is a later, measured ruling" (with 1584) |
| 1477 | Secret scanner known misses | AUDIT-NOTES | "the =/ skip in the redactor belongs to the lane that owns coagent-audit" |
| 1482 | If a scanner finding's count is ever | SCANNER-WIRE | "the wiring lane decides the card" |
| 1487 | The audit redactor misses a password flag | AUDIT-NOTES | crates/coagent-audit/src/redact.rs:491 starts a flag only after whitespace |
| 1492 | Secret scanner: U+2029, VT and FF as | UNPLACED | "a later lane with its own two-head differential"; no scanner-rules lane (SCANNER-WIRE only wires) |
| 1497 | An invitation whose own relay child died | DAEMON leftovers | 3 s MB_DOWN_GRACE (engine.rs:267) "the lane's choice, not a ruling" |
| 1502 | Design 06's changed-identity text says do not | DAEMON leftovers | "is a design question" |
| 1507 | --relay-url sha256: or --relay-url ::: is | DAEMON leftovers | "for the coordinator's ruling" |
| 1512 | VIEWER-NEXT record (the second check's N-7) | NO ACTION | "record only" |
| 1517 | AUDIT-WIRE (check note N-b of QA-AUDIT-HOST-FIX) | AUDIT-NEXT-B | the daemon must read a second Ok(Released); no Input::Release in daemon |
| 1523 | coagent-audit (check note N-e of QA-AUDIT-HOST-FIX) | AUDIT-NOTES | "owned by the later lane AUDIT-NOTES" |
| 1528 | scripts/red-controls-audit-host.sh: two pairs of red rows | AUDIT-NOTES | scripts/red-controls-audit-host.sh:77 shared log name |
| 1533 | AUDIT-HOST (check finding m-2 of QA-AUDIT-HOST-NOTES) | AUDIT-NOTES | docs/AUDIT-HOST.md:89 still "As the row of answer" |
| 1539 | AUDIT-HOST (check note N-1 of QA-AUDIT-HOST-NOTES) | NO ACTION | "by design ... refused either way, nothing touched" |
| 1540 | AUDIT-HOST (check note N-2 of QA-AUDIT-HOST-NOTES) | AUDIT-NOTES | "the open order (lock, try_lock, entries) is mandated"; no fix given (could be NO ACTION) |
| 1541 | AUDIT-HOST check note N-3: test strength | AUDIT-NOTES | notes_docs.rs:41 collapses rows (:55, :73) though "byte for byte" is claimed |
| 1542 | AUDIT-HOST check note N-4: wording | AUDIT-NOTES | record wording only (host.rs:1260 should read :1290) |
| 1543 | coagent-policy POLICY-NOTES item 1 owed to switch lane | DAEMON-MODE | "owed to the switch lane: state this limit on the switch screen" |
| 1548 | coagent-policy POLICY-NOTES item 2 agent-program spellings | DAEMON-MODE | "the switch screen states the limit" |
| 1553 | coagent-policy POLICY-NOTES item 3 blanks-only command | MEASURE | "UNVERIFIED (no model run)"; "a host run belongs to L5" |
| 1558 | coagent-policy POLICY-NOTES item 4 absolute cwd | W-GATE-ON | is_absolute "never tested on Windows" |
| 1563 | coagent-policy owner texts linked into daemon binary | NO ACTION | "record only (the coordinator's ruling R-4)" |
| 1568 | Outside crates/ the spike depends on policy | NO ACTION | "nothing to fix unless the spike is retired" |
| 1579 | Secret scanner seven password-flag forms not reached | NO ACTION | "record only in SCANNER-NEXT" |
| 1584 | Secret scanner owner's strictness decision at wiring time | OWNER | "the owner's strictness decision at wiring time" |
| 1609 | Multi-candidate invitation flagged identity changed | DAEMON leftovers | "record only (ruling R-9 of DAEMON-NEXT)... is a design question" |
| 1614 | Stopped relay guard killed, relay left running | DAEMON leftovers | relay_child.rs:414-422 stop arm kills only the guard; banner path :392 kills the relay; "needs its own lane" |
| 1619 | JOINER still gets other side left mailbox | DAEMON leftovers | "cannot tell a dead relay... without a new signal" |
| 1624 | coagent-policy POLICY-NEXT item 1 change/delete/send | DAEMON-MODE | "owed to the switch lane: state this limit" (owner answered a, line 1877) |
| 1629 | coagent-policy POLICY-NEXT item 2 mentions cannot be approved | DAEMON-MODE | "state it on the switch screen" |
| 1634 | AUDIT-WIRE N-r2-1: row 14 names files | AUDIT-NOTES | docs/AUDIT-HOST.md row 14 wording |
| 1639 | AUDIT-WIRE N-r2-3: row 14 step 0 wording | AUDIT-NOTES | docs wording point |
| 1644 | AUDIT-WIRE N-r2-4: NothingToSeal vs the seal once | AUDIT-NOTES | "the docs wording is not this lane's" |
| 1649 | AUDIT-WIRE N-r2-5: SealInProgress caller's own window | AUDIT-NOTES | docs wording, row 15 |
| 1654 | AUDIT-WIRE N-r2-6: notes_docs presence not order | AUDIT-NOTES | "compare the table's raw lines, in order" |
| 1659 | AUDIT-WIRE: rest of road plan G53 | AUDIT-NEXT-B | rate limits, totals, seal triggers, `coagent audit verify`, local-only record |
| 1660 | AUDIT-WIRE: filed logs of 64 MiB never deleted | OWNER | "the owner's known limit... (DQ-S2 open)" |
| 1661 | AUDIT-WIRE cannot tell row-13 from row-14 Dir | AUDIT-NOTES | needs host's limits_dirty exposed |
| 1670 | AUDIT-WIRE F-2: record of unsent message | AUDIT-NEXT-B | "Open for the next audit lane" |
| 1675 | AUDIT-WIRE F-4: reply charged to peer allowance | AUDIT-NEXT-B | "Open for the next audit lane" |
| 1680 | AUDIT-WIRE F-6: status.audit.reason loses cause | LIKELY DONE | body: "Resolved: 2026-11-26 by AUDIT-NEXT-A"; crates/coagent-daemon/tests/an_create.rs exists |
| 1686 | AUDIT-WIRE Notes N-1 to N-9 | AUDIT-NEXT-B | only N-3 open, "it needs ipc.rs and engine.rs" |
| 1711 | coagent-policy POLICY-AT item 2 send example wording | DAEMON-MODE | "the screen's words are the owner's"; answered a (line 1877) |
| 1716 | coagent-policy POLICY-AT R-2: free text 161 pieces | LIKELY DONE | closed by POLICY-B E-1 (line 1880 [x]); crates/coagent-policy/src/shell/mod.rs:495 scan_free_text |
| 1721 | coagent-policy option word ending slash over-refusal | POLICY leftovers | "a fix needs its own differential" |
| 1726 | coagent-policy POLICY-AT fix round six open points | POLICY leftovers | n-2, n-7, n-9 still open; n-10 fixed |
| 1731 | Measured U-B2 I1: tool_use_id passed to MCP | NO ACTION | "measurement lane, no product change" |
| 1736 | Measured U-B2 I1: what identifies the call | NO ACTION | "measurement lane" |
| 1741 | Measured U-B2 E1 E2 E3: elicitation answered | OWNER | "which surface the owner confirms the switch on is the owner's decision"; note 33 E-1 |
| 1746 | Measured U-B2 E2-mid: ConfigChange block | NO ACTION | "measurement lane, no product change" |
| 1751 | Measured U-B2 T1: MCP tool names renamed | NO ACTION | "measurement lane, no product change" |
| 1756 | Measured U-B2 P1: plugin exec-form hook runs | NO ACTION | "measurement lane, no product change" |
| 1761 | Measured U-B2 S1: skill injected line aborted | MEASURE | "a changed rig, so a new ask to the owner" |
| 1766 | Measured U-B2 W1: ask reason shown in Write | NO ACTION | measured fact |
| 1771 | U-B2 inject.sh logs meaningless rc | MEASURE | rig fix "applies to any later run" |
| 1776 | U-B2 raw files keep signature blobs plan label | PACKAGING/RELEASE | "decided in the pre-publication sweep" |
| 1781 | Method note: commit the rig first | MEASURE | "Method note for the next measurement lane" |
| 1786 | Method note: runner calls per-run check | MEASURE | "Method note for the next measurement lane" |
| 1791 | Method note: unset LAUNCHED_BY_SESSION_IDS | MEASURE | "Method note for the next measurement lane" |
| 1809 | AUDIT-WIRE doc debt AUDIT-HOST.md:3-4 | AUDIT-NOTES | docs/AUDIT-HOST.md:3-4 still "nothing depends on it yet" |
| 1811 | AUDIT-NEXT-A m-1: see status.audit names no cause | AUDIT-NEXT-B | crates/coagent-daemon/src/audit.rs:114, :122, :128, :138 |
| 1816 | AUDIT-NEXT-A N-1: NothingToSeal wording | AUDIT-NEXT-B | audit.rs:512 picks T_NOTHING_NEW |
| 1821 | AUDIT-NEXT-A N-2: end it and pair again | AUDIT-NEXT-B | audit.rs:141 |
| 1826 | AUDIT-NEXT-A N-3: seal_once None counts a call | AUDIT-NEXT-B | "unreachable ... for a later lane" |
| 1831 | AUDIT-NEXT-A N-5: no test of create failure | AUDIT-NEXT-B | "a later lane can add the case" |
| 1836 | AUDIT-NEXT-A N-9: restore reason replaces cause | AUDIT-NEXT-B | "a later lane may add the sentence there too" |
| 1841 | Preview from peer stored as written | NO ACTION | "recorded, nothing built. The owner will be told" |
| 1846 | REDACT_WINDOW_BYTES comment is false | AUDIT-NOTES | crates/coagent-audit/src/redact.rs:20 |
| 1852 | Email addresses the new rule does not catch | AUDIT-NOTES | residual misses "left for a later lane" |
| 1879 | repository pre-publication sweep all branches history | PACKAGING/RELEASE | "must cover every branch and all history" |
| 1896 | coagent-policy POLICY-B records four measured costs | POLICY leftovers | deny text unchanged at crates/coagent-policy/src/engine.rs:243 |
| 1904 | coagent-policy POLICY-B fix round three notes | POLICY leftovers | red-controls.sh:116-121 pipe; engine.rs:243 text |
| 1914 | coagent-policy POLICY-B m-4: pieces bounded by count | POLICY leftovers | "the per-piece check is in src/engine.rs, outside this lane" |
| 1939 | Gate witness open to same-user program | UNPLACED | part (2) measured (docs/DAEMON.md:989-994); (1) "needs a way to tell Claude Code's own hook from another same-user program, which no lane has"; (3) slot per call |
| 1944 | Rehearsal F1: product's wait not taught | KNOWN-TOOLS | crates/coagent-policy/src/known.rs:60 has share, no wait/inbox_read |
| 1949 | Rehearsal record F2: Yes, and don't ask | KNOWN-TOOLS | "What choosing it does was not tried" (could be MEASURE) |
| 1954 | Rehearsal record F3: Claude Code 2.1.332 starts | MEASURE | "What auto mode does with a call the gate allows was not tried" |
| 1965 | The refusal text this command takes no | DAEMON leftovers | crates/coagent-daemon/src/ipc.rs:328 |
| 1989 | coagent-policy (POLICY-C; R-a): measured | NO ACTION | measured record; "the weights stay in this lane" |
| 1994 | coagent-policy (POLICY-C; R-e): name in free | POLICY leftovers | "no answer of the gate changes in this lane" |
| 2000 | coagent-policy (POLICY-C): work measure of scan B | POLICY leftovers | bound design item |
| 2007 | The IPC request shutdown has not been | W-LIFECYCLE | "type-checked … never run" on Windows |
| 2012 | An app's End session must file the | LIKELY DONE | apps/desktop/src-tauri/src/service/session.rs:78-80 end_sequence seals first |
| 2017 | apps/desktop (APP-SHELL): the CoAgent app's skeleton | NO ACTION | as-built record |
| 2023 | apps/desktop and the wizard (APP-SHELL, FC-1) | LIKELY DONE | service/session.rs:78-80, as 2012 |
| 2033 | app and PACKAGING (APP-FIX, item 4): status | LIKELY DONE | apps/desktop/src-tauri/src/service/daemon.rs:163-164 passes --idle-exit-secs never |
| 2038 | PACKAGING (APP-FIX, item 5; three notes) | PACKAGING-final | "packaging, the identifier and the Windows kit are PACKAGING's" |
| 2043 | daemon lane (APP-FIX, FOR [the coordinator] 5): Activity | DAEMON leftovers | apps/desktop/src-tauri/src/views.rs:6-8 rewrites the texts; needs a pub fn in watch.rs |
| 2048 | Pair by short code (lane PAIR-CODE): Mac | W-TESTS | PC side "type-checked … never run" |
| 2053 | For the wizard-text and app lanes: three | LINK-UI | screen 6 words |
| 2058 | A learned relay pin is not compared | DAEMON leftovers | cmd_join_code stores the pin without comparing it |
| 2064 | The PC stop by shutdown is type-checked | W-LIFECYCLE | "needs the PC run of the entry above" |
| 2070 | A dead code is remembered in memory | LIKELY DONE | closed by a6a9f0d (line 2137); crates/coagent-daemon/src/engine.rs:310, :1993 dead-codes.json |
| 2075 | Trust-read M-1: the Mac can show a | UNPLACED | convener says paired while the joiner failed; needs a pairing-hardening lane (daemon plus screens) |
| 2080 | Trust-read M-2: the joiner's hello and the | UNPLACED | a wire change in coagent-crypto pairing.rs and coagent-proto handshake.rs; no lane owns them |
| 2085 | Trust-read M-3: a host that reaches the | RELAY-NOTES | nameplate taking blocks code links; relay limits or longer nameplate |
| 2090 | Trust-read m-1: a failed guess is not | DAEMON leftovers | the convener's failure texts; screen follow-up in LINK-UI |
| 2095 | Trust-read n-1: spake2 0.4 accepts the identity | UNPLACED | no small-order guard in coagent-crypto pake.rs; needs a crypto lane |
| 2100 | Trust-read n-2: join_code blocks the daemon's engine | DAEMON leftovers | up to 10 s on the engine loop |
| 2105 | Trust-read n-3: end answers ended false when | DAEMON leftovers | crates/coagent-daemon/src/engine.rs:2448-2456 |
| 2110 | cargo warns unused workspace dependency rand_core | PACKAGING/RELEASE | Cargo.toml:38 declared, unused (duplicates 191) |
| 2115 | A dead-code record that survives a restart | LIKELY DONE | option (b) in a6a9f0d (line 2137); engine.rs:2505 writes dead-codes.json |
| 2121 | Sentences in two crates' comments that the | UNPLACED | false comments at crates/coagent-crypto/src/pairing.rs:18-19, :26 and coagent-proto/src/handshake.rs:6-7; a ready patch exists; no lane owns crypto/proto |
| 2126 | The dead-code reply's middle clause a pairing | DAEMON leftovers | engine.rs:98-99 CODE_DEAD_TEXT |
| 2131 | The dead-code record's life is counted on | NO ACTION | "harmless as built" |
| 2138 | Two timing rules of the kept dead-code | DAEMON leftovers | "test additions owed, no product change" |
| 2139 | relay lane / PACKAGING (SERVICES, RULING 7): a | RELAY-NOTES | relay keeps listening after a killed app; no --exit-on-stdin-eof in crates/ |
| 2144 | SERVICES follow-up (RULING 8): home address is | SERVICES-next | only en0 read; "choosing among interfaces goes to BACKLOG" |
| 2149 | SERVICES follow-up (RULING 8, address changes during | SERVICES-next | no address watcher; re-link rule "which no ruling covers" |
| 2154 | daemon lane (SERVICES, ADDENDUM-1 point 2): status | DAEMON leftovers | "a 'restored' flag is a daemon change" |
| 2159 | daemon lane (SERVICES, T9 9b): a seal | DAEMON leftovers | app compares action text (service/session.rs:72); needs a nothing_new field |
| 2164 | daemon lane (SERVICES): end on a session | DAEMON leftovers | engine.rs:2467 answers ended true on an ended session |
| 2170 | SERVICES: cases written in code but not | SERVICES-next | fault-injection tests owed; 10-minute and 30 s bounds not run |
| 2176 | SERVICES: a daemon the app started under | OWNER | "A way out for the owner … is a design/WIZARD question" |
| 2181 | SERVICES: adoption reads the process's arguments as | SERVICES-next | needs the argument vector via sysctl |
| 2186 | SERVICES: a subnet's own broadcast or network | SERVICES-next | address_from has no netmask |
| 2191 | PC (for PACKAGING's first PC work order) | PACKAGING-final | SERVICES' Windows lines unrun; a PC work-order item |
| 2196 | daemon lane (found by SERVICES fix round) | DAEMON leftovers | reconnect 50-100 s; engine.rs:213 backoff_max 60 s |
| 2202 | SERVICES: a link at Library/Application Support is | OWNER | "that is a ruling, not a fix" |
| 2207 | SERVICES: the folder rule's another-user half not | SERVICES-next | "needs a second account or root" |
| 2212 | SERVICES: the window between the folder check | SERVICES-next | check-then-open race; needs openat |
| 2217 | SERVICES: Start session 8h's last arm has | LIKELY DONE | closed [x] at line 2247; apps/desktop/src-tauri/tests/sv_one_stop_request.rs:21, :285 |
| 2222 | PLUGIN-RENDER (found by SERVICES fix round 2) | SERVICES-next | plugin/write.rs:222-245 stages without a link check of the CoAgent folder |
| 2227 | SERVICES: one shared stop our relay by | SERVICES-next | refactor of duplicate steps |
| 2232 | SERVICES: the signal fallback after a stop | SERVICES-next | no real-program row |
| 2237 | SERVICES: the folder window without a held | SERVICES-next | same race as 2212, for relay.id |
| 2242 | SERVICES: a daemon that reports another pid | SERVICES-next | trusts status.pid; needs getpeereid |
| 2248 | SERVICES: a stranger met during a session | SERVICES-next | "is for the coordinator" |
| 2253 | SERVICES: a started daemon that stops answering | SERVICES-next | needs a rule (no restart over a living child) |
| 2258 | SERVICES: a daemon can be started over | SERVICES-next | needs a probe before every spawn (service/mod.rs:768, :785); note 33 A4 item 1 |
| 2263 | Windows: daemon test targets that do not | W-TESTS | tests/common/mod.rs uses std::os::unix; "a Windows test layer is its own lane" |

## Totals per placement

Command, run over this file: `awk -F' \\| ' '/^\| [0-9]+ \|/{print $3}' <this file> | sort | uniq -c | sort -rn`. Row count: `awk ... '{n++}'` prints **rows: 356**. The row line numbers were then compared by `diff` with `grep -n -i '^- \[ \]'` on BACKLOG.md at the SHA, and the diff was empty: every open entry has exactly one row.

| Placement | Count |
|---|---|
| DAEMON leftovers | 39 |
| AUDIT-NOTES | 39 |
| NO ACTION | 38 |
| OWNER | 28 |
| LIKELY DONE | 25 |
| POLICY leftovers | 20 |
| AUDIT-NEXT-B | 18 |
| SERVICES-next | 15 |
| DAEMON-MODE | 15 |
| UNPLACED | 14 |
| PACKAGING/RELEASE | 13 |
| RELAY-NOTES | 12 |
| WIN-SECURITY | 10 |
| W-TESTS | 10 |
| MEASURE (extra placement) | 10 |
| ROSTER-NOTES | 8 |
| W-LIFECYCLE | 7 |
| W-GATE-ON | 6 |
| KNOWN-TOOLS | 6 |
| PREVIEW-TIDY-WIN | 5 |
| GROUPS-WIRE | 5 |
| COLLABORATE | 3 |
| RESULT-CAPTURE | 2 |
| PACKAGING-final | 2 |
| VIEWER (G37) | 1 |
| VERIFY-COMMIT | 1 |
| SCANNER-WIRE | 1 |
| LINK-UI | 1 |
| CONSOLE | 1 |
| CONNECTION-CHOICE | 1 |
| **Total** | **356** |

These lanes received no entry: CONVERSATION, USER-DOCS, WIZARD and LAUNCH-next. Those lanes come from notes, verdicts and STATUS files, not from BACKLOG. That is expected, because BACKLOG holds deferred findings, not feature lists.

## LIKELY DONE (25): open checkbox, but the work appears at main

These rows are a candidate list for a words round that ticks boxes. Nothing has been closed.
- 8: key confirmation is built (crates/coagent-crypto/src/pairing.rs:148, test :517). Only the "RFC 9382" design wording remains.
- 13: ConfigChange is blocked (crates/coagent-daemon/src/gate.rs:326). It is partial: the user_settings test was never run.
- 28: the recogniser was removed (crates/coagent-policy/src/shell/ holds only mod.rs).
- 52: the roster uses the workspace sha2. It is partial: Cargo.lock still holds two versions.
- 182: attempts are persisted (crates/coagent-daemon/src/store.rs:240).
- 360: resume rebuilds the received-chain state from the store (crates/coagent-audit/src/session.rs:334, :627).
- 415: the causer is recorded (crates/coagent-daemon/src/audit.rs:823-824).
- 611 and 618: the daemon seals through AuditHost::seal (crates/coagent-daemon/src/audit.rs:18-22, :932).
- 715 and 746: the witness is bound to tool_use_id (crates/coagent-daemon/src/gate.rs:14-19, :26-28). The remaining limit is entry 1939.
- 975, 993, 999, 1005, 1016 and 1023: each carries "RESOLVED ... by lane AUDIT-HOST-FIX" in its own body, and the test files named exist under crates/coagent-audit-host/.
- 1680: its body says "Resolved: 2026-11-26 by AUDIT-NEXT-A", and crates/coagent-daemon/tests/an_create.rs exists.
- 1716: closed by the POLICY-B E-1 entry at line 1880 [x]. See crates/coagent-policy/src/shell/mod.rs:495.
- 2012 and 2023: apps/desktop/src-tauri/src/service/session.rs:78-80 seals before end.
- 2033: apps/desktop/src-tauri/src/service/daemon.rs:163-164.
- 2070 and 2115: closed by a6a9f0d, according to the correction at line 2137 (crates/coagent-daemon/src/engine.rs:310, :1993, :2505).
- 2217: a closed twin exists at line 2247 (apps/desktop/src-tauri/tests/sv_one_stop_request.rs:21, :285).

## UNPLACED (14)

- **Crypto and pairing, with no lane that owns `coagent-crypto` or `coagent-proto` (8 entries):**
  - 172: snow does not wipe its keys.
  - 196: spake2 does not wipe the code words.
  - 211: ChannelMap::open has no time argument.
  - 225: no small-order test.
  - 2080: Trust-read M-2, a change to the wire messages.
  - 2095: Trust-read n-1, spake2 accepts identity and small-order elements.
  - 2121: false comments in pairing.rs and handshake.rs; a patch is ready.
  - 2075: Trust-read M-1, the convener says paired while the joiner failed. This one spans the daemon and the screens.
  - **It would need a CRYPTO/PAIR-HARDEN lane.** That lane would own crates/coagent-crypto, crates/coagent-proto, the daemon's convener state and the pairing words on screen 6. Two of the entries need an upstream change or a wrapper.
- 33: elicitation can be auto-answered. It needs a ruling on whether the product uses elicitation (note 33 E-1 touches it), or else a USER-DOCS line.
- 67: edit cards show the tool input, not the real diff. It would need a daemon change that reads the file and computes the diff (the gate, or CONSOLE).
- 244: unread peer text is stored in clear. This is the same subject as 1177 (OWNER) and note 33 B20 and E-12. Once the owner rules, it would need an at-rest store lane.
- 249: no keep-alive, because addendum 4 forbids a heartbeat. It needs a ruling on the grace period or auto-pause. Note 25 counted it as no action.
- 1492: line-end and control-character rules of the scanner. It would need a SCANNER-RULES lane with its own two-head differential; SCANNER-WIRE only wires.
- 1939: the gate witness can be named by a same-user program. It needs a way to tell Claude Code's hook from another program ("which no lane has"), and the slot-per-call design.

## OWNER (28), grouped by decision

- **Where the switch to allow is confirmed, and the elicitation surface (note 33 E-1):** 1741. Related DAEMON-MODE rows that feed the same decision: 1233, 1264, 1304.
- **Card or summary in Claude Code's prompt (E-3):** 751.
- **A hand `send` (E-4):** 1172.
- **Unread text at rest (E-12):** 1177 (and 244, UNPLACED).
- **Audit seal policy and retention (E-8):** 625 (DQ-S2), 630 (DQ-S1) and 1660 (filed logs never deleted).
- **Audit design-owner items:** 635 (DQ-S5) and 640 (DQ-S6, re-anchoring); 471 and 490 (a re-added member and the seat cap; one state, two entries).
- **Receipts and full capture (E-11):** 385.
- **Verify ceremony and groups (E-10):** 201 (what a verify hard stop means), 206 (the 5 x 2^-31 bound), 221 (the decline step).
- **Policy limits (E-14):** 580 (custom helper types as strict). The 160-word bound itself (83) is placed under POLICY leftovers, and its text names the owner.
- **Agent-facing contract:** 296 (R2-8, cancelled pages of inbox_read and wait).
- **Secret scanner strictness:** 1472 and 1584.
- **Viewer wrap at a space:** 1421 ("the owner to be shown both screens").
- **Windows test conditions (E-13):** 1274 and 1316 (W1 on a PC without Git for Windows).
- **Windows kit (spend and licence, E-16):** 910 (the licence terms) and 915 (a hosted Windows build machine).
- **Dependencies and licence:** 42 (CDLA-Permissive-2.0 for webpki-roots) and 191 (an unused rand_core; "owner of the scaffold decides"; duplicated by 2110 under PACKAGING/RELEASE).
- **App (SERVICES):** 2176 (a way out for a daemon the app started; "a design/WIZARD question") and 2202 (refusing a link at Library/Application Support is "a ruling, not a fix").

The lost-invitation decision (E-9) sits on entry 1188. That entry is placed under DAEMON leftovers, and its text names the owner.

## Surprising, for the coordinator

1. **The 25 LIKELY DONE entries.** Seven of them say RESOLVED in their own body (975, 993, 999, 1005, 1016, 1023, 1680). Five have a closing correction or a closed twin elsewhere in the file (1716, 2070, 2115, 2217, and 2012/2023 by code). The open count of 356 therefore overstates the open work by at least these.
2. **The crypto and pairing cluster has no lane** (8 entries; see UNPLACED). It includes three Trust-read findings on the short-code pairing (M-1, M-2, n-1). M-1 is user-visible: the Mac can say linked while the PC failed.
3. **2222: the plugin writer stages inside the CoAgent folder without a link check** (apps/desktop/src-tauri/src/plugin/write.rs:222-245). PLUGIN-RENDER has merged and this is still open at main. It is a write-through-link gap. Placed under SERVICES-next.
4. **1614: stopping the relay guard leaves the relay running.** The stop arm in crates/coagent-daemon/src/relay_child.rs:414-422 kills only the guard, while the banner path at :392 kills the relay. Together with 2139 (the relay keeps listening on the home network after the app is killed), this is the orphan relay that note 33 A10 calls a risk.
5. **1487: the audit redactor still starts a password flag only after whitespace** (crates/coagent-audit/src/redact.rs:491). The scanner fixed the same miss. According to the entry, 126 of 240 wrapped cases leak in previews.

Also worth knowing:
- Ten entries need a live Claude Code run or a rig fix (the MEASURE placement). No lane of note 33 holds them.
- 1172 (a same-user hand `send` bypasses the gate) is the largest open hole in the gate's claim. It waits only on the owner's E-4.

## Against the plans (re-checked at main)

- Note 25's "not counted as work" list puts B:28-32 (the recogniser) and B:8-12 (spake2 key confirmation) under no action. Both are still open checkboxes at main, at lines 28 and 8. Both are placed here as LIKELY DONE.
- Note 25 G01 to G03 (AUDIT-HOST-FIX) is done according to the entries' own bodies, but the checkboxes stay open (975 to 1023).
- Note 33 B1 lists G43 under GATE-BIND as "not checked". Entry 736 at main still says the daemon does not learn the owner's answer and that this "needs a PermissionRequest hook or PostToolUse capture". It is placed under RESULT-CAPTURE because no PostToolUse appears in crates/coagent-daemon/src.

## NOT READ / NOT ESTABLISHED

- **NOT READ:**
  - Note 25 from line 218 to the end (owner questions, section 6). Lanes were taken from its gap table and from note 33.
  - Notes 26 and 32.
  - The STATUS files, the verdicts and CLARIFICATIONS.md.
  - The project's CLAUDE.md.
  - The coordinator's reader did not re-read lines 3 to 364 or 415 to 2267 itself. Those placements come from the six range readers, who each read their range whole and returned one row per entry. The coordinator's reader re-checked one claim (415, audit.rs:823-824; it holds) and placed lines 365 to 410 itself.
- **NOT ESTABLISHED:**
  - 264: whether DAEMON-NOTES fixed G10.
  - 52: which crate pulls in the second sha2 and rand_core.
  - 725: how much of "gate mode gates every session" GATE-BIND closed.
  - 360: whether resume restores every field.
  - 611 and 618: these rest on the daemon's single call site, not on a reading of AuditHost itself.
  - The switch-screen texts (DAEMON-MODE rows) are placed on the assumption that no switch lane has merged. Note 33 says DAEMON-MODE is "Not started".
- **Shell-rule note:** besides this file, the coordinator's reader wrote one temporary copy of BACKLOG.md at the SHA into the session scratchpad (`/private/tmp/claude-501/s/026419996831/scratchpad/BL.md`) for the range readers to read. Nothing else was written.
