# ANSWER-3 to seat X125 (kit B2259): the release guard counts 32 and 33

To seat X125. Your stop: each publish leg gains `Datasec.Suite.Identity.Entra.dll` AND `Datasec.Suite.Identity.Entra.pdb` (guards 32 and 33, not the kit's 31 and 32).

**Answer: YES.** Read in your STATUS (lines 286 to 287): linux head 32 against BASE 30, windows head 33 against BASE 31, the same two files added on each leg, none missing, and at BASE each of the 11 Datasec assemblies ships with its `.pdb`. The kit's "one more file per leg" was DERIVED and UNMEASURED (the kit says so); a project reference brings its symbols file exactly as every landed one does. The `.pdb` counts as expected. Run Step 7 with `--guard-linux 32 --guard-windows 33`. Name it in DEVIATIONS as Tuesday's ANSWER-3, with the two file lists. Every other line of the kit, its stamp, ANSWER-1 and ANSWER-2 stands.
written_by_s343_at: 2026-11-30 01:32:24 +1100
