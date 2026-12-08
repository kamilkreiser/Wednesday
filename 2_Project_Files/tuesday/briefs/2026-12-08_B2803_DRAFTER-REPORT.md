STARTABLE: YES

# B2803 drafter report (Tuesday s482; `date` at writing 11:33:35 AEDT 2026-12-08)

## BLUF
Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2803_SEAT-X348_oxpd2-phone-access-reads.md`, 9555 bytes (`wc -c`), sha256 3fb7ec1c384782b4cd834a47bcbf55d84662d3dcca29211adc619a76922d8f35. It is over the commission's "about 5 to 8 KB" by about 1.5 KB: the quoted grant scope, the quoted X327 identity lines and the seven command lines are kept verbatim. `stamp_check.py <kit>` rc 0, 13 of 13 claims measured. 6 four-underscore slots (S1-S5 and READ-WHOLE), last line `READ-WHOLE-BY-TUESDAY: ____`. Seat X348 is free: `ls <briefs> | grep -c X348` -> 0, X347 -> 2 (control).

## How the stored sign-in is reached (from X327's kit, quoted)
"**Identity: `AZURE_CONFIG_DIR` = `<project>/4_Credentials/.azure`** (`dep2339.py:78` `CFG["owner"]`, MEASURED)" and "**You never run `az login`, a service-principal login or `az logout`.**" The drafter re-read dep2339.py:78 (`"owner": PROJECT + "/4_Credentials/.azure"`, grep -c 1). X327 used it at 17:54 on 2026-12-07 with no prompt (X327 STATUS Step 2). The kit has no tool. It runs plain `az` with the variable inline and stdin closed. Check A comes before every read: tenantId ec01829b, user.type user, and `ends_with(user.name,'@datasec-rd.com')` true. The name itself is never printed. The query was evaluated with az 2.92.0's own jmespath on fake data, and its control fired.

## Test account
kamil@datasec-rd.com. Source: `<OXPd>/1_Project_Definition/Briefs/2026-12-08_B2758B_X332_ANSWER-2.md` line 6, the one distinct `@datasec-rd.com` address in that file. It is also in CLARIFICATIONS.md at lines 226 and 864. Per DRAFTER_RULES fence 7, the kit does not carry the name. The seat extracts it by grep at R4 and writes "the ANSWER-2 account" in STATUS. The same line gives the failure's correlation id feffe944-... and the time 23:56:30Z. Both fall inside R5's window.

## D-decisions
- D1: a refused Graph read (403, or an AADSTS on consent or scope while check A still passes) is recorded as a result and the seat goes on. Only check A failing, or a stderr about the login itself, STOPs as "stored sign-in expired".
- D2: R2 adds principalDisplayName. R5 adds userPrincipalName, resourceDisplayName and appliedConditionalAccessPolicies. The seat reports the user principal name as yes/no only.
- D3: raw outputs go to `<project>/.tools/b2803-x348` (gitignored at .gitignore:25). The kit scans them for tokens (`eyJ`, control fired).

## Q for Tuesday (with defaults)
- Q1: are R5 and R6 within what the Azure CLI's delegated sign-in can read (AuditLog.Read.All, Policy.Read.All)? This is UNMEASURED. Default: a 403 is a finding. The proposed fix is then that the product owner reads Entra > Sign-in logs himself.
- Q2: the Stamp HARD-STOP slot is left for Tuesday. Default: start within 30 minutes of the stamp, and STOP 60 minutes after start.

## UNMEASURED
Whether the stored sign-in still holds today. Every az and Graph result. Whether Graph's sign-in log keeps the device-code row in v1.0 `signIns`.

## Outside the fences / never run
No az, Graph, gh, Jira, printer or HTTP. Nothing was opened under any `3_Access_Keys/` or `4_Credentials/`. The OXPd project was read only. An early recursive grep over OXPd `1_Project_Definition` and `5_Project_History` timed out and was stopped. Its output was never read. One drafter Bash call's oversized output was auto-saved by the harness under the TUESDAY `4_Credentials/.claude` tool-results folder. That file was not opened. Writes: this report, the kit, its `.measured`, and scratch at /private/tmp/claude-501/s/755549788685/scratchpad/ (a jmespath copy and the eyJ control). The commission's scratch `fleet/state/s482/d2803/` was not used.
