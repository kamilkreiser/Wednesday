# B2882 drafter report: kit A (X393, issuer compared as received) and kit B (X394, contracts Beta 11, HELD)

Drafter for Tuesday, 2026-12-09, 10:31 to 10:46 AEDT. Read only on every other tree. Code read only by `gh api` (tarballs of 26c7230c and e1fca7a8 into the session scratchpad); the local OXPd_2 checkout was not read for code. Nothing compiled, nothing run in the project. The only files written are the two kits and this report.

## BLUF
- **PR 269 (X391) LANDED while I drafted.** Main is now `bc33a0fb5c27ff5744dc1c5ca3d07c7fcd708ab1` (GET 10:44:08). It has one parent, e1fca7a8, and its tree `464bf343…` EQUALS the tree of X391's head 26c7230c (GET). So every kit A line number measured at 26c7230c holds at bc33a0fb, and E26 to E28 are present. Compare e1fca7a8...bc33a0fb lists only `src/Datasec.Suite.Identity.Entra/IdTokenReader.cs` and `tests/Datasec.Suite.Identity.Entra.Tests/EntraTests.cs`, so every kit B measurement made at e1fca7a8 also holds at bc33a0fb. **S2 for both kits: bc33a0fb; hosted total 5945 (RELAYED: X391's hosted run on the equal tree); rules 1172 (RELAYED).** Kit A's Q4 (PR 269 still open) is now moot.
- **Kit A** (10237 bytes): one Theory, E29, with 4 rows (upper case and full-width, each on an ASCII authority and on E26's Unicode authority). It also makes the `:18` doc line name E29 and adds verdict F4's blank line. F3 is left alone, because it is the wording of X391's STATUS, not a repo file. There are two mutants, with row-level red sets that split cleanly between them. Tests only.
- **Kit B** (10236 bytes, **HARD HOLD on line 1**): 36 inputs are replaced, `types.authentication` is dropped, and 0 type files are added (closure DERIVED). The rebuilt `inputs.sha256` is pinned by its own sha256. All RegenerationTests and InputsTests numbers are DERIVED by a Python replica, which reproduced all 37 BASE rows and the BASE reference counts 3819/365/146 exactly. The repo has no generator writer, so the kit specifies a throwaway writer in the lane.
- **Biggest kit B risk (PREDICTED):** other surface-count pins in `tests/Datasec.Suite.Contracts.Tests` (12 named lines) will very likely go red. `ClientTests.cs:396` pins 201 operations and B11 has 206. That is why Q1 defaults to (a), letting the seat update only those named literals. The other risk is that the generator throws on a B11 shape, or that hand-written code breaks on the regenerated types. Both are STOP questions with a list, not fixes.

## LINES RE-MEASURED
| Line | Mark | How |
|---|---|---|
| main e1fca7a8 at 10:31, bc33a0fb at 10:44 (PR 269 closed, merged) | MEASURED | `gh api …/commits/main`, `…/pulls/269` |
| bc33a0fb tree = 26c7230c tree = 464bf343 | MEASURED | `gh api …/commits/<sha>`, `…/git/commits/26c7230c` |
| `matching-refs heads/b2882`, `/b2882a`, `/b2882b` = 0 (twice); control `heads/b2875a` = 1 | MEASURED | GET |
| Lanes `.tools/b2882a-x393` and `.tools/b2882b-x394` absent; no `x393`/`x394` name in Briefs (0) | MEASURED | `ls` |
| `IdTokenReader.cs:81` ordinal compare with `IdnHost.ToLowerInvariant()` | MEASURED | tarball 26c7230c, `cat -n` |
| E01 to E28 are the only `E\d+_` names in ET (all in EntraTests.cs); E29 is free | MEASURED | grep over the ET tarball |
| EntraTests `:18` text, `:653` `}` then `:654` `/// <summary>` (F4), `:698` `}`, `:699` blank, `:700` `[Fact]` (E20) | MEASURED | awk |
| E06 has 9 rows; issuer refusal rows E06 `:193`, U04 `:106` | MEASURED | sed |
| `Synthetic.Issuer`/`Authority` are ASCII `login.example.test` (EntraFakes `:28`, `:31`); Server `SignInFakes.cs:46`, `PanelPhoneSignInCellTests.cs:1062` Issuer constants | MEASURED | grep |
| PanelPhone cells C01-C22, PD01-PD04 (26); `SignInCellTests.cs:975` S28 | MEASURED | grep |
| ET whole Total 147 at 26c7230c (143 at e1fca7a8) | RELAYED | X391 lane logs `s3-et-whole.log`, `base-et-whole.log` |
| mutant-log `[FAIL]` line shape `E28_…(authority: "…") [FAIL]`; 2 `[FAIL]` lines in `mt-mIssuerOriginal.log` | MEASURED | grep of X391 lane log |
| E29 block: 28 lines, 0 non-ASCII bytes, longest line 159 (file max 182); sha256 b781b366…58c2 | MEASURED | python |
| `<src>` tool sha256s equal X391's S6 (clone 6dc83945…, heavy df9add82…, hosted3 969fe376…, mutants_c3 08e43be7…, words 1863886b…) | MEASURED | `shasum -a 256` |
| B11 spec folder exists; 35 entries; 36 of our 37 paths present; types.authentication absent; 0 sha256 equal to ours | MEASURED | python/`ls` |
| Rebuilt list sha256 092ecc6c…11b0, ordinal order equals `LC_ALL=C sort` (cmp rc 0); BASE list ends in LF | MEASURED | python, cmp, xxd |
| No B11 `$ref` from the 36 reaches a file outside them | DERIVED | python closure |
| Refs B11: bundle 4382, internal 403, external 137, failures 0 (replica gives 3819/365/146/0 at BASE = `InputsTests.cs:254-256`) | DERIVED | python replica of `InputChecks.References` |
| Surface rows (16 changed, 1 dropped); bundle ops 201 -> 206, clients 16 | DERIVED | python replica of `Report`; control: all 37 BASE rows equal `RegenerationTests.cs:106-142` (diff empty) |
| Target content types: 10 JSON-bodied ops each gain one vendor type; 12 ops, the 2 GETs empty | DERIVED | python over both trees |
| `licenseId|licenseManager` in the 36 B11 inputs: 0 (control licenseManager bundle: 34) | MEASURED | `grep -c -i` |
| `solutionId`/`schemas-solutionId` swapped; both a uuid string or an alias of one | MEASURED | python |
| Hand-written users of `Generated` namespaces: 4 src files, 14 test files; `Alternates` used outside Generated: 0 | MEASURED | grep |
| The generator is System.* only; Contracts csproj `:13` compiles it; no writer in the repo | MEASURED | grep |
| Generated files 86 at BASE (incl. `.gitattributes`, `* -text`) | MEASURED | find |
| Generated file set after regeneration unchanged in names | PREDICTED | same 16 bundles and 5 targets |
| Mutant red sets in kit A | PREDICTED | reasoning in D3 |

## D-DECISIONS
- D1 Kit A Rule 1 changes `:18` "E26 to E28" to "E26 to E29". E29 names a Microsoft host form and sends nothing, so the class doc stays true. It is the same file and tests only.
- D2 Kit A fixes F4 (inserts the blank line). F3 is not fixed: it is X391's STATUS text in Briefs, not in the repo. Both are within the commission's item 4.
- D3 E29 upper-cases the WHOLE issuer (Q1 a). Under mIssuerMapped (host mapped through IdnHost, path kept), an `upper` row keeps `/V2.0` and stays refused. Under mIssuerIgnoreCase, a `fullwidth` row stays refused, because ordinal-ignore-case does not fold width. So each mutant reds exactly its 2 rows (PREDICTED). Premise controls in the cell: the expected issuer reads; the form differs; the form equals the expected issuer ignoring case, or its `IdnHost` is the host. mIssuerMapped uses `Uri.TryCreate`, so a null or malformed `iss` keeps the old refusal and causes no exception outside the try.
- D4 `mutants_c3.py` counts a theory once, so kit A adds a row-level read of `mt-<name>.log` `[FAIL]` lines.
- D5 Kit A has no RED-first step: the product is already right. The proof is the 2 mutants plus the premise controls.
- D6 Kit B: no type file is added (Q2 a). B11's `action`, `licenseManager`, `optionProfile` and `usb` are reached by nothing we hold.
- D7 Kit B writes a throwaway writer in the lane, because the repo has none (the tests only compare). It quarantines the old `Generated/` and restores `.gitattributes`.
- D8 Kit B hosted `--total` = S2 total + (whole-solution Total after - before). Theory row counts may change with the generated surface. BASE runs the whole solution for that reason.
- D9 Size: each kit was cut to at most 10 KB. To fit, kit A's Launch line is HERE, not in the kit:
  `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X393 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2882A_SEAT-X393_oxpd2-issuer-compared-as-received.md'"`
  (kit B the same with `OXPd2-X394` and its own path, only after S8).
- D10 The Write tool turned `\uFF4C` escapes into UTF-8 in the kit (MEASURED, 15 characters). I repaired them by Python, and the kit is now 0 non-ASCII bytes. Its code block is byte-equal to the measured block file.

## Q-QUESTIONS (defaults)
Kit A: Q1 `upper` upper-cases the whole issuer (a yes). Q2 `:18` names E29 (a yes). Q3 a mutant compile error: STOP question (a). Q4 PR 269 open: moot (landed).
Kit B: Q1 other count pins red: (a) update only the 12 named literals to the printed values. Q2 add unreached B11 services/types: (a) no. Q3 build break: (a) STOP with the list.
For Tuesday: S8 KAM-B11-AGREEMENT needs Kam's words; no default.

## CENSUS
Kit A, cells reaching `:81` or pinned beside it:
| Cell | Rows | Reaches `:81` | Under mIssuerIgnoreCase / mIssuerMapped (PREDICTED) |
|---|---|---|---|
| E29 (new) | 4 | yes | red `upper` x2 / red `fullwidth` x2 |
| E06 | 9 (`iss` other host) | yes | green / green |
| E26, E27, E28 | 1, 1, 2 | yes | green / green |
| DeviceCodeUserTests.U04 | `other-issuer` (other tenant) | yes | green / green |
| E19, E24, E25 | options only | no | not run in the census as reaching; byte-unchanged |
| Server S28; PanelPhone C01-C22, PD01-PD04 | ASCII issuer | yes | not in the mutant suite; green in the whole run |

Kit B, sites the B11 changes reach:
| Change | Sites |
|---|---|
| types.authentication dropped | `RegenerationTests.cs:129`; `InputsTests.cs:215` (37); serviceTarget now 15 local schemas with the same 5 names it referenced (MEASURED) |
| solutionId swap | `Generated/SolutionManager/*` (SolutionId: Models 18 lines, Oxpd2Schemas 6, Client 79 at BASE) |
| vendor media types | `Generated/Targets/Oxpd2InboundCatalogue.cs` 10 entries; `Oxpd2ClientCore.cs:36` unchanged; `Callbacks/Oxpd2CallbackHandler.cs:268` unchanged (K3) |
| License Manager 64-bit ids | 0 sites |
| USB alternates array | `Generated/UsbAccessories/Models.cs` (RELAYED B2873 `:2035`); 0 hand-written uses |
| Count pins likely red | `ClientTests.cs:185`, `:337`, `:338`, `:396`; `TolerantReadingTests.cs:249`, `:334`, `:335`, `:692`, `:693`; `BodyReadTests.cs:164`, `:185`, `:211` |
| Hand-written Generated users (break risk) | `Callbacks/Oxpd2CallbackOptions.cs`, `Oxpd2CallbackHandler.cs`, `Oxpd2CallbackResult.cs`, `Device/DeviceTokenHolderOptions.cs`; tests in Contracts (9), Adapters.Oxpd2 (4), Server `HostCellTests.cs` |

Files kit B takes from B11 (sha256, the exact rebuilt `inputs.sha256`, own sha256 092ecc6ce80d154356d30c70a69395b6570697c267e5faec4b892daf971f11b0):
```
6c7ceb6049ae83fdea2c980670348400432ae23442729c62181ef331f1f54143  hp/com.hp.ext.service.application/1/0/openApi.bundle.json
a87e1b98649984ff3cf460f7f724371c8af5928e489979f0b6d48ee850d4cd03  hp/com.hp.ext.service.authentication/1/0/openApi.bundle.json
8c01090fdb64d0799001935116c996ff7495ab51b48472f5033e0a36d9a3c288  hp/com.hp.ext.service.authentication/1/0/serviceTarget.openapi.json
26fbc275d03fc72d20a1c73c78af1dd684b3ebff96768586f7ed2e246c063a3f  hp/com.hp.ext.service.copy/1/0/openApi.bundle.json
27daa81392ea0a0cb29d2f1a36f0bce900a74017328680bc560c39056ec55b10  hp/com.hp.ext.service.device/1/0/openApi.bundle.json
30af05de528971c7d35932a511ae5f5a3524f647135d8c42c913cfb99310edb1  hp/com.hp.ext.service.deviceUsage/1/0/openApi.bundle.json
5f94df2d883da2f5f665970d9d06a68189f9c0ed48bfaf7a7b73e6feb0a4802d  hp/com.hp.ext.service.jobStatistics/1/0/openApi.bundle.json
9081c152b8bc731736dcce7c5a4be3906a3f1f2e18b592fbfc009cec4d2cf1c5  hp/com.hp.ext.service.jobStatistics/1/0/statisticsServiceTarget.openapi.json
aa5b080c378a6bb9aca10a3d438300bc90fd161b11a7468889dfa7730616aad4  hp/com.hp.ext.service.printJob/1/0/openApi.bundle.json
8172f70f5872ab2f9cb321f72cd91e1d0ddf100ce7a172dd66f0619da7e21508  hp/com.hp.ext.service.scanJob/1/0/httpDestinationServiceTarget.openapi.json
f00d3c61be21a9e9d030c5ac143c8f15d91fdde999c35a82ad132ed8866e9a60  hp/com.hp.ext.service.scanJob/1/0/openApi.bundle.json
6303593ed1a77e4241ca87600b281dd3d4c26071a9aaba2157d22056cd6e92a1  hp/com.hp.ext.service.sdkSupport/1/0/openApi.bundle.json
722b69f5e7ab44c3f8583dbf4eb8781a609d55c1363c39f46990003153c6f16d  hp/com.hp.ext.service.security/1/0/openApi.bundle.json
c059b2d45e69f4c0f1499f111b9cf665bf9d9ba245bf83432b18e2e26b1536dd  hp/com.hp.ext.service.solutionDiagnostics/1/1/openApi.bundle.json
f9b0f32056a3764f617a5945f77ab03da128fd2cc3389d0ac5dd9f39673cec4c  hp/com.hp.ext.service.solutionManager/1/0/openApi.bundle.json
c0aef1e19384078a14d2f263645de04c9d3a0f4737e868fea93e6ec88343abc5  hp/com.hp.ext.service.supplies/1/0/openApi.bundle.json
5a22dd6d03f9f3ac834ac57ed1e3eb3a27702c8096d712da1f0b9f2d78bc77a3  hp/com.hp.ext.service.usbAccessories/1/0/accessoriesAgentServiceTarget.openapi.json
e95ec293a41562b2448140873a66a1d1e841d7e04a53ce84da55865aa2ff99fb  hp/com.hp.ext.service.usbAccessories/1/0/openApi.bundle.json
30448c986c8b73dc275dbc15d8d6c48d7f55117431e5cd700b54f545c845e942  hp/com.hp.ext.service.userPolicy/1/0/openApi.bundle.json
e875df6d5d1032bc963d4f0e69f11b22de2a6dfe466f446249362bd842043b0b  hp/com.hp.ext.service.userPolicy/1/0/userPolicyServiceTarget.openapi.json
cb91aa870665ca6bcec7f9726bea3f3378f8b3a368bf450cba3da6e2b2700dfe  hp/com.hp.ext.service.webHook/1/0/openApi.bundle.json
3a4f60d4765b6e906508e48dce63386c50779beb6d83a1c0dec162753d330a82  hp/com.hp.ext.types.actions/1/0/openapi.json
f88bdbd0ec5110954bede65c0970c2d445bb2005edca53c0c381d3c1dee96bf6  hp/com.hp.ext.types.agentTypes/1/0/openapi.json
187c76817615a3433b58c8c23e9efe9872091b61112af232d72ca606105740cc  hp/com.hp.ext.types.baseTypes/1/0/openapi.json
9c5497c59b888a2b4a7243f5040695e9a4e416becdfc31cd6602cb7430a14999  hp/com.hp.ext.types.commonTypes/1/0/openapi.json
67777d08dc7de23e949593fcb9106a2e1dd201eeda54e80ee09727db49301374  hp/com.hp.ext.types.fax/1/0/openapi.json
c44b6b37e0cf2d2802e7f7e586516c78db8eb48a36df091856361cea25318623  hp/com.hp.ext.types.imaging/1/0/openapi.json
2498df33a4a15600e00c5bb13ae61071f228ff48beecfadf52cde9f40f71113d  hp/com.hp.ext.types.job/1/0/openapi.json
312b6031d94b5e6a4a973f99225945c5b11526acab54199392c0b94468f05518  hp/com.hp.ext.types.localizationTypes/1/0/openapi.json
a8f642fc6ca2b72fe46bd4ca72e29b3855a53d88b6280f139c901b97648e6c9e  hp/com.hp.ext.types.media/1/0/openapi.json
6673cf38f605ce6ad5d4d2e9d628637c80377e4986bfa2439461e1ceae5870de  hp/com.hp.ext.types.network/1/0/openapi.json
0deef7b98e39909d148bda5049ec6b24c2796ee6ebc3b5a129dc2f34338ab220  hp/com.hp.ext.types.protocolTypes/1/0/openapi.json
37b3193733bf1a309c9827f6824d7fe14089fcbfb936e98a60a98cf7f43ffb17  hp/com.hp.ext.types.security/1/0/openapi.json
6d9f9abd97d0b007d6d93cc82d13e5ebd542b7c4a90620b733ce997e29c0383c  hp/com.hp.ext.types.supply/1/0/openapi.json
9f3833a9096a19e422a6a97e72b52aa2fabe3072d22e20d8957850a84fdaaf00  hp/com.hp.ext.types.targetTypes/1/0/openapi.json
2d90ffac16d6c6ef37f25d3253f2cbda99bbc976274c3cf4695a5dd099df3acb  hp/com.hp.ext.types.usage/1/0/openapi.json
```

## SIDECAR LINES (`stamp_check.py <kit>` run on each final kit: A 11 claims, B 9, all MISS until Tuesday writes the sidecar)
Kit A (`…B2882A_SEAT-X393_….md.measured`):
```
20ce3bca | ls -d '<project>/.tools/b2882a-x393' (10:45) -> No such file or directory, rc 1 (pointer, the lane must not exist)
bf4f411c | awk NR==81 on IdTokenReader.cs at 26c7230c (tree = bc33a0fb) -> the ordinal compare line, grep -c IdnHost.ToLowerInvariant() 1
f5bcd8fa | same line -> grep -c 'IdnHost.ToLowerInvariant()' 1
5303b3aa | ls X391 lane logs -> mt-mRevert.log, mt-mIssuerTail.log, mt-mIssuerOriginal.log (mt-<name>.log is the tool's name, mutants_c3.py header)
b05285e9 | grep -c '\[FAIL\]' X391 mt-mIssuerOriginal.log -> 2 (one per failed row)
5261aaf9 | grep X391 mt log -> 'E28_…(authority: "https://LOGIN.Example.TEST:443/") [FAIL]'; E29's parameter is named form, so 'form: "upper"' PREDICTED by the same shape
c8b15061 | as 5261aaf9 -> 'form: "fullwidth"' PREDICTED by the same shape
da6fd1d0 | X391 STATUS:80 -> one commit -F, repo identity, no -c user.* (the rule is the kit's; nothing to match)
cdf34480 | as da6fd1d0
ff96fb93 | as da6fd1d0
9638eba6 | X391 STATUS:80 -> git log --format='%h %ae | %ce' -1 printed '26c7230 <masked>@datasec.com.au | <masked>@datasec.com.au'
```
Kit B (`…B2882B_SEAT-X394_….md.measured`):
```
e1007177 | sed -n 27p contracts/oxpd2/generator/Oxpd2Generator.cs at e1fca7a8 -> 'public static IReadOnlyList<(string Path, string Text)> Generate(string contractsRoot)'
7d465378 | the writer's own argument (output folder); nothing in the repo to match
795f52a0 | the writer's own print, written by the seat; nothing in the repo to match
a768d043 | ls -d '<project>/.tools/b2882b-x394' (10:45) -> No such file or directory, rc 1
02754eee | gh api --paginate matching-refs/heads/ (274 refs) | grep -c of the three named branches -> 3
4308053b | X391 STATUS:80 (as kit A da6fd1d0)
94a83063 | as 4308053b
f08d221e | as 4308053b
e240d142 | X391 STATUS:80 -> '26c7230 <masked>@datasec.com.au | <masked>@datasec.com.au'
```

## UNMEASURED
- Nothing was compiled or run. Not measured: E29's green at BASE, the mutant reds, whether the generator accepts B11 shapes, whether hand-written code compiles against the regenerated types, the generated file set and the post-change test Totals.
- Whether xUnit prints the E29 row as `form: "upper"` (inferred from E28's `authority: "…"`).
- Whether `new Uri(<full-width login>.example.test).IdnHost` is `login.example.test` on this runtime. E25 measures the same mapping for `microsoftonline.com` only.
- Hosted total 5945 and rules 1172 at bc33a0fb are RELAYED from the equal-tree X391 run, not re-run by GET here.
- Whether the owner's agreement covers B11 files (Kam, S8).
- The B11 release notes (only inside the docs app, B2873).
- Any OXPd lane live at launch (S3).

DRAFTER B2882: DONE
