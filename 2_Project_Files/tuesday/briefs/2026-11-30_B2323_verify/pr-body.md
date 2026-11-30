## Why

The lab tool's `oxpd1 echo` opened its credentials file twice (once for the refusal of a name holding ADMIN, once
for the guest value), so a credentials file that is a named pipe fed once was read by the first open and the run
then waited in the second open with no writer, before any run folder was made. And a Universal Print token holder
test whose seam throws leaves the holder's call unfinished, so a cell that awaited the get outside a bound could hang
its test executable.

## What changed (7 files: 6 modified, 1 added; one commit)

- `src/Datasec.Suite.Lab/Commands/Oxpd1/LabFiles.cs`: `CredentialsFile.ReadForEcho(path, word, name)` reads the file
  ONCE: a line whose name holds the word (any case, any line) ends the read with the refusal and no value; otherwise
  the first line of the name gives the value by `Read`'s landed rule (the unquote moved into a shared `Unquoted`).
  `NameHolding` (its only caller was the echo) is removed. The answer is a plain `readonly struct EchoCredential`.
- `src/Datasec.Suite.Lab/Commands/Oxpd1/Oxpd1EchoVerb.cs`: the two calls become one. Exit codes, texts and the order
  of the refusals are unchanged.
- `src/Datasec.Suite.Lab/Commands/Oxpd1/README.md`: one Limits sentence.
- `tests/Datasec.Suite.Lab.Tests/Oxpd1/LabPipe.cs` (added): a named pipe made by `/usr/bin/mkfifo`, one writer, every
  wait bounded at 20 s, and a release (one empty open for writing) for a reader left waiting in a second open.
- `tests/Datasec.Suite.Lab.Tests/Oxpd1/Oxpd1EchoTests.cs`: cell E12, rows `guest`, `guest then admin`, `other name`;
  Unix only (returns at once on Windows, the lab's landed form).
- `tests/Datasec.Suite.UniversalPrint.Tests/Registration/RegistrationSupport.cs`: `Expect.GetWithin`, a get bounded at
  the folder's 10 s guard by a linked token and a wait that ends at the guard; a `TimeoutException` naming the cell.
- `tests/Datasec.Suite.UniversalPrint.Tests/Registration/CloudDeviceTokenHolderTests.cs`: cell T16.

No file under `src/Datasec.Suite.UniversalPrint/`; no project, lock, workflow or build file changes; landed test lines
are unchanged (lines added only).

## What proves it

- Red first, before the code change: the Lab test executable `Failed: 2`, exactly E12 `guest` and `other name`
  (`the echo did not end within 20 s of a pipe fed once`), E12 `guest then admin` and every landed cell green; the
  Universal Print test executable with an unbounded get hangs in T16 and no other cell until an outside wall ends it.
- After it: Lab and Universal Print test executables `Failed: 0`; the whole solution `total: 3484`, `failed: 0` on
  Linux and Windows (E12 runs on Linux, returns at once on Windows).
- 6 planted faults, each red in its own cell and undone equal: a second open after the read, the verb reading again,
  the refusal skipped after the value, a case-sensitive refusal, the cell name dropped from the timeout, the helper's
  name changed.
- Release guard, repository rules, the build unit tests and the secret scans clean.

## Named limits

- `GetWithin` bounds only the calls that use it (T16); the landed cells keep `Expect.Within`.
- A quoted value, an empty value, a CR line end and a second line of the same name are covered by reading (the
  landed text moved), not by a new cell; a pipe whose writer never opens still blocks the run, as documented.
- Which of the bound's two branches fires at the guard has no planted fault.
- The holder's own handling of a throwing seam is unchanged; T16 pins today's behaviour and is meant to turn red when
  that handling changes.
- On Windows E12 returns at once: the one read is tested by pipe on Unix only, and by the landed file cells everywhere.

Nothing is deployed, released or sent; no device, tenant or host was used.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
