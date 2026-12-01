STARTABLE: YES

# B2404 DRAFTER REPORT: kit X172 (OXPd_2, the onboarding binding's follow-up of gate B2392, F1 to F3)

Written 2026-12-02 at about 00:20 AEDT by the read-only drafter (Opus) for Tuesday s356.
- Kit: `2026-12-02_B2404_SEAT-X172_oxpd2-onboarding-followup-b2392.md`, 297 lines.
- Sidecar `.measured`: 108 claims. `stamp_check.py <kit>` exits 0 with `108 claims, 108 measured, 0 not measured`.
- Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s356/d2404/`.

## BLUF
- **The lane is test-only: two landed test files are replaced whole, and no product byte or caller changes.** That is why it is STARTABLE: YES. Every path it changes is under `tests/Datasec.Suite.Onboarding.Tests/`, so it overlaps neither X170 nor X171.
- **F1.** Six new cells, QB14 to QB19. Each is a `[Theory]` with one refused row and one control row that differs only in the refused part:
  - the attribute on the agent result;
  - text in the agent result;
  - an `id` nested below its record;
  - an `id` that holds a child element;
  - the CA store at 64 and 65 entries;
  - the button listing at 64 and 65 entries.
  
  Each cell has its own frozen mutant (`Oxpd1OnboardingDevice.cs`, edited and undone; never committed).
- **F2.**
  - The stub now keeps the `authenticationAgentRecord` that the register carried and lists it back whole. HP's schema gives the listing's records and the register's record the same type: `authentication.xsd:157` and `:260`.
  - Seeded records stay id-only.
  - New QB20 registers through the writer, then reads the agent listing back as answered.
  - Its mutant `mAgentIdOnlyRecord` refuses any record with more than one child.
- **F3.**
  - The stub now answers the CA store as base64 of PEM text, quoting HP's committed description at `certificatemanagement.wsdl:64` and `:89`. DER is still available under `ExportAsDer`, the landed adapter stub's name.
  - QB01 gains a `cader` row, and it now asserts the form the stub actually sent, from a new `Answers` record of the stub.
  - Census: QB01 `ca`, QB07 and QB11 are the cells that read a non-empty CA store; each now reads PEM.
  - Mutant `mStubAlwaysDer` turns QB01 red.
- **There are 14 new cases** (13 rows and 1 fact) **and 8 mutants.** Predicted hosted head: total 3924 on both legs (BASE e83e3bdd 3910 + 14). Rules 969, guards 40 and 41, unit and floor 121: all unchanged.

## FACTS RE-MEASURED (instrument and control)
- **The origin:**
  - main = `e83e3bdd4432a111e75896474a7f0b6122b4bf05` (`gh api -X GET commits/main`, 23:58:18).
  - 0 open pull requests; `matching-refs/heads/b2404` holds 0 refs.
  - Pull request 108 merged as `27dc6b2d`, and its files list holds 9 paths.
  - `compare/27dc6b2d...e83e3bdd`: 43 files, 0 of them Onboarding. So seat X164's local `Total: 81` for Onboarding.Tests still applies (RELAYED).
- **Pointers.** `tools/facts.py` over the tarball of e83e3bdd printed 24 literals with `MISSING 0` (file `facts.out`).
- **Blobs.** The tree's blob ids equal `git hash-object` of the tarball files:
  - `OnboardingBindingTests.cs` `674be6ca`
  - `OnboardingStubDevice.cs` `b8e3986a`
  - `Oxpd1OnboardingDevice.cs` `c9d13323`
- **Partition.** `tools/partition.py` over the 969-blob tree printed overlaps 0 with X170 (31 blobs) and 0 with X171 (47 blobs). Planted controls counted 1 each.
- **Cell census** (indented pattern; column-1 count 0):
  - BASE: Fact 25, Theory 12, InlineData 56.
  - Head: Fact 26, Theory 18, InlineData 69.
- **F3 census.** `tools/census_ca.py`; the stub is named by 2 files only.
- **Lane tool on a scratch rig.** It holds BASE's three blobs.
  - Runs: dry-run, apply, `CHECK x172: PASS (2 files)`, and diff stat `2 files changed, 250 insertions(+), 19 deletions(-)`.
  - Controls fired: `FAIL 2` before the apply, `REFUSED 3` on a second apply, and `FAIL 2` for check-range BASE..BASE.
- **Mutants.** `mutants_c3.py --list` printed `LIST: 8 mutants, 2 suites, 88 cells`. Each of the 8 rows was applied and undone on real input with `equal True`. A repeated apply was refused.
- **Words.** `words.py`: `WORDS: clean (3 files)` over the two frozen files and the message; `--control` 13 of 13. The B-number and seat-id scan, underscore-aware, gave 0 and 0 (control 2).
- **The machine:** load1 2.07 at 00:09, `heavy-slots` `2\n`, 753 GiB free. dotnet is `10.0.404`.

## D-DECISIONS (Tuesday's defaults, D1 to D6 in the kit)
- **D1:** one cell per refusal, not more QB02 rows. The mutant tool labels reds by cell, so a red then names exactly one refusal.
- **D2:** each control row differs from its refused row only in the refused part.
- **D3:** a registered agent record is echoed whole; a seeded one stays id-only.
- **D4:** PEM by default, with DER under `ExportAsDer`; the stub records its answers.
- **D5:** the CDATA half of the text refusal gets no cell (see Q-A below).
- **D6:** the files are frozen whole and applied by `x172_lane.py`, which is X169's `p24_lane.py` with only its docstring usage lines and MANIFEST changed (shown by `diff`). The mutants are frozen in `mutants_x172.json`.

## Q-QUESTIONS FOR TUESDAY (each with a default)
- **Q1:** Opus, one G2 gate, round 1 of 2 (default).
- **Q2:** QB14 to QB19 as separate cells (default), or rows in QB02 as the gate's HOW suggested.
- **Q3:** echo only registered agent records whole (default).
- **Q4:** PEM default with a DER switch (default).
- **Q5:** red rule: any red in Onboarding.Tests is a STOP, and a Server.Tests CELL-WATCH hang is RECORDED (default).
- **Q6:** names and window: READY at Step 0 + 210, push by Step 0 + 180 (default).
- **Q-A (new, a finding of this drafter, for Tuesday's records or a later lane):**
  - The binding's CDATA clause (`Oxpd1OnboardingDevice.cs:144`) cannot be reached through `Oxpd1Client`. The client masks every answer, and the mask joins CDATA into one plain `XText` (`Oxpd1Soap.cs:387`, `:402`).
  - So a white-space-only CDATA section on the wire is read as white space and accepted (DERIVED). This fails closed for every non-white-space CDATA.
  - Default: record it as an owed note; no change in this lane.

## UNMEASURED / NOT RUN
- **No build or test was run, so the C# compile is unverified.** The constructs used are copied from forms the landed files already compile:
  - collection-expression lambdas;
  - `case "a" or "b"`;
  - `PemEncoding.WriteString` (the landed adapter stub uses it);
  - the `"..."u8` literal passed to `Convert.ToBase64String`.
  
  If it does not compile, the seat stops with `STOPPED: NEEDS TUESDAY <compiler line>`.
- **The mutant run's real reds are PREDICTED.**
  - `mAgentIdOnlyRecord` may also turn QB07, QB11 and QB16 red. That is allowed by the tool's rule.
  - The `mutants_c3.py` run path is RELAYED from X164's lane, which printed 8 of 8 MATCH.
- **That QB15's `whitespace` row reaches the binding as a text node is UNMEASURED.** The client's `XDocument.Load` may drop white space. The row passes either way: it is a control.
- **Hosted numbers are PREDICTED** as BASE + 14.
- `hosted3.py`, `clone.py` and `run_step.py` were not run by me; they are byte-equal to kit X169's.

## CHAIN INPUTS
| Step | Inputs | From |
|---|---|---|
| 0 | kit, Stamp S1 to S8 | Tuesday |
| 1 | `<src>`: clone, hosted3, run_step, words, mutants_c3, x172_lane, `files/x172`, `mutants_x172.json`, `message.txt`; plus `heavy.py` (S8), the origin, and S2's blobs and numbers | drafter scratch; Tuesday; GitHub |
| 2 | files at BASE, B2392 VERDICT | Step 1 clone; briefs |
| 3 | restored and built clone, x172_lane.py | Step 1 |
| 4 | green tree, mutants_c3.py and its rows, empty `<lane>/keep` | Steps 3, 1 |
| 5 | green tree with all mutants undone | Step 4 |
| 6 | staged tree, words.py, message | Steps 5, 1 |
| 7 | commit, origin/main, hosted3.py | Steps 6, 1 |

## WHAT TUESDAY DECIDES AT THE STAMP
- **Place `<src>/heavy.py`** (runner v3 `df9add82...`) and fill S8. The drafter did NOT copy heavy.py.
- **S2:**
  - re-read main;
  - if it moved off e83e3bdd, re-check the three blobs (a different owned blob means the frozen files are re-cut);
  - re-print the hosted numbers.
- **S3:** X170 and X171 are allowed beside this seat. No `Datasec` tmux pane was live at 00:08.
- **S4:** answer Q1 to Q6, and Q-A for the records.
- Spot-measure at least five sidecar lines, and re-run `stamp_check.py`.

## OUTSIDE-THE-FENCES DISCLOSURE
- I made one scratch git repo (`d2404/rig`) with a repo-LOCAL identity (`drafter rig`, `rig@invalid.example`). It has no remote and is not a project repo.
- One hook refusal occurred. A `git -C "$G" init` with a variable path was refused as outside TUESDAY. I re-ran it with the literal scratch path, which is inside TUESDAY.
- I downloaded the tarball of e83e3bdd and read the tree, compare and pull request 108 with `gh api -X GET` under the project `GH_CONFIG_DIR`.
- Read-only reads in the project:
  - `.tools/` listing;
  - `.tools/b2388-x164/gate/mutants_x164.json`;
  - seat X164's STATUS (grep);
  - `CLARIFICATIONS.md` (grep, line 1088);
  - `CLAUDE.md` lines 7 and 82.
- I read the sibling commissions B2402 and B2403 for the partition, and ran `tmux list-panes` for pane names only.
- No dotnet, build, test or lock was run or taken. Nothing was written to the OXPd project. Nothing was read from `Source_Documents/`, `3_Access_Keys/` or `4_Credentials/` (beyond `GH_CONFIG_DIR`). No mail was sent and nothing was published.
