# VERDICT B2961, seat X416 (kit B2958A), G2 round 1 of 2, code-only
Read 2026-12-10 08:44 to 08:46 AEDT (`date`). HEAD bfd68d1f08805942a347483c0e90911c72c6821a on BASE e6342f790f636eb457a53689df381e0a18b7e10a.

## FOUND
1. Info, ActionNamesReadBackTests.cs:81-82 (R07): the cell reads ServerContextId's maxLength only; the doc comment of Oxpd1ActionNames.cs:42 says "1 to 256" and no constant holds the 1, so nothing is uncovered. No action.
2. Info, ActionNamesReadBackTests.cs:67,73 and every Assert.Equal: the arguments are (constant, file text), the reverse of xUnit's (expected, actual). Only the failure message reads oddly; red/green is unaffected. No action.
3. Info, hosted: windows `skipped: 21` against linux `skipped: 4` at the same `total: 6184`. Not from this diff (two test files, 9 facts, none with a Skip); the platform skips are pre-existing and not compared to BASE here. No action.
4. Info, the commit trailer is `Co-Authored-By: Claude Opus 5.5`; the STATUS records it as D5. Not a finding against the repo rules read here.
No Blocker, Major or Minor.

## Questions
(1) YES, each cell reads back. R01-R04 compare the constant with wsdl/xsd attributes (targetNamespace, wsaw:Action, soap12 soapAction, import namespace); R05/R06 with the enumeration lists in file order; R07 with common.xsd maxLength and the two agentContext types; K01/K02 with the security.xsd para under clientId (line 71, "min length=1, max length=512") and clientSecret (line 82, 8/32). Nothing restates a constant (the only literal is the common namespace, itself checked via GetNamespaceOfPrefix). Mutation judged by reading, not run: AgentNs, either reply action, one TriggerNames swap, one dropped ActionName, MaxAgentContext, MaxClientIdLength, MinSecretLength each change the left side of an Assert.Equal whose right side is the file, so each goes red; the STATUS mutant table (7 of 7 red, run by the seat at d2abf624) agrees with that reasoning. A wrong constant cannot pass; the contract file would have to change with it. Single() on elements/paras fails closed (throws) if the contract gains a duplicate.
(2) YES. Counted at BASE: Oxpd1ActionNames.cs has 17 constants/lists (AN:12-94): 9 with a counterpart (AgentNs, DomainNs, 4 actions, MaxAgentContext, TriggerNames, ActionNamesList) all cells R01-R07; 7 without (SignatureHeader, DateHeader, ResponseSignatureHeader, PayloadTypePrefix, MaxTriggerName, MaxText, Unlisted), each named in the class summary (:13-15). Oxpd1SecurityNames.cs has 18: 4 with a counterpart (Min/MaxClientIdLength, Min/MaxSecretLength) in K01/K02; 14 without, all named in the summary (:15-17). I did not re-run the "no counterpart" grep counts over the contract files beyond reading security.xsd, actionagent.wsdl and actionagent.xsd; they are the seat's and drafter's (X-OXPd etc. 0).
(3) NO platform dependence found. Root walks up from AppContext.BaseDirectory to Datasec.Suite.slnx (not the working directory); Path.Combine and Path.GetFileName on a forward-slash schemaLocation work on both; XDocument normalises CRLF; the bounds regex matches inside one single-line para; no file order is used except the enumeration order inside one file; security.xsd has 0 CR bytes; no .gitattributes at BASE. Hosted windows green.
(4) YES. Run 48410001239 (push, attempt 1) all 4 jobs success. Job logs (gh api, --allow-escape-sequences): linux `total: 6184` x2, `succeeded: 6180`, `skipped: 4`, `failed: 0`, GUARD clean (48 files; 46 oxpd1); windows `total: 6184` x2, `failed: 0`, `succeeded: 6163`, `skipped: 21`, GUARD clean (49; 47 oxpd1); rules `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1211 files)`; secret-scan success. 6184 = moved main 6175 + 9.
(5) Added bytes: 0 non-ASCII (diff and message), 0 CR, 0 matches for B-numbers, seat ids (X4xx, R44x), drafter, tuesday, secret/password/token in the added lines. Message has no non-ASCII.
(6) Compare by GET: ahead 1, behind 0, exactly 2 added files, the two expected. Commit: one commit, one parent e6342f79 (log shows parents e6342f79 only); message claims (7 cells R01-R07 plus K01/K02, no counterpart list, tests only) true at source. STATUS claims true at source: 7 and 2 facts, class names, the (1,512)/(8,32) values, hosted numbers, LIMITS lists (counted above), author datasec.com.au. Stamp: judged sound (S2 base, counts, S6 shas not re-hashed by me); the stamp's S1 says the drafter report was not read whole, which this gate did not need to reread.

## TESTED
Diff whole; both constants files whole at BASE; contract text of security.xsd lines 63-83 and 158, actionagent.xsd lines 9-11/43/272, actionagent.wsdl lines 33-54; GitHub compare; the commit by read-only git; the hosted run and three job logs; non-ASCII/CR/identifier scans of the added lines.

## NOT TESTED
No build, no test run, no mutant run (reasoned only). The kit's windows-versus-linux skips (4 vs 21) not compared with main. CodeQL (runs on the PR). Mutants after the seat's rebase (the seat says not re-run). The CLARIFICATIONS file and BACKLOG item 457 text were read (457 open, fix shape "cells that read the contract files and compare each constant"), no edit proposed here.

## HOW
git show/diff/log with explicit sha:path in the seat's clone (read-only verbs); gh api -X GET on compare, runs, jobs and job logs with the project GH_CONFIG_DIR; /usr/bin/grep with positive controls on the contract files.

GATE B2961-X416: GO
