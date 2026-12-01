#!/usr/bin/env python3
"""Validate all README links, SVG XML/GitHub-safety, PNG transparency, and workflow YAML."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from lxml import etree
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
ASSETS = ROOT / "assets"
WORKFLOW = ROOT / ".github" / "workflows" / "profile-3d.yml"


def validate_svgs() -> list[str]:
    errors: list[str] = []
    svg_files = sorted(ASSETS.glob("*.svg"))
    if not svg_files:
        return ["No SVG files found in assets/"]

    for svg in svg_files:
        raw = svg.read_text(encoding="utf-8")
        try:
            doc = etree.fromstring(raw.encode("utf-8"))
        except etree.XMLSyntaxError as exc:
            errors.append(f"SVG XML error in {svg.name}: {exc}")
            continue

        if "viewBox" not in doc.attrib:
            errors.append(f"SVG missing viewBox attribute: {svg.name}")

        lowered = raw.lower()
        for forbidden in ("<script", "javascript:", "onload=", "onclick=", "<foreignobject"):
            if forbidden in lowered:
                errors.append(f"GitHub-unsafe SVG construct '{forbidden}' in {svg.name}")

        size_kb = svg.stat().st_size / 1024.0
        if size_kb > 250:
            errors.append(f"SVG unusually large ({size_kb:.1f} KB): {svg.name}")

    print(f"[OK] Validated {len(svg_files)} SVG files in assets/")
    return errors


def validate_pngs() -> list[str]:
    errors: list[str] = []
    png_files = sorted(ASSETS.glob("*.png"))
    if not png_files:
        return ["No PNG files found in assets/"]

    for png in png_files:
        try:
            with Image.open(png) as img:
                if img.mode != "RGBA":
                    errors.append(f"PNG is {img.mode}, expected RGBA transparency: {png.name}")
                else:
                    alpha = img.getchannel("A")
                    min_a, max_a = alpha.getextrema()
                    if min_a > 20:
                        errors.append(f"PNG lacks transparent background (min alpha={min_a}): {png.name}")
                size_kb = png.stat().st_size / 1024.0
                if size_kb > 1024:
                    errors.append(f"PNG too heavy ({size_kb:.1f} KB > 1 MB): {png.name}")
        except Exception as exc:
            errors.append(f"PNG read failure {png.name}: {exc}")

    print(f"[OK] Validated {len(png_files)} transparent RGBA PNG files in assets/")
    return errors


def validate_readme() -> list[str]:
    errors: list[str] = []
    if not README.exists():
        return ["README.md is missing"]

    text = README.read_text(encoding="utf-8")
    # Check local asset references in markdown & HTML
    local_refs = set(
        re.findall(r'(?:src|href)=["\'](\./assets/[^"\']+|assets/[^"\']+)["\']', text)
        + re.findall(r'!\[[^\]]*\]\((\./assets/[^)]+|assets/[^)]+)\)', text)
    )
    if not local_refs:
        errors.append("No local asset references found in README.md")

    for ref in sorted(local_refs):
        clean = ref.lstrip("./")
        target = ROOT / clean
        if not target.exists():
            errors.append(f"Missing referenced asset in README.md: {ref}")

    # Verify alt attributes on HTML <img> tags
    for tag in re.findall(r"<img\b[^>]*>", text):
        if "alt=" not in tag:
            errors.append(f"<img> tag missing alt attribute: {tag[:80]}")

    # Check for forbidden placeholder patterns or dead forensic-ai GitHub link
    if "forensic-ai-deepfake-detection" in text:
        errors.append("Dead GitHub link forensic-ai-deepfake-detection found in README.md")
    if "YOUR_USERNAME" in text or "TODO" in text:
        errors.append("Unresolved placeholder text found in README.md")

    print(f"[OK] Validated README.md ({len(local_refs)} local asset references)")
    return errors


def validate_workflow() -> list[str]:
    errors: list[str] = []
    if not WORKFLOW.exists():
        return ["Workflow .github/workflows/profile-3d.yml is missing"]

    raw = WORKFLOW.read_text(encoding="utf-8")
    for required in (
        "yoshi389111/github-profile-3d-contrib",
        "contents: write",
        "secrets.GITHUB_TOKEN",
        "github.repository_owner",
        "schedule:",
        "workflow_dispatch:",
    ):
        if required not in raw:
            errors.append(f"Workflow missing required field '{required}'")

    if re.search(r"ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}", raw):
        errors.append("Potential hardcoded GitHub token detected in workflow!")

    print("[OK] Validated .github/workflows/profile-3d.yml")
    return errors


def main() -> int:
    errors: list[str] = []
    errors.extend(validate_svgs())
    errors.extend(validate_pngs())
    errors.extend(validate_readme())
    errors.extend(validate_workflow())

    if errors:
        print("\nVALIDATION FAILED:")
        for err in errors:
            print("  -", err)
        return 1

    print("\nALL VALIDATION CHECKS PASSED!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
