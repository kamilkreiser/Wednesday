STARTABLE: YES once Tuesday stamps S1-S8. The deadline (landed and green before Sun 13 Dec 12:45 AEDT) is reachable: about 27 h remain from 09:17 Sat, and the lane is one heavy test project. But read FOR TUESDAY 1 first: HP's contract does not say the printer ever sends this token. Lane mode: "code ready, value supplied on Sunday" (the token exists only once the card reader verb runs with --execute on Sunday).

# Drafter report B3132: kit B3132A, seat X498, lane FB (Sunday action-token fallback)

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3132A_SEAT-X498_oxpd-sunday-action-token-fallback.md`, 17717 B, 79 lines, 0 non-ASCII characters. This is above the 6-15 KB guide, because SPEC 3 spells out the token store so that the seat has nothing to interpret.
- Sidecar `.measured`: 13 claims, 13 measured. It also holds 20 extra lines (m01-m20), one for each fact the kit relies on.
- `stamp_check.py`: launch mode rc 0. Stamp mode, with `STAMP_CHECK_REPO` set to the main tarball, rc 0: it passes on (a) RANGES, kit plus whole-read files 29883 B.
- Main is `3834af227eb681602a4fa55513b009104a878d7b` (GET 09:06:50). Open PRs 0. `matching-refs/heads/b3132a` 0 (control `b3130a` 1).
- What gets built: 10 owned paths, 2 of them new. Test project: Server.Tests only.
  - Behind the existing switch `Suite:Oxpd1:CardTap`, the endpoint takes a runtime token in place of the Basic credential. It does so ONLY when the signature seam is on. The signature's client must still be bound to the token's device.
  - The card reader verb keeps the token's SHA-256 together with the device key.
  - Cells: 23 new cases, WR10-WR16 and KS06. Mutants: 8. All counts are PREDICTED.
- Sunday step sheet `2026-12-11_B3048_STEP-SHEET.md`: **no step changes**. It has no card-tap step (grep of `card reader|badge|reader|HID` 0, control `OneDrive card` 2).
  - The card-tap section that option a adds must run in this order: (1) a lab image holding this lane; (2) the switch on; (3) `oxpd1-register-card-reader --execute`, run AFTER that image is up; (4) the first tap, with option a's scheme and signature record.

## SECURITY SURFACE (stamp item 15; code read at main 3834af22)
- **(a) Where the token comes from at run time.**
  - It is drawn by the verb itself: `RCV:200`, `Base64Url` of 24 random bytes, 32 characters (`TokenBytes = 24` at `:66`).
  - Today it is sent to the printer and dropped (`RCV:47` "not kept").
  - HP never returns it: write-only, `action.xsd:351`.
  - No env var, lab config value or registration response can supply it.
  - After the kit, the verb writes ONLY a record in the host's secret store: `oxpd1/action-tokens/<hex of a domain-separated SHA-256>`, value SHA-256(token) plus the device key. The new line is right after `RCV:200`: `tokens.Put(device.Serial, token)`.
  - The token is never in the repo (synthetic in cells), never logged (STK has no logger; Step 5 census `Log` 0), and never in a STATUS line (HOLDS plus the token census).
  - KS03 at main already asserts that verb output holds no `action.RuntimeToken` (`RCT:128`).
- **(b) How it is compared.** One `CryptographicOperations.FixedTimeEquals` of SHA-256s per call. When there is no record, the compare runs against 32 random bytes drawn once per instance (the `Oxpd1CallbackCredentials` form). At most one store read per call, and only for a 32-character base64url candidate.
- **(c) Who else can present a value.** Anyone who reaches port 443 with an HTTPS POST.
  - Switch on: they need the 192-bit token AND a valid OXPd HMAC signature by the client bound to that device. The seam is on and its check is unchanged.
  - Switch off: `Tokens` is null, so `EP:61` reduces to main's expression. WR10 proves this across 8 rows.
  - WR16 proves the endpoint refuses the token path when the seam is off, even with `Tokens` set.
- **(d) Nothing changes with the switch off.** WR10 has one row per existing refusal: none, two lines, malformed Basic, wrong password, signature header with the seam off. It also has 3 token-form rows.

## Q-QUESTIONS (each with a default; in the kit)
- Q1, forms: (a) as ruled, the token as Basic with any user name, as Bearer, or alone; (b) also a request with no Authorization whose signature verifies. Default (a).
- Q2, the verb keeps the hash even with the switch off: (a) yes; (b) only when on. Default (a).
- Q3, an unpredicted red: STOP q. Default (a).
- Q4, clocks (proposal): PUSH-BY Sat 18:00, READY-BY 20:00, HARD STOP Sun 06:00.

## UNMEASURED / PREDICTED
- Nothing was built, compiled or run.
- Red-first (7 failed) and every mutant red set are a reader's guess, and the seat measures them.
- S0 for Server.Tests at main was not measured. The kit has the seat measure it at Step 1.
- Hosted `--total 6662 --rules 1320` = 6639 + 23 and 1318 + 2 (6639 and 1318 MEASURED from push run 48862001384's job logs).
- The project's `CLARIFICATIONS.md` holds no entry on the action agent's registration or its token. Several patterns returned 0; controls: `card-reader` 2, `oxpd` 511.
- A grep of `Source_Documents/` and `Analysis/` for `runtimeAuthorizationToken` returned 0, but its control `ActionTriggered` also returned 0. That instrument is inconclusive and nothing is claimed from it.

## FOR TUESDAY
FOR TUESDAY 1: HP's contract in the repo names the action agent's runtime token only for calls the solution makes TO the printer (action.wsdl:241, TriggerAction's authorizationToken; actionagent.xsd:96-101 is the authorization our reply's operations carry); no document read says the printer sends it on ActionTriggered, and our action-agent register writes no networkCredentials (Oxpd1Action.cs ActionBody), so the likeliest first-trigger 401 is "no Authorization at all", which neither main nor this fallback accepts; option a's scheme record on Sunday is what tells; Kam's ruling stands as built, but he may want to know before the gate.
FOR TUESDAY 2: the token cannot be obtained without a device step: today's registration's token is lost by design, and a new one exists only when `oxpd1-register-card-reader --execute` (the product owner's verb, talks to the printer) runs on a server image that holds this lane; that run is the Sunday step, a card for Kam if Tuesday wants it before the window, never the seat.
FOR TUESDAY 3: seat X465 has not started (no X465 file in the project Briefs; control x490 4) and its S2 BASE is unfilled: for the fallback to reach the lab, X465's BASE must be the main this lane lands on, and the card-tap switch keys must be in the lab's boot.env (a setting change of X465's Q-3 kind, not this lane's).
FOR TUESDAY 4: the kit is 17717 B, above the 6-15 KB guide; SPEC 3's exact token-store rules are the bulk and I kept them so the seat interprets nothing.

## OUTSIDE THE FENCES (disclosure)
- Reads only:
  - `gh api -X GET` under the OXPd_2 GH_CONFIG_DIR: ref, pulls, matching-refs, pulls/322 body and files, tarball, contents `.sha`, actions runs/jobs/logs.
  - Local reads of the project's `CLARIFICATIONS.md` (grep only), `Source_Documents/` and `Analysis/` (grep only), and its Briefs listing.
- Writes went only to the kit, its `.measured` file, this report, and my scratchpad `/private/tmp/claude-501/s/680070737542/scratchpad/b3132/`.
- One background grep of `Source_Documents/` ran past 120 s and finished on its own.
- There was no build, no message and no git write.

DRAFT B3132: DONE
