---
date: 2026-12-09
type: grant
tier: W
source: Kam, live board 2026-12-09 10:23:57 and 10:25:01 (view=tuesday)
status: live (until 2026-12-25 or Kam's word)
---

# OXPd: as many agents as possible is a standing rule until Christmas

**Rule:** On OXPd, every Tuesday seat at every boot and free slot runs as many agents as the code partition, the one heavy slot and machine load allow, so the Christmas deadline is met with time left to test before Christmas.

**Kam's words, verbatim:** "thanks.  I look forward to seeing the next build.  Please use as many agents as you can to move as fast as you can on this" (10:23:57), then "for OXPd, make this a standing rule so we can meet our Christmas deadline and ideally have enough time to test before christmas" (10:25:01).

**How to apply:** partition by directory, own clone per seat, one OXPd heavy job at a time via heavy.py, load-gated waves (LOAD_MAX 24); drafters, records, gates and text lanes fill the rest. Signature classes (printer device runs need his card, Azure spend, HP-facing, production), the QA gate and CodeQL are unchanged. Reinforces [[2026-09-13_as-many-agents-as-possible-partitioned-by-code]] and the 2026-11-27 "use as many agents as possible" line in the pickup's OXPd block; this one is OXPd-specific and standing.

**Expiry:** 2026-12-25 (Christmas; `date -j -f %Y-%m-%d 2026-12-25 +%A` = Friday) or Kam's word. Re-ask on 2026-12-26 if work continues.

## Reinforced 2026-12-11 17:01:41 (Kam's correction, ledger row 2026-12-11)
Kam, verbatim: "You keep holding back.  I know its not the GPU, and its not credits.  Why so few agents during the build process?"
Measured 17:02: 0 build seats, load1 2.70 of 24, heavy-slots 2. The bottleneck was the coordinator's serial kit pipeline.
**Operative rule from now:** OXPd keeps FOUR build seats live; drafting runs a full wave ahead (at least four kits drafted beyond the live seats); gates overlap builds; a boot commissions the next drafter wave before its own long reads; the live-seat count goes into every handover. Under four with load under 24 is the defect.
