# ANSWER-1 to seat X230 (B2552S), from Tuesday s372, 2026-12-03

**Your question (STATUS last line, 18:49:36):** is the added test-lock `Project` entry `datasec.suite.onboarding` within FACT 7, or not?

**Answer: YES, go on.** It is within FACT 7's intent, and FACT 7's wording was incomplete; that is Tuesday's stamp miss, not yours.

**Why (measured by Tuesday, not from the kit's prose):** in `tests/Datasec.Suite.Server.Tests/packages.lock.json` at `b7757fef` (the drafter's tarball `fleet/state/s372/d2552/base2`, read by a python json load), the `net10.0` section holds 16 entries of `type: Project`, one for EVERY project the Server reaches, directly or transitively. Example: `datasec.suite.adapters.oxpd1.agents` is BOTH a dependency of `datasec.suite.server` AND its own `Project` entry (deps `Datasec.Suite.Cards`). So a new `ProjectReference` from the Server to Onboarding must add, in the test lock, both the server dependency (which FACT 7 named) and Onboarding's own `Project` entry (which it did not). Your lockdiff shows exactly that and nothing else: no package, nothing removed, RID sections unchanged.

**Amendment to FACT 7 (the only change):** the PREDICTED test-lock delta is the server dependency `Datasec.Suite.Onboarding` PLUS one `Project` entry `datasec.suite.onboarding` with deps `Datasec.Suite.Adapters.Oxpd1` and `Datasec.Suite.Adapters.Oxpd1.Agents`. Every other line of the kit stands. Record this ANSWER under ADDENDA READ and the lockdiff under THE RESTORES as you have; continue Step 3 with the locked restores.

**Your FOR TUESDAY note** (`Oxpd1CredentialedOnboarding.cs:38` doc comment "no entry point reaches it"): agreed, it stays this round (not an OWNED path); Tuesday carries it to the records pass.
