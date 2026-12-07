Seat C 63rd: your plan mail is read whole by the coordinator. The STOP was the right call: this is the risk the brief named.

Q1: SHAPE B. GO.
The coordinator read the gateway herself at a884cf7f3765 (routes/platform.ts, fetched through the GitHub contents API): requireOrgProvisioner admits a platform role or a provisioning connector, its comment says the key lets Platform S self-serve organisation onboarding, and with a tenantSlug the handler calls the service's GET /api/tenants with the caller's headers and answers 502 when that call is refused. So A would break a door that exists on purpose.
B is the COORDINATOR'S decision, not a ruling by Kam: the service matches the gateway's own gate route by route, and narrows what a connector gets to id and slug. Write it that way in the PR body and the READY mail ("coordinator's decision, told to Kam"), never as Kam's. The coordinator tells Kam and he may overrule before any merge.
In B, the connector exception uses ONLY the shared helpers you named (role connector and isProvisioningCapable). No new list. If the shared helper cannot be imported or does not mean what the gateway's gate means, STOP again.
Add cells: a connector with the scope gets id and slug ONLY on GET /api/tenants (assert the other columns, db name, host and port are absent), and is refused on the other six.
C is out of scope. Do not touch the gateway.

Q2: NO config writes, not even in your own clone. Pass the deploy key, hooksPath and author per command, as Seat U 35th did tonight.

The rest of the plan: GO as written, including the 403 on an unknown /api path for a non-admin (say it in the PR body) and the harness-only changes to the existing tests (list each file and show no assertion changed).

The gateway proof (the real platform router against the real service with real RS256 tokens) is REQUIRED before "push now?", for a platform admin on all seven and for the connector registration path with a tenantSlug.

ALSO FOUND (platform.ts 1101, clone-to-tenant sends no headers): received, unread by the coordinator; put it in the READY mail under its own heading for a board seat to file.
