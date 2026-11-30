## Why

The onboarding project held a skeleton only. Onboarding an OXPd 1.x device means writing to its CA store, its sign-in
agent records and its home-screen buttons, and taking those writes back out again. This is the engine for that, as a
library over its own device port, tested against an in-memory fake: it decides what to write and what to remove, and
it never writes on a guess.

## What changed (11 files: 10 added, 1 modified; one commit; all under the two Onboarding folders)

- `src/Datasec.Suite.Onboarding/IOxpd1OnboardingDevice.cs`: the port, two calls: a listing of one kind (answered with
  its keys, or unreadable) and one add or remove (answered `No`, `Yes` or `Unknown`).
- `OnboardingItem.cs`: an item is a kind and a key: a CA by the SHA-256 of its DER bytes in lower-case hex, a sign-in
  agent or a button by its UUID in lower-case `D` form; anything else is refused.
- `OnboardingRequest.cs`: at most one CA, exactly one sign-in agent, at most 8 buttons, no key twice, held in write
  order (CA, agent, buttons); a dry run unless `execute` is set.
- `Oxpd1Onboarder.cs`: `OnboardAsync` reads the three listings first and refuses the run (nothing written) on a listing
  it cannot read whole or on another agent's record; an item already listed, in any letter case, is `PresentBefore`
  and never written; one add per absent item, stopping at the first that is not answered `Yes`; the result and its
  manifest are returned, never thrown; a read back after a full run. `UndoAsync` removes only the `Written` and
  `MayBeWritten` rows, in reverse order, stops at the first remove that is not answered `Yes`, names what is still
  owed, and reads back; a manifest with no such row makes no call (`NothingToUndo`).
- `OnboardingManifest.cs`, `OnboardingResult.cs`: the manifest (made only by the engine) and the two results.
- `README.md`: the port, every rule in one line, the limits and what is not built.
- `AssemblyMarker.cs`: its one summary line.
- Tests: `OnboardingFakes.cs` (the in-memory device and the synthetic keys), `OnboardTests.cs` (B01 to B15) and
  `UndoTests.cs` (U01 to U08).

No other project is referenced and no package is added: no project, lock, props, solution, workflow or build file
changes. 15 public types.

## What proves it

- 46 new test cases (the Onboarding tests 1 to 47); the whole solution `total: 3526`, `failed: 0` on Linux and
  Windows.
- 18 planted faults, each seen red by its own cells: an unreadable or malformed listing taken, another agent passed, a
  case-blind match lost, the write order lost, a listed item written, a dry run writing, a write after `No` or
  `Unknown`, a write's exception escaping, the read back skipped, nine buttons or a key twice taken, the undo run
  forward, a `PresentBefore`, `NotWritten`, `NotTried` or `WouldWrite` row removed, a `MayBeWritten` row kept, the
  undo's read back skipped.

## Named limits

- The port is not bound to a device yet: how a device answers each call is not measured, and nothing here can write
  to a device.
- A record added by another party between the read and the write is not seen; two runs at once on one device are the
  caller's to keep apart.
- The undo removes a CA this module wrote without checking whether anything else on the device uses it.
- The manifest is not stored.

Nothing here is deployed: the repository's only workflow (`.github/workflows/ci.yml`) builds, tests and scans.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
