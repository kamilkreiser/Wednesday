---
date: 2026-12-01
type: reference
source: Kam's card secuura-acs-email-who-creates-1130 = b ("Give an agent a scoped login"), live board 06:35:24
status: live
---

# Azure email for Kintsugi: a scoped login for an agent (Kam's steps, about 5 minutes)

**What you do:** sign in to the Secuura Azure account, register one provider, make one empty
resource group and one login that can touch ONLY that group. The login's password goes straight
into a file in the Secuura project's own credentials folder. It never appears on screen or in mail.

**What an agent then does (a Secuura deploy seat, Kintsugi first):** signs in with that login,
creates the Communication Services resource and the Email resource with Azure's own sending
domain inside that one group, connects them, and puts the two settings Kintsugi's sign-in code
reads (`ACS_CONNECTION_STRING`, `ACS_SENDER_ADDRESS`) on Kintsugi. The cost is about 3 to 26 cents a month.
Sign-in ships after that (your card on the org-less admins = a).

All commands go in a Terminal on this Mac. Tenant and subscription are the Secuura Founders Hub
ones from `!CODING/Secuura/CLAUDE.md`.

**Revised 2026-12-01, after Kam's 09:14 paste:** the first version put the path in DOUBLE quotes; zsh reads the `!`
in `!CODING` as a history reference ("event not found"), so the export failed and later commands
used the Mac's global Azure sign-in, which points at the DEAD old tenant `4012a4e8-…`. **If Azure
ever suggests `az login --tenant "4012a4e8-…"`, do NOT run it** (decommissioned 2026-06-25). Every
path below is now in SINGLE quotes, where zsh leaves `!` alone. Do every step in the SAME
Terminal window as step 1a.

## 1a. Point Azure at Secuura's own sign-in folder (paste this line alone)

```bash
export AZURE_CONFIG_DIR='/Volumes/DevMASTER/!CODING/Secuura/Blockchain/4_Credentials/.azure'; printenv AZURE_CONFIG_DIR
```
It must print the path ending in `4_Credentials/.azure`. If it prints NOTHING, the word `export` was lost and `az` will use the Mac's global sign-in: stop and paste the line again. (`printenv` shows only exported variables; `echo` would print the path either way, which is how the 1 Dec run went through the global folder unnoticed.)

## 1b. Sign in to the Secuura account

```bash
az login --tenant efc17e5f-7637-4118-b92c-c5236d591cad
```
A browser opens; sign in as your Secuura login (`kam@philipcuffyahooco.onmicrosoft.com`). Then:

```bash
az account set --subscription a0ee7d32-2e4a-47a0-9a49-9c001817a545
az account show --query "{tenant:tenantId, sub:id, user:user.name}" -o table
```
**Check the table shows tenant `efc17e5f-…` and subscription `a0ee7d32-…` before going on.**
Anything else (above all `4012a4e8-…`): stop and tell me.

## 2. Register the email provider (subscription-wide, so only you can do it)

```bash
az provider register --namespace Microsoft.Communication
az provider show --namespace Microsoft.Communication --query registrationState -o tsv
```
Repeat the second line until it prints `Registered` (usually a minute or two).

## 3. Make the empty group

```bash
az group create --name secuura-mail-rg --location southeastasia
```
(southeastasia is where Kintsugi's box is. A group's location is only where its own record lives.)

## 4. Make the login, scoped to that group only, with its password written to a file

```bash
umask 077
az ad sp create-for-rbac \
  --name secuura-mail-claude-deploy \
  --role Contributor \
  --scopes /subscriptions/a0ee7d32-2e4a-47a0-9a49-9c001817a545/resourceGroups/secuura-mail-rg \
  > '/Volumes/DevMASTER/!CODING/Secuura/Blockchain/4_Credentials/secuura-mail-sp.json'
ls -l '/Volumes/DevMASTER/!CODING/Secuura/Blockchain/4_Credentials/secuura-mail-sp.json'
```
The `ls` line should show `-rw-------` and a size above zero. Nothing secret is printed; a
yellow warning about credentials is normal.

**If step 4 says `AuthorizationFailed` or `Insufficient privileges`:** your login cannot give
roles or register apps in this tenant. Stop there and tell me on the board; nothing half-made matters.

## 5. Tell me on the board

Write "mail login done" on the board. I then commission the deploy seat. Its first act is to
prove the boundary: the login must be REFUSED outside `secuura-mail-rg`. That refusal is the
proof it is scoped, and the seat never works around it.

## What this does NOT give

- Nothing outside `secuura-mail-rg`: not the demo group `secuura-demo-rg`, not the box, not billing.
- No custom domain on secuura.net (that would need DNS changes at the registrar; the Azure-managed
  domain you chose needs none). Azure's limits on that domain: 5 mails a minute, 10 an hour, no
  increase (D 94th's reading of Microsoft's service-limits page).
- Remove it later with `az ad sp delete --id <appId from the file>` and `az group delete -n secuura-mail-rg`.
