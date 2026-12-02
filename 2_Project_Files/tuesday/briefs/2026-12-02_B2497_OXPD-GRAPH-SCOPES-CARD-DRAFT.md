# DRAFT card (B2497, Tuesday s365, 2026-12-02): Microsoft 365 permissions for the OXPd SharePoint, Teams and Mail pages

Drafter's draft only: nothing posted, nothing added to the queue. The JSON form for `decision_queue.sh add --json` is at
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s365/d2497/card.json`. Code read at `datasecau/OXPd_2` main
`068c15e87e9a376eaae860899b9b2bfa846cebe4` (GET only, copies under `.../d2497/main/`); project records read in place.

---

## THE CARD (what Kam reads)

**id:** `datasec-oxpd-graph-scopes-sharepoint-teams-mail-1202`
**client_project:** `Datasec/OXPd`
**title:** OXPd: approve the extra Microsoft 365 permissions the SharePoint, Teams and Mail pages need

**BLUF.** Today the printer app asks each company's Microsoft 365 for two permissions only: read the user's profile,
and read and write the user's own OneDrive. The SharePoint, Teams and Mail pages need seven more (table below). Every
company that installs the product has to grant them. They are the same permissions the current HP suite already asks
customers to grant for these three apps, and the list below is cut to what our code calls. What waits on your answer:
switching those three pages on in a real sign-in and testing them in the test tenant before Christmas. If you do not
tap: the permission list stays as it is, the three pages are still built and tested against our fake Microsoft
service, they stay switched off on real printers, and I ask again before the live test.

**Options**
- **(a) Approve the narrowest set as listed.** The app asks for the seven permissions below, and only for the apps a
  company switches on.
- **(b) SharePoint and Teams now, Mail later.** Five permissions now; the two mail ones wait, so the Mail page stays
  off in the first working copy.
- **(c) I want a different set** (write it in your note).
- **(d) Hold all three until after the first working copy.** No new permissions; the first working copy has OneDrive
  only among the Microsoft 365 apps.

**Recommended: (a).** The working copy by Christmas needs these three pages to work against a real tenant. Each
permission is one our code actually calls; one the old design listed for Mail (reading your contacts for
auto-complete) is left out because nothing calls it yet. Customers already grant this set to the HP suite today.

**Default if no tap:** the sign-in keeps asking only the two it asks today. The three pages are built and tested
against the fake Microsoft service and stay switched off on real printers; nothing a company must grant changes;
I ask again before the live test in the test tenant.

| App | Permission | Why (plain) | Admin consent needed |
|---|---|---|---|
| SharePoint | Sites.ReadWrite.All | Find sites, list libraries and folders, save the scan into a library and fill in its columns | unmeasured |
| Teams | Team.ReadBasic.All | List the teams the user is in | unmeasured |
| Teams | Channel.ReadBasic.All | List a team's channels | unmeasured |
| Teams | Files.ReadWrite.All | Save the scan into the channel's Files folder | unmeasured |
| Teams | ChannelMessage.Send | Post the "here is the scan" message in the channel (the page says it does) | unmeasured |
| Mail | Mail.ReadWrite | Read the inbox and a message; make a draft and delete it if sending fails | unmeasured |
| Mail | Mail.Send | Send the draft | unmeasured |

"Unmeasured": no project record says whether any of these needs an administrator. The current HP guide has the
administrator grant all of them for the company anyway. From general knowledge (not checked): Microsoft lets a user
grant each of these for themselves unless the company has switched that off, which many companies do.

**The test tenant is a separate step.** Approving here changes what the app asks for. It grants nothing. Someone who
is an administrator of datasec-rd.com still has to grant the permissions to the test app registration. Earlier test
pieces were set up by an agent under your sign-in, so that would be you, or an agent under your sign-in if you say so
on that card. No project record says what the test registration holds today beyond the first permission.

---

## PROVENANCE (every claim with its source)

### 1. What the sign-in asks today
- `src/Datasec.Suite.Server/Composition/LibraryWiring.cs:154` (main): `ExtraScopes = ["User.Read", "Files.ReadWrite"],`.
  Doc comment `:119-120`: User.Read for the one Graph read of the user, Files.ReadWrite for the panel's OneDrive;
  "the scopes Graph's calls need are general knowledge, UNMEASURED here".
- Base scopes always added: `src/Datasec.Suite.Identity.Entra/EntraOptions.cs:15` (`openid profile offline_access`),
  joined with `ExtraScopes` at `:83`.
- Same at `src/Datasec.Suite.Server/README.md:316-318`. CLARIFICATIONS C-171 (`CLARIFICATIONS.md:2284`): the registration
  must allow `Files.ReadWrite` before any real sign-in. BACKLOG `:1873`: whether `Files.ReadWrite` is the narrowest scope
  that works is unmeasured (a tenant test is described there and was not taken).

### 2. The scopes each source names (the sources disagree)
| Source | SharePoint | Teams | Mail |
|---|---|---|---|
| Design 02 §7.2 (`02_architecture.md:790-792`) | OneDrive/SharePoint row: `Files.ReadWrite.All`, `Sites.ReadWrite.All`, `User.Read`; `Mail.Send` only when Send-to-e-mail (F38) is on | `Team.ReadBasic.All`, `Channel.ReadBasic.All`, `Files.ReadWrite.All`, `ChannelMessage.Send` | `Mail.ReadWrite`, `Mail.Send`, `People.Read` |
| Design 02 per-app text | `:551`: `Files.ReadWrite.All`, `Sites.ReadWrite.All` | `:556`: same four as §7.2 | `:546`: same three as §7.2 |
| Shipped HP guide as relayed in CLARIFICATIONS C-82 (`CLARIFICATIONS.md:1024`, HOSTED p18) | SharePoint & OneDrive: `Sites.ReadWrite.All`, `User.Read` | `ChannelMessage.Send`, `Channel.ReadBasic.All`, `Sites.ReadWrite.All`, `User.Read`, `Files.ReadWrite.All` (and `Team.ReadBasic.All` is in the 13 on p17) | `Mail.ReadWrite`, `Mail.Send`, `People.Read`, `User.Read` |
| Analysis A6 (`A6_product-behaviour-spec-from-docs.md:353-364`) | `Sites.ReadWrite.All` (SharePoint, OneDrive, Teams) | `Files.ReadWrite.All` "Teams (listed there only)", `ChannelMessage.Send`, `Channel.ReadBasic.All`, `Team.ReadBasic.All` | `Mail.ReadWrite`, `Mail.Send`, `People.Read` |
| Analysis A2 (`A2_mailflow-teams-source.md:169`, `:320`, `:404`) | not covered | the four; `Files.ReadWrite.All` for calls 3-14, 16 "channel files live in the team's SharePoint site" | `Mail.ReadWrite`, `Mail.Send`, `People.Read` (+ a Files scope only if the OneDrive conversion is kept) |
| Module READMEs at main | `src/Datasec.Suite.SharePoint/README.md`: names **no** scope. Kit X201 took `Sites.ReadWrite.All` from `CLARIFICATIONS.md:1024` | `src/Datasec.Suite.Teams/README.md:22-24`: the three Microsoft pages name `Team.ReadBasic.All`, `Channel.ReadBasic.All`, `Files.Read.All` as least privileged; the design's set is the four. `:35` upload: `Files.ReadWrite.All`; `:51` message: `ChannelMessage.Send` | `src/Datasec.Suite.Mailflow/README.md:20-21` (`Mail.ReadWrite`; `Mail.Send` and `People.Read` for later slices); `:34` "which of them each call needs is UNMEASURED" |
| Kit X201 (`2026-12-02_B2494_SEAT-X201_oxpd2-l11-host-routes.md:47-49`, `:246`) | `Sites.ReadWrite.All` | the four | `Mail.ReadWrite`, `Mail.Send` (no `People.Read`) |

Disagreements, recorded as found and not reconciled:
- **D1 SharePoint, `Files.ReadWrite.All`:** design §7.2 and `:551` add it; the HP guide (C-82) and A6 give SharePoint
  `Sites.ReadWrite.All` and `User.Read` only, and A6 says `Files.ReadWrite.All` is listed for Teams only.
- **D2 Teams, `Sites.ReadWrite.All`:** the HP guide per app (C-82, p18) and A6:354 list it for Teams. Design §7.2,
  A2 and the Teams README do not.
- **D3 Teams, `Files.Read.All` against `Files.ReadWrite.All`:** Teams README `:22-23`: the read pages name
  `Files.Read.All` as least privileged. The upload needs write (`:35`, A2:320).
- **D4 Mail, `People.Read`:** the design, the HP guide, A6 and A2 all list it. The kit leaves it out. No built call
  uses it: `people` appears 0 times in Mailflow `.cs` files and only in `README.md:9`, `:20` as later slices.
  Positive control: `Mail` 42 hits in `MailComposer.cs`.
- **D5 OneDrive `Files.ReadWrite` (today's code) is not in the shipped 13.** C-82 lists `Files.ReadWrite.All` but not
  `Files.ReadWrite`. So a customer that reuses its HP registration (C-25, below) has not granted the scope the
  sign-in asks today. This is outside this card's three apps but it is the same consent question. Flagged, not
  folded in.
- **D6 fixed list against per-app list:** design `02_architecture.md:795` says the server requests only the union
  of the **enabled** apps, and a tenant that consented to a subset must not be asked for the full union. A6:364
  (`HD:492-494`) says only installed apps' permissions need to be granted. The code asks for one fixed list
  (`LibraryWiring.cs:154`), with no per-app selection. Option (a) as worded ("only for the apps a company switches
  on") needs that selection built. Without it, every tenant is asked for all seven.
- **D7 `Mail.Send` placement:** design §7.2 and design 99 / F38 also put `Mail.Send` on OneDrive/SharePoint for
  Send-to-e-mail. Not needed by the three pages here.

### 3. Narrowest set the code calls (call sites at main)
**SharePoint** (`src/Datasec.Suite.SharePoint/`):
- `SharePointBrowser.cs:90` `GET sites?search=`
- `:115` `GET sites/{s}/drives`
- `:146` `GET sites/{s}/lists`
- `:202` `GET sites/{s}/lists/{l}/columns`
- `:250` `GET sites/{s}/drives/{d}/.../children`
- `SharePointFiles.cs:136` `GET` item by path (the find)
- `:255` `POST ...:/createUploadSession`
- `:345` `PATCH sites/{s}/lists/{l}/items/{key}/fields`

Writes into a site's library and list items, so a read scope is not enough.
- Narrowest named in project sources: `Sites.ReadWrite.All`. Design `:792` says the fit was stated in A8 "from general
  knowledge of Graph and was not checked against Microsoft's documentation".
- `Sites.Selected`: **no project source names it.** From general knowledge, unverified: it needs an administrator to
  grant each site one by one, and the site search (`:90`) would show only the sites granted. That does not fit "find
  any site" browsing. Not offered as an option; Kam can name it under (c).

**Teams** (`src/Datasec.Suite.Teams/`):
- `TeamsBrowser.cs:54` `GET me/joinedTeams` (Team.ReadBasic.All)
- `:71` `GET teams/{t}/channels` (Channel.ReadBasic.All)
- `:94` `GET .../filesFolder` (Files.Read.All per README `:22`)
- `TeamsFiles.cs:109` `POST drives/{d}/items/{f}:/{name}:/createUploadSession` (write into the team's SharePoint drive:
  `Files.ReadWrite.All` per README `:35` and A2:320)
- `TeamsMessages.cs:106` `GET drives/{d}/items/{id}`
- `:110` `POST teams/{t}/channels/{c}/messages` (`ChannelMessage.Send` per README `:51`)

**`ChannelMessage.Send` is needed for the scan-to-channel flow as built:** the panel's scan page carries "the line that
a message with the scan is posted in the channel" (`src/Datasec.Suite.Panel/Apps/Teams/README.md:17-19`). "whether
the user may choose not to post one is not built" (`:47`). The flow ends in `TeamsMessages.PostFileAsync`
(`TeamsMessages.cs:68`, `:110`; panel README `:31-32`).

`Files.Read.All` covers the browse but not the upload, so `Files.ReadWrite.All` stays. Whether `Sites.ReadWrite.All`
alone would cover the channel upload (D2) is general knowledge, unverified, and was not assumed.

Narrowest: `Team.ReadBasic.All`, `Channel.ReadBasic.All`, `Files.ReadWrite.All`, `ChannelMessage.Send`.

**Mail** (`src/Datasec.Suite.Mailflow/`):
- `MailReader.cs:84` `GET me/mailFolders/{f}/messages`
- `:116` `GET me/messages/{id}`
- `MailComposer.cs:52` `POST me/messages` (draft)
- `:65` / `:277` `POST me/messages/{id}/send`
- `:284` / `:305` `DELETE me/messages/{id}`
- `:125` `GET me/messages/{id}?$select=isDraft`

Making and deleting a draft is a write to the mailbox. Sending is a send. So the narrowest set is `Mail.ReadWrite` +
`Mail.Send`. Which call needs which is "UNMEASURED" (README `:34`). That `Mail.Read` cannot make a draft is general
knowledge, unverified. `People.Read`: no call (D4).

**OneDrive (unchanged by this card):**
- `MyDriveBrowser.cs:60`, `:77`
- `MyDriveFiles.cs:133`, `:171`

All under `me/drive`, asked today as `Files.ReadWrite`.

### 4. Admin consent: what the project says
- No project source says, scope by scope, which needs admin consent. The search covered `1_Project_Definition/**`
  (`.md`), `2_Project_Files/src/**` README, `CLAUDE.md`, `BACKLOG.md` and `SETUP_RUNBOOK.md`, with
  `Source_Documents`, `3_Access_Keys` and `4_Credentials` excluded: 22 hits for admin-consent wording, kept at
  `.../d2497/admin_hits.txt`.
- What the sources do say: the shipped product's deployment has the administrator add the delegated permissions and
  "grant admin consent" (A6 `:291`, `HD:563-601`; D2 `:102` "13 delegated Microsoft Graph permissions and admin
  consent | always (only those of the installed apps)", `:211`).
- The server's first run gives an "Entra admin consent link for the registration" (design `:846`). The new
  registration (Option B) needs "admin consent" (design `:775`).
- A1 `:528`: "Assumed: admin consent on the registration makes the token carry the full delegated set; to be confirmed
  in the app lanes."
- The table's "unmeasured" is therefore the project's honest state. The general-knowledge line in the card (each is
  user-consentable unless the tenant blocks it) is marked unverified.

### 5. The test tenant (datasec-rd.com): what it has consented to
- C-97 (`CLARIFICATIONS.md:1358`): Kam's taps have agents create a Teams team, a SharePoint site and sample mail "through
  Microsoft Graph and after his admin consent", by 2026-12-10. That is content, not the app's permissions.
- C-100 (`CLARIFICATIONS.md:1466`): agents made the test user, "the app registration, the card attribute set, its two
  roles and the admin consent". That is the coordinator's record, relayed, not Kam's word, and it does not list the
  permissions consented.
- BACKLOG `:1714`: what was owed to the registration (relayed) was "the permission User.Read".
- C-171 (`CLARIFICATIONS.md:2284`): `Files.ReadWrite` must be allowed before a real sign-in.
- **What the test registration holds today: UNMEASURED.** No record lists it beyond `User.Read` being owed. No tenant
  was read: the commission forbids it.
- Who did the earlier consent: an agent (C-100, relayed). C-97's content step is "after his admin consent". Hence the
  card's "you, or an agent under your sign-in if you say so".

### 6. Earlier cards and rulings
- `decision_queue.sh list all` (read verb only; 1861 lines, 137 mention oxpd; kept at `.../d2497/dq_all.txt`): **no
  card on Graph scopes, permissions or consent.**
  - The three oxpd cards matching scope/permission/consent words are about release scope or working-copy scope:
    `datasec-oxpd-q15-release-one-scope-1118`, `datasec-oxpd-after-kickoff-lanes-1124`,
    `datasec-oxpd-working-copy-scope-1127`.
  - Bearing on this card: `datasec-oxpd-q06-reuse-entra-registration-1118` => a, "Reuse the existing one" (CLARIFICATIONS
    C-25, `:152`). Design 7.1 Option A (`02_architecture.md:771-781`, recommendation ruled C-25). A customer reuses
    its "HP Authentication Manager" registration, which per C-82 already holds the 13 delegated permissions for the
    apps it installed. So for such a customer the seven in this card are already granted, if it installed those
    apps. This is relayed from the HP guide, not measured on any customer tenant (C-82: "What a real customer tenant
    has consented to is still unmeasured").
  - Tenant cards `datasec-oxpd-tenant-pieces-k2-1127` and `datasec-oxpd-tenant-content-d3-1127` (C-97/C-100) set up
    the test tenant. They rule nothing on scopes.
- No CLARIFICATIONS entry rules on a scope set. C-82 records documentation, and C-171 is a landing note.

### 7. Unmeasured / not done by this draft
- Whether any scope needs admin consent (project), and what datasec-rd.com's test registration holds.
- Whether each call works with the scope named: none of it has been called against Microsoft Graph (SharePoint README
  `:8-10`, Teams README `:35-36`, `:51-52`, Mailflow README `:16-18`, `:29-32`).
- `Sites.Selected` and "`Sites.ReadWrite.All` covers the Teams upload": general knowledge only.
- The per-app scope selection the design asks for (D6) is not built, and its cost was not sized.
- The "by Christmas" deadline is taken from the commission (pickup top block, 2026-11-27). This drafter did not read
  that block.
