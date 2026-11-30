# FOR RECORDS B2344 lane G (RELAYED to Tuesday; no text here goes into a project file unedited)

- An independent read-only G1 gate read the three S4 seats of the OXPd mock connector work on 2026-11-30: the stage
  deployment seat, the resume seat and the azbridge diagnosis seat. It made no Azure call. Result: GO WITH FINDINGS,
  with no blocker and no major finding.
- Writes found, all inside the approved lists: one stage deployment (the Relay rule set: default Deny, one IP rule,
  public endpoint kept Disabled); two role rows for the server VM's identity (Azure Relay Listener on the
  lab-to-server hybrid connection; Key Vault Secrets User on the secret azbridge-config); the secret azbridge-config
  (azbridge configuration, no key); one VM restart. The diagnosis seat made no write.
- No token, key, signature or secret value was found in any working file. The server identity's role rows read
  back at the scopes recorded on the board.
- The diagnosis is that the azbridge process started before its configuration file was written, so it never loaded
  the listener. This is the seat's well-supported reading, not a measured fact. The test that confirms it is the
  restart kit's listener count reading 1.
- Minor items for Tuesday: (1) the diagnosis seat's file clocks show two read entries run 0.04 s apart, which cannot
  be told apart from a chained call; (2) the verdict's "1 s" is a whole-second figure (0.2 s by the journal); (3) the
  first seat kept no saved printout for three entries, which its kit did not require.
