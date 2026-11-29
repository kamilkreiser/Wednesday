## Why

The mock client environment needs its server in Azure before anything else can reach it. This change writes the
server into the environment's Bicep template and writes the VM's boot. It is checked with what-if only, against the
existing resource group: nothing is deployed, and no resource is made, changed or deleted.

## What changed (7 files: 2 modified, 5 added)

- `deploy/azure/main.bicep` (modified): 15 new parameters, the boot env and the cloud-init assembly as variables,
  eight new resources (the VM, its NIC, a Standard static public IP for outbound, the data disk, the storage account,
  its blob service and the `images` and `backups` containers), five outbound rules added after the server subnet's
  three landed rules (443 to `AzureActiveDirectory`, `AzureKeyVault.AustraliaEast`, `Storage.AustraliaEast` and
  `Internet`, then `deny-all-outbound` at 4096), and three outputs (the private address, the identity's principal id,
  the blob endpoint). Every other landed line is unchanged.
- `deploy/azure/README.md` (modified): the server's resources, the outbound rules, what is not in the template yet,
  how it is checked, and the known differences.
- `packaging/linux/cloud-init.yaml`, `boot.sh`, `backup.sh`, `compose.json`, `README.md` (added): the VM's custom data,
  its boot and nightly backup scripts, the `server` and `db` containers, and what each does and what is not measured.
  `packaging/linux/Dockerfile` is unchanged.

## What proves it

- Bicep (pinned CLI): 0 warnings. Static checks over the compiled template: the closed resource list, the outbound
  list with the deny last and no inbound allow, the storage and disk settings, the OS disk's storage type, the boot
  assembly (30,628 characters of custom data), no secret-shaped value in the 7 files, the compose file's shape, the
  scripts' hygiene.
- Fourteen boot cells against local fakes (bash 3.2), each with a planted fault seen red: unverified bytes are never
  loaded or installed, no secret value reaches any output, a disk with a file system is never formatted, a missing
  boot env key stops the boot before any network call.
- What-if against the existing group: the foundation reads `NoChange` or only Azure's own six values, the security
  group changes on its rules only, exactly eight `Create` rows with their values; nine planted changes, each seen in
  what-if as exactly that change. The group's resources and deployments read the same after.
- Repository rules, the build tests, the secret scan and the word checks clean.

## Named limits

- What-if's answer masks the custom data and leaves out the OS disk's storage type; both are checked over the
  compiled template only.
- Ubuntu, cloud-init's reading of the JSON form, Docker, systemd, the metadata service, Key Vault, Blob storage and
  azbridge are not measured until a deployed VM's first boot (the cells run against fakes).
- Whether the outbound deny also stops the platform addresses `169.254.169.254` and `168.63.129.16` is not measured.
- The service tag names are as documented; the region's tag read returned an empty list.
- A bearer token is a curl argument while a call runs, visible to a local process listing.

Nothing here is deployed: the repository's only workflow (`.github/workflows/ci.yml`) builds, tests and scans, and no
line of it reads `deploy/` or runs `az`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
