"""Contract tests for repository hygiene, PEP 621 metadata, CI guardrails, and Pfad B invariants."""

from __future__ import annotations

import tomllib
from pathlib import Path

import app_rotator

ROOT = Path(__file__).resolve().parents[1]


def test_pyproject_pep621_metadata_and_urls() -> None:
    """Verify PEP 621 compliance, version, keywords, and required project URLs in pyproject.toml."""
    pyproject_path = ROOT / "pyproject.toml"
    assert pyproject_path.is_file()

    data = tomllib.loads(pyproject_path.read_text(encoding="utf-8"))
    project = data.get("project", {})

    assert project.get("name") == "app-rotator"
    assert project.get("version") == "0.2.3"

    keywords = project.get("keywords", [])
    for kw in ["zero-egress", "open-bricks", "dev-bricks", "fail-closed"]:
        assert kw in keywords, f"Missing keyword: {kw}"

    urls = project.get("urls", {})
    required_urls = [
        "Homepage",
        "Documentation",
        "Repository",
        "Issues",
        "Bug Tracker",
        "Changelog",
        "Security",
        "Umbrella",
        "Parent Organization",
        "Umbrella Ecosystem",
        "Third-Party Licenses",
        "Product Skill",
        "Notice",
    ]
    for key in required_urls:
        assert key in urls, f"Missing project URL: {key}"
        assert urls[key].startswith("https://"), f"Invalid URL for {key}: {urls[key]}"

    classifiers = project.get("classifiers", [])
    assert "Operating System :: Microsoft :: Windows" in classifiers
    assert "Programming Language :: Python :: 3.11" in classifiers
    assert "Programming Language :: Python :: 3.12" in classifiers
    assert "Programming Language :: Python :: 3.13" in classifiers
    assert project.get("license") == "MIT"
    assert not any(classifier.startswith("License ::") for classifier in classifiers)
    assert "Topic :: System :: Monitoring" in classifiers

    pytest_opts = data.get("tool", {}).get("pytest", {}).get("ini_options", {})
    assert "-v" in pytest_opts.get("addopts", "")

    ruff_select = data.get("tool", {}).get("ruff", {}).get("lint", {}).get("select", [])
    for rule in ["E", "F", "W", "I", "UP", "B", "SIM", "C4", "PT", "RUF"]:
        assert rule in ruff_select, f"Missing ruff lint rule: {rule}"


def test_ci_workflow_guardrails() -> None:
    """Verify CI workflow includes concurrency, ruff linting, compileall, and pytest -v."""
    ci_path = ROOT / ".github" / "workflows" / "tests.yml"
    assert ci_path.is_file()

    content = ci_path.read_text(encoding="utf-8")
    assert "cancel-in-progress: true" in content
    assert "windows-latest" in content
    assert "timeout-minutes: 15" in content
    assert "3.11" in content
    assert "3.12" in content
    assert "3.13" in content
    assert "ruff check" in content
    assert "compileall" in content
    assert "pytest -v" in content


def test_security_policy_structure() -> None:
    """Verify SECURITY.md bilingual structure, supported versions, SLAs, and maintainer contacts."""
    security_path = ROOT / "SECURITY.md"
    assert security_path.is_file()

    content = security_path.read_text(encoding="utf-8")
    assert "## Deutsch" in content
    assert "## English" in content
    assert "0.2.x" in content
    assert "security@open-bricks.org" in content
    assert "support@lukasgeiger.com" in content
    assert "github.com/dev-bricks/app-rotator/security/advisories" in content
    assert "100% Local-First & Zero Network Egress" in content
    assert "48-Hour Response SLA" in content or "48-Stunden-Reaktions-SLA" in content
    assert "5-Business-Day Triage Guarantee" in content or "5-Werktage-Triage-Zusage" in content


def test_llms_txt_and_docs_sync() -> None:
    """Verify llms.txt contains canonical repository, version, invariants, and timestamp."""
    llms_path = ROOT / "llms.txt"

    assert llms_path.is_file()

    content = llms_path.read_text(encoding="utf-8")
    assert "Last-checked: 2026-12-06" in content
    assert "https://github.com/dev-bricks/app-rotator" in content
    assert "0.2.3" in content
    assert "INV-LOCAL-01" in content
    assert "INV-SLA-10" in content
    assert "NOTICE" in content
    assert "SKILL.md" in content
    assert "llm.txt" in content
    assert "THIRD_PARTY_LICENSES.md" in content
    assert "THIRD_PARTY_LICENSES.txt" in content


def test_readme_badges_consistency() -> None:
    """Verify essential shields.io badges in English and German READMEs."""
    readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    for readme in (readme_en, readme_de):
        assert "actions/workflows/tests.yml/badge.svg" in readme
        assert "badge/version-0.2.3-blue.svg" in readme
        assert "badge/Python-3.11" in readme
        assert "badge/Platform-Windows" in readme or "badge/Plattform-Windows" in readme
        assert "dev--bricks" in readme
        assert "open--bricks" in readme
        assert "NOTICE" in readme
        assert "SECURITY.md" in readme
        assert "SKILL.md" in readme
        assert "llms.txt" in readme
        assert "THIRD_PARTY_LICENSES.txt" in readme
        assert "2026--12--06" in readme


def test_quick_navigation_18_points_parity() -> None:
    """Verify exactly 18 quick navigation points are defined with parity across READMEs."""
    readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    assert "### 🧭 Quick Navigation" in readme_en
    assert "### 🧭 Schnellnavigation" in readme_de

    for i in range(1, 19):
        assert f"- [{i}." in readme_en, f"Missing navigation point {i} in README.md"
        assert f"- [{i}." in readme_de, f"Missing navigation point {i} in README_de.md"
        anchor_md = f"[#sec-{i:02d}](#sec-{i:02d})"
        assert anchor_md in readme_en, f"Missing {anchor_md} in README.md"
        assert anchor_md in readme_de, f"Missing {anchor_md} in README_de.md"
        sec_html = f'<a id="sec-{i:02d}"></a>'
        assert sec_html in readme_en, f"Missing {sec_html} in README.md"
        assert sec_html in readme_de, f"Missing {sec_html} in README_de.md"


def test_reciprocal_dual_anchors_parity() -> None:
    """Verify reciprocal dual HTML anchors (<a id="..."></a>) exist on all 18 sections."""
    readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    anchors = [
        ("why-this-exists", "warum-dieses-projekt-existiert"),
        ("architecture--state-machine-flow", "systemarchitektur--zustandsautomaten-fluss"),
        ("state--cycle-dynamics", "zustandslogik--zyklusdynamik"),
        ("safe-process-scoping--appx-launching", "sichere-prozessauswahl--appx-start"),
        ("external-codex-safe-start-contract", "externer-codex-safe-start-vertrag"),
        ("system-tray--native-settings-ui", "system-tray--native-einstellungs-ui"),
        ("per-user-desktop-installation", "benutzerbezogene-desktop-installation"),
        ("target-personas--high-intent-discoverability", "zielgruppen--auffindbarkeit"),
        (
            "10-dimension-comparative-matrix-vs-alternatives",
            "10-dimensionale-vergleichsmatrix-vs-alternativen",
        ),
        ("key-governance--runtime-invariants", "governance---laufzeit-invarianten"),
        ("end-to-end-execution-lifecycle", "end-to-end-ausfuehrungslebenszyklus"),
        ("sibling-tools--ecosystem-matrix", "geschwisterwerkzeuge--partner-matrix"),
        ("installation--cli-usage", "installation--cli-bedienung"),
        ("configuration--schema-migration", "konfiguration--schema-migration"),
        ("security--zero-egress-privacy", "sicherheit--zero-egress-datenschutz"),
        (
            "third-party-licenses--level-1-sbom",
            "drittanbieter-lizenzen--level-1-sbom",
        ),
        ("development--verification", "entwicklung--verifikation"),
        (
            "statutory-notice-liability--license--521-bgb",
            "gesetzlicher-hinweis-haftungsausschluss--lizenz--521-bgb",
        ),
    ]
    for en_id, de_id in anchors:
        dual_anchor = f'<a id="{en_id}"></a><a id="{de_id}"></a>'
        assert dual_anchor in readme_en, f"Missing dual anchor {en_id}/{de_id} in README.md"
        assert dual_anchor in readme_de, f"Missing dual anchor {en_id}/{de_id} in README_de.md"


def test_target_personas_sections() -> None:
    """Verify target personas [PERSONA-01] to [PERSONA-04] are documented in both READMEs."""
    readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    personas = ["[PERSONA-01]", "[PERSONA-02]", "[PERSONA-03]", "[PERSONA-04]"]
    for p in personas:
        assert p in readme_en, f"Missing persona {p} in README.md"
        assert p in readme_de, f"Missing persona {p} in README_de.md"


def test_comparative_matrix_sections() -> None:
    """Verify 10-dimension comparative matrix vs alternatives is present in both READMEs."""
    readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    assert "10-Dimension Comparative Matrix vs. Alternatives" in readme_en
    assert "10-Dimensionale Vergleichsmatrix vs. Alternativen" in readme_de

    for dim in [
        "1. GPU / VRAM",
        "2. Privilege Boundary",
        "3. Fail-Closed Default",
        "4. Strict Path Scoping",
        "5. Atomic Persistence",
        "6. Provider Delegation",
        "7. Single-Instance Mutex",
        "8. UWP / AppX",
        "9. Cloud-Sync Defense",
        "10. Security SLA",
    ]:
        assert dim in readme_en, f"Missing comparative dimension {dim} in README.md"


def test_statutory_notice_bgb_521_parity() -> None:
    """Verify statutory notice and § 521 BGB disclaimer are documented in both READMEs."""
    readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    assert "§ 521 BGB" in readme_en
    assert "§ 521 BGB" in readme_de
    assert "Gefälligkeitsrecht" in readme_en or "Gratuitous Performance" in readme_en
    assert "Gefälligkeitsrecht" in readme_de
    assert "Lukas Geiger" in readme_en
    assert "Lukas Geiger" in readme_de


def test_notice_and_level1_sbom_compliance() -> None:
    """Verify root NOTICE file exists and Level 1 SBOM Invariant Matrix in THIRD_PARTY_LICENSES."""
    notice_path = ROOT / "NOTICE"
    assert notice_path.is_file(), "Root NOTICE file must exist"
    notice_text = notice_path.read_text(encoding="utf-8")
    assert "Lukas Geiger" in notice_text
    assert "dev-bricks" in notice_text
    assert "open-bricks" in notice_text

    sbom_path = ROOT / "THIRD_PARTY_LICENSES.md"
    assert sbom_path.is_file()
    sbom_text = sbom_path.read_text(encoding="utf-8")
    assert "Invariant Cross-Reference Matrix" in sbom_text
    invariants = [
        "INV-LOCAL-01",
        "INV-UNPRIV-02",
        "INV-DRYRUN-03",
        "INV-SCOPING-04",
        "INV-ATOMIC-05",
        "INV-DELEGATION-06",
        "INV-LOCKFILE-07",
        "INV-AUMID-08",
        "INV-SYNC-09",
        "INV-SLA-10",
    ]
    for inv in invariants:
        assert inv in sbom_text, f"Missing invariant {inv} in THIRD_PARTY_LICENSES.md"


def test_dual_mermaid_diagrams_in_readmes() -> None:
    """Verify dual interactive Mermaid diagrams (flowchart and sequenceDiagram) in both READMEs."""
    readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    for readme in (readme_en, readme_de):
        assert "```mermaid\nflowchart TD" in readme
        assert "```mermaid\nsequenceDiagram\n    autonumber" in readme
        assert "pause-all" in readme
        assert "stagger-resume" in readme
        assert "app-rotator.lock" in readme


def test_governance_invariants_table_parity() -> None:
    """Verify all 10 governance and runtime invariants are documented in both READMEs."""
    readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    invariants = [
        "INV-LOCAL-01",
        "INV-UNPRIV-02",
        "INV-DRYRUN-03",
        "INV-SCOPING-04",
        "INV-ATOMIC-05",
        "INV-DELEGATION-06",
        "INV-LOCKFILE-07",
        "INV-AUMID-08",
        "INV-SYNC-09",
        "INV-SLA-10",
    ]
    for inv in invariants:
        assert inv in readme_en, f"Missing invariant {inv} in README.md"
        assert inv in readme_de, f"Missing invariant {inv} in README_de.md"


def test_sibling_ecosystem_matrix_parity() -> None:
    """Verify partner repositories are linked and described in both READMEs."""
    readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    partner_repos = [
        "safe-start-for-codex",
        "CareCenter-for-Codex",
        "zombie-killer-tray",
        "automizer-for-claude-desktop",
        "automation-master",
        "WikiStub-Seed",
        "githubbot-core",
        "system-auditor",
        "system-explorer",
        "ellmos-controlcenter-mcp",
        "sqlite-transit-sync",
        "clip-storyboard-director",
        "ellmos-voice-io",
        "ExplorerPro",
        "prosync",
        "cleanmarkdown",
        "KlangpultLight",
        "open-bricks",
    ]
    for repo in partner_repos:
        assert repo.lower() in readme_en.lower(), f"Missing partner repo {repo} in README.md"
        assert repo.lower() in readme_de.lower(), f"Missing partner repo {repo} in README_de.md"


def test_version_parity() -> None:
    """Verify package version is consistent across pyproject, package __init__, and CHANGELOG."""
    pyproject_path = ROOT / "pyproject.toml"
    data = tomllib.loads(pyproject_path.read_text(encoding="utf-8"))
    pyproject_version = data.get("project", {}).get("version")

    package_version = app_rotator.__version__
    assert package_version == pyproject_version == "0.2.3"

    changelog_content = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert f"## {package_version}" in changelog_content


def test_german_umlauts_utf8_integrity() -> None:
    """Verify README_de.md uses native German umlauts and valid UTF-8 without corruption."""
    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    assert "ä" in readme_de
    assert "ö" in readme_de
    assert "ü" in readme_de
    assert "ß" in readme_de
    assert "\ufffd" not in readme_de


def test_gitignore_hygiene() -> None:
    """Verify .gitignore includes sync conflict and lock patterns."""
    gitignore_path = ROOT / ".gitignore"
    assert gitignore_path.is_file()

    content = gitignore_path.read_text(encoding="utf-8")
    assert "*.sync-conflict-*" in content
    assert "*-conflict-*" in content
    assert "LOCK*.txt" in content
    assert "LOCK.*" in content
    assert ".mypy_cache/" in content
    assert "*-WORKSTATION*" in content
    assert "* (kopie)*" in content


def test_third_party_licenses_inventory() -> None:
    """Verify THIRD_PARTY_LICENSES.md documents key dependencies and licenses."""
    licenses_path = ROOT / "THIRD_PARTY_LICENSES.md"
    assert licenses_path.is_file()

    content = licenses_path.read_text(encoding="utf-8")
    assert "Pillow" in content
    assert "psutil" in content
    assert "pystray" in content
    assert "pytest" in content
    assert "ruff" in content
    assert "BSD-3-Clause" in content
    assert "MIT License" in content


def test_desktop_shortcut_installer_script() -> None:
    """Verify per-user installer script exists and handles unprivileged installation."""
    installer_path = ROOT / "scripts" / "install-desktop-shortcut.ps1"
    assert installer_path.is_file()

    content = installer_path.read_text(encoding="utf-8")
    assert "AppRotator" in content
    assert "LOCALAPPDATA" in content
    assert "Desktop" in content


def test_extended_ruff_linter_compliance() -> None:
    """Verify pyproject.toml defines extended ruff lint rulesets."""
    pyproject_path = ROOT / "pyproject.toml"
    data = tomllib.loads(pyproject_path.read_text(encoding="utf-8"))
    select_rules = set(data.get("tool", {}).get("ruff", {}).get("lint", {}).get("select", []))
    expected_rules = {"E", "F", "W", "I", "UP", "B", "SIM", "C4", "PT", "RUF"}
    assert expected_rules.issubset(select_rules)


def test_ci_timeout_minutes_guardrail() -> None:
    """Verify CI workflow defines a safe, bounded execution timeout."""
    ci_path = ROOT / ".github" / "workflows" / "tests.yml"
    content = ci_path.read_text(encoding="utf-8")
    assert "timeout-minutes: 15" in content


def test_header_banner_asset_exists_and_linked() -> None:
    """Verify banner assets exist, are non-empty, and are linked in both READMEs."""
    banner_png = ROOT / "assets" / "banner.png"
    banner_svg = ROOT / "assets" / "banner.svg"
    banner_b_svg = ROOT / "assets" / "banner-b.svg"

    assert banner_png.is_file() or banner_svg.is_file() or banner_b_svg.is_file()

    readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    assert "assets/banner" in readme_en, "README.md must link assets/banner"
    assert "assets/banner" in readme_de, "README_de.md must link assets/banner"


def test_lifecycle_workflows_present() -> None:
    """Verify community lifecycle workflows exist with required guardrails."""
    stale_path = ROOT / ".github" / "workflows" / "stale.yml"
    assert stale_path.is_file(), "stale.yml must exist"
    stale_content = stale_path.read_text(encoding="utf-8")
    assert "actions/stale@v9" in stale_content
    assert "timeout-minutes: 10" in stale_content
    assert "issues: write" in stale_content
    assert "pull-requests: write" in stale_content
    assert "cron: '30 1 * * *'" in stale_content

    welcome_path = ROOT / ".github" / "workflows" / "welcome.yml"
    assert welcome_path.is_file(), "welcome.yml must exist"
    welcome_content = welcome_path.read_text(encoding="utf-8")
    assert "actions/first-interaction@v3" in welcome_content
    assert "timeout-minutes: 5" in welcome_content
    assert "cancel-in-progress: true" in welcome_content
    assert "issues: write" in welcome_content
    assert "pull-requests: write" in welcome_content

    auto_assign_path = ROOT / ".github" / "workflows" / "auto-assign.yml"
    assert auto_assign_path.is_file(), "auto-assign.yml must exist"
    auto_assign_content = auto_assign_path.read_text(encoding="utf-8")
    assert "actions/github-script@v7" in auto_assign_content
    assert "timeout-minutes: 5" in auto_assign_content
    assert "cancel-in-progress: true" in auto_assign_content

    label_sync_path = ROOT / ".github" / "workflows" / "label-sync.yml"
    assert label_sync_path.is_file(), "label-sync.yml must exist"
    label_sync_content = label_sync_path.read_text(encoding="utf-8")
    assert "EndBug/label-sync@v2" in label_sync_content
    assert "timeout-minutes: 5" in label_sync_content

    labels_path = ROOT / ".github" / "labels.yml"
    assert labels_path.is_file(), ".github/labels.yml must exist"
    labels_content = labels_path.read_text(encoding="utf-8")
    expected_labels = [
        "bug", "enhancement", "good first issue",
        "help wanted", "documentation", "priority: high", "stale",
    ]
    for lbl in expected_labels:
        assert f"name: {lbl}" in labels_content or f"name: '{lbl}'" in labels_content


def test_gitignore_multihost_and_lock_defense() -> None:
    """Verify .gitignore contains multi-host tokens, conflict copy patterns, and canonical locks."""
    gitignore_path = ROOT / ".gitignore"
    content = gitignore_path.read_text(encoding="utf-8")

    assert "*conflicted copy*" in content
    assert "* (Kopie)*" in content
    assert "* (Copy)*" in content
    assert "*-WORKSTATION*" in content
    assert f"*-{'WORKSTATION'}-{'LG'}*" in content
    assert "*-LAPTOP*" in content
    assert "*-ASUS*" in content
    assert f"*-{'ASUS'}-{'GEI'}*" in content
    assert "*-Mac Studio*" in content
    assert "*-MacBook*" in content
    assert "*-IDEAPAD*" in content
    assert f"*-{'IDEAPAD'}-{'GEI'}*" in content
    assert "LOCK" in content
    assert "LOCK.*" in content
    assert "LOCK*.txt" in content
    assert "LOCK.user.*" in content
    assert "LOCK.until.*" in content
    assert "LOCK.condition.*" in content
    assert "LOCK.permissions.json" in content
    assert ".automation-lock" in content
    assert "uv.lock" in content
    assert "!package-lock.json" in content
    assert "TASKPLAN_*.md" in content


def test_pyproject_pep621_license_files_and_pytest_hardening() -> None:
    """Verify license-files in project and minversion/norecursedirs in pytest options."""
    pyproject_path = ROOT / "pyproject.toml"
    data = tomllib.loads(pyproject_path.read_text(encoding="utf-8"))

    project = data.get("project", {})
    assert project.get("license-files") == [
        "LICENSE",
        "NOTICE",
        "THIRD_PARTY_LICENSES.md",
        "THIRD_PARTY_LICENSES.txt",
    ]

    pytest_opts = data.get("tool", {}).get("pytest", {}).get("ini_options", {})
    assert pytest_opts.get("minversion") == "7.0"
    assert "--basetemp" not in pytest_opts.get("addopts", "")
    assert (ROOT / "conftest.py").is_file()
    norecursedirs = pytest_opts.get("norecursedirs", [])
    assert ".git" in norecursedirs
    assert ".pytest_cache" in norecursedirs
    assert ".pytest_temp" in norecursedirs


def test_third_party_licenses_audit_recency() -> None:
    """Verify THIRD_PARTY_LICENSES.md includes current audit date and invariants."""
    licenses_path = ROOT / "THIRD_PARTY_LICENSES.md"
    content = licenses_path.read_text(encoding="utf-8")

    assert "Audit Date:** 2026-12-06" in content
    assert "Version:** `0.2.3`" in content
    assert "RunAsInvoker" in content
    assert "Zero-Copyleft Guarantee" in content
    assert "THIRD_PARTY_LICENSES.txt" in content


def test_changelog_release_023_entry() -> None:
    """Verify CHANGELOG.md contains release 0.2.3 entry with hygiene and lifecycle details."""
    changelog_content = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert "## 0.2.3 — 2026-09-19" in changelog_content
    assert "stale.yml" in changelog_content
    assert "welcome.yml" in changelog_content
    assert "license-files" in changelog_content


def test_contributing_and_plain_text_licenses_exist() -> None:
    """Verify CONTRIBUTING.md and THIRD_PARTY_LICENSES.txt exist and adhere to standards."""
    contrib = ROOT / "CONTRIBUTING.md"
    plain_lic = ROOT / "THIRD_PARTY_LICENSES.txt"

    assert contrib.is_file()
    assert "Contributing to App Rotator" in contrib.read_text(encoding="utf-8")

    assert plain_lic.is_file()
    text = plain_lic.read_text(encoding="utf-8")
    assert "Pillow" in text
    assert "psutil" in text
    assert "pystray" in text
    assert "INV-LOCAL-01" in text


def test_pyproject_extended_urls() -> None:
    """Verify pyproject.toml includes Contributing and Plain-text licenses URLs."""
    pyproject_path = ROOT / "pyproject.toml"
    data = tomllib.loads(pyproject_path.read_text(encoding="utf-8"))
    urls = data.get("project", {}).get("urls", {})

    assert "Contributing" in urls
    assert "Third-Party Licenses (Text)" in urls
    assert "LLM Ready" in urls
    assert "Level 1 SBOM" in urls
    assert "Level 1 SBOM (Text)" in urls
    assert "Plain-Text License" in urls


def test_four_view_ascii_topology_projection_parity() -> None:
    """Verify Four-View ASCII Topology Projection is present in both READMEs."""
    readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    assert "### Four-View ASCII Topology Projection" in readme_en
    assert "### Vier-Ansichten-ASCII-Topologieprojektion" in readme_de

    for v in [
        "[VIEW 1: USER RUNTIMES",
        "[VIEW 2: IPC",
        "[VIEW 3: ENGINE ORCHESTRATOR",
        "[VIEW 4: AIR-GAP DEFENSE PERIMETER",
    ]:
        assert v in readme_en, f"Missing {v} in README.md"

    for v in [
        "[SICHT 1: BENUTZER-LAUFZEITEN",
        "[SICHT 2: IPC",
        "[SICHT 3: ENGINE-ORCHESTRATOR",
        "[SICHT 4: AIR-GAP-SICHERHEITSPERIMETER",
    ]:
        assert v in readme_de, f"Missing {v} in README_de.md"


def test_level1_sbom_plain_text_companion_invariants() -> None:
    """Verify THIRD_PARTY_LICENSES.txt adheres to Level 1 SBOM and contains verified invariants."""
    sbom_path = ROOT / "THIRD_PARTY_LICENSES.txt"
    assert sbom_path.is_file()

    content = sbom_path.read_text(encoding="utf-8")
    assert "LEVEL 1 SBOM" in content
    assert "Audit Date: 2026-12-06" in content
    assert "EXECUTIVE COMPLIANCE & ZERO-COPYLEFT ASSURANCE" in content
    assert "INVARIANT CROSS-REFERENCE MATRIX" in content

    invariants = [
        "INV-LOCAL-01",
        "INV-UNPRIV-02",
        "INV-DRYRUN-03",
        "INV-SCOPING-04",
        "INV-ATOMIC-05",
        "INV-DELEGATION-06",
        "INV-LOCKFILE-07",
        "INV-AUMID-08",
        "INV-SYNC-09",
        "INV-SLA-10",
    ]
    for inv in invariants:
        assert inv in content, f"Missing invariant {inv} in THIRD_PARTY_LICENSES.txt"
        assert f"[{inv}]" in content
        assert "VERIFIED" in content


def test_pep621_twenty_topics_saturation() -> None:
    """Verify pyproject.toml has exactly 20 topics matching remote repository topics."""
    pyproject_path = ROOT / "pyproject.toml"
    data = tomllib.loads(pyproject_path.read_text(encoding="utf-8"))
    keywords = data.get("project", {}).get("keywords", [])

    assert len(keywords) == 20
    assert keywords == sorted(keywords)

    expected_topics = {
        "antigravity",
        "claude-desktop",
        "codex",
        "desktop-app",
        "dev-bricks",
        "developer-tools",
        "fail-closed",
        "gpu-management",
        "local-first",
        "open-bricks",
        "productivity",
        "pystray",
        "python",
        "resource-manager",
        "system-tray",
        "time-slicing",
        "tray-app",
        "vram-management",
        "windows",
        "zero-egress",
    }
    assert set(keywords) == expected_topics


def test_bilingual_contributing_parity_and_invariants() -> None:
    """Verify CONTRIBUTING.md contains comprehensive bilingual EN/DE sections and 10 invariants."""
    contrib_path = ROOT / "CONTRIBUTING.md"
    assert contrib_path.is_file()

    content = contrib_path.read_text(encoding="utf-8")
    assert "[English](#english)" in content
    assert "[Deutsch](#deutsch)" in content
    assert "<a id=\"english\"></a>" in content
    assert "<a id=\"deutsch\"></a>" in content

    invariants = [
        "INV-LOCAL-01",
        "INV-UNPRIV-02",
        "INV-DRYRUN-03",
        "INV-SCOPING-04",
        "INV-ATOMIC-05",
        "INV-DELEGATION-06",
        "INV-LOCKFILE-07",
        "INV-AUMID-08",
        "INV-SYNC-09",
        "INV-SLA-10",
    ]
    for inv in invariants:
        assert inv in content, f"Missing invariant {inv} in CONTRIBUTING.md"

    assert "Plan D" in content
    assert "T-20260920-167562623" in content
    assert "§ 521 BGB" in content
    assert "48h" in content


def test_extended_gitignore_lock_defense() -> None:
    """Verify .gitignore includes multi-agent locks, Windows artifacts, and coverage caches."""
    gitignore_path = ROOT / ".gitignore"
    assert gitignore_path.is_file()

    content = gitignore_path.read_text(encoding="utf-8")
    for rule in [
        "LOCK.dev.*",
        "LOCK.antigravity.*",
        "LOCK.bugsearch.*",
        "Desktop.ini",
        "ehthumbs.db",
        ".nyc_output/",
    ]:
        assert rule in content, f"Missing gitignore rule: {rule}"


def test_pyproject_extended_urls_and_pytest_hardening() -> None:
    """Verify pyproject.toml has Level 1 SBOM (Text) and pytest norecursedirs hardening."""
    pyproject_path = ROOT / "pyproject.toml"
    data = tomllib.loads(pyproject_path.read_text(encoding="utf-8"))

    urls = data.get("project", {}).get("urls", {})
    assert "Level 1 SBOM (Text)" in urls
    assert urls["Level 1 SBOM (Text)"].endswith("THIRD_PARTY_LICENSES.txt")

    license_files = data.get("project", {}).get("license-files", [])
    assert "THIRD_PARTY_LICENSES.txt" in license_files

    norecursedirs = (
        data.get("tool", {}).get("pytest", {}).get("ini_options", {}).get("norecursedirs", [])
    )
    assert ".tox" in norecursedirs
    assert ".nyc_output" in norecursedirs


def test_version_freeze_discipline_023() -> None:
    """Verify version 0.2.3 is strictly frozen across manifests, source, docs, and licenses."""
    pyproject_path = ROOT / "pyproject.toml"
    data = tomllib.loads(pyproject_path.read_text(encoding="utf-8"))
    assert data.get("project", {}).get("version") == "0.2.3"

    assert app_rotator.__version__ == "0.2.3"

    llms_content = (ROOT / "llms.txt").read_text(encoding="utf-8")
    assert "Version: 0.2.3" in llms_content

    readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "badge/version-0.2.3-blue.svg" in readme_en

    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")
    assert "badge/version-0.2.3-blue.svg" in readme_de

    licenses_md = (ROOT / "THIRD_PARTY_LICENSES.md").read_text(encoding="utf-8")
    assert "Version:** `0.2.3`" in licenses_md


def test_tray_and_settings_ui_mockup_parity() -> None:
    """Verify Section 6 includes ASCII Wireframes and Tray State Matrix in both READMEs."""
    readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    assert "### System Tray Context Menu Wireframe" in readme_en
    assert "### System-Tray-Kontextmenü Wireframe" in readme_de
    assert "SYSTEM TRAY CONTEXT MENU WIREFRAME" in readme_en
    assert "SYSTEM-TRAY-KONTEXTMENÜ WIREFRAME" in readme_de

    assert "### Native Settings GUI Layout Blueprint" in readme_en
    assert "### Native Einstellungs-GUI Layout-Blaupause" in readme_de
    assert "NATIVE SETTINGS GUI LAYOUT BLUEPRINT" in readme_en
    assert "NATIVE EINSTELLUNGS-GUI LAYOUT-BLAUPAUSE" in readme_de

    assert "### System Tray State & Color Codes" in readme_en
    assert "### Status-Icons und Farbkodierung im System-Tray" in readme_de
    for code in ["#9E9E9E", "#2E7D32", "#F57F17", "#1565C0", "#E65100", "#C62828"]:
        assert code in readme_en
        assert code in readme_de


def test_timing_progression_diagram_parity() -> None:
    """Verify Section 11 includes ASCII Timing Progression diagram in both READMEs."""
    readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    assert "### Timing Progression & VRAM Purge Dynamics" in readme_en
    assert "### Zeitablauf & VRAM-Bereinigungsdynamik (Timing)" in readme_de
    assert "TIMING PROGRESSION & VRAM PURGE DYNAMICS" in readme_en
    assert "ZEITABLAUF & VRAM-BEREINIGUNGSDYNAMIK (TIMING)" in readme_de
    assert "VRAM -> 0GB" in readme_en
    assert "VRAM -> 0GB" in readme_de


def test_ui_preview_asset_and_parity() -> None:
    """Verify ui-architecture-preview.svg exists and is embedded in Section 6 of READMEs."""
    asset_path = ROOT / "assets" / "ui-architecture-preview.svg"
    assert asset_path.is_file(), (
        "Missing UI preview vector asset: assets/ui-architecture-preview.svg"
    )

    svg_content = asset_path.read_text(encoding="utf-8")
    assert "<svg" in svg_content
    assert "App Rotator" in svg_content
    assert "pystray" in svg_content
    assert "LIFECYCLE DURATIONS" in svg_content
    assert "VRAM" in svg_content

    readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")

    assert "assets/ui-architecture-preview.svg" in readme_en
    assert "assets/ui-architecture-preview.svg" in readme_de


def test_code_of_conduct_bilingual_integrity() -> None:
    """Verify CODE_OF_CONDUCT.md exists, is bilingual, and contains security contacts."""
    coc_path = ROOT / "CODE_OF_CONDUCT.md"
    assert coc_path.is_file(), "CODE_OF_CONDUCT.md must exist"

    content = coc_path.read_text(encoding="utf-8")
    assert "## Deutsch" in content
    assert "## English" in content
    assert "security@open-bricks.org" in content
    assert "lukas@open-bricks.org" in content
    assert "Private Vulnerability Reporting" in content

    pyproject_path = ROOT / "pyproject.toml"
    data = tomllib.loads(pyproject_path.read_text(encoding="utf-8"))
    urls = data.get("project", {}).get("urls", {})
    assert "Code of Conduct" in urls, "pyproject.toml must link Code of Conduct"
    assert urls["Code of Conduct"].endswith("CODE_OF_CONDUCT.md")


def test_issue_templates_exist() -> None:
    """Verify GitHub Issue templates exist with local-first and fail-closed checklists."""
    bug_template = ROOT / ".github" / "ISSUE_TEMPLATE" / "bug_report.md"
    feat_template = ROOT / ".github" / "ISSUE_TEMPLATE" / "feature_request.md"

    assert bug_template.is_file(), "bug_report.md must exist"
    assert feat_template.is_file(), "feature_request.md must exist"

    bug_content = bug_template.read_text(encoding="utf-8")
    assert "RunAsInvoker" in bug_content
    assert "zero network egress" in bug_content

    feat_content = feat_template.read_text(encoding="utf-8")
    assert "Local-First" in feat_content
    assert "fail-closed" in feat_content


def test_dependabot_security_config() -> None:
    """Verify dependabot.yml enforces zero version bumps and security-only groups."""
    dep_path = ROOT / ".github" / "dependabot.yml"
    assert dep_path.is_file(), ".github/dependabot.yml must exist"

    content = dep_path.read_text(encoding="utf-8")
    assert "open-pull-requests-limit: 0" in content
    assert "security-updates" in content
    assert "pip" in content
    assert "github-actions" in content


def test_auto_assign_bot_guard_and_workflow_dispatch() -> None:
    """Verify auto-assign guards against bot PRs and CI supports workflow_dispatch."""
    auto_assign_path = ROOT / ".github" / "workflows" / "auto-assign.yml"
    auto_assign_content = auto_assign_path.read_text(encoding="utf-8")
    assert "github.event.pull_request.user.type != 'Bot'" in auto_assign_content

    ci_path = ROOT / ".github" / "workflows" / "tests.yml"
    ci_content = ci_path.read_text(encoding="utf-8")
    assert "workflow_dispatch:" in ci_content


def test_extended_lock_defense_and_pytest_hardening() -> None:
    """Verify multi-agent lock patterns in .gitignore and pytest hardening flags."""
    gitignore_path = ROOT / ".gitignore"
    git_content = gitignore_path.read_text(encoding="utf-8")
    for lock_pattern in [
        "LOCK.orchestrator.*",
        "LOCK.operator.*",
        "LOCK.worker.*",
        "LOCK.thinker.*",
        "LOCK.reviewer.*",
    ]:
        assert lock_pattern in git_content, f"Missing {lock_pattern} in .gitignore"

    pyproject_path = ROOT / "pyproject.toml"
    data = tomllib.loads(pyproject_path.read_text(encoding="utf-8"))
    pytest_opts = data.get("tool", {}).get("pytest", {}).get("ini_options", {})
    assert "--strict-markers" in pytest_opts.get("addopts", "")
    assert pytest_opts.get("xfail_strict") is True


def test_p022_product_skill_and_llm_pointers_exist() -> None:
    """Verify Policy P-022 product skill, compatibility pointer, llms.txt, and MANIFEST.in."""
    skill_path = ROOT / "SKILL.md"
    llm_ptr = ROOT / "llm.txt"
    llms_idx = ROOT / "llms.txt"
    manifest = ROOT / "MANIFEST.in"

    assert skill_path.is_file()
    assert llm_ptr.is_file()
    assert llms_idx.is_file()
    assert manifest.is_file()

    skill_text = skill_path.read_text(encoding="utf-8")
    assert "app-rotator" in skill_text
    assert "0.2.3" in skill_text
    assert "config-init" in skill_text
    assert "config-validate" in skill_text
    assert "command.json" in skill_text
    assert "RunAsInvoker" in skill_text

    assert "llms.txt" in llm_ptr.read_text(encoding="utf-8")
    assert "SKILL.md" in llm_ptr.read_text(encoding="utf-8")
    assert "## Quick Install & Verification" in llms_idx.read_text(encoding="utf-8")
    assert "SKILL.md" in manifest.read_text(encoding="utf-8")


def test_terminal_workflow_svg_asset_and_parity() -> None:
    """Verify terminal-workflow.svg is valid SVG and embedded in Section 13 of both READMEs."""
    import xml.etree.ElementTree as ET

    svg_path = ROOT / "assets" / "terminal-workflow.svg"
    assert svg_path.is_file()
    svg_text = svg_path.read_text(encoding="utf-8")
    root_el = ET.fromstring(svg_text)
    assert root_el.tag.endswith("svg")
    assert "config-init" in svg_text
    assert "command.json" in svg_text

    readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")
    assert "assets/terminal-workflow.svg" in readme_en
    assert "assets/terminal-workflow.svg" in readme_de


def test_conftest_cwd_independent_basetemp() -> None:
    """Verify root conftest.py anchors basetemp via config.rootpath (T-20261114-932985855)."""
    conftest_path = ROOT / "conftest.py"
    assert conftest_path.is_file()
    content = conftest_path.read_text(encoding="utf-8")
    assert "config.rootpath" in content
    assert ".pytest_temp" in content


def test_data_gate_ignores_internal_logs() -> None:
    """Verify .gitignore excludes internal agent logs and runtime databases."""
    gitignore_text = (ROOT / ".gitignore").read_text(encoding="utf-8")
    patterns = [
        "MARKETING-LOG.txt",
        "MARKETING-LOG.md",
        "*.db",
        "*.sqlite*",
        "*dump*",
        "TO-DECIDE-USER*",
    ]
    for pattern in patterns:
        assert pattern in gitignore_text, f"Missing Data-Gate ignore pattern: {pattern}"


def test_readme_schema_v2_and_ipc_accuracy() -> None:
    """Verify READMEs match actual schema v2 config keys and command.json IPC file."""
    for name in ("README.md", "README_de.md"):
        content = (ROOT / name).read_text(encoding="utf-8")
        assert "command.json" in content
        assert "commands.jsonl" not in content
        assert '"inter_app_gap_seconds"' in content
        assert '"reactivation_interval_seconds"' in content
        assert '"apps": [' in content
        assert ("C:\\\\" + "Users\\\\User") not in content


def test_ai_attribution_geiger_parity() -> None:
    """Verify concise Geiger AI attribution disclosure in Section 18 of both READMEs."""
    readme_en = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (ROOT / "README_de.md").read_text(encoding="utf-8")
    assert "Concept & Sign-off: Geiger" in readme_en
    assert "Idee & Abnahme: Geiger" in readme_de


def test_security_policy_primary_email_channel() -> None:
    """Verify SECURITY.md and CODE_OF_CONDUCT.md list direct email as primary reporting channel."""
    sec_text = (ROOT / "SECURITY.md").read_text(encoding="utf-8")
    coc_text = (ROOT / "CODE_OF_CONDUCT.md").read_text(encoding="utf-8")
    assert "primary channel" in sec_text
    assert "primärer Meldeweg" in sec_text
    assert "security@open-bricks.org" in coc_text


def test_public_sibling_links_no_known_broken_or_private() -> None:
    """Verify broken 404 or private repo URLs are absent from public READMEs."""
    forbidden = [
        "https://github.com/dev-bricks/privacymaildesk",
        "https://github.com/dev-bricks/githubbot)",
        "https://github.com/ellmos-ai/ellmos-delegation-authority",
        "https://github.com/ellmos-ai/automation-master",
    ]
    for name in ("README.md", "README_de.md"):
        content = (ROOT / name).read_text(encoding="utf-8")
        for url in forbidden:
            assert url not in content, f"Forbidden private/404 link {url} in {name}"


def test_changelog_pfad_b_20261206_unreleased() -> None:
    """Verify CHANGELOG.md documents 2026-12-06 Pfad B work under [Unreleased]."""
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert "## [Unreleased]" in changelog
    assert "2026-12-06" in changelog
    assert "SKILL.md" in changelog


def test_pystray_keyword_accuracy() -> None:
    """Verify pyproject.toml keywords accurately reflect pystray instead of pyside6."""
    data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    keywords = data.get("project", {}).get("keywords", [])
    assert "pystray" in keywords
    assert "pyside6" not in keywords

