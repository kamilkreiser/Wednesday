GATE B2336: GO WITH FINDINGS @ edcf9e3 on main cac3655

# Gate B2336 (G1, Opus, read-only): OXPd plan B2327 S3, the Relay namespace's IP firewall for the lab connector, kit B2329, seat X141, round 1 of 2

Commissioned by Tuesday s349. Reads 16:29:32 to about 16:40 AEDT 2026-11-30 (`date`). gh under the OXPd
GH_CONFIG_DIR, GET only. No PR, comment, merge, alert change, Jira, az, Azure, device, tenant or host. The project was
read with git read verbs and file reads only; scratch `fleet/state/s349/d2336/` (a `--no-hardlinks` clone of the seat's
clone, an export of `cac36555` for the tool re-run, probe scripts). The lab address was held in memory only (taken from
the seat's saved green what-if answer, never from `egress.json` or a parameters file's value) and never printed.

**The verdict is on the COMMIT, and the LANDING may go ahead** (a merge deploys nothing). **M1 is a precondition on S4's
kit, not on this landing.**

## Inputs, as read

- main = `cac36555c1309af04f421c8da3b13c3a8de69a82` (matching-refs 16:32:48); head = `edcf9e331f8f389ddc2f50458a22df6f8909bd09`
  (one ref), parent cac36555, tree `bc65e275...` (903 files); compare ahead 1, behind 0, 5 files; open PRs 0; newest
  number 93; open code-scanning alerts 0; main's csharp analysis 2 (dismissed #4, #5).
- Read whole: the commission, kit B2329 (173 lines), the STATUS (442 lines), plan B2327, both 2026-11-27 rulings
  (`decision_queue.sh show`), gate B2307's folder, the 5-file diff, `apply2329.py` header, `wi2329.py` judge
  (lines 143-215, 500-640), the seat's `checks6.py` checks 4 and 7, ci.yml at the head (222 lines), boot.sh 244-268.

## Findings by severity

**M1 (Major; for S4, not landing-blocking): one deploy of this template opens the public endpoint before the deny.**
FOUND: in the compiled template (the seat's `whatif/green/main.json`) the rule set `networkRuleSets/default` has
`dependsOn` the namespace; the namespace carries `publicNetworkAccess: Enabled` itself. The rule set Azure holds today
reads `defaultAction Allow`, 0 IP rules (the seat's `nrs-before`, 16:15:16; what-if green shows `defaultAction Allow ->
Deny`). So an incremental deploy writes the namespace (public ON) first while the rule set still says Allow, and if
the rule set's write then fails (L2's `ipMask` form is exactly such a failure, UNMEASURED) the namespace stays public
with default Allow. That Relay admits every address in that state is DERIVED from the Allow semantics, UNMEASURED. What-
if cannot show a transient, and the README's "refuses every other" is true of the end state only. HOW: python read of
`main.json` resources 2 and 4. FOR S4: set the rule set to Deny with its one rule while public access stays Disabled
(a first deploy or PUT of the rule set alone), then the full template; read `nrs-show` after; a failed write is a stop
that turns public access back off. The PR body names it as a limit.

**m1 (minor, README, ask 4): L9 is not named in the README.** `README.md:87-90` (the design-change line) is true to
the template and names L5 (":89-90 ... refused until `relayAllowedIpAddress` is updated and the template is deployed
again"). It does not name L9: `:116-118` still says only that the template "does not turn off key-based access"; no
line says the key now works over the public endpoint from the admitted address, nor that the one address is every
host behind the lab's NAT. Not false, incomplete. Named in pr-body.md; a README line is round 2's or S4's.

**m2 (minor, the judge, for its reuse by S4): four shapes it does not see.** My in-process probe over the seat's real
answers (`d2336/judgeprobe.txt`): real green PASS, mAllow PASS, mAllow-as-green FAIL 1; planted on green: a second IP
rule FAIL, `0.0.0.0/0` FAIL, `ip/32` FAIL, `ip/0` FAIL, `defaultAction Allow` FAIL, rule action Deny FAIL, trusted on
FAIL, a vnet rule FAIL, rule set publicNetworkAccess Disabled FAIL, an extra Create row FAIL, status Failed FAIL. It
PASSes: a Create only in `potentialChanges` (never read); an extra key on the IP rule; an unknown property in the rule
set's `after`; a namespace `after`-only change; a delta leaf under `properties.ipRules` that disagrees with `after`.
None bites here: the three real answers hold `potentialChanges` 0 and `diagnostics` 0, the rule set's `after` holds
exactly the four keys and ONE rule, bare dotted-quad `ipMask` (MEASURED). So the judge CAN'T pass a wrong
`defaultAction`, a second rule or a `0.0.0.0/0`-shaped rule.

**m3 (minor, an unenforced sentence): `site/azbridge/README.md`: "a file that still holds an `@` is not used".**
Nothing at the head enforces it: `boot.sh:252-258` enables azbridge on any HTTP 200 of `azbridge-config`. It is a
rule S4 must keep (refuse a secret value holding `@`), else the sentence is untrue.

**m4 (minor): `relayAllowedIpAddress` takes any string** (no length or form constraint), so `0.0.0.0/0` or a range
would compile; only the what-if judge stops it. S4 should carry `egress_judge`'s one-global-IPv4 check.

**n1: words.py is blind to current ids**: its B-number class is `B1[0-9]{3}` and its seat class misses `X1nn`; the
seat's check 6 closed this for the commit, and I ran a B2nnn / X1nn / s3nn / dotted-quad scan over my four texts: 0
each (control 1 each).
**n2: check 7 cannot see the masked form** (three octets + `x`); my scan did (0; planted control fired).
**n3: the STATUS (project `Briefs/`, not the repository) prints three of four octets plus tenant, subscription and
app ids**, by D2's design. Never in the repository.
**n4: the seat's two disclosed deviations** (a /tmp listing quarantined; the STATUS helper in its scratchpad) change
nothing. My gitleaks over `cac36555..edcf9e33` rc 0 ran without a planted control (the seat's control-first run
stands).

## The asks

**Ask 1: no byte not the tool's.** `apply2329.py` (sha256 `26f61c8f...`) re-run over a fresh `git archive cac36555
deploy`: `APPLY B2329: OK`, five `AFTER ... equal True`; each of the five files `cmp`-equal to `git show edcf9e33:<f>`.
`git diff --quiet cac36555 edcf9e33 -- . ':!deploy/azure'` rc 0; name-status 2 M, 3 A; modes 100644.

**Ask 2: yes.** The green judgement proves default Deny, exactly ONE ipRule equal to the parameter's value, trusted off,
the namespace +1 leaf (`publicNetworkAccess` Disabled -> Enabled), 23 other rows identical; see m2 for the limits.

**Ask 3: no lab value in any added line.** Over the 92 added lines and the message: the full address, first three
octets, masked form, last three, first two; tenant, subscription and app ids; `oxpd2-mock`, `oxpd2-dev-rg`, `oxpd2`,
the three hybrid connection names, `datasec-rd`, `192.168.`, the PE NIC guid: 0 each. Positive control (masked form
and full address planted in a scratch copy): 1 and 1. `git grep -F` of the address and its first three octets at
edcf9e33 and cac36555: rc 1. Seat check 4 (address over HEAD and message, control in green params) and check 7 read
and sound (n2).

**Ask 4:** see m1.

**Ask 5 (L9): landing with L9 named is acceptable; S4 should not open the endpoint before key access is settled.**
Landing deploys nothing. Exposure once deployed: anyone holding the root key (read by `listKeys`, i.e. Contributor
on the group) from the lab's NAT address. Recommendation: S4 first measures azbridge's Entra sign-in (L1); if it
works, remove `RootManageSharedAccessKey` before (or with) the endpoint opening. The Bicep 0.48.1 type data has no
`disableLocalAuth` for `Microsoft.Relay/namespaces` at 2021-11-01 or 2024-01-01 (BCP037, MEASURED), so removal is a
delete of the rule. Cost: one Azure delete, a README line, a kit step; if azbridge needs SAS, a per-hybrid-connection
Listen or Send rule instead of root Manage, and a SAS value in `azbridge-config`. The product owner's call.

**Ask 6: the hosted run.** hosted3.py (`969fe376...`, from `s348/d2329/seat-tools/`) over edcf9e33 with the seat's
numbers (3530 / 903 / 4 / 21 / 117 / 117 / 32 / 33): `HOSTED edcf9e33...: PASS` rc 0; control `--total 3531`: FAIL 4,
rc 1. Four check runs, all success; no other.

**Ask 7: landing texts written** (`landing.txt`, `pr-title.txt` 160 bytes, `pr-body.md` (workflow paragraph from
ci.yml lines 1-222 read at the head: triggers 3-9, `contents: read` 11-12, jobs at 24, 55, 84, 201; 0 lines
azure|bicep|deploy, control dotnet 14), `squash-subject.txt` (#PRNUM), `squash-body.txt`, `FOR-RECORDS.md`), MAIN
MOVES written in for X139. words.py (control 13 of 13) over subject with #94, body, title, PR body less attribution:
`WORDS: clean (4 files)`; `build/squash_scan.py` (from the clone at edcf9e33) with #94: control rc 1 found 2, message
rc 0 found 0, `SQUASH-SCAN: clean`.

## Not run

az or any Azure call; local CodeQL; a deploy-order probe (M1 is DERIVED from the template's dependsOn and the seat's
reading); azbridge.
