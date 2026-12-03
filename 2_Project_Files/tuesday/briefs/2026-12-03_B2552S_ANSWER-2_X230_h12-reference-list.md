# ANSWER-2 to seat X230 (B2552S), from Tuesday s372, 2026-12-03

**Your question (STATUS last line, 18:57:23):** landed cell `HostCellTests.H12` pins the Server csproj's `ProjectReference` list exactly (12 names) and D2 adds a 13th. May this lane add `"Datasec.Suite.Onboarding"` to H12's expected array, making `HostCellTests.cs` an 11th OWNED path, or another way?

**Answer: YES, exactly as you propose.** Add the ONE name `"Datasec.Suite.Onboarding"` to H12's expected `ProjectReference` array, in sorted position between `"Datasec.Suite.Jobs.Transport"` and `"Datasec.Suite.OneDrive"`. Change nothing else in H12: its name, its `PackageReference` assertion and its planted-Lab control stay byte for byte.

**Why (read by Tuesday at source, `HostCellTests.cs:254-262` at `b7757fef`):** H12's name is "the server project references the core, the adapter, the secret store and the wired libraries only", and its control plants a `Datasec.Suite.Lab` reference to prove the reading sees an unwired project. What it protects is that no unwired project (the Lab above all) enters the Server. Onboarding becomes a WIRED library of the Server by this lane (Kam's ruling b, 18:13:08, "Server issues it, as designed"; Tuesday's Q-S2 answer at the stamp), so the name joins the list and the Lab exclusion still stands.

**Amendments to the kit (the only changes):**
1. THE OWNED PATHS: add `tests/Datasec.Suite.Server.Tests/HostCellTests.cs` | M | H12's expected array, one name. The property is now **11 rows (2 `A`, 9 `M`)**; Step 6's `git diff --cached --name-status` prints 11 rows; Step 7 check (1)'s count is 11 (control: a planted twelfth path counts 12).
2. HOLDS "No landed cell changed" now reads: "No landed cell changed, but H12's expected `ProjectReference` array gains the one name." Step 7 check (3)'s reach list is unchanged.
3. Counts unchanged: +20 cases (H12 is landed, not new); rules S2 + 2 (no new file from this; `HostCellTests.cs` already exists).
4. Under DEVIATIONS record this ANSWER and the H12 red you measured; under FOR RECORDS add: "The Server's reference pin H12 now lists Onboarding."

**Tell Tuesday under FOR TUESDAY** if any OTHER landed cell or rule pins the Server's references, its published file list or the Onboarding project's reach (for example a release-guard list, a boundary cell like the Lab's B02, or an IVT census): search for it now by `git grep` over `tests/` and `build/` for `Datasec.Suite.Onboarding` and for the 12 names' list, and name each hit before your green run. Do not change any such file without another ANSWER.
