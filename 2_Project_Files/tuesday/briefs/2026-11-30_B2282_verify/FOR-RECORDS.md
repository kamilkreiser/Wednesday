# B2282 FOR-RECORDS: gate on B2279-X130, OXPd test user TOTP registration (2026-11-30)

**Verdict: `GATE B2282: GO WITH FINDINGS`.** No Blocker; three Major findings; four Minor; seven Info. The full verdict is `VERDICT.md` in this folder.

## What the gate accepts as done (from the files, ids only)
- Tenant `ec01829b-fdcb-4503-9834-eb2ffbd99169`, test user `c1033aec-8829-44bd-980b-3affb6619280`, lab app `d3536a51-8926-42e1-a923-8f7aad8338e6`. The lab app has two roles only (`logs/01-whoami.txt`).
- **Passes:**
  - B2166's expired pass `c190de05-ebe1-4e94-bb89-3710673e9b0e` was deleted (204).
  - X130's pass `58c80e68-e7a3-4bb3-816d-72407ee78e8d` (60 min, one-time) was minted (201) and deleted (204) before the proof.
  - The list ends at `rows 0`.
- **Registration:** software OATH ("Authenticator app, Time-based one-time password (TOTP)") is registered for the test user (`logs/reg-13-look.txt`, `logs/reg-15-look.txt`). The seed was stored by name, `OXPD_TEST_USER_TOTP_SEED` (len 16).
- **Proof:** a fresh-profile sign-in with password, then a TOTP code, with no pass alive. P1 is `logs/proof-04-look.txt` (code prompt). P2 is `logs/proof-06-look.txt` (the signed-in security-info page listing the TOTP app). Both are PROVEN on look-file text.
- **Leak:**
  - The seat's scan read 0 hits in 56 files, and its control fired.
  - The gate's own shape scan, which read no env, counted 0 tokens, unbroken keys or code fragments across the same 56 files. Its planted control fired 8 of 8.
- **Mask proof: NOT PROVEN.** No image was saved. `reg-key` refused with rc 4; `reg-done` and `proof-signed-in` refused with rc 1 at the edge column, under ANSWER-1, and the gate reproduced that by test.

## Owed (Tuesday's; none done by the gate)
1. **Tool fixes before any reuse** (Major):
   - M1: one integer device-pixel mask geometry, outward, shared by `cdp2279.mjs` and `pngmask2279.py`.
   - M2: `look` prints origin and path only, never `#` fragments.
   - M3: `type-env`, `type-totp` and `click` refuse a page outside `HOST_OK`.
   - Plus Minors m1 to m3: key split by newline or tab; the key view always refusing with rc 4; masks not clipped to the viewport.
   - Each fix gets a selftest cell with a control.
2. **U3:** remove both browser profiles under `/private/tmp/b2279-x130/` soon. They may hold session data, or a cached copy of the key page; this is UNMEASURED. They were launched with a mock keychain.
3. **The `.env` names:** remove the dead pass names `OXPD_TEST_USER_TAP` and `OXPD_TEST_USER_TAP_X130`.
4. **U2, only if the factor is retired:** remove the OATH method by the Entra portal, together with `OXPD_TEST_USER_TOTP_SEED`.
5. **The lab app's secret** expires Fri 04 Dec 2026 18:13:17 AEDT. Renewing or removing it is a later decision.

## Records lines (proposed, for Tuesday to place; the gate writes no project record)
- `2026-11-30 B2279-X130: OXPd test user's software OATH (TOTP) registered; sign-in by password + TOTP with no pass PROVEN (P1 proof-04, P2 proof-06); passes c190de05 and 58c80e68 deleted (rows 0); mask proof NOT PROVEN (no image saved). Gate B2282 GO WITH FINDINGS (0 Blocker, 3 Major tool defects for reuse).`
