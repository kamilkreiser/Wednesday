STARTABLE: L3a YES NOW (kit B2817A, seat X356); L3b NO, only after L1, L2 and L3a have landed (kit B2817B, seat X357). **Why L3a can start early:** L3a adds two NEW files, `Server/Oxpd1/PhoneLink.cs` and its cell file. It reads and writes no file of L1 (X352) or L2 (X354), and no file that L3b owns. A program checked this, and its control fired. It serves no route, so nothing reachable changes until L3b lands. L3a does not wait on the screen approval.

# B2817 drafter report (Tuesday s483, Tue 2026-12-08; drafter clocks by `date`: 18:53:05 first read, 19:07:29 last measure)

## BLUF
- **I split the lane** because L3 as designed is about 25 cells plus five source files and a rework of the existing phone cells. That is more than one seat window.
  - **L3a, the link table.** The class that carries every security rule of the link: 128-bit link, 5-minute life, spent once, a 256-bit phone key that binds the callback, the code held UNREDEEMED, three choices, one pick in 2 minutes. The frozen code is in `fleet/state/s483/d2817/after/` (2 files) and the tools in `.../d2817/kit-tools/` (8 files). Cells: 14 (28 rows). Frozen mutants: 9. **L3a lands first.**
  - **L3b, the routes.** The press without Microsoft, `GET`/`POST /p/{link}`, the callback branch, the state route, match, cancel, the opt-in typed-code setting, the global ceiling, the README (with L1's two owed rows), and the rework of the existing device-code cells onto the fallback path.
- **L3b is NOT frozen. The seat writes the code to the design note.** This is the X319 form (kit B2737A, "no edit is frozen: you write the code, to the design note"). It departs from the commission's habit of a staged-blob sha256 compare. Reasons:
  - L3b draws L2's renderers, which may change before L2 lands (its landing waits on the product owner's screen approval).
  - About 60 KB of uncompiled C# frozen against a head that can still move would be frozen a second time anyway.
  - In place of the compare, the seat records its own mutant table's sha256 in STATUS before its run. The OWNED PATHS property is checked by program, and the gate is G1 with a second round. See Q1 for the other choice.
- **Kits:**
  - `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2817A_SEAT-X356_oxpd2-phone-link-table.md`: **10249 bytes**. Sidecar: 15 claims, 15 measured (`stamp_check.py` rc 0).
  - `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2817B_SEAT-X357_oxpd2-phone-link-routes.md`: **11196 bytes**. This is about 1 KB over the 10 KB band: the security answers, 13 cells and 12 mutants all had to be in the kit. Sidecar: 14 claims, 14 measured (rc 0).
- **Read lists** (by program over the local copies):
  - L3a: **57420 bytes** (kit, CLAUDE.md, the 2 frozen files, two short ranges, the json and the tool header).
  - L3b: **178249 bytes** with its kit. Ranges are named for `PanelSignIn.cs`, `ServerHost.cs`, `EntraSignIn.cs`, L2's `PhoneSignInPage.cs`, L1's `PanelDevices.cs`, `PanelPhoneSignInCellTests.cs` (53 KB whole), `SignInFakes.cs` and `README.md` (92 KB whole). Both are under the 250 KB stamp ceiling.
- **Seat ids and READY lines:**
  - X357 and the READY lines `READY B2817A-X356` and `READY B2817B-X357` are my proposals: the commission named `READY B2817-X356` for one kit.
  - Both lines match `status_watch.sh:56`. I ran the case pattern on both shapes, and on the commission's `READY B2817-X356` shape too.
  - The names `x356` and `x357` appear in 0 OXPd Briefs file names. In Tuesday's briefs, `x357` appears in 0 names and `x356` only in this commission and kit A.

## Facts re-measured (MEASURED, GitHub GET under OXPd's GH_CONFIG_DIR passed as a variable)
- **Main.** Main is `09642cbb70b1854c6f9aeaafee9910fe411f7ac9` (18:53). Its push run 47985078712:
  - linux and windows: `total: 5813`, skipped 4 and 21, `GUARD: clean (48 files)` and `(49 files)`.
  - rules: `RULES: clean (1167 files)`, `Ran 162 tests`.
- **L1.** PR 241 head `2b9ffa71...`: 1 ahead and 0 behind main; touches PanelDevices.cs and PanelDeviceCellTests.cs. Its push run reads total 5823 and rules 1167. Its pull run was in progress when read (between 18:53 and 19:07).
- **L2.** Branch head `29b3bcbf...`: 1 ahead and 0 behind; 8 files.
  - Push run: total 5824, rules 1169.
  - 7 of 8 files equal the B2814 drafter's frozen AFTER files by sha256.
  - **`PhoneSignInPageTests.cs` differs.** Lines 221 and 231 now expect one `<img>` tag finding instead of `Assert.Empty`. That was the seat's deviation and is for X354's records; it does not touch L3.
  - The renderer signatures L3b uses are as in the B2814 report: `RenderLinkWaiting(PhoneLinkWaitView, PanelProfile, DateTimeOffset)`, `RenderMatch(PhoneMatchView, PanelProfile)`, `LinkQrPng(Uri, string)`, `PhoneLinkPage.RenderLink/RenderEnded/RenderNumber/RenderNotFinished`, `HubPaths.PhoneMatch/PhoneCode/PhoneCancel`, `PhoneLinkPage.LinkLength = 22`.
- **BASE blobs.** 13 BASE blobs, 2 L1 files and 8 L2 files were fetched. Every `git hash-object` equals its tree or contents sha.
- **Branches.** `matching-refs/heads/b2817` returns 0; the control `b2814` returns 1.
- **Toolchain and slots.** dotnet 10.0.404; `heavy-slots` = `2\n`; neither lane folder `b2817-x356` nor `b2817-x357` exists.
- **Prior-work word fixed in kit A.** `grep -c -F 'class PhoneLink'` over L2's `PhoneLinkPage.cs` reads **2** (PhoneLinkPage, PhoneLinkView). So kit A's prior-work word is `-E 'class PhoneLink( |$)'`, which reads 0 on all 7 L2 files and 1 on the new class.
- **Predicted totals for L3a.** At 09642cbb: 5813 + 28 = 5841, rules 1169. After L1 lands: 5823 + 28 = 5851. After L1 and L2: 5834 + 28 = 5862.

## Partition (firing control)
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s483/d2817/disjoint2817.py` printed rows X356 2, X357 7, X354 8 and X352 2, with "shared: none" for all 5 pairs. It printed DISJOINT, rc 0. The control (`src/Datasec.Suite.Panel/Hub/HubPaths.cs` planted into L3b) printed `X357 vs X354 shared: src/Datasec.Suite.Panel/Hub/HubPaths.cs` and FIRED, rc 1. L3b is told never to edit an L2 file; a renderer that does not fit is a STOP question.

## Security answers (DERIVED from the design note and the code at BASE; per route)
- **`GET /p/{link}`.** Anyone can call it and chooses the link. A 16-byte CSPRNG link means 2^-128 per guess, and the whole link is compared in fixed time (K02, mFindPrefix). It spends nothing (K04, mGetSpends). One byte-equal ended page covers every other case (R03, mEndedVaries).
- **`POST /p/{link}`.** Anyone holding a live link can call it, and the first caller spends it (K04, mSpendTwice).
  - The link lives 5 minutes (K03, mLifeLong).
  - It sets the host-only `__Host-dslink` cookie: a 32-byte key with a 600-second life.
- **The callback.** Anyone can call it, with values they choose. The link branch needs a held state AND the phone key of the phone that spent the link, compared in fixed time (K05/R06, mKeyIgnored/mNoPhoneKey). It must arrive within 10 minutes (K13). Otherwise the state is cancelled and nothing is redeemed.
- **`match`, `cancel`, `code`.** Only the printer's binder holder can call them; the binder cookie is host-only, Lax and HttpOnly. A stranger changes nothing (R10, mMatchWithoutBinder).
- **The number match as the anti-phishing step.** The phone shows N; the printer shows 3 distinct values from 10 to 99, at a random place (K08, mNumberFirst). There is ONE pick:
  - The right pick redeems once (K09, R08).
  - A wrong pick, a malformed pick or a late pick ends the session and drops the code unredeemed (K10/K11/K12, mRetry/mPickLoose/mNoMatchDeadline; R09, mWrongPickRedeems).
  - There is no retry storm. A new attempt needs a new press, bounded by the existing 6 starts per 60 s per device, plus a full sign-in with `prompt=login` on the victim's side.
  - A blind guess wins 1 in 3 (Q1 of the design, ruled a: "Yes, build it in").
- **Token custody** (card `datasec-oxpd-token-custody-1204`, ruled c "Keep the design as written", read by `show` into scratch, id hits 1):
  - No token exists before a right pick; the code sits in memory for at most 2 minutes.
  - After a right pick, the grant goes to the broker exactly as today's two sign-ins hand it, and nothing new is stored.
  - L3a holds a code, never a token.
- **Logs.** No link, state, key, code, number, display name, location or object id appears in a log or an exception text.
  - L3a: no logger, and `ToString` is fixed (K14).
  - L3b: a full-run log capture (R12, mLogsLink).
- **Number-match card.** `datasec-oxpd-printer-number-match-1208` is ruled a, at 18:28:00 (`show`, id hits 1).

## Open fact carried, not resolved
Design note section 5 item (5) leans on X348's derived cause of the morning refusal. Tonight's re-test refuted that cause for another account, and seat X355 (kit B2816) is reading the real cause. Neither kit restates a cause. Both say the code does not depend on it; the L4 lab window does.

## D-decisions (the drafter's)
- **D1 split.** L3a = `PhoneLink` alone, and it lands first. L3b = the rest.
- **D2.** L3a adds a 10-minute wait for the callback (`AwayLife`), equal to the phone cookie's Max-Age and to `EntraOptions.PendingLifetime`. The design gave the cookie's life only.
- **D3.** The printer state route keeps waiting (404) while the phone is at Microsoft (Away). The design note said "Linked" only, which would send the printer to its page before there is anything new to show.
- **D4.** L3b's existing device-code cells move onto the fallback path. They are never deleted, and each is listed in STATUS.

## Questions with defaults (for Tuesday; none needs the product owner except where noted)
- **Q1, L3b's form:** (a) the seat writes to the design (this kit); (b) re-commission a frozen L3b after L2 lands.
- **Q2, the seat ids and READY lines:** (a) X356 for L3a and X357 for L3b, with `READY B2817A-X356` and `READY B2817B-X357`.
- **Q3, the `/p/` ceiling:** (a) 300 per 60 s, global.
- **Q4, the ended page's status:** (a) 404 for every case.
- **Q5, cancel:** (a) 303 to the sign-in prompt.
- **Q6, L3a launch now beside X352's landing, X354's hosted wait and X355's reads:** (a) yes. The heavy slots are 2. X355 holds no slot by its kit, which I read only by name.
- **The product owner's:** only the screens through L2's approval, and Q1 of the design ("3 choices"), which his card answers by building it in.

## Chain inputs (L3a)
| Step | Inputs | Made by |
|---|---|---|
| 1 | `<src>` (8 files), clone | drafter / Step 1 |
| 2 | `after/PhoneLinkCellTests.cs`, clone at BASE | drafter / Step 1 |
| 3 | `after/PhoneLink.cs`, Step 2's tree, mutants json | drafter / Step 2 |
| 4 | Step 3's tree, json in scratch | Step 3 |
| 5-7 | Step 3's tree, `commit-message-x356.txt` | Step 3 / drafter |

## S6 for Tuesday (sha256)
- L3a, kit-tools:
  - clone.py 6dc83945...f62
  - commit-message-x356.txt e0834b8473114f48c63c0d7600a0408a93f0c115e795e11e289fc865dc003473
  - heavy.py df9add82...c28
  - hosted3.py 969fe376...ce
  - mutants_c3.py 08e43be7...c27
  - mutants_x356_frozen.json 5d06657811e638f85d9cc86c099ea2d421cdc97a68cc89842e114d349d34d40b
  - owned_x356.txt 89ed94d8108d5b8813cc1d81e7fc5454b9f1b2f393ecdb6725eb002a75861779
  - words.py 1863886b...9ea
- L3a, after:
  - PhoneLink.cs 74c5c7ed26cc22de2484749dc5f3eb4c4deb6c779383d4932459a07f5a813f21
  - PhoneLinkCellTests.cs 143d340a4b847165ebeb85e337147fc4bd3d440675ecc0cd05eec138cf4f28d1
- L3b, kit-tools-b:
  - commit-message-x357.txt 7bd20c6ee4c869ed8d1f44824513f835d81d61c58639ad030a01c12b08546e73
  - owned_x357.txt 43817baad4c49dcff65ce6995eab13c600f623d0a01c7d3d9e0be9873b2ff929
  - The other five files equal the L3a copies, which equal B2814's S6.
- Full lists: `d2817/tools_sha256_x356.txt` and `tools_sha256_x357.txt`.

## UNMEASURED / never run
- **Not run:** no clone, restore, build, compile, test or mutant run, by me or by anyone, on the frozen L3a files or the mutants' NEW texts. Kit A Step 3 compiles each one, and a compile error is a STOP question.
- **Mutant predictions:** the expected red cells are PREDICTED from reading the code.
- **Assumptions about the cells:**
  - `HostRig.CellTimeoutMilliseconds` and `SignInClock` are used as the BASE files show them; I did not compile against them.
  - `Base64Url.DecodeFromChars` returning `byte[]` is the .NET 9+ API, from general knowledge.
- **L3b's cell count and total** are the seat's to set; only the rules count +1 is PREDICTED.
- **Never touched:** no HTTP to any hosted host, Microsoft, the relay or a printer; no az. No decision-card list was read; I did two `show` reads by exact id into scratch.

## Outside the fences
- **Written:** only the two kits, their `.measured` sidecars and this report in `tuesday/briefs/`, plus scratch under `fleet/state/s483/d2817/`.
- **The sidecars of kit A were written twice.** `--init`, then a whole re-write through a temp file and `os.replace` after the prior-work pattern changed. Nothing was deleted.
- **Quarantined, not deleted:** four zero-byte job logs from a GET without `--allow-escape-sequences`, now in `d2817/_quarantine_2026-12-08/`.
- **A typing fault I fixed:** my editor wrote the K11 row (ARABIC-INDIC DIGIT ONE, written as a backslash-u escape) as a literal UTF-8 character. I restored it to the ASCII escape and re-checked: 0 bytes outside printable ASCII. `words.py` reads clean on all three repository texts, and its control printed `CONTROL FIRED: 13 of 13`.
