---
date: 2026-12-09
type: reference
source: HP Developers portal, read READ-ONLY by Tuesday s505 via Claude in Chrome under Kam's own sign-in (he signed in ~09:0x)
status: live
---
# HP Developers portal: OXPd 1.9 group, what it holds (read 2026-12-09)

Read-only: no posts, no forms, no downloads. Pages opened: /group/248241, /oxpd19/getting-started, /oxpd19/downloads (reached via /oxpd1/downloads), /oxpd-netjava/doc/sdk-compatibility-guide (reached via compatible-devices-zendesk). NOT opened: /oxpd19/architecture-overview, the group's Articles/community, the zendesk forum, the per-service spec pages.

## Group page
"OXPd 1.9 Beta": OXPd1 workflows for public cloud / zero-trust deployments, .NET and Java. Links: Getting Started, Downloads, Architecture overview, Articles, Compatible Devices, Printer Primer, community forum (jetadvantage.zendesk.com).

## Getting started (/oxpd19/getting-started)
- Download the OXPd 1.9 Beta SDK (libraries + examples); install per the OXPd SDK User Guide; Examples for .NET Framework and Java.
- Demos: "Cloud Auth and Pull Print Demo" (uses the NEW Action and Security services); SDK demos on the .NET/Java portal. Demos must be built in VS 2022 or `dotnet build` (no longer prebuilt in 1.9).
- OXPd Simulator User Guide.
- Prereqs: .NET 8.0 + a supported CoreWCF; .NET Framework 4.8 (Win10/11, Server 2019+); Java SE 21 + JAX-WS 4.0.1.
- NEW 1.9 Beta specs on this portal: Action Service, Action Agent Service, Security Service.
- Existing specs (on the .NET/Java portal): Accessories, Authentication (+Agent), Authorization (+Agent), Browser Use Model and UIConfiguration, Certificate Management, Copy, Device Info, IPP Extensions, Quota (+Agent), Scan, SendFax, Service Discovery, Statistics (+Agent), Test.
- UI guides: Look and Feel Comparison, OXPd UI User Guide, Omni UI (recommended for new work), WindJammer UI.

## Downloads (/oxpd19/downloads)
- **OXPd 1.9.1 SDK** (+ release notes)
- **OXPd Demos 1.10**
- **OXPd Cloud Auth Pull Print Demo**
- **OXPd Simulator 1.4.1** ("does not take the place of device testing")
- Beta firmware images: "There are no available beta firmware versions currently available." Beta firmware is internal-test only, never to customers.

## Device compatibility (/oxpd-netjava/doc/sdk-compatibility-guide)
Table columns: Device | OXPd Java/.Net | OXPd JavaScript | Not Extensible. Row read: "HP Color LaserJet M577 MFP | X | X |" (also M578 X X). This is the general SDK guide, NOT a 1.9-specific list; HP warns it is reference only (use the Discovery Service in code).
