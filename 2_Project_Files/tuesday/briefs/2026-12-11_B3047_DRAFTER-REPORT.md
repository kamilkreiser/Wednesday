STARTABLE: YES (after Tuesday's stamp and the .measured sidecar; S2 BEFORE-VALUE should read 180)

# B3047 drafter report: kit B3047A, seat X464, the M577's Inactivity Timeout from 180 to 300 s

## BLUF
- Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3047A_SEAT-X464_m577-inactivity-300.md`: 8624 B, 49 lines, 0 non-ASCII bytes, 7 Stamp slots plus `READ-WHOLE-BY-TUESDAY: ____` (8 lines with `____`), 0 typed `HH:Mx` clocks. It stands alone, with X411's kit as the recipe.
- The seat writes NO code. It copies X411's `ews_set_x411.py` byte for byte (the tool is already generic: `--from N --to N`, range 10-300), along with `envsecret.py`, `r03_x402.html` and X411's AFTER page s05. It runs the offline test, then ONE live call with `--from 180 --to 300 --execute`. The tool refuses to send when BEFORE is not 180, or when any field other than the token and the timeout differs from r03.
- `stamp_check.py <kit>` rc 1: 15 claims, 0 in a sidecar. The commission fences me to two files, so I wrote no `.measured` sidecar. Each MISS is measured below, in a shape ready for the sidecar (Tuesday writes it, as s520 did for R445). Read list 37395 B.

## FOUND
- Ruling: `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/decision_queue.sh show datasec-oxpd-printer-timeout-300-1211` returned `status: ruled (Datasec/OXPd)` and `choice='a' ruled_ts=2026-12-11T13:43:54.515933+11:00`, re-read at 13:50:58. The option a detail is quoted verbatim in the kit. **The commission's path `2_Project_Files/fleet/decision_queue.sh` does not exist; the tool is at `2_Project_Files/tools/`.** The board clock 13:43:29 comes from today's note at 13:44. The store's 13:43:54 is when s548 ran `rule`. The kit quotes both.
- The card's default is "b: no device change". Kam ruled a, so the change is owed.
- Printer address: the X411 tool's HOST is `npi5a4e46.local`, not an IP. `dscacheutil -q host -a name npi5a4e46.local` -> `ip_address: 192.168.8.157`, which equals the pickup's recorded IP (NEXT-PICKUP-TUESDAY.md:18 and :84). They do not differ. The kit makes that resolution a REFUSE check.
- X411 outcome re-read at source (`<briefs>/2026-12-09_B2944A_X411_STATUS.md`): BEFORE 60, Save POST 200 "The operation was completed successfully." (grep -c 1), AFTER 180 at 20:53:27, exactly one difference, token unchanged, Leave 302, 7 requests. UNDO line as in the commission.
- Copy, not call in place (my decision): `<x411>/gate/__pycache__` already holds `envsecret.cpython-314.pyc` and `ews_set_x411.cpython-314.pyc`, so a run in place would write into X411's lane, which holds Tuesday's 9 Dec undo. The tool also resolves REFERENCE and `envsecret` from its own folder. A byte-equal copy (sha256 checked) keeps `<x411>` untouched and needs no edit. The cost: the tool's own last line says `DONE B2944A-X411: ...`. The kit names that as the tool's line; the seat's STATUS last line is `DONE B3047A-X464: ...`.

## TESTED (drafter, read-only, 13:49-13:51)
- `/sbin/ping -c 3 -t 6 192.168.8.157` -> 3 sent, 3 received, 0.0% loss, avg 1.304 ms (13:49:14).
- `curl -k -s -I -m 10 https://192.168.8.157/` -> `HTTP/1.1 200 OK`, `Server: HP_Compact_Server`. `curl -k -s -I https://npi5a4e46.local/hp/device/DisplaySettings/Index` -> `302 Found`, `Location: /hp/device/SignIn/Index?url=/hp/device/DisplaySettings/Index` (asks for a sign-in, as on 9 Dec). No credential was sent. These were 3 unauthenticated HEAD requests in all.
- `python3 -I -B <x411>/gate/ews_set_x411.py <scratch>/offline --from 180 --to 300 --offline <x411>/logs/live/s05__hp_device_DisplaySettings_Index.html` -> rc 0. Output: 2 forms; one DisplaySettings/Save form, post, urlencoded, 18 controls, disabled 0; `BEFORE InactivityTimeout 180`; vs r03 0 differences; `InactivityTimeout=300 (served 180; the ONE change)`; PAIRS 15, BODY 367 B; planted 2 differences FIRES; control `InactivityTimeout 180 -> 300` PASSES; last line `OFFLINE OK: 15 pairs; planted copy FIRES (2 differences); control copy PASSES (1 difference)`. Scratch was `/private/tmp/claude-501/s/152590780612/scratchpad/b3047/`. `-B` was used, and `<x411>/gate` mtimes are unchanged (listing still reads 9 Dec 20:50-20:52).
- Same call with `--to 301` -> `REFUSED: --to 301 is outside 10-300`, rc 1. With no arguments, the usage text prints.
- Census (the kit's pattern, 13:49:50): 354 `<briefs>/2026-12-*_STATUS.md` files, 0 open. Names matching `x464|b3047` in `<briefs>`: 0. `<lane>` `.tools/b3047a-x464`: does not exist. PRIOR-WORK `grep -l -i 'DisplaySettings/Save'` over the STATUS files: 1 (X411's).
- sha256 for S6, measured with `shasum -a 256`: ews_set_x411.py 510a78bf5c210612583c016b63f4d6021c3041036b588eefdd63800352fca4f6 (= X411 STATUS); envsecret.py 53174619f8067d8230939585629df639d5c297e244941948969f78c3812b9de5; r03_x402.html 93e2c59ec8e9d8c209b5fc7ffe3e86c1d332b6a28930fc9ef41b2685faee0ad3; s05 (copied as s05_x411_after.html) dcb5d99300c87288de2396558aeb7e6e8dd06b8f4f378ebafd13ae169f358e57.
- NOT RUN: anything with credentials, `envsecret.py --shape` (it reads 4_Credentials), any `--execute`, the live POST, the Leave path, and the token behaviour at 300. Whether the device accepts 300 (the field note says "(10-300)", the tool's bound is inclusive, and the device's own acceptance of the top value is UNMEASURED: Q1 covers it).

## SIDECAR LINES (stamp_check MISS ids; for Tuesday's `.measured`)
- 8a49da35: decision_queue.sh show (13:50:58) -> status ruled, choice a, ruled_ts 13:43:54.
- a64566a6: `date` -> 13:50:58.
- dfa3a027: grep -c -F the banner in the X411 STATUS -> 1.
- 2a4fe745: drafter offline run -> last line `OFFLINE OK: 15 pairs; ...`, rc 0.
- ab3de073: `--to 301` run -> `REFUSED: --to 301 is outside 10-300`, rc 1.
- 455fcb9a / df30b8d1: PLACES definitions (not output claims); `ls -la <x411>` -> exists, gate/ and logs/.
- e6f6593e / 4cfaef88 / a9b69701: false picks (text between backticks); nothing to measure.
- d7db2a04: `ls <x411>/gate/__pycache__` -> envsecret.cpython-314.pyc, ews_set_x411.cpython-314.pyc.
- cda9aa80: `ls -d <lane>` -> No such file or directory.
- 4bb3159f: offline run printed `BEFORE InactivityTimeout 180`.
- fcd7c850: the tool's format string at ews_set_x411.py:385 (sed -n 385p); this is a code-read, not a live output.
- c323438b: offline control copy printed `diff: InactivityTimeout 180 -> 300`.

## HOW
I read the commission, the X411 kit (stamped, with C1-C4), its drafter report, its commission, the .measured file, the X411 STATUS and the tool (430 lines) whole. I grepped the 12-09 and 12-11 notes, ran the commands above, and wrote the kit and this report. I made no HTTP request with credentials, ran no `--execute`, no `cd`, no git, sent no message, opened nothing under 4_Credentials/3_Access_Keys, and wrote nothing in !CODING.

## STAMP SLOTS TUESDAY FILLS
S1 STAMP (who decided, verified; any corrections), S2 BEFORE-VALUE (180: X411 AFTER at 20:53:27 plus C-381; no live re-read), S3 PANES (the allowed list at launch), S4 Q-ANSWERS (Q1-Q5), S5 MODEL-AND-LEVEL, S6 TOOLS-SHA (the four hashes above, re-measured), S7 HARD-STOP (launch + 45 min, as a clock), READ-WHOLE-BY-TUESDAY.

## RECORDS
Records by the seat: none. The CLARIFICATIONS C-entry (Kam 13:43:29, 180 -> 300, BEFORE/AFTER from the X464 STATUS) goes to the next records kit, **R458** (it already owes X459's m1, m2 and I3). After DONE, Tuesday runs `decision_queue.sh --delivered datasec-oxpd-printer-timeout-300-1211 <C>` once R458 assigns the number (pickup line 84).

## Questions (each has a default)
- Q-A: The commission says "question to Tuesday by mail" for BEFORE != 180. The X411 template uses STATUS as the channel, and I found no seat mail tool in the December kits. Default: the STATUS last line `STOPPED B3047A-X464: NEEDS TUESDAY ...`, which the kit uses. Tuesday adds a mail line in S1 if the launch preamble gives the seat one.
- Q-B: Timing. Kam's "before Sunday's test". X463 is launching now. Default: launch X464 in parallel only if the census at launch shows no open device seat (the kit refuses otherwise), and in any case before the Sunday 12:45 path-open.
- Q-C: Should a live read-only re-read of 180 be required before stamping S2? Default: no. The tool reads BEFORE live and refuses to send unless it is 180, so S2 cites X411's AFTER read.
- Model: Opus `claude-opus-5-5`, as the commission chose (light device kit; drafter row). Launch name `Datasec/OXPd2-X464`.

DRAFTER B3047A: DONE
