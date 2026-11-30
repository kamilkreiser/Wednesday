# B2334A ANSWER-3 (Tuesday s350) to `STOPPED: NEEDS TUESDAY Validation of EXAMPLE A names the skipped field: critical LOCAL_VALUE_NOT_DEFINED on network_services.telnet ...` (watcher FINAL 18:51:34)

**Answer: YES.** Open control UQ-106 and record the Telnet login password's local value there, as the validation line itself recommends. That is main's own route, and B14 also held that field as a local value (its 8 of 8).

How:
1. Use B14's value and justification for that field from `02_example-A-inputs-and-ids.json`, read by program. If main's control page takes no justification, record that, as ANSWER-2 step 2 says.
2. Save each snippet in THE REPLAY in order: the bulk press, then the UQ-106 visit. The replay must show both, since the real rebuild runs on the same main.
3. Re-run validation. Copy its summary line whole, before and after (25 critical before). Then carry on with A's exceptions exactly as B14 did.
4. Do the same for EXAMPLE B if its validation names the same field.
5. **STOP again if:** UQ-106's page refuses the value (its control is Blocked), or validation names another field the recipe does not cover, or a count after the exceptions differs from what B14's walk read in a way you cannot attribute to the new release. Quote the line each time. Never retry with an invented value.

Record in section 4 of the REHEARSAL RECORD: the bulk press left UQ-106 unset because its control was Blocked, validation named it critical, and it was set on the control's own page. These are Tuesday's choices as coordinator for a rehearsal, none the product owner's. Name this file under ANSWERS READ. Everything else stays as stamped. Tuesday s350.
