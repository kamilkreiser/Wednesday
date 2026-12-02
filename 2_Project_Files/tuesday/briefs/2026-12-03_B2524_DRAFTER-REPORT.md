STARTABLE: YES (after the stamp answers Q1 ports, Q2 order and budget, Q3 the X191 CA key, and Tuesday registers 47783 and 47784 in PORTS.md)

# B2524 DRAFTER REPORT: kit SEAT-X213, M577 print-by-reference tests (https primary, per the 09:5x addendum)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2524_SEAT-X213_oxpd2-m577-print-uri-tests.md` (+ `.measured`, `stamp_check.py` exit 0: 136 claims, 136 measured). Tools: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s367/d2524/seat-tools/` (8 files). Prototype evidence: `.../d2524/proto/`. Drafted 09:44 to 10:03 AEDT. The drafter sent the printer nothing.

## BLUF
- The kit was rewritten after Tuesday's addendum. Every IPP call now goes to `ipps://192.168.8.157:443/ipp/print`; 631 is used only after a 443 transport failure. The https question comes first. There are four https Print-URI cases:
  - **Ha:** self-signed certificate.
  - **Hb:** a fresh local CA that the printer does not trust.
  - **Hc:** a leaf signed by the X191 lab CA, which seat X191 put into the printer's CA store on 2026-12-02. Using it changes nothing on the printer.
  - **Hd:** Hc's kind of leaf, plus HP's `print-uri-cookie` attribute.
- The series stops at the first case that prints. The http one-time link (T2a, then T2b with the same link) and one Print-Job push (T1) follow as comparisons. At most three pages: one https page, T2a and T1.
- **What the addendum asked for and could not be met in this kit (C2):** a CA imported through OXPd `ImportCaCertificate` is named but NOT RUN (Q4). It needs a lab build, the admin password and a printer write. A follow-up kit is warranted only if Hc fails with `TLS-FAIL`.
- **Why the https test can find something:** HP's SDK says Print-URI validates https links against "the OXPd CA store" (`OXPd_2/1_Project_Definition/Analysis/C1_oxpd1-platform-specs-sdk.md:231`). This disagrees with the printer's own advertised `reference-uri-schemes-supported = http`.
- Every tool ran end to end on 127.0.0.1 against prototype IPP responders. Covered: http one-use, three TLS trust cases (untrusted fails, trusted fetches), the cookie being sent, scheme refusal, and seven IPP statuses.

## The three tests: frozen commands and PREDICTED results (printer side UNMEASURED)
`PRN` = `'ipps://192.168.8.157:443/ipp/print'`
1. **The https test (primary), per case X in ha, hb, hc, hd:**
   - Certificate:
     - ha: `bash '<lane>/tools/make_cert.sh' '<lane>/ha/tls' '<mac>'`
     - hb: `make_chain.sh ... new`
     - hc and hd: `make_chain.sh ... use <xca> <xkey>`
   - Server: `bash '<lane>/tools/start_server.sh' '<lane>/<x>' '<mac>' 47784 '<lane>/x213.pdf' 300 '<lane>/<x>/tls/cert.pem' '<lane>/<x>/tls/key.pem'`
   - Request: `/usr/bin/ipptool -tv -T 30 -d "docuri=$(head -1 '<lane>/<x>/url.txt')" -d jobname=oxpd-x213-<x> PRN '<lane>/tools/x213-print-uri.test' > '<lane>/<x>/ipp.out' 2>&1`. Hd uses `x213-print-uri-cookie.test` with `-d "cookie=x213=$(head -1 '<lane>/hd/cookie.txt')"`.
   - **PREDICTED:** one of two branches.
     - **(i)** All four cases get `client-error-uri-scheme-not-supported` and no connection is logged (the advertised attribute holds).
     - **(ii)** The printer connects. Ha and Hb end `TLS-FAIL` with the job `aborted` `document-access-error`. Hc ends `TLS-OK` with `GET 200`, `completed` and 1 page, but only if the store X191 used is the store the fetch checks.
2. **The http one-time-link comparison:**
   - Server: `bash '<lane>/tools/start_server.sh' '<lane>/t2' '<mac>' 47783 '<lane>/x213.pdf' 300`
   - T2a: `/usr/bin/ipptool -tv -T 30 -d "docuri=$(head -1 '<lane>/t2/url.txt')" -d jobname=oxpd-x213-t2a PRN '<lane>/tools/x213-print-uri.test' > '<lane>/t2/t2a.out' 2>&1`
   - T2b: the same `url.txt`, with `jobname=oxpd-x213-t2b` and `> '<lane>/t2/t2b.out'`.
   - **PREDICTED T2a:** `successful-ok`; a `GET /<token>.pdf 200` from `192.168.8.157:<port>`; the job `completed`; 1 page.
   - **PREDICTED T2b:** `410` logged; the job `aborted` `document-access-error` or the status `0x0424`; 0 pages. This is ONE-USE PROVEN.
3. **The Print-Job push (Direct):**
   - Command: `/usr/bin/ipptool -tv -T 30 -f '<lane>/x213.pdf' PRN '<lane>/tools/x213-print-job.test' > '<lane>/t1/ipptool.out' 2>&1`
   - **PREDICTED:** `status-code = successful-ok (successful-ok)`, `job-state (enum) = completed`, `job-impressions-completed (integer) = 1`, `Summary: 2 tests, 2 passed, 0 failed, 0 skipped`.
- The attribute reads T0 and T9 use the stock `get-printer-attributes.test` on PRN.

## Facts re-measured with instruments
- This Mac at 09:44:32:
  - `en0` is `192.168.20.220`; the route to 192.168.8.157 goes through gateway `192.168.20.1` on en0.
  - The application firewall is disabled.
  - Ports 47780 to 47789 have no listener (`lsof` rc 1; the control saw other listeners).
- Tools: `ipptool` is `CUPS v2.3.4`; Homebrew `OpenSSL 4.1.0`; `/usr/bin/openssl` is `LibreSSL 3.3.6`; Python 3.14.10. The sha256 of each is in the kit.
- `<xca>` = `OXPd_2/.tools/b2472-x191/_quarantine/ca/x191-devca.crt`:
  - SHA-1 `B7:FE:0A:E5:...:B0:D1`, which equals the value X191 read in the printer's store (`B2472_X191_STATUS.md:249`).
  - notAfter `Jan  1 05:17:42 2027 GMT`.
  - The key beside it is `-rw-------`, 1704 bytes (by `stat` only; never opened).
- Port census: 47780 to 47789 are named in 0 of the 79 SEAT kits of 12-02 and 12-03 (control: 9970 in 2, 443 in 12). No X213 pane is open.
- Prior work: 0 STATUS files show a Print-URI or a `print-job.test` against the M577 (control: 5 of 267 name its address).
- The X88 STATUS (2026-11-27) shows the printer calling this Mac over plain HTTP from its own address on 18627, 18631 and 18632.

## Defects the prototype caught (fixed before freezing)
1. **`DELAY 2,5` (as in the man page) is a parse error in CUPS 2.3.4.** `ipptool` then exits **rc 0** with no `Summary:` line. It is now `DELAY 2`, and the kit's classifier reads lines, never the rc.
2. **Python's strict verifier refused a leaf without an authority key identifier** (`Missing Authority Key Identifier`). `make_chain.sh` now writes the SKI and AKI. Without this fix, Hc would have failed for our own reasons and been misread as a printer refusal.
3. **IPP status 0x0418 is `client-error-document-password-error`, not document-access-error.** CUPS 2.3.4 prints document-access-error (0x0424) as the bare `0x0424`. The kit accepts both forms.
4. A bare `x2*` glob stops zsh with `no matches found`. The prior-work check uses `ls` of the folder instead.

## D-decisions (Tuesday's defaults in the kit)
- **D1:** order T0, Ha, Hb, Hc, Hd, T2a, T2b, T1, T9.
- **D2:** the https series stops at its first print. If Ha prints, that is a SECURITY finding (no certificate validation).
- **D3:** no printer credential; Hd's cookie is our own random value, and only its presence is logged.
- **D4:** the one-time link is a 128-bit token, used once, 410 afterwards, 300 s maximum.
- **D5:** findings are never retried; a job that does not end is a STOP with no cancel.
- **D6:** keys are mode 600 and quarantined at close; `<xkey>` is read by one openssl call each in Hc and Hd and is never moved.
- **D7:** 631 is used only after a 443 transport failure.
- **D8:** one server at a time, stopped by pid; then `lsof` must show nothing and `curl` must print `000`.

## Q-questions for Tuesday (each with a default)
- **Q1 (STOP-class): the ports.** Default: 47784 (https) and 47783 (http) bound to `<mac>`, registered as TEMPORARY rows in PORTS.md. **PORTS.md's header says the block is "127.0.0.1 only, never exposed"; the printer cannot reach 127.0.0.1, so this needs your word.** Alternatives: serve on the Mac's 443 (a common port, so only on Kam's word), or 18627 and 18631 (proven reachable by X88).
- **Q2 (STOP-class): order and page budget.** Default as D1 and D2.
- **Q3 (STOP-class): may the seat use X191's quarantined lab CA key (one openssl call each for Hc and Hd)?** Default yes. If no, Hc and Hd are NOT RUN.
- **Q4:** C2 (CA import through OXPd) is not in this kit. Default: a follow-up kit if Hc shows `TLS-FAIL`.
- **Q5 to Q9:** no cancel; quarantine the keys; 631 only on transport failure; one curl to `/` before T2a; no gate, Opus, READY at Step 0 + 75 minutes, pane `Datasec/OXPd2-X213`.

## Chain inputs
Every step's inputs exist at drafting or come from an earlier step. The table is printed in the kit's CHAIN INPUTS.

## UNMEASURED
- Everything the printer will answer.
- Whether the router passes ports 47783 and 47784.
- Whether the X191 CA is still in the store today.
- Whether the printer's certificate-page CA store is HP's "OXPd CA store".
- The syntax HP expects for `print-uri-cookie` (the kit sends `text` in the operation group, read from the project analyses, not the SDK).
- Whether `job-impressions-completed` is returned.
- The printer's user agent on a fetch.

## Outside-the-fences disclosure
- **Reads outside my two files:**
  - OXPd project records, read-only: the B2521 ANSWER and CORRECTION-1; the X85, X88 and X191 STATUS files and the X85 kit; Analysis C1, B1, B2, B4 and C2 by grep.
  - X191's quarantined CA certificate (openssl `-noout`) and the key's `stat`. The key itself was never opened.
  - The TUESDAY `.gitignore` by `git check-ignore`.
  - `tmux list-panes`, and the background-task output files of my own commands.
- **Writes outside the two files:**
  - The tools and prototype under `fleet/state/s367/d2524/`, which the commission names as my scratch.
  - The first sidecar was replaced after the addendum. The old one was MOVED to `d2524/old-v1.measured`, not deleted.
- **Local listeners:** prototype responders and servers on 127.0.0.1 ports 56665 to 56667 (OS-assigned, outside the reserved block), each stopped by pid. `lsof` printed rc 1 on 56660 to 56670 at the end.
- **Not read:** no credential and no `.env`. Not run: no `decision_queue.sh`, no FRIDAY or WEDNESDAY tree, no HP SDK library.
- One long `grep` over `tuesday/` matched the `4778x` pattern wrongly, ran into the background and was stopped by its task id.
