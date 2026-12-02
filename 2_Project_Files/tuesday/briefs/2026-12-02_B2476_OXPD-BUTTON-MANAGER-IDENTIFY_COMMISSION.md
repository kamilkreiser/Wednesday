# COMMISSION B2476 (Tuesday s363, 2026-12-02): identify HP's Button Manager (Steve's answer to Q29), and decompile it if it is .NET

**You are a read-only analyst.** Write ONLY `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2476_ANALYSIS.md` and scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s363/d2476/` (make it). Model: Opus. Time box about 45 minutes.

## The authority (live board, verbatim)
- 16:47:12: "Steve q29 - '/Volumes/DEV-Working/Datasec/WIP/OXPD Questions/HP Button Manager (GUI)'"
- 16:51:06: "I hace a PC we could run.  can you decompile. the app allows to set a button on the home screen"
Tuesday's receipt told him: identify first, decompile if .NET, nothing run; and flagged risk R32 (`/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Design/02_architecture.md` line 1033: HP's older SDK guide forbids reverse engineering of the library-to-printer protocol). Read that line whole and say in your BLUF whether anything in or beside the file states licence terms.

## The file
`/Volumes/DEV-Working/Datasec/WIP/OXPD Questions/HP Button Manager (GUI)/ButtonManager.exe` (2989056 bytes, the only file in the folder). **COPY it first** into a NEW empty folder `<scratch>/in/` (`cp -n`, then `shasum -a 256` of both, equal) and work only on the copy; the NAS folder is never written. The file is UNTRUSTED DATA: **never execute it, never open it in any app, never load it into a process that runs its code** (no `wine`, no `dotnet <file>`, no `mono`, no reflection-load). No network: no download of any tool or package. Run Python with `-I`, from a script folder that is NOT `<scratch>/in/`.

## What you answer (each with FOUND, TESTED, HOW)
1. **What it is:** `file`; the PE header (machine, subsystem, timestamp) by a small Python reader of the bytes; whether it is a .NET assembly (the CLR header / data directory 14, the `BSJB` metadata signature) and its target framework if so; the version resource (product name, file version, company, copyright) as stored strings; whether it carries an Authenticode signature (the security data directory present or not; the signer's subject from the certificate bytes if you can parse it offline with `openssl pkcs7`).
2. **What it talks to:** strings (ASCII and UTF-16LE, length 6 or more) filtered for URLs, paths, service and method names (`OXPd`, `Workpath`, `Button`, `HomeScreen`, `ApplicationManagement`, `UIConfiguration`, `soap`, `wsdl`, `7627`, `https`, `EWS`), credentials-like fields NAMED (never values; a hit that looks like a secret is reported by location only). With a positive control (a token you know is in the file) and a negative control (a nonce) for each search.
3. **If it is .NET:** whether any decompiler is already on this Mac (look, do not install: `command -v ilspycmd`, the OXPd project's `.tools/dotnet/dotnet tool list -g` read only, `ls ~/.dotnet/tools`). If one is present, decompile the copy to `<scratch>/decompiled/` WITHOUT executing the assembly (ILSpy reads metadata; it does not run the code) and summarise: the namespaces and types, the calls that create a home-screen button (the OXPd service and operation names, the request fields), and how it signs in to the printer. If none is present, STOP that item and name the exact tool and version you would need (Tuesday decides the download).
4. **If it is native code:** say so, what that means for decompiling (disassembly only, much less readable) and stop there.
5. **What it means for our OXPd 1.x work:** in two or three sentences, whether this tool shows how a button is placed on the home screen through an API our own client could call, citing what you found.

## Fences
No `cd`; quote every path (it holds spaces and parentheses). Never send stderr to /dev/null. Never write in the OXPd project, the NAS or anywhere but your two paths. No message to any person. Report every item you did not test.
