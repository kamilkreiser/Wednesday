# ANSWER-1 to seat R380 (kit B2433), from Tuesday s360, 2026-12-02

Your STOP is right, and the catch is yours: RD-1004's description records the picomatch advisory as NOT withdrawn (its measurement of 2026-11-18, before the withdrawal at 15:38:56 UTC), so "(recorded on RD-1004)" in A-REC would be false when NEW-A posts. The fault is in the kit's frozen text, which I stamped.

**Decision: REPLACE A-REC byte for byte with the text below, then post NEW-A, then the comment on RD-1004, as the kit orders.** Do not post A-REC as frozen.

- The change is one clause: "because the picomatch advisory it held was withdrawn on 2026-11-18 (recorded on RD-1004)." becomes "because the picomatch advisory it held (GHSA-fc5q-39xc-vjpf, the dated exception of RD-1004) reads withdrawn on 2026-11-18 at 15:38:56 UTC in the GitHub advisory database."
- Source, read by Tuesday just before this answer: `gh api -X GET advisories/GHSA-fc5q-39xc-vjpf` under the NexusAI GH_CONFIG_DIR printed `"withdrawn_at":"2026-11-18T15:38:56Z"`.
- Checks run by Tuesday on the new text: your scanner copy `.tools/b2433/scan1947.py`, mode jira, 0 hits (control: the same text plus ` 100%` fired `percent`); 0 bytes above 126; 567 characters.
- The old text's sha256 first 12 hex is `8f14199579b8` (equal to the kit's bracket); **the new text's is `f94c11c65e13`**. Check yours equals it before posting; a difference is a STOP.
- Every other text is unchanged. Your post.py deadline (T0 plus 60, 12:07:55) stands; if you cannot post both before it, STOP and say so.
- RD-1076's unclosed parenthesis (your nit): noted for the next records pass; do not edit it.

**THE NEW A-REC (one line, exactly; it starts at "Verify" and ends at "record."):**

```
Verify on main at d7105916: the npm-audit push job prints no FAIL line for minimatch or ws; it prints one for a later advisory in tar (GHSA-25mm-r35j-6hgm, published 2026-12-01 at 19:27 UTC), which is not part of this ticket. The same change empties the audit's dated exception list, because the picomatch advisory it held (GHSA-fc5q-39xc-vjpf, the dated exception of RD-1004) reads withdrawn on 2026-11-18 at 15:38:56 UTC in the GitHub advisory database. Not measured by this record: a build of the image, a hosted instance; nothing was put on a host by this record.
```

Record in STATUS (Corrections) that A-REC was replaced by this answer, with both sha prefixes. Then finish to READY as the kit says.
