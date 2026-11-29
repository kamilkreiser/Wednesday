# FOR RECORDS: gate B2222 (Teams slice 1 fix, round 2 of 2; Teams slice 2 upload, round 1 of 2)

For the records pass after the landing (no text of the gate goes into a project file by the gate itself).

- **Teams slice 1's id rules made exact (round 2 of 2) DONE when the squash lands.** Gate B2208's findings discharged:
  F1 (the channel and drive id patterns end at end-of-text, `\z`; an id ending in a line feed is refused) DISCHARGED;
  F2 (the team id is the 8-4-4-4-12 hexadecimal pattern only; the GUID reader removed, `+` and `0x` refused) DISCHARGED;
  F3 (a channel id ending in a dot, or dots only, refused) DISCHARGED for channel ids; its recommendation for drive and
  item ids NOT taken (the coordinator's Q5 kept OneDrive's drive rule; a drive or folder id ending in a dot, or `...`,
  is still sent: named limit). B2208's two surviving gate mutants are closed (the length test is gone; the drive rule's
  dot test is now guarded by U03). Six rows in T04, T06, T09, seen red on the old rules first. (Gate-measured: kit
  mutants 16 of 16 MATCH; probes over the head's rules.)
- **Teams slice 2, the upload (WP3.5 / F40, scan to a channel folder; round 1 of 2) DONE when the squash lands:** one file
  uploaded into a channel's files folder (`POST drives/{d}/items/{folder}:/{name}:/createUploadSession` with the
  conflict rule `fail`, then the pieces through the shared Graph layer, no token at the session address); every
  argument checked before any request; the stored answer taken only as a file with an id in the drive rule, the name
  sent, no folder facet and the size sent (a missing size refused). Cells U01 to U11 (48 cases) against a fake. Against
  a fake only: how Microsoft Graph answers the upload is UNMEASURED. (RELAYED from the kit's FOR RECORDS, confirmed by
  the gate.)
- **ANSWER-1 (Tuesday, 2026-11-29 10:30):** the kit's mutant row `mTeamIdUnchecked` did not build (CS8602: in C# `&&`
  binds tighter than `||`, so the kit's NEW text put `teamId.Length` outside the null guard, and nullable warnings are
  errors here). The seat's run 1 printed `MUTANTS: 15 of 16 MATCH` and stopped; Tuesday amended that one NEW text to
  `(TeamPattern().IsMatch(teamId) || teamId.Length >= 0)` (meaning unchanged: every non-null id passes, null refused);
  run 2 `16 of 16 MATCH`; the gate's re-run the same (that row Failed 10, T04 and T07). The cause was the kit's wording
  (NEVER RUN), not the seat's code.
- **Main moved under the seat** (e078e6f6 -> 43edfe24, PR 70, Mailflow; none of the lane's inputs): the unpushed commit was
  rebased with no conflict; the gate proved the rebased tree = 43edfe24's tree + the 8 head blobs. Main moved again
  during the gate (-> ba673425, PR 71, lane L1 agents; no overlap): the squash on it measured 2855 / 818.
- **Owed, from this gate's VERDICT.md:** F1 MINOR, two T04 rows pinning the team pattern's end anchor (a valid id plus
  `\n`, and plus one more digit) in the next Teams slice; F3, the stored answer comes from whoever answers the unbound
  session address: the channel-message slice (which will use the stored id) should bind the session host once
  Microsoft's hosts are measured, or re-read the item from Graph; F4, duplicate JSON keys read last-wins (record only).
- **Owed to the OneDrive lane (Info, pre-existing, not this lane's):** `MyDriveBrowser.IsItemId`
  (`src/Datasec.Suite.OneDrive/MyDriveBrowser.cs:87`) still ends in `$` at main ba673425.
- **Wording:** the commit subject of the reviewed head says "through one session that never overwrites"; the squash
  subject says "whose conflict rule is fail" instead (that the service never overwrites is UNMEASURED).
- **For the first tenant run:** the session answer and its address's host; the stored answer's `name` and `size` (and
  whether a case-only name variant is refused under `fail`); the status of a name already taken; whether a trailing-dot
  drive or item segment is trimmed; and slice 1's R10 and R12 (RELAYED).
- Nothing here ran against a device, a printer, a tenant, Azure, a Microsoft host or HP.
