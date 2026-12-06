---
name: app-rotator
version: 0.2.3
description: "Product skill for dev-bricks/app-rotator: configurable, fail-closed Windows tray and CLI orchestrator that time-slices resource-heavy desktop apps (Codex Desktop, Claude Desktop, Antigravity) to eliminate VRAM exhaustion and background contention."
license: MIT
platforms: [windows]
requires_python: ">=3.11"
---

# App Rotator — Product Skill (`v0.2.3`)

## 1. Purpose & When to Use

`app-rotator` is a 100% local-first, zero-egress, unprivileged (`RunAsInvoker`) Windows tray application and CLI orchestrator (`dev-bricks/app-rotator`). It strictly serializes resource-heavy desktop applications so **at most one configured application runs at a time**, inserts an all-closed cooldown gap (`inter_app_gap_seconds`) between switches so GPU VRAM and RAM caches purge completely, and optionally delegates automation pause/staggered-resume to an external controller.

**Use this skill when:**
- Installing, validating, inspecting, or safely controlling `app-rotator` on Windows 10/11 via CLI.
- Automating `config-init`, `config-validate`, `status`, `play`, `pause`, or `stop` commands.
- Integrating an external Codex automation controller (`pause-all`, `stagger-resume`, `cancel`).

**Do NOT use this skill when:**
- Running on Linux/macOS (AppX `shell:AppsFolder` and Win32 `msvcrt` process/lock primitives target Microsoft Windows).
- Attempting to terminate arbitrary processes by name alone (`INV-SCOPING-04` rejects name-only filters without `path_exact` or `path_contains`).
- Looking for a generic background service requiring UAC elevation (`INV-UNPRIV-02` forbids elevation).

---

## 2. Installation & Safe Initialization

```powershell
$env:PYTHONIOENCODING = "utf-8"
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"

# Write fail-closed default config (enabled: false, dry_run: true)
.\.venv\Scripts\app-rotator.exe config-init
.\.venv\Scripts\app-rotator.exe config-validate
```

Default runtime directory: `%LOCALAPPDATA%\AppRotator`
- `config.json` — schema v2 configuration (`enabled: false`, `dry_run: true` by default)
- `state.json` — atomic runtime state snapshot (`status`, `phase`, `app_index`, `remaining_seconds`, `active_elapsed_seconds`, `last_command_id`, `blocked_reason`, `updated_at`)
- `command.json` — atomic IPC mailbox (`id`, `command`, `timestamp`)
- `events.jsonl` — structured append-only JSONL lifecycle audit log
- `app-rotator.lock` — single-instance non-blocking mutex lock

---

## 3. Verified CLI Surface & Exit Codes

Entry point: `app-rotator [--config <PATH>] <subcommand>`

| Command | Action & Side Effects | Output / Readback | Exit Codes |
| :--- | :--- | :--- | :--- |
| `app-rotator config-init [--force]` | Writes safe disabled dry-run `config.json` (refuses overwrite without `--force`) | Prints written config path | `0` ok, `2` exists/error |
| `app-rotator config-validate` | Validates schema v2, path scoping, and controller settings (auto-migrates v1 safely) | Prints `valid` | `0` valid, `2` `ConfigError` |
| `app-rotator status` | Read-only inspection of `state.json` (returns default `stopped` state if missing) | Formatted JSON `RuntimeState` | `0` ok |
| `app-rotator play` | Enqueues atomic `play` command in `command.json` | `{"sent": "play", "command_id": <int>}` | `0` ok |
| `app-rotator pause` | Enqueues atomic `pause` command (closes active app, freezes timer) | `{"sent": "pause", "command_id": <int>}` | `0` ok |
| `app-rotator stop` | Enqueues atomic `stop` command (closes active app, resets index to `0`) | `{"sent": "stop", "command_id": <int>}` | `0` ok |
| `app-rotator run` | Acquires `app-rotator.lock` and runs headless rotation loop | Structured log via `events.jsonl` | `0` / `2` lock or config error / `130` Ctrl+C |
| `app-rotator tray` | Acquires `app-rotator.lock` and launches `pystray` tray UI + Tkinter settings | Tray icon & menu | `0` / `2` lock or config error / `130` Ctrl+C |

---

## 4. Machine-Safe Readback & Verification Workflow

Before and after issuing state-changing mailbox commands (`play`, `pause`, `stop`), always read back `status`:

```powershell
# 1. Verify configuration is valid and check current state
app-rotator --config "$env:LOCALAPPDATA\AppRotator\config.json" config-validate
app-rotator status

# 2. Enqueue control command and verify command_id acknowledgement
app-rotator pause
app-rotator status
```

Expected `status` JSON shape:

```json
{
  "status": "stopped",
  "phase": "app",
  "app_index": 0,
  "remaining_seconds": 0.0,
  "active_elapsed_seconds": 0.0,
  "last_command_id": 0,
  "blocked_reason": null,
  "updated_at": 0.0
}
```

---

## 5. Governance & Runtime Invariants (`INV-LOCAL-01` .. `INV-SLA-10`)

1. `INV-LOCAL-01`: 100% local-first privacy; zero telemetry or outbound network sockets.
2. `INV-UNPRIV-02`: Unprivileged `RunAsInvoker` execution under `%LOCALAPPDATA%`.
3. `INV-DRYRUN-03`: Fail-closed default configuration (`enabled: false`, `dry_run: true`).
4. `INV-SCOPING-04`: Every `AppSpec` requires `process_name` plus **exactly one** of `path_contains` or `path_exact`.
5. `INV-ATOMIC-05`: All JSON writes (`config.json`, `state.json`, `command.json`) use temp-file + `os.replace`.
6. `INV-DELEGATION-06`: External provider orchestration uses CLI subcommands (`pause-all`, `stagger-resume --interval-seconds N`, `cancel`); missing binary defaults to `missing_behavior: "block"`.
7. `INV-LOCKFILE-07`: Single-instance `InstanceLock` (`app-rotator.lock`) prevents concurrent `run`/`tray` loops.
8. `INV-AUMID-08`: AppX/MSIX launches use fixed argument vectors (`explorer.exe shell:AppsFolder\<AUMID>`).
9. `INV-SYNC-09`: Runtime state stays outside cloud-synced folders; `.gitignore` blocks conflict/lock leaks.
10. `INV-SLA-10`: 48h security response SLA & 5-business-day triage (`SECURITY.md`).

---

## 6. Further References

- Bilingual documentation: [`README.md`](README.md) · [`README_de.md`](README_de.md)
- Machine index: [`llms.txt`](llms.txt) · Compatibility pointer: [`llm.txt`](llm.txt)
- Security & SBOM: [`SECURITY.md`](SECURITY.md) · [`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md) · [`THIRD_PARTY_LICENSES.txt`](THIRD_PARTY_LICENSES.txt)
