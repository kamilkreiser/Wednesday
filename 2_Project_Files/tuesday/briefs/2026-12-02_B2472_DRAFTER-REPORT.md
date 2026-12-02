STARTABLE: YES (to the before-write STOP at Step 4, which the commission requires anyway; the write half needs ANSWER-1, and ANSWER-1 must name the CA, because the dev CA's key is NOT on disk)

# B2472 DRAFTER REPORT: kit for seat X191, a CA-issued certificate on the M577, then OXPdLib re-tried

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2472_SEAT-X191_oxpd-m577-ca-certificate.md` (49606 bytes, 9 slot lines, last line `READ-WHOLE-BY-TUESDAY: ____`), sidecar `...ca-certificate.md.measured` (92 claims: 36 measured, 56 marked as rule words or formats the seat writes; `stamp_check.py <kit>` rc 0). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s363/d2472/`. Drafted 15:50 to about 16:00 AEDT 2026-12-02.

## BLUF
1. **The dev CA cannot sign.** The CA imported at first-run row 3 on 2026-11-27 (sha256 `21bdbec1...85ad`) EXPIRED on 29 Nov 07:50:47 GMT, and its private key was never written. The lab tool's `lab-cert` never keeps a CA key (README, X85 STATUS line 92). The only other CA (the mock client's issuing CA in `oxpd2-ca-kv`) is non-exportable and needs Kam's sign-in, so it is not granted. The kit therefore STOPS before any write and asks for the CA (Q1). Default: the seat makes a new 30-day lab CA with openssl in its lane.
2. **The EWS has been driven by script before, without a browser.** `ews_admin.py` (B2044, 2026-11-24) made a form POST with CSRF and a verified sign-in through urllib. The kit's new `ews_cert_x191.py` copies that code and swaps the doc for `envsecret` (`.env` by name, as grant line 17 says). The certificate pages are the Networking > Authorization link `/websecurity/cert_status1.html` and Security > Certificate Management `/hp/device/CertificatesTabs/Index`. I measured both links in X62's saved pages, with no device contact. Everything past those two links is UNMEASURED, so the seat surveys it by GET plus one sign-in, plans each POST field by field, and stops.
3. **The CA sets the SAN, whatever the form allows.** On throwaway keys, a request with only a DNS SAN, signed with an extension file, came out with `IP Address:192.168.8.157, DNS:NPI5A4E46.localdomain`, and `verify -verify_ip` passed (control: a wrong IP failed). So the IP SAN question on the form is recorded, not blocking. Whether the printer installs a certificate whose SAN differs from its own request is UNMEASURED.
4. **An openssl trap, MEASURED.** OpenSSL 4.1.0 `x509 -ext subjectAltName -fingerprint -sha256` in one call prints a WRONG fingerprint. This is the unexplained first print disclosed in B2456. The kit takes every sha256 from `shasum` of the DER.
5. **OLDPIN is lost for good once the install takes** (DERIVED). A rollback can only give a NEW self-signed certificate. The kit puts this line into the before-write STOP for Kam. No code in the repository holds the pin: `git grep` found 0 files at eb3a3ef (control: 12 files). So re-pinning our client is a run argument, not a code change.
6. **Process-only trust for .NET on macOS is probably impossible.** The kit spends one guest read to test `SSL_CERT_FILE` (UNMEASURED). After an A1 TLS failure, an A2 run with the hook pinned to the new certificate shows whether NameMismatch is gone. If only ChainErrors remains, the kit stops with the keychain question, which is a machine change and Kam's word.
7. The probe is X188's build copied byte for byte (12 hashes in FACT 9), so there is no restore and no rebuild. The lab is rebuilt in a fresh draft clone through two heavy jobs (X188's pattern).

## Facts re-measured (instrument, control)
| Fact | Instrument | Result |
|---|---|---|
| Ruling | `decision_queue.sh show datasec-oxpd-oxpdlib-one-more-check-result-1202` into `card_raw.txt` | 13 lines; `choice='c'`; `ruled_ts=2026-12-02T15:43:43.296575+11:00` (the commission says 15:43:16; the store governs); labels a, b, c verbatim in the kit |
| Grant line 17 | `sed -n 17p` plus `grep -c -F` of the quoted phrase | 1 |
| Old CA | `openssl x509 -dates`, `shasum` of the DER, `ls` of its folder | notAfter Nov 29 07:50:47 2026 GMT; `21bdbec1...`; no CA key file |
| Pin in code | `git grep -c -i a36e8cb9` at eb3a3ef | rc 1, 0 lines; control `GetManufacturerInfo` 12 |
| Lab README unchanged at main | `gh api -X GET contents?ref=43e854cb` vs `git rev-parse eb3a3ef:` | README `7f9260f1...` equal; `Oxpd1Command.cs` `cf112a4a...` equal |
| Origin main | `gh api -X GET git/ref/heads/main` | `43e854cbb0e735aea5a50206a75c16209e7bf681` (X188's BASE was eb3a3ef; 4 commits ahead, no Lab or Oxpd1 adapter path in the compare list) |
| EWS links | `grep -o` over `.tools/b2044/ews/` | `CertificatesTabs/Index` 11; `cert_status1.html` in 3 pages; `secure_comm` text 1 |
| Tools | `shasum -a 256` | clone, heavy (d2422A), envsecret, lab_run_env2, ews_admin: values in FACT 13 |
| Probe build | `shasum -a 256` of 12 files | FACT 9 |
| openssl signing | `proto_run.sh` on throwaway keys | rc 0 throughout; SAN, verify and control as in BLUF 3; fingerprint trap as in BLUF 4 |
| Toolchain | `dotnet --version`, `od -c heavy-slots`, `uptime`, `df -g` | 10.0.404; `2 \n`; load 2.94; 722 GiB |
| Names and panes | `ls`/`grep -c`; `tmux list-panes` | X191 0 (control X190 5); x191/b2472 0 (control x188 1); panes `Datasec/MPS-R385`, `tuesday` |

## Chain inputs (DRAFTER_RULES literals rule 4)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 1 | five tools, X188 probe build, origin | drafters' scratch; `.tools/b2442-x188`; GitHub (all exist, hashed) |
| 2 | built lab (l02), HOST, `.env` by name, certread | Step 1; records; Tuesday's `.env`; Step 1 |
| 3 | ews_cert_x191.py, `.env` | Step 1 |
| 4 | survey forms | Step 3 |
| 5 | ANSWER-1 | Tuesday |
| 6 | CA and leaf.ext (5), plan (4), ANSWER-1 | Steps 4, 5 |
| 7 | NEWPIN | Step 6 |
| 8 | probe copy, NEWPIN, CA cert | Steps 1, 5, 6 |
| 9 | OLDPIN, NEWPIN | Steps 2, 6 |
| 10, 11 | survey pages, runs | Steps 3 to 9 |

## D-decisions (in the kit)
D1 a new lab CA after ANSWER-1; D2 SAN IP plus name, set by the CA; D3 the password from `.env` by name through envsecret, 4 single attempts (C02, survey sign-in, write sign-in, C06); D4 one write sequence with request, sign and install in one session (HP white paper line 270, relayed by B2461); D5 X188's probe copied and unchanged, A1 with `SSL_CERT_FILE`, then A2 with the new pin only after a TLS failure; D6 lab builds heavy, device calls light.

## Q-questions for Tuesday (each with its default)
- **Q1 the CA:** default: the seat makes a NEW 30-day lab dev CA in `<lane>/ca/` (key mode 600, moved to quarantine at wrap). Alternatives: the mock issuing CA, or a CA Kam hands over (each a card).
- **Q2 the SAN:** default: `IP:192.168.8.157` plus `DNS:NPI5A4E46.localdomain`, set by the CA's extension file. Alternative: the name only, which would need a hosts entry.
- **Q3 the trust for the re-try:** default: `SSL_CERT_FILE` for the one process, then STOP if the chain still fails. Alternative: a login-keychain entry for the run (a machine change, Kam's word; he chose c, not b).
- **Q4 our client after:** default YES: C05 with the old pin (expected exit 4) and C06 with the new pin (one more admin attempt, expected exit 0). Alternative: C05 only.
- **Q5 no stop between request and install:** default YES (HP: same session).
- **Q6 names and window:** default X191, `b2472-x191`, pane `Datasec/OXPd2-X191`; READY at Step 0 + 150 minutes, not counting the ANSWER-1 wait.

## UNMEASURED (premises the kit rests on, none run)
1. The certificate pages beyond the two links: their forms; whether they need sign-in now that the password is set; whether the wizard steps are GET or POST; whether a plain HTML form exists at all (a browser-only page is a STOP).
2. Whether the request form takes an IP SAN, and whether the printer installs a certificate whose SAN differs from its request.
3. The install's accepted format (PEM or DER) and file field name.
4. Whether making the request changes the active certificate before the install.
5. Whether the web server restarts after the install, and whether the EWS stays responsive with TLS 1.2+ (readme line 936, relayed).
6. Whether 443 and 7627 both take the new certificate (both show OLDPIN today).
7. Whether .NET 10 on macOS honours `SSL_CERT_FILE` (probably not; DERIVED).
8. Whether a copied framework-dependent probe build runs from a new folder (DERIVED yes).
9. That a control read with the old pin ends exit 4 before the password is sent (DERIVED from README lines 27, 30, 50).
10. Whether the mock server in Azure or the azbridge stand-in holds OLDPIN.
11. Whether the wizard offers a "create self-signed" rollback.
12. Whether Web Jetadmin installs identity certificates on the M577 (B2461 says UNMEASURED).
13. Whether the OXPdLib 7627 channel then connects at all.

## Not done by the drafter
No program of the kit was written or run (`certread_x191.py`, `ews_cert_x191.py`, `run_probe_x191.py` are closed forms the seat writes). The lab and the probe were not compiled. Nothing was run against the printer.

## Outside the fences (disclosure)
- I ran `decision_queue.sh show <exact id>` once into scratch (allowed by DRAFTER_RULES fence 1).
- `gh api -X GET` three times under OXPd's `GH_CONFIG_DIR`.
- `git grep` and `git rev-parse` in X188's clone (read verbs, `--no-optional-locks`).
- Local openssl wrote THROWAWAY private keys `x191-devca.key` and `standin-printer.key` in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s363/d2472/proto/`. That folder is mode 700, the files are mode 600, and `git check-ignore` matched `.gitignore:44 2_Project_Files/fleet/state/`. Neither key was printed. Both are trusted by nothing and can be quarantined by Tuesday.
- I named, but never opened, other `.key` files under `.tools/` (`find -name '*.key'` listed 10 paths: throwaways, X85's `server.key`, and the ceremony's quarantined self-test keys).
- One earlier sidecar init was moved, not deleted, to `<d>/sidecar-first-init.measured`.
- Nothing under `Source_Documents/`, `3_Access_Keys/` or `4_Credentials/` was opened or listed. I did not open the persisted tool-output files the harness placed under `TUESDAY/4_Credentials/.claude/...`; I re-read their sources directly instead.
- There was no device contact, Jira, Azure, build or browser.
