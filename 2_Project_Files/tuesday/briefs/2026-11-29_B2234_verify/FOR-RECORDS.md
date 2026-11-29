# FOR RECORDS: gate B2234 (lane AZ-1X slice 1, the OXPd 1.x callback credential, round 1 of 2)

For the records pass after the landing (no text of the gate goes into a project file by the gate itself).

- **AZ-1X slice 1 DONE when the squash lands** (the design's trust boundary B1 to B3, 02:610, for OXPd 1.x; 02:613 item 2
  closes for the CODE half only): `Oxpd1CallbackCredentials` issues a device its credential (the device key as the user
  name, 32 random bytes as a 43-character base64url password, only the SHA-256 kept in a store the host supplies), checks
  one HTTP Basic value with exactly one constant-time comparison, and forgets it; `Oxpd1CheckedAgentEndpoint` refuses a
  caller with 401, a fixed SOAP Sender fault and the challenge `Basic realm="oxpd1-agent"` before any byte of the call is
  read, else answers through the landed agent endpoint over that device's handler. Cells K01 to K12 (44 cases) against
  fakes; twelve mutants turn them red (gate re-run on the head: 12 of 12 MATCH, 12 of 12 undone equal). How a device
  presents the credential is UNMEASURED. RELAYED from the kit's FOR RECORDS, confirmed by the gate.
- Placed in `src/Datasec.Suite.Adapters.Oxpd1.Agents/Callbacks/` (Q1 "a"); the shared credential assembly of the design
  review's proposal A14 stays a proposal. The carrier is the registration's `networkCredentials` (Q2 "a"), never the
  server context id. Design-text item: 02:831 ("`serverContextId` = device record id + callback credential") to be read as
  the registration record carrying both (the context id carries no secret: C1 section 4.18).
- **THE HOST MUST WIRE THE CHECKED ENDPOINT BEFORE ANY BUILD LEAVES THE LAB.** The bare `Oxpd1AuthenticationAgentEndpoint`
  still answers any caller, and lane L3b's head (X113, fe70baec, gate B2233) wires the BARE endpoint
  (`ServerHost.cs:54`, `Oxpd1/AgentRoute.cs`; READ by this gate). The host slice that wires the checked one must: pass the
  request's one raw `Authorization` value as `authorization`; send `Oxpd1CheckedAgentEndpoint.Challenge` as
  `WWW-Authenticate` on a 401 (the route today writes only status, content type and body); and know that its
  `catch (Exception)` would turn a store failure or a null handler into a 400 (fails closed, never a pass). The lab
  deviation "the 1.x callback credential absent in the lab" (plan r2 line 48) closes only then. Both lanes build and test
  green together, either order (gate combo tree: total 2978, failed 0).
- **OWED (later slices; NO Azure step in this one):** the store over the server's secret store C15 and the DEPLOYED VAULT,
  with its per-secret role assignment under the Owner-scope items of the plan (K-OWN) (a later slice and the Owner kit);
  whether that store's lookup costs the same for a known and an unknown key (VERDICT F5); writing the issued credential
  into the device's agent record and rotating it (lane L7); the same check in front of the accessories callback (lane L8);
  a hash cache; binding the caller's key to the call's server context id; the device run that measures what the M577
  sends, at once or after the challenge, padded or not (lane L1d; if it sends nothing after the challenge, Q2 reopens).
- **Owed to slice 2 (VERDICT.md, Minor, not blocking):** F1 a static rule or seam cell that pins the constant-time
  comparer (today only the seat's own `checks_az1x.py` check 8 sees it; no CI step does); F2 two README lines (the Rules
  line that says a wrong password is compared with the random value; the missing context-id binding limit).
- **Info for the records (VERDICT.md):** F4 hyphen-edge keys are distinct valid devices; the 256 bound is unreachable by a
  well-formed value (at most 150 characters). F6 a non-canonical base64 of the same bytes is accepted (not a bypass). F7
  four defence-in-depth rules no cell pins (length bound, printable bytes, password form, first-colon split), each
  redundant by construction.
- **Seat X114's 45 released lock folders:** every one the seat's own job (45 of 45 `owner.txt` name `B2226 seat X114`).
  D-4 (one read-only `cd /`) a standing-line slip with no state change.
- **The gate's texts (MEASURED at writing):** see the words.py and gitleaks lines appended below. `squash_scan.py` NOT RUN
  by the gate (needs the real number).
- Nothing here ran against a device, a printer, a vault, a tenant, Azure or any Microsoft host; no key, certificate or
  secret was made or read but the cells' and probes' own random passwords at run time; no mail was sent.
- **words.py and gitleaks over the gate's texts (MEASURED 14:50 AEDT, 2026-11-29):** words.py over pr-title.txt,
  squash-subject.txt and squash-body.txt: `WORDS: clean (1 files)` each (the texts that enter the repository); over
  pr-body.md: 5 hits, all by design and never committed: the word "coordinator" once (the form asks the body to name the
  coordinator's choices) and the 4 bytes of the attribution line's emoji; the `B2nnn`/`X1nn` count 0 in all four.
  gitleaks 8.30.1 over the four texts under neutral names: rc 0 (its planted control earlier this gate: rc 1).
