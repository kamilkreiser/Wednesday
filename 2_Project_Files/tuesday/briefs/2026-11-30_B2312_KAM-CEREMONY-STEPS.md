Subject: OXPd certificate ceremony, today Mon 30 Nov at <TIME> - your steps (about 45 minutes)

Hi Kam,

Today at <TIME> we make the pretend customer's certificate authority, so the M577 can trust the Azure test server (the first end-to-end printer test, about Thu 3 Dec). Your part is three things: you give yourself two short-lived permissions on the certificate vault oxpd2-ca-kv and take them away at the end; you type a passphrase for a locked disk image on this Mac; and you run every command that touches that vault. The agent on this Mac does the offline part and never gets any permission on the vault.

**Why two permissions, not one:** "Key Vault Certificates Officer" lets you create the issuing certificate, but it cannot sign with a key. Signing the server's certificate needs "Key Vault Crypto User" too. Both stay on until step 10 takes them off, so step 10 is never skipped. Aim to be through step 10 by one hour after <TIME>.

## Before you start (5 minutes, any time before <TIME>)
- Have a USB stick or other removable drive with you (for the second copy, step 11).
- Choose the passphrase: five or more random words, or a long one from your password manager. Store it in your password manager. **Never put it in chat, on the board or in an email.** If it is lost, the root is gone and we redo the authority (about an hour); nothing in Azure is harmed.
- Open **Terminal** on this Mac. Use this one window for every step. If it closes, open a new one and paste step 1 again.

How to read each step: paste each grey line on its own and press Return. "You should see" is what comes back. If what you see is different, do **"If something goes wrong"** at the bottom.

## Step 1. Set up the window (1 minute)
Paste these six lines, one at a time:

```
export AZURE_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.azure'
```
```
L='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/ca-ceremony-20261201'
```
```
X="$L/exchange"
```
```
IMG='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/3_Access_Keys/mock-ca-root/oxpd2-mock-ca-root.dmg'
```
```
KV=/subscriptions/a6b8fe11-d1b5-4293-8727-b34aba08a705/resourceGroups/oxpd2-ca-rg/providers/Microsoft.KeyVault/vaults/oxpd2-ca-kv
```
```
az account show --query "{tenant:tenantId, subscription:id}" -o tsv
```
**You should see:** `ec01829b-fdcb-4503-9834-eb2ffbd99169` and `a6b8fe11-d1b5-4293-8727-b34aba08a705` on one line.
**If it says "Please run 'az login'":** paste `az login --tenant ec01829b-fdcb-4503-9834-eb2ffbd99169`, sign in in the browser with your datasec-rd account, then paste the `az account show` line again.

Then:
```
ME=$(az ad signed-in-user show --query id -o tsv)
```
```
echo "$ME"
```
**You should see:** one long id starting `60270b08`.

## Step 2. Give yourself the two permissions (2 minutes)
```
az role assignment create --assignee-object-id "$ME" --assignee-principal-type User --role "Key Vault Certificates Officer" --scope "$KV" -o none
```
```
az role assignment create --assignee-object-id "$ME" --assignee-principal-type User --role "Key Vault Crypto User" --scope "$KV" -o none
```
```
az role assignment list --scope "$KV" --include-inherited --fill-principal-name false --query "[].[roleDefinitionName, principalType]" -o tsv | tee "$X/roles-during.txt"
```
**You should see:** three lines, in any order: `Owner  User`, `Key Vault Certificates Officer  User`, `Key Vault Crypto User  User`. Nothing that says `ServicePrincipal`.

## Step 3. Create the locked disk image (1 minute; passphrase, first time)
```
hdiutil create -size 64m -fs APFS -volname OXPD2-MOCK-CA -encryption AES-256 -stdinpass "$IMG"
```
It waits for the passphrase. **Type it and press Return. Nothing shows while you type; that is normal.** If it asks a second time, type the same passphrase again.
**You should see:** a line starting `created:` and ending `oxpd2-mock-ca-root.dmg`. A WARNING that the command "is deprecated" may follow on the same line; that is normal, go on.

## Step 4. Open it (1 minute; passphrase, second time)
```
hdiutil attach -stdinpass "$IMG"
```
Type the same passphrase and press Return.
**You should see:** a few lines, the last ending `/Volumes/OXPD2-MOCK-CA`. A WARNING that something "is deprecated" may appear; that is normal, go on. This also proves you typed the passphrase the same both times.
**If it says the passphrase is wrong:** it was mistyped in step 3. Do not guess. Paste
```
touch "$X/passphrase-refused"
```
then paste
```
until grep -q -E 'set aside|STOPPED' "$X/NEXT.txt"; do sleep 5; done; cat "$X/NEXT.txt"
```
You should see `Agent: the old image is set aside. Do step 3 again.` Then do step 3 and step 4 again. You keep the permissions; step 10 still ends the hour. If nothing appears within 5 minutes, press Control and C together and go to "If something goes wrong". If step 4 refuses a second time, go to "If something goes wrong".

The agent now makes the root inside the image (about 2 minutes). You do not wait for it: go on to step 5.

## Step 5. Create the issuing certificate inside the vault (1 minute)
```
az keyvault certificate create --vault-name oxpd2-ca-kv --name oxpd2-mock-issuing-ca-1 --policy @"$L/public/issuing-policy.json" --tags project=OXPd_2 purpose=mock-client-issuing-ca --query status -o tsv
```
**You should see:** `inProgress`.
**If it says "Forbidden" or "does not have authorization":** the permission from step 2 is not active yet. Wait 5 minutes and paste the same line once more. If it says that a second time, go to "If something goes wrong".

## Step 6. Hand its signing request to the agent (30 seconds)
```
az keyvault certificate pending show --vault-name oxpd2-ca-kv --name oxpd2-mock-issuing-ca-1 --query csr -o tsv > "$X/issuing.csr.b64"
```
```
wc -c < "$X/issuing.csr.b64"
```
**You should see:** one number, roughly between 900 and 1600.

## Step 7. Wait for the agent, then put the signed certificate back (2 to 5 minutes)
This line waits by itself until the agent is ready, then prints its message:
```
until grep -q -E 'step 7|STOPPED' "$X/NEXT.txt"; do sleep 5; done; cat "$X/NEXT.txt"
```
**You should see:** `Agent: ready for step 7.` (If it says `STOPPED`, go to "If something goes wrong".) If nothing appears within 15 minutes, press Control and C together, then go to "If something goes wrong".
Then:
```
az keyvault certificate pending merge --vault-name oxpd2-ca-kv --name oxpd2-mock-issuing-ca-1 --file "$X/issuing-chain.pem" -o none
```
**You should see:** nothing, just the prompt back.

## Step 8. Check the vault's copy (1 minute)
```
az keyvault certificate show --vault-name oxpd2-ca-kv --name oxpd2-mock-issuing-ca-1 --query "policy.keyProperties.exportable" -o tsv
```
**You should see:** `false` (the key can never leave the vault).
```
az keyvault certificate show --vault-name oxpd2-ca-kv --name oxpd2-mock-issuing-ca-1 --query cer -o tsv > "$X/issuing.kv.cer.b64"
```
**You should see:** nothing, just the prompt back.
```
az keyvault key show --vault-name oxpd2-ca-kv --name oxpd2-mock-issuing-ca-1 --query "{managed:managed, keyType:key.kty, keyOps:key.keyOps, exportable:attributes.exportable}" -o json | tee "$X/issuing.key.json"
```
**You should see:** `"managed": true`, `"keyType": "RSA"`, a `"keyOps"` list that includes `"sign"`, and `"exportable"` either `false` or `null`. If exportable says `true`, or `sign` is missing, go to "If something goes wrong".

## Step 9. Wait for the agent, then sign the server's certificate (2 minutes)
```
until grep -q -E 'step 9|STOPPED' "$X/NEXT.txt"; do sleep 5; done; cat "$X/NEXT.txt"
```
**You should see:** `Agent: ready for step 9.` If nothing appears within 15 minutes, press Control and C together, then go to "If something goes wrong".
```
az keyvault key sign --vault-name oxpd2-ca-kv --name oxpd2-mock-issuing-ca-1 --algorithm RS256 --digest "$(cat "$X/leaf.digest.b64")" -o json > "$X/leaf.sign.json"
```
```
grep -c RS256 "$X/leaf.sign.json"
```
**You should see:** `1`.

## Step 10. Take both permissions away (2 minutes) - ALWAYS do this step, even if something went wrong
```
until grep -q -E 'step 10|STOPPED' "$X/NEXT.txt"; do sleep 5; done; cat "$X/NEXT.txt"
```
**You should see:** `Agent: ready for step 10. The locked disk image is closed.` (If you came here because something went wrong, skip this waiting line.) If nothing appears within 15 minutes, press Control and C together and carry on with the lines below.
```
az role assignment delete --assignee-object-id "$ME" --role "Key Vault Crypto User" --scope "$KV"
```
```
az role assignment delete --assignee-object-id "$ME" --role "Key Vault Certificates Officer" --scope "$KV"
```
```
az role assignment list --scope "$KV" --include-inherited --fill-principal-name false --query "[].[roleDefinitionName, principalType]" -o tsv | tee "$X/roles-after.txt"
```
**You should see:** exactly one line, `Owner  User`. If either Key Vault line is still there, paste the two delete lines again, then the list line.

## Step 11. The second copy on your removable drive (3 minutes)
Plug in the drive. Find its name:
```
ls /Volumes
```
Then, putting your drive's name where it says YOURDRIVE (keep the quotes):
```
cp "$IMG" "/Volumes/YOURDRIVE/"
```
```
shasum -a 256 "$IMG" "/Volumes/YOURDRIVE/oxpd2-mock-ca-root.dmg"
```
**You should see:** two lines with the same long number. The copy is locked by the same passphrase. Eject the drive in Finder and keep it somewhere safe, away from this Mac.

## Step 12. Tell Tuesday (30 seconds)
On the board: "ceremony done". You can close the Terminal window. The agent's record (fingerprints, times, the checks) goes to Tuesday, who confirms on the board that the permissions are gone and the image is closed.

## If something goes wrong
1. Stop. Do not retry anything except where a step says to.
2. **Do step 10 anyway** (skip its waiting line): permissions must not stay on.
3. Close the locked image if it is still open. Paste `ls /Volumes`. If `OXPD2-MOCK-CA` is in the list, paste `hdiutil detach /Volumes/OXPD2-MOCK-CA`; you should see a line ending `ejected`. Paste `ls /Volumes` again: `OXPD2-MOCK-CA` is gone.
4. Tell Tuesday on the board which step and what you saw (copy the error text; **never the passphrase**).
5. Nothing is lost: once it is closed (item 3), the image is locked on this Mac; anything half-made in the vault stays there, harmless, with no permission on it, until we pick it up again in a new short window.

What this does not need from you: no purchase, no change to the printer, nothing outside the certificate vault. Cost: under one cent.
