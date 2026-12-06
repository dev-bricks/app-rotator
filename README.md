<p align="center">
  <img src="assets/banner.png" alt="App Rotator Banner" width="100%">
</p>
<!-- alternate banner: assets/banner-b.svg (swap on occasion) -->

# App Rotator

<p align="center">
  <strong>Configurable, Fail-Closed Windows Tray Rotator for Resource-Heavy Desktop Apps</strong><br>
  <em>Time-slicing local AI applications (Codex Desktop, Claude Desktop, Antigravity IDE) to eliminate VRAM exhaustion, GPU contention, and background runaway execution.</em>
</p>

<p align="center">
  <a href="README.md"><strong>English</strong></a> |
  <a href="README_de.md"><strong>Deutsch</strong></a>
</p>

<p align="center">
  <a href="https://github.com/dev-bricks/app-rotator/actions/workflows/tests.yml"><img src="https://github.com/dev-bricks/app-rotator/actions/workflows/tests.yml/badge.svg?branch=master" alt="CI"></a>
  <a href="https://github.com/dev-bricks/app-rotator/releases"><img src="https://img.shields.io/badge/version-0.2.3-blue.svg" alt="Version 0.2.3"></a>
  <a href="https://github.com/dev-bricks/app-rotator"><img src="https://img.shields.io/badge/pytest-87%20passed%20%7C%20100%25%20green-brightgreen.svg" alt="Pytest Passing"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.11%20%7C%203.12%20%7C%203.13-blue.svg" alt="Python Versions"></a>
  <a href="https://github.com/dev-bricks/app-rotator"><img src="https://img.shields.io/badge/Platform-Windows-blue.svg" alt="Platform: Windows"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License: MIT"></a>
  <a href="NOTICE"><img src="https://img.shields.io/badge/Attribution-NOTICE-blue.svg" alt="Attribution: NOTICE"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/Contributing-Guide-blue.svg" alt="Contributing: Guide"></a>
  <a href="CODE_OF_CONDUCT.md"><img src="https://img.shields.io/badge/Code%20of%20Conduct-v2.1-blue.svg" alt="Code of Conduct: v2.1"></a>
  <a href="THIRD_PARTY_LICENSES.txt"><img src="https://img.shields.io/badge/Level%201%20SBOM-Plain%20Text%20Audited-brightgreen.svg" alt="Level 1 SBOM: Plain Text"></a>
  <a href="SECURITY.md"><img src="https://img.shields.io/badge/Privacy-100%25%20Local--First%20%7C%20Zero--Egress-brightgreen.svg" alt="Privacy: Local-First"></a>
  <a href="SECURITY.md"><img src="https://img.shields.io/badge/Security-RunAsInvoker%20%7C%20Non--Elevation-blue.svg" alt="Security: RunAsInvoker"></a>
  <a href="SECURITY.md"><img src="https://img.shields.io/badge/Security%20SLA-48h%20response%20%7C%205d%20triage-blue.svg" alt="Security SLA"></a>
  <a href="https://astral.sh/ruff"><img src="https://img.shields.io/badge/Code%20Style-Ruff-000000.svg" alt="Code Style: Ruff"></a>
  <a href="https://github.com/dev-bricks"><img src="https://img.shields.io/badge/Org-dev--bricks-orange.svg" alt="Org: dev-bricks"></a>
  <a href="https://github.com/open-bricks"><img src="https://img.shields.io/badge/Umbrella-open--bricks-blueviolet.svg" alt="Umbrella: open-bricks"></a>
  <a href="SKILL.md"><img src="https://img.shields.io/badge/Product%20Skill-SKILL.md-blue.svg" alt="Product Skill"></a>
  <a href="llms.txt"><img src="https://img.shields.io/badge/llms.txt-Ready-blue.svg" alt="LLM Context"></a>
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/Verified-2026--12--06-informational.svg" alt="Verified Date"></a>
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/Last%20Checked-2026--12--06-informational.svg" alt="Last Checked"></a>
</p>

---

### 🧭 Quick Navigation

| Section | Title | Nav Anchor |
| :---: | :--- | :---: |
| 01 | [Why This Exists](#why-this-exists) | [#sec-01](#sec-01) |
| 02 | [Architecture & State Machine Flow](#architecture--state-machine-flow) | [#sec-02](#sec-02) |
| 03 | [State & Cycle Dynamics](#state--cycle-dynamics) | [#sec-03](#sec-03) |
| 04 | [Safe Process Scoping & AppX Launching](#safe-process-scoping--appx-launching) | [#sec-04](#sec-04) |
| 05 | [External Codex Safe-Start Contract](#external-codex-safe-start-contract) | [#sec-05](#sec-05) |
| 06 | [System Tray & Native Settings UI](#system-tray--native-settings-ui) | [#sec-06](#sec-06) |
| 07 | [Per-User Desktop Installation](#per-user-desktop-installation) | [#sec-07](#sec-07) |
| 08 | [Target Personas & High-Intent Discoverability](#target-personas--high-intent-discoverability) | [#sec-08](#sec-08) |
| 09 | [10-Dimension Comparative Matrix vs. Alternatives](#10-dimension-comparative-matrix-vs-alternatives) | [#sec-09](#sec-09) |
| 10 | [Key Governance & Runtime Invariants](#key-governance--runtime-invariants) | [#sec-10](#sec-10) |
| 11 | [End-to-End Execution Lifecycle](#end-to-end-execution-lifecycle) | [#sec-11](#sec-11) |
| 12 | [Sibling Tools & Ecosystem Matrix](#sibling-tools--ecosystem-matrix) | [#sec-12](#sec-12) |
| 13 | [Installation & CLI Usage](#installation--cli-usage) | [#sec-13](#sec-13) |
| 14 | [Configuration & Schema Migration](#configuration--schema-migration) | [#sec-14](#sec-14) |
| 15 | [Security & Zero-Egress Privacy](#security--zero-egress-privacy) | [#sec-15](#sec-15) |
| 16 | [Third-Party Licenses & Level 1 SBOM](#third-party-licenses--level-1-sbom) | [#sec-16](#sec-16) |
| 17 | [Development, Test Matrix & Verification](#development--verification) | [#sec-17](#sec-17) |
| 18 | [Statutory Notice, Liability Limitation & License (§ 521 BGB)](#statutory-notice-liability--license--521-bgb) | [#sec-18](#sec-18) |

- [1. Why This Exists](#why-this-exists)
- [2. Architecture & State Machine Flow](#architecture--state-machine-flow)
- [3. State & Cycle Dynamics](#state--cycle-dynamics)
- [4. Safe Process Scoping & AppX Launching](#safe-process-scoping--appx-launching)
- [5. External Codex Safe-Start Contract](#external-codex-safe-start-contract)
- [6. System Tray & Native Settings UI](#system-tray--native-settings-ui)
- [7. Per-User Desktop Installation](#per-user-desktop-installation)
- [8. Target Personas & High-Intent Discoverability](#target-personas--high-intent-discoverability)
- [9. 10-Dimension Comparative Matrix vs. Alternatives](#10-dimension-comparative-matrix-vs-alternatives)
- [10. Key Governance & Runtime Invariants](#key-governance--runtime-invariants)
- [11. End-to-End Execution Lifecycle](#end-to-end-execution-lifecycle)
- [12. Sibling Tools & Ecosystem Matrix](#sibling-tools--ecosystem-matrix)
- [13. Installation & CLI Usage](#installation--cli-usage)
- [14. Configuration & Schema Migration](#configuration--schema-migration)
- [15. Security & Zero-Egress Privacy](#security--zero-egress-privacy)
- [16. Third-Party Licenses & Level 1 SBOM](#third-party-licenses--level-1-sbom)
- [17. Development, Test Matrix & Verification](#development--verification)
- [18. Statutory Notice, Liability Limitation & License (§ 521 BGB)](#statutory-notice-liability--license--521-bgb)

---

<a id="sec-01"></a><a id="why-this-exists"></a><a id="warum-dieses-projekt-existiert"></a>
## 1. Why This Exists

Modern agentic engineering workflows rely heavily on local, autonomous AI desktop environments—specifically **Codex Desktop**, **Claude Desktop**, and **Antigravity IDE**. When executed concurrently or left unattended, these environments produce severe system contention:

1. **VRAM Exhaustion & GPU Thrashing**: Local inference engines and GPU-accelerated WebView UI layers compete for dedicated video RAM, causing driver resets, frame drops, and severe latency spikes.
2. **Memory Leaks & CPU Contention**: Unbounded background execution and continuous indexing loops consume excess system memory, starving adjacent compilation and development tools.
3. **Runaway Background Automation**: Subagents, file watchers, and MCP servers spawned by inactive desktop environments continue executing in the background, creating unintended race conditions on shared repositories.
4. **Thermal Throttling & Power Waste**: Concurrent heavy desktop clients force workstations into sustained maximum power states, degrading thermal headroom.

`app-rotator` solves these problems through disciplined, time-sliced desktop orchestration. It operates as a local Windows tray controller that strictly serializes desktop applications: **exactly one configured heavy app runs at any time**. When an app's scheduled allotment expires, App Rotator gracefully terminates it, enters an all-closed inter-app gap to allow full VRAM and garbage collection release, and launches the next configured provider.

The shipped configuration is deliberately **disabled and set to dry-run by default**. It logs intended actions but cannot launch or terminate processes until explicitly enabled by the user.

---

<a id="sec-02"></a><a id="architecture--state-machine-flow"></a><a id="systemarchitektur--zustandsautomaten-fluss"></a>
## 2. Architecture & State Machine Flow

The following architecture diagram illustrates the decoupled subsystems of `app-rotator`:

```mermaid
flowchart TD
    subgraph UI["1. User Controls & System Tray"]
        Tray["pystray Tray Icon<br/>(Menu: Play / Pause / Stop / Settings / Exit)"]
        GUI["Native Tkinter Settings GUI<br/>(Minute-Based Configuration & Reordering)"]
        CLI["CLI Commands<br/>(app-rotator run / play / pause / stop / status)"]
    end

    subgraph IPC["2. IPC & State Persistence"]
        Mailbox["Atomic Mailbox<br/>(%LOCALAPPDATA%/AppRotator/command.json)"]
        State["Atomic Engine State<br/>(%LOCALAPPDATA%/AppRotator/state.json)"]
        Events["Audit Log<br/>(events.jsonl)"]
        Lock["Single-Instance File Lock<br/>(app-rotator.lock)"]
    end

    subgraph Core["3. Engine Orchestrator & Loop Core"]
        Engine["RotatorEngine<br/>(Phase Timer & Countdown)"]
        Queue["Active Rotation Queue<br/>(Enabled Providers at Index N)"]
        Gap["Inter-App & Cycle Gap Handler<br/>(All-Closed Cooldown)"]
    end

    subgraph ProcessMgr["4. Safe Process Scoping & Launchers"]
        Matcher["Process Matcher<br/>(psutil: Exe Name + Strict Path Constraint)"]
        AppX["AppX Shell Launcher<br/>(explorer.exe shell:AppsFolder/AUMID)"]
        Killer["Graceful Process Terminator<br/>(Scoped PID Termination)"]
    end

    subgraph ExtCtrl["5. External Delegation Authority"]
        CodexCtrl["External Provider Controller<br/>(pause-all / stagger-resume / cancel)"]
    end

    Tray --> Mailbox
    GUI --> State
    CLI --> Mailbox
    Mailbox --> Engine
    Lock -.-> Engine
    Engine --> State
    Engine --> Events
    Engine --> Queue
    Queue --> Matcher
    Queue --> AppX
    Engine --> Gap
    Gap --> Killer
    Engine --> CodexCtrl

    classDef ui fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef ipc fill:#7c3aed,stroke:#6d28d9,color:#ffffff;
    classDef core fill:#059669,stroke:#047857,color:#ffffff;
    classDef proc fill:#d97706,stroke:#b45309,color:#ffffff;
    classDef ext fill:#dc2626,stroke:#b91c1c,color:#ffffff;
    class Tray,GUI,CLI ui;
    class Mailbox,State,Events,Lock ipc;
    class Engine,Queue,Gap core;
    class Matcher,AppX,Killer proc;
    class CodexCtrl ext;
```

### Four-View ASCII Topology Projection

```text
===================================================================================================
[VIEW 1: USER RUNTIMES, SYSTEM TRAY & NATIVE SETTINGS COCKPIT]
+-------------------------------------------------------------------------------------------------+
| Caller Invocations: app-rotator tray | run | play | pause | stop | status | config-init         |
| System Tray Interface (pystray): Real-time state icon, provider display, minute-based countdown |
| Native Settings GUI (tkinter): Safe duration inputs, provider reordering, enabled toggles       |
+-------------------------------------------------------------------------------------------------+
                                      | (INV-LOCAL-01, INV-UNPRIV-02)
                                      v
===================================================================================================
[VIEW 2: IPC, LOCALAPPDATA MAILBOX & ATOMIC ENGINE STATE]
+-------------------------------------------------------------------------------------------------+
| Atomic Mailbox IPC: %LOCALAPPDATA%\AppRotator\command.json (play / pause / stop)          |
| Persistent State WAL: %LOCALAPPDATA%\AppRotator\state.json (atomic os.replace, phase timer)     |
| Audit Event Log: %LOCALAPPDATA%\AppRotator\events.jsonl (structured lifecycle audit trail)      |
| Single-Instance Mutex: %LOCALAPPDATA%\AppRotator\app-rotator.lock (INV-LOCKFILE-07)             |
+-------------------------------------------------------------------------------------------------+
                                      | (INV-ATOMIC-05, INV-SYNC-09)
                                      v
===================================================================================================
[VIEW 3: ENGINE ORCHESTRATOR, QUEUE SCHEDULER & GAP PURGE COOLDOWN]
+-------------------------------------------------------------------------------------------------+
| RotatorEngine Loop Core: Deterministic lifecycle orchestration & overall stop watchdog         |
| Active Provider Queue: [Codex Desktop] ──> [Claude Desktop] ──> [Antigravity IDE]              |
| Scoped Process Terminator: psutil dual-constraint scoping (process_name + path constraint)      |
| Windows AppX Shell Launcher: explorer.exe shell:AppsFolder\<AUMID> (INV-AUMID-08)               |
| Inter-App & Cycle Gap Purge: All-closed cooldown period for full GPU VRAM and RAM deallocation  |
| External Provider Controller: CLI contract (pause-all / stagger-resume / cancel) (INV-DELEG)   |
+-------------------------------------------------------------------------------------------------+
                                      | (INV-SCOPING-04, INV-DRYRUN-03, INV-DELEGATION-06)
                                      v
===================================================================================================
[VIEW 4: AIR-GAP DEFENSE PERIMETER, ZERO-EGRESS & RUNASINVOKER]
+-------------------------------------------------------------------------------------------------+
| Zero-Egress Boundary: 100% offline local execution, zero telemetry, zero outbound sockets      |
| Non-Elevation Privilege: Standard user-mode execution (RunAsInvoker), zero admin elevation     |
| Fail-Closed Protection: Default configuration delivered with enabled: false, dry_run: true      |
| Zero-Copyleft Perimeter: 100% permissive dependencies (Pillow, psutil, pystray, Python stdlib)  |
| Governance & Audit: Level 1 Plain-Text SBOM, 48h Security SLA, § 521 BGB statutory disclaimer  |
+-------------------------------------------------------------------------------------------------+
===================================================================================================
```

---

<a id="sec-03"></a><a id="state--cycle-dynamics"></a><a id="zustandslogik--zyklusdynamik"></a>
## 3. State & Cycle Dynamics

App Rotator enforces a deterministic state machine across four primary lifecycle states:

- **Stopped**: All managed apps are confirmed closed. The loop index is reset to `0`. Clicking *Play* closes any residual processes and starts provider `0` with a fresh timer.
- **Running**: The engine actively manages a phase. In an `app` phase, the current provider process is monitored. In a `gap` or `cycle_pause` phase, all apps remain strictly closed.
- **Paused**: Clicking *Pause* closes the active app immediately, dispatches a cancellation signal to external controllers, and freezes the loop state—retaining the active phase, provider index, and exact remaining seconds.
- **Play from Paused**: Resumes the exact frozen phase and remaining countdown. If resumed during an `app` phase, the provider is launched fresh.
- **Stop / Aus**: Gracefully closes the active app, dispatches external controller `cancel`, flushes state, and resets the loop index to `0`.
- **Automatic Overall Stop**: An optional active runtime watchdog (`overall_stop_seconds`) triggers the same safe *Stop* operation after total cumulative active operation. Time spent paused does not deplete the overall budget.
- **Loop Progression Sequence**:
  $$\text{App Phase } N \longrightarrow \text{Inter-App Gap} \longrightarrow \text{App Phase } N+1 \longrightarrow \dots \longrightarrow \text{Cycle Pause} \longrightarrow \text{App Phase } 0$$

All state changes write atomically to `%LOCALAPPDATA%\AppRotator\state.json` via temporary files and atomic replacement (`os.replace`), ensuring that abrupt power interruptions cannot corrupt state files.

---

<a id="sec-04"></a><a id="safe-process-scoping--appx-launching"></a><a id="sichere-prozessauswahl--appx-start"></a>
## 4. Safe Process Scoping & AppX Launching

Terminating processes on an operating system carries severe risks if selectors are loosely defined. App Rotator enforces strict, fail-closed scoping rules:

1. **Dual Criteria Requirement**: An app configuration must specify both a target executable name (`ChatGPT.exe`) **and exactly one path constraint** (`path_exact` or `path_contains`).
2. **Zero Wildcards on Unchecked Executables**: Processes without readable executable paths or running under elevated foreign security tokens are completely ignored.
3. **CLI / Developer Tool Immunity**: By restricting Codex Desktop matching strictly to `WindowsApps\OpenAI.Codex_`, any command-line tools such as npm `codex.exe` or terminal instances running from developer directories remain completely outside the kill scope.
4. **AppX Packaging Protocol**: Modern UWP/MSIX packaged apps cannot be launched via simple direct `.exe` paths due to Windows sandboxing. App Rotator launches them via the Windows Shell AppFolder protocol:
   ```text
   explorer.exe shell:AppsFolder\<AUMID>
   ```
   Default built-in AUMIDs include:
   - **Codex Desktop**: `OpenAI.Codex_2p2nqsd0c76g0!App`
   - **Claude Desktop**: `Claude_pzs8sxrjxfjjc!Claude`
   - **Antigravity**: Targeted via verified absolute binary path (`path_exact`)

---

<a id="sec-05"></a><a id="external-codex-safe-start-contract"></a><a id="externer-codex-safe-start-vertrag"></a>
## 5. External Codex Safe-Start Contract

App Rotator strictly adheres to the Single Responsibility Principle: **it never parses, modifies, or writes to internal provider files like `automation.toml`**.

Instead, provider-specific orchestration is delegated to an unbundled, user-specified external executable controller:

```text
controller.exe pause-all
controller.exe stagger-resume --interval-seconds 60
controller.exe cancel
```

### Delegation Protocol:
1. **Prior to Codex Launch**: The engine invokes `controller.exe pause-all` to ensure no background tasks trigger simultaneous executions.
2. **Post-Launch Staggering**: Once Codex initializes, the engine invokes `controller.exe stagger-resume --interval-seconds 60` to reactivate automations progressively without overwhelming system resources.
3. **On Phase Exit / Pause / Stop**: The engine dispatches `controller.exe cancel` to immediately abort any pending reactivation requests.
4. **Fail-Closed Missing Controller Policy**: If the configured controller binary is absent:
   - `missing_behavior: "block"` (Default): The engine halts rotation, transitions to an alert state, and logs a clear explanatory reason.
   - `missing_behavior: "skip"`: The engine explicitly skips the Codex stage and proceeds safely to the next provider.
   - **Dry-Run**: Records contract calls to the audit log without executing subcommands.

---

<a id="sec-06"></a><a id="system-tray--native-settings-ui"></a><a id="system-tray--native-einstellungs-ui"></a>
## 6. System Tray & Native Settings UI

The desktop user interface is designed for zero intrusion and native responsiveness:

- **System Tray Icon (`pystray`)**:
  - Color-coded icon states reflecting engine status (Idle, Active, Paused, Cooldown).
  - Context menu displays current provider, active phase, and remaining countdown.
  - One-click commands: *Play*, *Pause*, *Stop*, *Settings*, and *Exit*.
- **Native Settings GUI (`tkinter`)**:
  - Entirely local, responsive configuration editor without external web or browser dependencies.
  - **Minute-Based Inputs**: All user-facing durations (provider runtime, inter-app gaps, cycle pauses, overall runtime, and reactivation intervals) are entered and displayed in **minutes** for human convenience. Internally, the engine computes and stores exact seconds.
  - **Provider Management**: Dedicated checkboxes (*Enabled / in rotation*) permit temporarily disabling specific providers without deleting their configuration. Built-in providers (Codex, Claude, Antigravity) cannot be accidentally deleted and can be reordered seamlessly.

<p align="center">
  <img src="assets/ui-architecture-preview.svg" alt="App Rotator System Tray & Native Settings UI Architecture" width="100%">
</p>

### System Tray Context Menu Wireframe

```text
+-----------------------------------------------------------------------------------+
|                        SYSTEM TRAY CONTEXT MENU WIREFRAME                         |
+-----------------------------------------------------------------------------------+
|  [●] App Rotator v0.2.3 (Running)                                                 |
|  -------------------------------------------------------------------------------  |
|  Active Provider : [Codex Desktop]                                                |
|  Current Phase   : App Allotment (Phase 1/3)                                      |
|  Time Remaining  : 45 min 20 sec                                                  |
|  Cycle Iteration : #4                                                             |
|  -------------------------------------------------------------------------------  |
|  ▶ Play / Start Rotation                                                          |
|  ⏸ Pause Rotation                                                                 |
|  ⏹ Stop / Aus (Close Active App & Reset)                                          |
|  -------------------------------------------------------------------------------  |
|  ⚙ Settings & Durations...                                                        |
|  📄 View Audit Log (events.jsonl)                                                 |
|  ❌ Exit App Rotator                                                              |
+-----------------------------------------------------------------------------------+
```

### Native Settings GUI Layout Blueprint

```text
+-----------------------------------------------------------------------------------+
|                      NATIVE SETTINGS GUI LAYOUT BLUEPRINT                         |
+-----------------------------------------------------------------------------------+
| [Window Title: App Rotator Settings — Fail-Closed User Mode (RunAsInvoker)]       |
|                                                                                   |
| +-- Global Lifecycle Durations (in Minutes) ------------------------------------+ |
| | Inter-App Purge Gap (min) : [ 2.0 ]   (All apps closed; VRAM & RAM purge)     | |
| | Cycle Pause Cooldown (min): [15.0 ]   (Rest gap after full provider cycle)    | |
| | Cumulative Budget (min)   : [240.0]   (Overall stop budget; 0 = unlimited)    | |
| | Dry-Run Simulation Only   : [   ]     (Log actions without killing processes) | |
| +-------------------------------------------------------------------------------+ |
|                                                                                   |
| +-- Configured Application Rotation Queue --------------------------------------+ |
| | [Active] | Provider Name     | Runtime (min) | Scoping Rule  | Delegation     | |
| | -------- | ----------------- | ------------- | ------------- | -------------- | |
| |   [✓]    | Codex Desktop     |     60.0      | WindowsApps\* | controller.exe | |
| |   [✓]    | Claude Desktop    |     45.0      | WindowsApps\* | none           | |
| |   [✓]    | Antigravity IDE   |     60.0      | Exact Path    | none           | |
| +-------------------------------------------------------------------------------+ |
| | Toolbar: [▲ Move Up]  [▼ Move Down]  [+ Add Custom Provider]  [- Remove]     | |
|                                                                                   |
| +-- Delegation & IPC Contracts -------------------------------------------------+ |
| | Codex Controller Path: [ %LOCALAPPDATA%\AppRotator\codex_controller.exe          ] | |
| | Missing Controller   : (•) Block Fail-Closed   ( ) Skip Stage Safely          | |
| +-------------------------------------------------------------------------------+ |
|                                                                                   |
| Bottom Actions: [ 💾 Save & Apply to %LOCALAPPDATA% ]           [ ✕ Cancel ]     |
+-----------------------------------------------------------------------------------+
```

### System Tray State & Color Codes

| State | Glyph | Color | Engine Phase | VRAM / Process Lifecycle Behavior |
| :--- | :---: | :--- | :--- | :--- |
| **Idle / Aus** | ⚪ | Gray (`#9E9E9E`) | `stopped` | All managed apps closed; 0% GPU VRAM allocated; index at 0 |
| **Active App** | 🟢 | Green (`#2E7D32`) | `running` (`app`) | Exactly 1 configured app running; countdown active |
| **Inter-App Gap** | 🟡 | Amber (`#F57F17`) | `running` (`gap`) | All apps terminated; full GPU driver VRAM garbage collection |
| **Cycle Pause** | 🔵 | Blue (`#1565C0`) | `running` (`cycle_pause`) | All apps closed; inter-cycle rest period before restart |
| **Paused** | 🟠 | Orange (`#E65100`) | `paused` | Active app closed; timer frozen; resumes at exact remaining minute |
| **Blocked / Alert** | 🔴 | Red (`#C62828`) | `blocked` | Fail-closed stop due to missing controller or active lock conflict |

---

<a id="sec-07"></a><a id="per-user-desktop-installation"></a><a id="benutzerbezogene-desktop-installation"></a>
## 7. Per-User Desktop Installation

App Rotator provides an unprivileged, per-user installation script:

```powershell
.\scripts\install-desktop-shortcut.ps1
```

### Installer Guarantees:
- **Zero Administrator Elevation**: Installs entirely inside the current user profile under `%LOCALAPPDATA%\Programs\AppRotator`.
- **Desktop Shortcut Independence**: Resolves the true Windows Shell Desktop folder path via the Windows API, creating a permanent desktop icon that functions independently of repository locations or cloud synchronization folders.
- **Automatic Environment Scaffolding**: Provisions an isolated per-user Python virtual environment, installs App Rotator in user mode, copies packaged high-resolution application icons, and seeds the initial fail-closed configuration.

---

<a id="sec-08"></a><a id="target-personas--high-intent-discoverability"></a><a id="zielgruppen--auffindbarkeit"></a>
## 8. Target Personas & High-Intent Discoverability

App Rotator is engineered for engineers and power users operating multi-model AI environments on local developer workstations:

### `[PERSONA-01]` Autonomous AI Desktop Engineers & Swarm Operators
- **Profile**: Software engineers and researchers running local AI desktop clients (**Codex Desktop**, **Claude Desktop**, and **Antigravity IDE**) concurrently.
- **Pain Point**: Simultaneous multi-agent indexing and active LLM UI sessions provoke critical VRAM exhaustion, GPU driver watchdog resets, and severe OS UI lag.
- **App Rotator Solution**: Serializes execution into deterministic time slices with configurable inter-app cooldown gaps, completely freeing GPU VRAM between model switches.
- **High-Intent Search Queries**: `windows time slice ai desktop apps`, `prevent vram exhaustion claude codex antigravity`, `gpu scheduler for local ai agents`, `time-slice heavy desktop applications windows`.

### `[PERSONA-02]` Local-First & Air-Gapped Developers
- **Profile**: Security-conscious developers operating within enterprise firewalls, air-gapped networks, or strict zero-telemetry policies.
- **Pain Point**: Third-party process managers frequently bundle cloud synchronization, remote telemetry daemons, or unsolicited auto-update background services.
- **App Rotator Solution**: Guaranteed 100% local-first architecture (`INV-LOCAL-01`) with zero telemetry sockets, zero network requests, and unprivileged user-mode execution (`RunAsInvoker`).
- **High-Intent Search Queries**: `zero-egress desktop process rotator`, `air-gapped windows tray process scheduler`, `offline local-first app manager python`, `fail-closed local process rotator`.

### `[PERSONA-03]` Windows Power Users & System Performance Tuners
- **Profile**: Developers managing multi-gigabyte Electron, PySide6, and Chromium WebView desktop clients on dedicated workstations or laptops.
- **Pain Point**: Memory leaks, unbounded Chromium cache growth, and runaway background file-watchers degrade system thermals, trigger fan noise, and waste battery.
- **App Rotator Solution**: Automates periodic graceful process termination, forced garbage collection windows, and optional cumulative runtime budgeting (`overall_stop_seconds`).
- **High-Intent Search Queries**: `stop electron background memory leak windows`, `automate desktop app rotation battery saver`, `time-based process switcher windows tray`, `scheduled memory release heavy windows apps`.

### `[PERSONA-04]` Security & Infrastructure Compliance Auditors
- **Profile**: Compliance officers, IT administrators, and security auditors verifying corporate workstation safety and privilege minimization.
- **Pain Point**: Generic process killers require Administrator elevation (`SeDebugPrivilege`), employ risky wildcard matching, or directly mutate opaque application configuration files.
- **App Rotator Solution**: Strict path-restricted matching (`INV-SCOPING-04`), fail-closed dry-run defaults (`INV-DRYRUN-03`), atomic persistence (`INV-ATOMIC-05`), and clean CLI delegation (`INV-DELEGATION-06`).
- **High-Intent Search Queries**: `unprivileged process manager windows RunAsInvoker`, `fail-closed desktop app scheduler`, `non-invasive UWP AppX process controller`, `auditable open-source tray manager`.

---

<a id="sec-09"></a><a id="10-dimension-comparative-matrix-vs-alternatives"></a><a id="10-dimensionale-vergleichsmatrix-vs-alternativen"></a>
## 9. 10-Dimension Comparative Matrix vs. Alternatives

The following matrix compares **App Rotator** against traditional alternatives across 10 architectural and operational dimensions mapped to Governance & Runtime Invariants:

| Technical Dimension | Mapped Invariant | App Rotator (`dev-bricks`) | Manual Task Manager / Alt+F4 | Windows Sleep / Power Plans | Generic Process Killers / AutoHotkey | VM / Container Sandboxes (WSL2/Docker) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. GPU / VRAM Purge Gap** | `INV-LOCAL-01` | **Automated inter-app gap** (clean VRAM/RAM release) | Manual & error-prone | Freezes state; does not purge VRAM | Abrupt kill; no deallocation gap | High overhead; GPU passthrough complex |
| **2. Privilege Boundary** | `INV-UNPRIV-02` | **100% Unprivileged** (`RunAsInvoker`) | User or Admin | System service | Often requires Admin elevation | Hypervisor / Admin elevation required |
| **3. Fail-Closed Default** | `INV-DRYRUN-03` | **Yes** (`enabled: false`, `dry_run: true`) | No (immediate human action) | N/A | No (immediate execution) | No |
| **4. Strict Path Scoping** | `INV-SCOPING-04` | **Exe Name + Exact/Contains Path constraint** | Name only (risk of killing CLI tools) | N/A | Typically name only (wildcard danger) | Container namespace |
| **5. Atomic Persistence** | `INV-ATOMIC-05` | **Atomic temporary file + replace** (`os.replace`) | None | System hibernation file | Direct unsafe overwrite | Volume snapshot |
| **6. Provider Delegation** | `INV-DELEGATION-06` | **Decoupled CLI contract** (`pause-all`/`cancel`) | None | None | Hardcoded process killing | Container lifecycle hooks |
| **7. Single-Instance Mutex** | `INV-LOCKFILE-07` | **Exclusive file lock** (`app-rotator.lock`) | None | OS power lock | Ad-hoc or missing | Docker daemon single daemon |
| **8. UWP / AppX Activation**| `INV-AUMID-08` | **Native Shell AppFolder protocol** (`AUMID`) | Interactive UI launch | N/A | Fails on AppX without complex COM | Headless / non-AppX only |
| **9. Cloud-Sync Defense** | `INV-SYNC-09` | **State in `%LOCALAPPDATA%`**, `.gitignore` hardened | N/A | N/A | Frequently pollutes cloud folders | Independent disk volumes |
| **10. Security SLA & Triage**| `INV-SLA-10` | **48h response / 5d triage SLA** (`SECURITY.md`) | Vendor OS lifecycle | Microsoft lifecycle | Community best-effort (no SLA) | Upstream vendor lifecycle |

---

<a id="sec-10"></a><a id="key-governance--runtime-invariants"></a><a id="governance---laufzeit-invarianten"></a>
## 10. Key Governance & Runtime Invariants

The following 10 invariants govern every operation of `app-rotator`:

| Guarantee | Invariant Code | Enforcement Mechanism | Verification Rule |
| :--- | :--- | :--- | :--- |
| **1. 100% Local-First Privacy** | `INV-LOCAL-01` | Zero telemetry, analytics, or network socket bindings. | Code inspection confirms zero outbound HTTP/network requests. |
| **2. Unprivileged Execution** | `INV-UNPRIV-02` | Standard user context (`RunAsInvoker`), no elevation. | `SECURITY.md` and runtime checks verify non-elevated operation. |
| **3. Fail-Closed Dry-Run** | `INV-DRYRUN-03` | Default config delivered with `enabled: false`, `dry_run: true`. | Clean installation test verifies no process actions without opt-in. |
| **4. Strict Path Scoping** | `INV-SCOPING-04` | Process matching requires executable name + path constraint. | psutil audit rejects unmatched or ambiguous process names. |
| **5. Atomic Persistence** | `INV-ATOMIC-05` | State and mailbox writes execute via temporary file + replace. | Power-loss fault tolerance tests confirm non-corrupting writes. |
| **6. Provider Delegation** | `INV-DELEGATION-06` | External provider automation controlled via external CLI. | Zero direct reads or modifications of provider internal configs. |
| **7. Single-Instance Mutex** | `INV-LOCKFILE-07` | Exclusive file lock (`app-rotator.lock`) on run and tray. | Second process launch aborts immediately with exit code 0/1. |
| **8. Non-Invasive AppX** | `INV-AUMID-08` | UWP/MSIX activation via standard Windows Shell AppFolder. | Subprocess invocations use fixed parameter vectors without shell. |
| **9. Cloud-Sync Resilience** | `INV-SYNC-09` | Runtime state below `%LOCALAPPDATA%`; `.gitignore` conflict filters. | State path outside OneDrive; `.gitignore` contains sync patterns. |
| **10. 48h Security SLA** | `INV-SLA-10` | 48h vulnerability acknowledgment and 5-day triage commitment. | Documented in `SECURITY.md` and validated in contract tests. |

---

<a id="sec-11"></a><a id="end-to-end-execution-lifecycle"></a><a id="end-to-end-ausfuehrungslebenszyklus"></a>
## 11. End-to-End Execution Lifecycle

The following sequence diagram traces an end-to-end execution cycle:

```mermaid
sequenceDiagram
    autonumber
    actor User as Desktop User / CLI
    participant Tray as Tray / Mailbox IPC
    participant Engine as Rotator Engine Core
    participant Ctrl as External Controller
    participant Apps as Managed Desktop App (AppX / Win32)
    participant State as Persisted State & Audit Log

    User->>Tray: Click "Play" or execute CLI play
    Tray->>Engine: Enqueue mailbox command {action: "play"}
    Engine->>Engine: Acquire file lock & load active providers
    Engine->>State: Atomic write state.json (status: "running", phase: "app", index: 0)
    alt Provider requires External Automation Controller (e.g. Codex)
        Engine->>Ctrl: Invoke controller.exe pause-all
        Ctrl-->>Engine: Confirm automations paused
    end
    Engine->>Apps: Launch active app via explorer.exe shell:AppsFolder/<AUMID>
    alt Provider requires Staggered Reactivation
        Engine->>Ctrl: Invoke controller.exe stagger-resume --interval-seconds 60
    end
    loop Active App Duration (Minute Countdown)
        Engine->>State: Tick remaining seconds & append events.jsonl
    end
    Engine->>Apps: Match strict path & gracefully terminate PID
    alt External Controller Active
        Engine->>Ctrl: Invoke controller.exe cancel
    end
    Engine->>State: Transition to phase: "gap" (all apps closed)
    loop Inter-App Gap Cooldown
        Engine->>State: Wait configured gap seconds (VRAM & RAM purge)
    end
    Engine->>Engine: Increment index to next enabled provider
    Engine->>State: Transition to next app or cycle pause
```

### Timing Progression & VRAM Purge Dynamics

```text
+---------------------------------------------------------------------------------------------------+
|                          TIMING PROGRESSION & VRAM PURGE DYNAMICS                                 |
+---------------------------------------------------------------------------------------------------+
|  [App 1: Codex Desktop]   [Gap Purge]   [App 2: Claude Desktop]   [Gap Purge]   [Cycle Pause]     |
|  |=======================|             |=======================|             |=============|      |
|  |  Running (60 min)     |  2 min gap  |  Running (45 min)     |  2 min gap  | 15 min rest |      |
|  |  VRAM in use: ~8 GB   | VRAM -> 0GB |  VRAM in use: ~6 GB   | VRAM -> 0GB | VRAM: 0 GB  |      |
|  +-----------------------+-------------+-----------------------+-------------+-------------+----> |
|  t=0                    t=60          t=62                    t=107         t=109         t=124   |
+---------------------------------------------------------------------------------------------------+
```

---

<a id="sec-12"></a><a id="sibling-tools--ecosystem-matrix"></a><a id="geschwisterwerkzeuge--partner-matrix"></a>
## 12. Sibling Tools & Ecosystem Matrix

`app-rotator` operates within the **dev-bricks** software family under the **open-bricks** open-source ecosystem:

| Repository | Domain & Purpose | Integration with App Rotator |
| :--- | :--- | :--- |
| [safe-start-for-codex](https://github.com/dev-bricks/safe-start-for-codex) | Controlled Startup Gate for Codex Desktop | Direct delegation controller (`pause-all`, `stagger-resume`, `cancel`). |
| [CareCenter-for-Codex](https://github.com/dev-bricks/CareCenter-for-Codex) | Local Codex Desktop Diagnostics & Repair | Keeps Codex Desktop caches and sessions healthy between rotations. |
| [zombie-killer-tray](https://github.com/dev-bricks/zombie-killer-tray) | Conservative Orphan MCP & Server Cleanup | Cleans stale language-server processes during inter-app cooldown gaps. |
| [automizer-for-claude-desktop](https://github.com/dev-bricks/automizer-for-claude-desktop) | Claude Desktop Scheduled-Task Utility | Coordinates scheduled Claude Desktop workloads within rotation windows. |
| [automation-master](https://github.com/dev-bricks/automation-master) | Local Automation Scheduler & Orchestration | Coordinates headless background job schedules across workstations. |
| [WikiStub-Seed](https://github.com/dev-bricks/WikiStub-Seed) | World-Building & Markdown Documentation Tools | Provides structured technical knowledge bases. |
| [githubbot-core](https://github.com/dev-bricks/githubbot-core) | Neutral GitHub Maintenance Core | Manages repository reports, issue triage, and exact-SHA review receipts. |
| [system-auditor](https://github.com/open201miles/system-auditor) | Multi-Host Audit Engine & Lock Governance | Audits file mutexes and multi-host synchronization status. |
| [system-explorer](https://github.com/open201miles/system-explorer) | Local System Introspection & Hardware Discovery | Inspects process memory, GPU utilization, and system thermals. |
| [ellmos-controlcenter-mcp](https://github.com/open201miles/controlcenter-mcp) | Governance & Capability Routing Hub | Governs tool allocations and operational boundaries. |
| [sqlite-transit-sync](https://github.com/open201miles/sqlite-transit-sync) | Zero-Conflict Database Synchronization | Manages atomic state sync across multi-host environments. |
| [clip-storyboard-director](https://github.com/open201miles/clip-storyboard-director) | Local-First AI Video Directing Pipeline | Heavy client benefited by scheduled time-sliced execution. |
| [ellmos-voice-io](https://github.com/open201miles/201miles-voice-io) | Speech Synthesis & Audio Streaming Engine | Local audio engine managed in rotation. |
| [ExplorerPro](https://github.com/file-bricks/ExplorerPro) | Tabbed Desktop File Manager | High-productivity file explorer for development assets. |
| [ProSync](https://github.com/file-bricks/prosync) | Resilient File Mirroring & Backup Utility | Synchronizes project backups across local volumes. |
| [CleanMarkdown](https://github.com/doc-bricks/cleanmarkdown) | Markdown Document Sanitizer & Linter | Normalizes markdown documentation and notes. |
| [KlangpultLight](https://github.com/entertain-and-more/KlangpultLight) | Zero-Egress Soundboard & Desktop Audio Recorder | Media companion utility for live sessions. |
| [open-bricks](https://github.com/open-bricks) | Umbrella Open-Source Ecosystem | Architectural standards, security SLAs, and release governance. |

---

<a id="sec-13"></a><a id="installation--cli-usage"></a><a id="installation--cli-bedienung"></a>
## 13. Installation & CLI Usage

### Requirements
- **Operating System**: Microsoft Windows 10 or Windows 11 (64-bit)
- **Python**: Version 3.11, 3.12, or 3.13
- **Dependencies**: `Pillow`, `psutil`, `pystray`

### Installation

```powershell
$env:PYTHONIOENCODING = "utf-8"
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
```

### Initial Configuration & Validation

```powershell
# Initialize default fail-closed configuration
app-rotator config-init

# Validate configuration structure and syntax
app-rotator config-validate
```

<p align="center">
  <img src="assets/terminal-workflow.svg" alt="App Rotator CLI & Fail-Closed Readback Workflow" width="100%">
</p>

### Machine-Actionable Assistant Entry (Policy P-022)
- [`SKILL.md`](SKILL.md) — self-contained product skill with CLI contract, exit codes, and readback checks.
- [`llms.txt`](llms.txt) — canonical machine-readable index and Quick Install & Verification block.
- [`llm.txt`](llm.txt) — compatibility pointer to `llms.txt` and `SKILL.md`.

### CLI Command Reference

```powershell
# Start the system tray application
app-rotator tray

# Run the rotator engine in foreground console mode
app-rotator run

# Query current engine status, active provider, and countdown
app-rotator status

# Send atomic control commands via mailbox
app-rotator play
app-rotator pause
app-rotator stop
```

---

<a id="sec-14"></a><a id="configuration--schema-migration"></a><a id="konfiguration--schema-migration"></a>
## 14. Configuration & Schema Migration

App Rotator configuration is stored under `%LOCALAPPDATA%\AppRotator\config.json`.

```json
{
  "schema_version": 2,
  "enabled": false,
  "dry_run": true,
  "inter_app_gap_seconds": 10.0,
  "cycle_pause_seconds": 60.0,
  "overall_stop_seconds": 14400.0,
  "tick_seconds": 0.5,
  "terminate_timeout_seconds": 8.0,
  "apps": [
    {
      "id": "codex",
      "label": "Codex Desktop",
      "duration_seconds": 1800,
      "process_name": "ChatGPT.exe",
      "path_contains": "WindowsApps\\OpenAI.Codex_",
      "path_exact": null,
      "launch_type": "appsfolder",
      "launch_value": "OpenAI.Codex_2p2nqsd0c76g0!App",
      "launch_args": [],
      "enabled": true,
      "codex_safe_start": true
    },
    {
      "id": "claude",
      "label": "Claude Desktop",
      "duration_seconds": 1800,
      "process_name": "Claude.exe",
      "path_contains": "WindowsApps\\Claude_",
      "path_exact": null,
      "launch_type": "appsfolder",
      "launch_value": "Claude_pzs8sxrjxfjjc!Claude",
      "launch_args": [],
      "enabled": true,
      "codex_safe_start": false
    },
    {
      "id": "antigravity",
      "label": "Antigravity",
      "duration_seconds": 1800,
      "process_name": "Antigravity.exe",
      "path_contains": null,
      "path_exact": "%LOCALAPPDATA%\\Programs\\Antigravity\\Antigravity.exe",
      "launch_type": "executable",
      "launch_value": "%LOCALAPPDATA%\\Programs\\Antigravity\\Antigravity.exe",
      "launch_args": [],
      "enabled": true,
      "codex_safe_start": false
    }
  ],
  "codex_controller": {
    "executable": "",
    "reactivation_interval_seconds": 60.0,
    "missing_behavior": "block",
    "timeout_seconds": 20.0
  }
}
```

### Schema Migration Guarantees:
- **Automatic v1 to v2 Upgrade**: Older configurations are automatically upgraded to schema version 2 without data loss.
- **Additive Inactive Providers**: When older configurations are upgraded, newly recognized built-in providers are inserted with `enabled: false`, ensuring a live user rotation is never expanded silently.

---

<a id="sec-15"></a><a id="security--zero-egress-privacy"></a><a id="sicherheit--zero-egress-datenschutz"></a>
## 15. Security & Zero-Egress Privacy

App Rotator is engineered from the ground up for strict security:

- **Zero Network Ingestion or Egress**: Does not open outbound network connections, make telemetry calls, or contact remote servers.
- **Unprivileged Execution (`RunAsInvoker`)**: Never requires or requests administrative privileges. Runs entirely inside standard user context.
- **Strict Path Sandboxing**: Refuses to terminate processes without a verified, matched executable path on disk.
- **48-Hour Response SLA & 5-Day Triage**: We provide an initial response to security vulnerability disclosures within 48 hours and a comprehensive technical triage within 5 business days. See [SECURITY.md](SECURITY.md) for vulnerability reporting procedures.

---

<a id="sec-16"></a><a id="third-party-licenses--level-1-sbom"></a><a id="drittanbieter-lizenzen--level-1-sbom"></a>
## 16. Third-Party Licenses & Level 1 SBOM

App Rotator provides full provenance tracking and software supply-chain transparency through a Level 1 Software Bill of Materials (SBOM) and zero-copyleft dependency perimeter.

### Supply Chain & Zero-Copyleft Perimeter
All direct production and development dependencies are strictly governed by permissive open-source licenses (MIT, BSD-3-Clause, PSF-2.0, HPND). No reciprocal copyleft (GPL, AGPL) dependencies are bundled, linked, or required at runtime. Dynamic platform libraries (e.g. LGPL-3.0-only dynamic runtimes) are unbundled and loaded strictly via operating system standard dynamic link mechanisms without binary modification.

### Level 1 SBOM Plain-Text Companion
In addition to the markdown documentation in [`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md), a machine-readable plain-text companion file is maintained in [`THIRD_PARTY_LICENSES.txt`](THIRD_PARTY_LICENSES.txt) in compliance with OpenChain and Level 1 SBOM standards.

- **Direct Production Dependencies**: `Pillow` (HPND/BSD-like), `psutil` (BSD-3-Clause), `pystray` (LGPL-3.0-only dynamic link exception / BSD compliant).
- **Development Tooling**: `pytest` (MIT), `ruff` (MIT / Apache-2.0), `setuptools` (MIT).
- **Core Invariant Cross-Reference Matrix**: All 10 invariants (`INV-LOCAL-01` through `INV-SLA-10`) are cataloged, verified, and cross-referenced in [`THIRD_PARTY_LICENSES.txt`](THIRD_PARTY_LICENSES.txt) and [`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md).

---

<a id="sec-17"></a><a id="development--verification"></a><a id="entwicklung--verifikation"></a>
## 17. Development, Test Matrix & Verification

### Running Linters & Bytecode Validation

```powershell
$env:PYTHONIOENCODING = "utf-8"
python -m ruff check .
python -m compileall -q src tests
```

### Running Test Suite

```powershell
$env:PYTHONIOENCODING = "utf-8"
python -m pytest -v
```

---

<a id="sec-18"></a><a id="statutory-notice-liability--license--521-bgb"></a><a id="gesetzlicher-hinweis-haftungsausschluss--lizenz--521-bgb"></a>
## 18. Statutory Notice, Liability Limitation & License (§ 521 BGB)

### Open Source Attribution & License
`app-rotator` is authored by **Lukas Geiger** and published under the permissive **[MIT License](LICENSE)** as part of the **dev-bricks** family within the **open-bricks** open-source ecosystem. A formal open-source attribution notice is maintained in [`NOTICE`](NOTICE). Complete third-party dependency licensing details and invariant cross-reference tables are cataloged in [`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md) and [`THIRD_PARTY_LICENSES.txt`](THIRD_PARTY_LICENSES.txt).

### Statutory Liability Limitation (§ 521 BGB Gefälligkeitsrecht)
This software is made available free of charge without commercial compensation. In accordance with German statutory law (§ 521 BGB - *Gefälligkeitsrecht / Gratuitous Performance*), the liability of the author and contributors is strictly limited to intentional misconduct (*Vorsatz*) and gross negligence (*grobe Fahrlässigkeit*). The software is provided "as is", without warranty of any kind, express or implied.

### Security Response Commitment
Security disclosures are governed by [SECURITY.md](SECURITY.md), providing a 48-hour response acknowledgment and a 5-business-day triage commitment.

### Origin & Assistance Disclosure
Concept & Sign-off: Geiger · Text assistance: LLM-assisted · Graphics: SVG-generated

---

<p align="center">
  Part of the <strong><a href="https://github.com/dev-bricks">dev-bricks</a></strong> suite under the <strong><a href="https://github.com/open-bricks">open-bricks</a></strong> umbrella.
</p>
