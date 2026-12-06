# CoAgent preview plugin (template)

**Status: phase 1 PREVIEW, unreviewed beta.** This directory is a TEMPLATE. It is not a working plugin
until `preview/make-plugin.sh` writes a concrete copy with absolute paths baked in.

## The three rules

1. **Load it ONLY with `claude --plugin-dir <out-dir>`**, in a throwaway working directory.
   Never `/plugin install`, never a marketplace, never user scope, never a project `.claude/` that is
   not itself throwaway. (Project rule: the Claude config directory on this laptop is shared by other
   seats; a gate hook there would gate every agent on the machine.)
2. **The plugin blocks EVERY tool call of the session when its daemon is not running.** The gate fails
   closed by design: socket missing, daemon killed, daemon idle-exited, a refusal or a timeout all
   block the call (`coagent-hook` exit 2, plus `"onFailure": "block"` for a crash or a missing binary).
   Never load it into a session you need for other work.
3. **It gates the whole session.** The preview has no session binding (no `/collaborate` skill): every
   tool call of every session that loads this plugin is decided by the daemon named in it.

## What a concrete copy holds

```
<out-dir>/
  .claude-plugin/plugin.json   name "coagent", version 0.0.1-preview
  hooks/hooks.json             PreToolUse (matcher "*") and ConfigChange -> coagent-hook --data-dir <data>
  .mcp.json                    server "link" -> coagent-mcp --data-dir <data>
  README.md                    this file
```

* The plugin name `coagent` and the server key `link` make the tool names
  `mcp__plugin_coagent_link__send`, `__inbox_read` and `__wait`, which the gate policy and the daemon's
  liveness witness match exactly. Documented naming for plugin-bundled MCP servers:
  `mcp__plugin_<plugin-name>_<server-name>__<tool>` (https://code.claude.com/docs/en/hooks, section
  "Match MCP tools", read 2026-11-19). Whether a plugin loaded with `--plugin-dir` gets the same prefix
  is checked live at the first host tool call of the demo (`preview/demo/one-mac.md` step 7).
* The hook command is shell form, both paths single-quoted (the project path can contain spaces and
  `!`), the structure spikes G1, G2 and U6 ran with Claude Code 2.1.325. `make-plugin.sh` refuses a path
  containing a single quote or a control character.
* `"onFailure": "block"` needs Claude Code v2.1.295 or later (https://code.claude.com/docs/en/hooks,
  "Block the action when a hook fails", read 2026-11-19). On an older Claude Code a crashed or missing
  hook FAILS OPEN; check `claude --version` before loading.
* A plugin hooks file wraps the event map in a top-level `"hooks"` key, with an optional
  `"description"` (https://code.claude.com/docs/en/plugins-reference, section `hooks`, read
  2026-11-19: "A file that contains only the event map, without that wrapper, fails to load").

## Make one

```
preview/make-plugin.sh <bin-dir> <data-dir> <out-dir>
```

`<bin-dir>` holds `coagent-hook` and `coagent-mcp`; `<data-dir>` is the daemon's `--data-dir`;
`<out-dir>` must not exist yet and must not be under `$HOME/.claude` or `$CLAUDE_CONFIG_DIR`.
