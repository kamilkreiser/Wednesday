# DRAFTER REPORT: Seat D 106th brief (Kintsugi reads, then demo-pk clear-out)

## Checks
- Draft 12,975 bytes (cap 13,000), sha16 069ab82d5506f593. At-signs 0. 12 PROVENANCE lines match the form, all paths exist. Subjects hold no STOP, GO or WRAP. Option a label and detail present verbatim. Model claude-opus-5-5, row C6: same as D 105th's header.
- history.md: seat d 106th 0, heading 0; seat d 105th heading at line 1; no seatD-106th folder.

## Read whole
REC105 HANDOVER, DECLARED, reads/r_shfp_after_build.txt; REC100 HANDOVER, STATE; D 105th brief and drafter report; rorun_d104.sh, errlines3_d104.sh; both cards (decision_queue.sh show).
## Read in part
REC100 mail/03_status.txt (October lines), 00_brief.txt, demo_run_d100.sh, demo_readD_d100.sh (grep); E14_watch15.txt (grep); EXPIRING-GRANTS.md row 12; decisions.json (grep: card id 2, detail 1).
## NOT read
Seat S 171st's record, boxrun_d104.sh whole, demo_hostkey_d100.sh, any box. D 101st to 104th HANDOVERs name demo-pk 0 times (control: REC100 HANDOVER names it).

## Option a, verbatim
Label: "Clear the October rollback images". Detail: "Frees about 88 GB measured. Rollback on demo-pk then reaches back to the two November rounds only. A deploy seat lists every image first and I check the list before it runs."

## demo-pk access
ESTABLISHED for reads: D 100th's kit (REC100/tools: hostkey pin, hostname guard secuura02-demo-vm, demo_run_d100.sh with a licence file and refusal line, demo_readD_d100.sh lists images and containers). NOT established for removal: its refusal regex holds `docker (rm|...)` with no word boundary, so it refuses rmi and image rm. The brief makes the seat propose a new narrow removal runner, shown whole, in the plan confirmation mail.

## Findings
1. D 105th's OPEN ITEM 3 is wrong in one point: r_shfp_after_build.txt does name the tokens (docker run -i --rm in mi(), docker exec -i in mc()). migrations has no container, so only docker run applies: not read-only. Brief says it stays UNMEASURED unless a non-container read is found.
2. errlines3's LVL counts a bare ERROR word, so api-gateway's error_level=1 may not be an error line (inferred).
3. rorun_d104 runs only REC104/tools, so the seat needs its own runner copy for new read tools.

## Open questions
1. Authority: the card covers removal on demo-pk clearly (bluf: "A Secuura deploy seat would do the removal on the demo-pk box"), but the register row keeps "irreversible steps" as Kam's. I read the card as Kam taking that step himself. Whether demo-pk is the "demo" that the row puts behind Stuart's nod is NOT SETTLED (D 100th's brief). The nod card's bluf says the clear-out does not need the nod; that is Wednesday's reading, not Kam's.
2. "Two November rounds only": pre-20261104d14 is also a November round and stays. So rollback reaches three. I kept d14 out of scope.
3. Timing: the commission says 06:57. The store's ruled_ts is 2026-12-08T06:58:30+11:00. The brief gives the date only.
4. Two plan mails (kit, then list) were needed because no read runner had a licence. The commission asked for one.
5. The PROVENANCE cites decisions.json for the card. I read the card through decision_queue.sh and checked the json by grep only.
