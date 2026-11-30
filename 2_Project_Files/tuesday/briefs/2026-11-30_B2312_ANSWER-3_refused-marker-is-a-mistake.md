# B2312 ANSWER-3 (Tuesday s348): the `passphrase-refused` marker is a MISTAKE; his passphrase WORKED. Do NOT run R1.

The product owner pasted his terminal to Tuesday: `hdiutil create` printed `created: .../oxpd2-mock-ca-root.dmg`, and `hdiutil attach -stdinpass` printed `/dev/disk7s1 ... /Volumes/OXPD2-MOCK-CA` (attached). He then ran the R1 line `touch "$X/passphrase-refused"` by mistake (it belongs to the "if the passphrase is refused" branch), at 14:41.

1. **Ignore the marker.** Do NOT move the image aside, do NOT write `set aside` to NEXT.txt, do NOT ask him for step 3 again. The image is good and attached (you are already at C2 inside it).
2. **Move the marker out of the exchange folder** so no later wait can fire on it: `mv -n "$X/passphrase-refused" "<lane>/_quarantine/passphrase-refused.mistaken-1441"`, and print the listing of `$X` after.
3. **Write NEXT.txt as the kit's normal path says for where you are** (C2 onwards), as you would have. His terminal is currently waiting on `grep -q -E 'set aside|STOPPED' "$X/NEXT.txt"`; Tuesday is telling him to press Control-C and paste the normal step-5 wait instead.
4. Record it under DEVIATIONS: `14:41 the product owner touched passphrase-refused by mistake after a successful attach; ignored by ANSWER-3; marker quarantined`.

Everything else unchanged. Name this file under ADDENDA READ. Tuesday s348.
