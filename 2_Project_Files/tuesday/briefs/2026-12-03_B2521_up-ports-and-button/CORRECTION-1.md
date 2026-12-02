# CORRECTION 1 to ANSWER.md and its PDF (Tuesday s367, 2026-12-03, after the 09:39 measurement)

**Withdrawn, by name:** "the printer downloads the PDF from our server over outbound HTTPS" (ANSWER.md BLUF item 4 and section 4/5: "the printer fetches the document from our server over HTTPS, trusted through the CA we already push at onboarding").

**The measurement (Tuesday, 09:39:10 AEDT, test M577 192.168.8.157, under Kam's 2026-11-27 printer grant):** `ipptool -tv ipps://192.168.8.157:631/ipp/print get-printer-attributes.test` returned `[PASS]`, `successful-ok`. `operations-supported` includes `Print-Job, Print-URI, Validate-Job, Create-Job, Send-Document, Send-URI, ...`. **`reference-uri-schemes-supported (uriScheme) = http`** (only). `document-format-supported` includes `application/pdf`. Model `HP Color LaserJet MFP M577`; `ipp-versions-supported 1.0,1.1,2.0`.

**What survives:** the printer supports print-by-reference (Print-URI, Send-URI), so the release-by-button design remains possible: the printer opens the connection, not our server. **What is not established:** that it can fetch over HTTPS. The device advertises only `http`. HP's OXPd extension (OXPd JavaScript `PrintUri`, the `print-uri-*` attributes) may behave differently; UNMEASURED.

**Consequences for the design until HP answers or a test shows otherwise:** a document fetched over plain HTTP crosses the customer's network unencrypted; a design using it would need at least a one-use, short-lived, unguessable link issued by our server per job (and named as a limit in the security architecture), or another route (Direct push over IPPS, which the printer does accept on 631 with TLS).

**Owed:** an M577 test of Print-URI with an `http` one-time link and an attempt with an `https` link (lane D kit); one question to HP added via Kam's board message bf-b0bf6a2ce388; the security architecture document's Universal Print section to carry this limit at its next version.
