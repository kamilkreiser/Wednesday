This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. It is for the seat GATE-BIND alone and answers its `STOP Q5`. Read it whole, then go on; your STATUS file stays `coagent/5_Project_History/STATUS_GATE_BIND.md`.

## ANSWER TO Q5: your option (a)
Your stop is right, and it is the system working: the brief's A6 named a variable its drafter had not run against the hook's build script. The brief's words "variable `COAGENT_RED_P1P`, as the P1P rows use" are WITHDRAWN BY NAME. What holds instead:

1. The four new red rows of A6 (`witness_any_call`, `mcp_drops_call_id`, `witness_id_unbounded`, `refused_read_taints`) use the variable `COAGENT_RED_DAEMON`.
2. Their names are appended to the `RED` list of BOTH `crates/coagent-daemon/build.rs` and `crates/coagent-mcp/build.rs` (both are owned files in section 4), in the form of the precedent you named. Nothing under `crates/coagent-hook/` is edited; the hook's `build.rs` and `src/main.rs` stay blob-equal at base and head (add `crates/coagent-hook/build.rs` to the blob-equal proof of section 6).
3. Before you write the four rows, prove the choice on ONE of them in a scratch tree (own empty target): with `COAGENT_RED_DAEMON=<the new name>` the workspace bins build as the red script builds them, exit 0, and the hook's build script does not panic. Quote the command and its last lines. If that build fails for a reason this addendum does not cover: `STOP Q5 AGAIN` with the log's first error. This can fire once.
4. The coordinator did not run any of this; the reading of the two build scripts and the exit 101 are yours (your Q5 text), and the ruling rests on them.

## TWO CORRECTIONS OF THE BRIEF FROM YOUR ITEM 0, taken as you measured them
- The existing `COAGENT_RED_P1P` rows are 13, not 14 (the brief counted a comment line). Wherever the brief says "the existing 14 `P1P-*` rows", read 13; the whole script has 203 rows by your program, and the expected final count is 203 + 4 = 207 (unmeasured until your Final).
- `la_nothing_to_peer.rs:63` reads on an ungated daemon (your Item 0 (3)): it is not in the set of tests whose read requests gain the call id.

## ONE THING TO KEEP IN VIEW FROM YOUR ITEM 0 (4)
At the base, a `PreToolUse` WITHOUT `tool_use_id` records a witness, and a read with no call named is then answered. Under A1 such an event records no witness at the head. That is the lane's intended change and it is inside the differential's allowed class only for the READ's answer; the gate's ANSWER to that hook event must still be byte-identical to the base's (`ask`, the same reason). Keep one test row for exactly this pair (the hook event's answer unchanged; the later read `gate_missing`), and list it in your Final under the allowed class with both sides quoted.

Nothing else of the brief changes. The owner's two cards are still open; no measurement order comes with this addendum (Item 0 (8) stands as written).
