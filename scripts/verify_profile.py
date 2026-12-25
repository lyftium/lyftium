#!/usr/bin/env python3
"""Cold-start SVG/PNG asset, editorial guardrail, and privacy verifier for lyftium-profile."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import struct
from typing import Any
import xml.etree.ElementTree as ET

REPO_ROOT = Path(__file__).resolve().parent.parent

_EDITORIAL_BANNED = (
    ("Sub" + "jects:", "Subjects heading"),
    ("## Abs" + "tract", "Abstract heading"),
    ("paris-" + "based", "city-based phrasing"),
)


def _check_agents_md() -> dict[str, Any]:
    agents_path = REPO_ROOT / "AGENTS.md"
    if not agents_path.is_file():
        return {"ok": False, "error": "AGENTS.md missing"}
    text = agents_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    missing: list[str] = []
    checked: list[str] = []
    for token in re.findall(r"`([^`\n]+)`", text):
        candidate = token.strip().rstrip("/")
        if "/" not in candidate or candidate.startswith(("http://", "https://", "/")):
            continue
        if any(ch in candidate for ch in ("*", "{", "}", " ", "<", ">")):
            continue
        if (REPO_ROOT / candidate).exists():
            checked.append(candidate)
        else:
            missing.append(candidate)
    return {
        "ok": len(lines) <= 60 and not missing,
        "line_count": len(lines),
        "checked_paths": len(checked),
        "missing_paths": missing,
    }


def _check_assets_and_parity() -> dict[str, Any]:
    readme_path = REPO_ROOT / "README.md"
    assets_dir = REPO_ROOT / "assets"
    if not readme_path.is_file() or not assets_dir.is_dir():
        return {"ok": False, "error": "README.md or assets/ missing"}

    readme_text = readme_path.read_text(encoding="utf-8")
    referenced = set(re.findall(r"assets/[A-Za-z0-9_.-]+", readme_text))
    actual_files = {f"assets/{p.name}" for p in assets_dir.iterdir() if p.is_file()}

    missing_refs = sorted(referenced - actual_files)
    orphaned_assets = sorted(actual_files - referenced)

    svg_checks: dict[str, Any] = {}
    png_checks: dict[str, Any] = {}
    asset_issues: list[str] = []

    for path in sorted(assets_dir.iterdir()):
        if not path.is_file():
            continue
        suffix = path.suffix.lower()
        if suffix == ".svg":
            try:
                root = ET.fromstring(path.read_text(encoding="utf-8"))
                is_svg = root.tag.split("}")[-1].lower() == "svg"
                view_box = root.attrib.get("viewBox", "")
                if not is_svg or not view_box:
                    asset_issues.append(f"Invalid SVG metadata in {path.name}")
                svg_checks[path.name] = {"ok": is_svg and bool(view_box), "viewBox": view_box}
            except ET.ParseError as exc:
                asset_issues.append(f"SVG parse error in {path.name}: {exc}")
                svg_checks[path.name] = {"ok": False, "error": str(exc)}
        elif suffix == ".png":
            data = path.read_bytes()
            valid_sig = len(data) >= 24 and data[:8] == b"\x89PNG\r\n\x1a\n"
            width, height = (0, 0)
            if valid_sig:
                width, height = struct.unpack(">II", data[16:24])
            valid_png = valid_sig and width > 0 and height > 0
            if not valid_png:
                asset_issues.append(f"Invalid PNG header/dimensions in {path.name}")
            png_checks[path.name] = {"ok": valid_png, "width": width, "height": height}

    ok = (
        not missing_refs
        and not orphaned_assets
        and not asset_issues
        and len(referenced) > 0
    )
    return {
        "ok": ok,
        "referenced_count": len(referenced),
        "missing_refs": missing_refs,
        "orphaned_assets": orphaned_assets,
        "svg": svg_checks,
        "png": png_checks,
        "issues": asset_issues,
    }


def _check_privacy() -> dict[str, Any]:
    """Privacy check delegated to the hash-based clean-room gate (working tree).

    The gate stores markers only as salted hashes, so this verifier no longer
    carries any identifier list. Output lists paths and opaque marker ids only.
    """
    import subprocess
    import sys

    gate = Path(__file__).resolve().parent / "clean_room_gate.py"
    proc = subprocess.run(
        [sys.executable, str(gate), "--repo", str(REPO_ROOT)],
        capture_output=True,
        text=True,
    )
    hits = [line for line in proc.stdout.splitlines() if line.startswith("FAIL ")]
    # Editorial rule kept from the previous verifier (not a confidential marker).
    for path in sorted(REPO_ROOT.rglob("*")):
        if path.is_file() and ".git" not in path.parts and path.suffix.lower() in {
            ".html", ".md", ".txt", ".xml", ".yml", ".yaml", ".py", ".toml", ".json", ".jsonl", ".svg",
        }:
            if "fail-" + "closed" in path.read_text(encoding="utf-8", errors="ignore").lower():
                hits.append(f"{path.relative_to(REPO_ROOT)} (editorial rule)")
    if proc.returncode not in (0, 1):
        hits.append(f"clean-room gate error (exit {proc.returncode})")
    return {"ok": proc.returncode == 0 and not hits, "matches": hits}


def _check_editorial_and_privacy() -> dict[str, Any]:
    readme_path = REPO_ROOT / "README.md"
    readme_text = readme_path.read_text(encoding="utf-8")
    readme_lines = readme_text.splitlines()
    issues: list[str] = []

    if len(readme_lines) > 140:
        issues.append(f"README.md too long: {len(readme_lines)} lines (limit 140)")
    if "## About me" not in readme_text:
        issues.append("Missing required '## About me' heading")
    if "\u2014" in readme_text:
        issues.append("Em-dash found in README.md")

    lowered = readme_text.lower()
    for pattern, label in _EDITORIAL_BANNED:
        if pattern.lower() in lowered:
            issues.append(f"Banned editorial pattern present: {label}")

    privacy = _check_privacy()
    if not privacy["ok"]:
        issues.extend(privacy["matches"] or ["clean-room gate failed"])

    return {
        "ok": not issues,
        "readme_lines": len(readme_lines),
        "issues": issues,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify lyftium GitHub profile repository.")
    parser.add_argument("--out", type=Path, default=Path("/tmp/lyftium_profile_proof"))
    args = parser.parse_args(argv)

    checks = {
        "agents_md": _check_agents_md(),
        "assets_and_parity": _check_assets_and_parity(),
        "editorial_and_privacy": _check_editorial_and_privacy(),
    }
    report = {"ok": all(bool(item.get("ok")) for item in checks.values()), "checks": checks}

    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
