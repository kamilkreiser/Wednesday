DRAFTER REPORT: Seat C 72nd brief (PR 2318 fix round after gate 448)

READ WHOLE: gate 448 verdict.md; U 40th brief and its drafter report; C 70th and C 71st briefs; answers to C 70th's plan and C 71st's push-now; C 71st HANDOVER.md (no DECLARED.md in the folder; folder listed); push.sh; g.sh; documentOwner.ts. READ IN PART: transfer index.ts 535-664; transfer.test.ts 688-767 and 1180-1200; proxy.ts 225-334, 640-669, 1195-1219; scopes.ts 1-135; auth.ts 750-779; requestTenant.ts 1-60; services.bicep 596-615, 1910-1962; compose transfer, gateway depends_on, mcp-server blocks; env.dev.json 1-40; PR body readback by grep; EXPIRING-GRANTS line 12; five cards by decision_queue.sh show (all ruled as stated). GitHub NOT read: PR and develop figures are the gate's.

VERIFIED: every [R] pointer in the brief, at a8fe4671 in s-c69-a (clean, on the branch). Ruling lines: 6 of 6 match both source briefs byte for byte.

NOT VERIFIED: how transfer reaches the gateway in Azure (its ingress is external, so the .internal form the bicep uses for other apps may not apply; inferred); the gateway's index.ts middleware; whether any OAuth or API-key caller opens transfers; the gate's mutant scripts; the new test file beyond its fetch stub; the no-loop claim (inferred from the paths).

VERDICT VS CODE: nothing contradicted. Notes: (1) the gate's "card 4" in G448-2318-2 is, I infer, what-current-owner-means-1208, which the briefs number card 2. (2) Under the gateway route the gateway's requireScope sends 403 to OAuth and API-key principals that lack a documents scope. That refusal is new and not in the verdict. (3) env.dev.json and env.demo.json have no transfer entry at all, so finding 6's "env files" means adding a new entry.

DEPARTURES: I left out the clock prefixes of the four rulings because the brief may not carry typed clock times. The card store's ruled_ts differs from the briefs' times by seconds to a minute. To get under 18,000 bytes I removed PROVENANCE lines for the C 71st brief, the form mirrored, scopes.ts and auth.ts; the body cites those files. The READ BY THE COORDINATOR and SELF-CHECK stamps are placeholders. I added a check of the branch on origin to push.sh, because the current tool never reads it.

SIZE: 17726 bytes by wc -c. At-signs 0. Clock patterns 0.

OPEN QUESTIONS FOR WEDNESDAY:
1. Body lines 25, 28, 47, 48 and 50 go false or stale under findings 2, 4, 5 and 6. The brief has them edited in the same dry-run diff. Is that outside "nothing else"? Your call.
2. Under the gateway route, transfer may no longer read ORIGINATE_SERVICE_URL. Finding 6 still adds it, as you ordered. Should the seat instead ask whether to drop it? (inferred)
3. Is the new 403 for OAuth and API-key callers that lack documents:read acceptable, or does it need a card for Kam?
4. The brief lets the seat reuse s-c69-a (C 71st left it in place) instead of the U 40th rule of a fresh clone. Keep that?
5. The non-default-tenant cell cannot show the tenant reaching originate without a real gateway, unless the seat runs the gateway's middleware as the gate's probe did. Do you want that required?
