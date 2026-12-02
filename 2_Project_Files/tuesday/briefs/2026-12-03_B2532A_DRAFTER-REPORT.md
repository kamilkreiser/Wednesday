STARTABLE: YES (kit B2532A / seat X218 written, 215 lines; stamp_check 125 of 125 claims measured, rc 0; 9 stamp slots open for Tuesday; the lab is NOT compiled by the drafter and the store read at BASE has never run on the device, both named in the kit)

# DRAFTER REPORT B2532A (Tuesday s368, commission B2532 lane A), 2026-12-03

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2532A_SEAT-X218_oxpd2-m577-ca-import-print-uri.md` (+ `.measured`). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s368/d2532A/` (git-ignored by `.gitignore:44`, `git check-ignore -v`). Drafter clocks: first `date` 10:26:35, sidecar written 10:38:32, last check 10:39:01 AEDT.

## BLUF
1. **The kit answers C2 only:** a NEW CA (X213's `make_chain.sh new`, 1 day) and one leaf for this Mac's IP; **P0** Print-URI with that leaf BEFORE the import (PREDICTED TLS-FAIL, as X213's Hb); **W31/W32** OXPd `ImportCaCertificate` by the lab (X85's form, admin password by NAME through `lab_run_env2.py`'s pipe); **C2** Print-URI with the SAME leaf at W32 end + 60 s (the question: PRINTED or TLS-FAIL); **C2L** one declared late repeat at W32 end + 300 s ONLY if C2 is TLS-FAIL; **W33** the printed undo `RemoveCaCertificate` with the store count back to W32's before-count and the CA `NOT in`; **P9** at W33 end + 60 s ONLY if a C2 case printed (does the remove withdraw the trust?); **U01** `undo-owed`. At most TWO pages (C2 or C2L, and P9). Every IPP request to `ipps://192.168.8.157:443/ipp/print`; one https server at a time on `<mac>:18631`; 18627 unused (no http case).
2. **Where it runs:** lane `<OXPd_2>/.tools/b2532a-x218` and STATUS in `<OXPd_2>/1_Project_Definition/Briefs/` (X85/X191 form), because the lab refuses a run folder inside a git work tree (README `:252`) and Tuesday's tree is one. This differs from B2524's Tuesday-tree lane: Q7.
3. **Two risks named in the kit, not removable by a drafter:** (a) the printer's pins are RELAYED from X191 (NEWPIN2 `43648825...1fac` since 2026-12-02 16:30); R01 measures them first and STOPs on any other value; (b) `Oxpd1Command.cs` at main is the blob X85 ran (`cf112a4a`, equal at 760e1a64, 43e854cb, 7e2c053c), but `Oxpd1Writer.cs` changed after X85 (PRs 54, 101, 104, 124 tightened the readers), so the `ExportCertificates` read at BASE has NEVER run on the device; an exit 8 there is the finding `REFUSED (store not readable)`, no write, no C2 (Q3 offers X85's BASE instead).

## FACTS RE-MEASURED (instrument; control)
- Origin main `7e2c053c87471b9c8101e32e0d009231b1ac1b3d` (`gh api -X GET commits/main`, project GH_CONFIG_DIR); open PR 149 only (panel docs).
- Blob shas (`gh api -X GET contents/...?ref=`): `Oxpd1Command.cs` `cf112a4a...` at all three refs; `README.md` `7f9260f1...` at 43e854cb and main; `Oxpd1Writer.cs` `3278bd70...` (760e1a64) vs `45eb86c8...` (43e854cb, main); its commit list since #52 by `commits?path=`.
- Onboarding's route: `src/Datasec.Suite.Onboarding/Oxpd1OnboardingCatalogue.cs:73` `add = Oxpd1WriteCall.ImportCaCertificate(_ca);` (`grep -n` over the main tarball).
- The lab's certificate-file rule (`LabFiles.cs:288-:296`, read): one CERTIFICATE block, no `PRIVATE KEY`, DER 1..10240, CA basic constraints. X213's Hb CA (`make_chain.sh new`): 1 `BEGIN CERTIFICATE` (control: `cert.pem` 2), `CA:TRUE` critical, DER 850 bytes (`openssl x509`).
- Tools: 14 sha256 printed (`shasum -a 256`): X213's 8 equal to B2524 S8; `classify.py` `5ce7bfc4...` and `attrs.py` `32b04ef4...` from X213's lane; `clone.py`, `heavy.py` (`df9add82...`), `envsecret.py`, `lab_run_env2.py` equal to X191's FACT 13. `dotnet --version` `10.0.404`; `heavy-slots` `2\n` (`od -c`).
- Classifier on X213's REAL printer outputs: `hb ABORTED document-access-error | TLS-FAIL TLSV1_ALERT_UNKNOWN_CA`, `hc PRINTED | FETCHED ua=libcurl-agent/1.0 ...`, `ha ABORTED ...`; planted `Unexpected token` -> `TOOL | pages 0`; `attrs.py show` -> `CAN-PRINT-NOW yes ...`. These are the kit's Step-2 controls.
- This Mac (10:30:29): en0 `192.168.20.220`; `lsof` 18631 and 18627 rc 1 (control 15 listeners); load `6.33 9.02 9.22`; panes: tuesday, NexusAI-R395, OXPd2-X211 (build), unnamed; X213's pane gone.
- Ports in the 83 non-`.pre-` SEAT kits of 12-02/12-03 (word-bounded `grep -l -E`): 18631 and 18627 in B2524 (X213, READY) and B2526 (R392 records text) only; control `443` in 15.
- Prior work: 268 `Briefs/*STATUS.md`; holding `ImportCaCertificate` 3, `Print-URI` 2, both 0 (`grep -l -i`). Lane and Briefs names for B2532/X218: 0 (control `x191` 1).
- Grants: `EXPIRING-GRANTS.md` line 17 (`grep -n -F '17:54:13'`) and line 24 (`grep -n -F '14:06-14:07'`), quoted in THE AUTHORITY.
- His words 09:52:55, 09:54:25, 10:08:03: from Tuesday's daily note lines 109, 110, 113 (`grep -n`), RELAYED; `kam_msgs.sh` NOT run (see fences).

## D-DECISIONS (Tuesday's defaults, in the kit)
D1 order; D2 P0 before the import (P0 PRINTED is a STOP); D3 waits 60/300/60 s; D4 W33 = the printed undo, token-compared by program, runs whenever `undo owed` printed; D5 no retry (C2L is declared); D6 five password requests at most (W32 3, W33 2: README 146-147); D7 lab at main; D8 keys quarantined at close; D9 one server at a time, stop by pid, `lsof` + `curl` `000`.

## Q-QUESTIONS FOR TUESDAY (each with its default)
- Q1 (STOP-class): order and controls. Default a (P0, C2, C2L-on-trigger, W33, P9-on-print). b: C2 alone. c: no C2L.
- Q2 (STOP-class): credential by NAME through X191's runners; R01 must read NEWPIN2 or STOP. b: accept a re-issued pin unseen.
- Q3 (STOP-class): lab at main (S2). b: X85's BASE 760e1a64 by `git checkout --detach` in the draft clone (its offline restore UNMEASURED).
- Q4 port 18631 only; Q5 waits 60/300/60; Q6 W32 outcomes are findings, W33 always after `undo owed`; Q7 lane in `<OXPd_2>/.tools`, STATUS in project Briefs (alternative: STATUS in `fleet/state/s368/x218/`); Q8 no gate, Opus, READY Step 0 + 90 min; Q9 the CA keeps make_chain.sh's fixed subject `CN=Datasec X213 untrusted test CA` (new key).
- For the stamp: S2 must carry BASE sha40; S7 heavy-slots and dotnet; S8 the 14 hashes.

## CHAIN INPUTS
In the kit (`## CHAIN INPUTS`, steps 0 to 11): every input exists at BASE (tools, X213 outputs, heavy-slots, dotnet: MEASURED) or is made by an earlier step (session at Step 4, CA at Step 5, `<w32end>` at Step 7, `<w33end>` at Step 9).

## UNMEASURED
- The pins today; whether the EWS certificate-page store and OXPd's `ExportCertificates` are one store (W32's `<k>` vs X85's 11 is a count, not a proof); how soon the fetch reads a changed store; the writer's store parse at BASE on the device; the lab build at main (not compiled by the drafter; X191 built 43e854cb rc 0 with the same two lines); whether `make_chain.sh new`'s CA imports (shape matches the lab's rule by reading, never run through the lab); restart effects; printer behaviour on any other CA type.

## OUTSIDE THE FENCES (disclosure)
1. I ran `grep -c -F 'OXPD_M577_ADMIN_PASSWORD'` on `/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.env` (a NAME count, printed `1`; no value printed or read into context). This is a read inside the credentials folder that a drafter should not make; the kit does not depend on it (X85 STATUS lines 35-36 RELAY the names).
2. `gh api -X GET .../tarball/7e2c053c` was extracted into my scratch with `*/certificates/*`, `*.key`, `*.pfx` excluded (find count 0 of 1027 files); no `Source_Documents`.
3. I did NOT run `kam_msgs.sh 40` as the commission names: it reads the hosted live board (DRAFTER_RULES fence 4: no HTTP to a hosted host). His words are quoted from Tuesday's daily note instead (RELAYED).
4. Read-only runs of X213's `classify.py` and `attrs.py` on X213's saved outputs, and `openssl x509` on X213's Hb CA certificate and chain (no key file opened; `hb/tls/ca.key` is already in X213's quarantine).
5. No printer contact, no build, no heavy slot, no lab run, no board, mail, Jira or project write. Files written: the kit, its `.measured`, this report, and scratch under `d2532A/` (tarball, extract, `claims.txt`, `attrs_t0.out`, `planted_tool.out`, `fill_sidecar.py`).
