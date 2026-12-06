| file:line at H | sentence (short) | evidence | judged |
|---|---|---|---|
| `src/plugin/mod.rs:2-3` | "Nothing calls this module yet … It adds no app command and starts no program." | `git grep 'plugin::\|use crate::plugin'` outside `src/plugin/`: only `lib.rs:9 pub mod plugin;`; (L) scan 0 process words; 8 `#[tauri::command]` at B and H | true |
| `mod.rs:8-10` | "Nothing is ever written into a Claude Code settings or sign-in folder … loaded only with `--plugin-dir`" | (C) K1-K10 + sandbox: no write outside the add-on folder; decoys unchanged | true in every run; WIDER than the code under a same-user race (finding L-3) |
| `mod.rs:11-13` | "Four files, the set and the bytes `preview/make-plugin.sh` writes … Folders 0700, files 0600." | (F) c1-c7 equal incl. modes; fixtures reproduced | true |
| `mod.rs:14-17` | PC: "Two files … Never a hooks folder … access list is not set" | (P) set exactly two; `.mcp.json` = WO-T layout; no ACL code in `src/plugin/**` | true |
| `mod.rs:19-20` | write's "notes say what a same-user program can still do in the moment between the last check and the rename" | `write.rs:10-13` names only the empty-folder replacement; the walk→staging window (link swap) is not named (READ) | wider (L-3) |
| `mod.rs:21-23` | `--gate-dir` "is the only thing that keeps a checked agent from rewriting `hooks/hooks.json`" | `patterns.rs:31-80` at H names `.mcp.json`, `.claude-plugin/**`, user config; no `hooks/hooks.json` (READ) | true |
| `checks.rs:1-2` | "Every check here only reads; a refusal leaves the disk as it was." | (C)/(F) refusal rows: listings equal; checks.rs calls only metadata/canonicalize/symlink_metadata | true |
| `checks.rs:19` | "The walk never follows a link." | `checks.rs:361` `symlink_metadata`; K4-K8 refused as Link/ClaudeFolder; M-4 test result | true |
| `checks.rs:8-10` | glob chars: daemon "refuses the first five and widens on the last two" | (N): `\ [ ] { }` validate Err; `* ?` validate Ok | true |
| `escape.rs:6-11` | "Measured against Python 3.14.9 … DEL is escaped too" | unit test pins `\u007f`; my (F) runs used 3.9.6 and agree byte for byte | true (3.9.6 also, per lane STATUS A5) |
| `write.rs:2-3` | "a crash never leaves a half add-on that Claude Code might load without its hook" | (K) 40 SIGKILLs: 0 partial | true (within the 0-20 ms window) |
| `write.rs:14-15` | "exactly the files and folders this call made are removed … never a whole tree" | no `remove_dir_all`; `clean_up` over `made` only; M-7 result | true |
| `write.rs:16-17` | "An existing add-on folder is never replaced or merged" | K10a-c refused, folder unchanged; K10d AlreadyCurrent, no mtime change | true |
| `launch.rs:1-2` | "this module starts nothing, finds nothing on disk and opens no window" | pure functions only (READ) | true |
| `launch.rs:12-21` | floor 2.1.295 quoted from `preview/plugin-template/README.md:38-40`; measured 2.1.332-2.1.333; five results | README lines re-read at B (quoted in verdict); DAEMON.md:887-889 at H names 2.1.332 with `--plugin-dir`; (L) table | true |
| `templates/windows/.claude-plugin/plugin.json:4` | "CoAgent message tools only. On this PC, CoAgent does not check or record what Claude does." | `engine.rs:98` (gate refused on Windows), `audit.rs:55` (audit refused), `watch.rs:95-96` (gate off) | true |
| `tests/pr_pc_mcp_only.rs:7-9` | "UNVERIFIED: the real file's line ends … never read" | ruling on point 6 | true (honest) |
| `tests/pr_refusals.rs:386-387` | "The PC walk itself is `cfg(windows)` and NEVER RUN here." | (W) | true |
| commit `8fb1c64` | "Refuses … links and reparse points" | reparse-point code never type-checked or run ((W)) | wider (Note L-9; STATUS's UNVERIFIED list says it) |
| commit `8fb1c64` | "on the Mac the four files make-plugin.sh writes, byte for byte" | (F) | true |
| commit `2849e21` | "A5 modes set explicitly (umask-independent)" | code sets 0700/0600 after create (READ); not run under a hostile umask (lane says so) | true as code; unrun |
