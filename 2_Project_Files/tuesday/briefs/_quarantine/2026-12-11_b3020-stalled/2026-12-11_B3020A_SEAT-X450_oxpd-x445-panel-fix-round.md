From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X450 (kit B3020A): fix round on X445's `2221894a73c5c094c7e3e02daedf55a828d3f1ce`** (Tuesday's ruling after G1 round 1 GO/GO, not the product owner's). ONE new commit on the same branch. **Two README sentences, one premise cell, one doc sentence; no product code change.**

## WHY (MEASURED by drafter B3020 at 2221894a)
`HR` = `src/Datasec.Suite.Panel/Hub/README.md`, `SPR` = `src/Datasec.Suite.Panel/Apps/SharePoint/README.md`, `PBT` = `tests/Datasec.Suite.Panel.Tests/PlaybookStyleTests.cs`; READ ONLY `PS` = `src/Datasec.Suite.Panel/PanelStyle.cs`, `SH` = `src/Datasec.Suite.Panel/PanelShell.cs`, `PLR` = `src/Datasec.Suite.Server/Oxpd1/PhoneLinkRoutes.cs`.
- **A m1.** `HR:53-54` say the host serves `PhoneLinkPage` at `PathPrefix` and the link. `PLR:167` draws `RenderNumber` inside `CallbackAsync` (`PLR:140`; `RenderNotFinished` `PLR:172`), reached from `PanelSignIn.cs:346` on `Oxpd1SignInRoutes.CallbackPath` (`ServerHost.cs:205`).
- **A m2.** `SPR:44-46` end the exception with `(CommonPaths)`. The shell's links are `PanelPaths.Apps` (`SH:64,116`), `PanelPaths.SignOut` (`SH:82,102`), each app's `LauncherPage.Target` (`SH:78`); stylesheet `SH:112`, script `SH:124`.
- **B m1+m2.** PB11's reader (`PBT:551-620`) reads names `width height margin padding top bottom display` under `.p-x S` or `S` only. `PS` holds no `@media` and no `!important` today.

## RULES (CLOSED; any other edit, or an OLD count not 1: STOP)
1. **Cell PB12** by ONE program: CELLS (blank first line included) after `PBT:371`, the end of PB11. Helpers, unchanged: `Comment`, `Rules`.
```
CELLS
