#!/usr/bin/env python3
"""Validate high-value Hello Agency presentation workflow invariants.

Usage: python scripts/validate_project_state.py path/to/project-manifest.json
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path


FINAL_STATES = {"committed", "merged"}


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: validate_project_state.py PROJECT_MANIFEST.json", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    data = json.loads(path.read_text(encoding="utf-8"))
    errors: list[str] = []
    warnings: list[str] = []

    if data.get("master", {}).get("design_id") != "DAHP_2UkSqc":
        errors.append("master.design_id must be DAHP_2UkSqc")

    slides = data.get("slides", [])
    for index, slide in enumerate(slides, 1):
        label = f"slide {index}"
        if not slide.get("layout_id", "").startswith("HA_"):
            errors.append(f"{label}: missing stable HA_ layout_id")
        if not slide.get("selection_rationale"):
            errors.append(f"{label}: missing layout selection rationale")
        body_pt = slide.get("body_font_pt")
        if body_pt is not None and body_pt < 17:
            errors.append(f"{label}: body_font_pt {body_pt} is below 17")
        if data.get("status") in FINAL_STATES and not slide.get("preview_verified"):
            errors.append(f"{label}: final state without verified preview")
        semantic = slide.get("semantic_type")
        if semantic == "KEY_VISUAL" and slide.get("body_paragraphs", 0) > 0:
            errors.append(f"{label}: KEY_VISUAL contains body paragraphs")
        if semantic == "MAIN_SECTION_DIVIDER" and slide.get("body_paragraphs", 0) > 0:
            errors.append(f"{label}: MAIN_SECTION_DIVIDER contains body paragraphs")

    if data.get("mode") == "standalone_deck":
        if not slides or slides[-1].get("layout_id") != "HA_CLOSER":
            errors.append("standalone_deck must end with HA_CLOSER")
    elif data.get("mode") == "insertable_chapter":
        if any(s.get("layout_id") == "HA_CLOSER" for s in slides):
            warnings.append("insertable_chapter contains HA_CLOSER; verify explicit request")

    assets = data.get("assets", [])
    reusable = [a.get("asset_id") for a in assets if a.get("asset_id") and not a.get("repeat_allowed")]
    for asset_id, count in Counter(reusable).items():
        if count > 1:
            errors.append(f"non-repeatable asset {asset_id} is used {count} times")
    if data.get("status") in FINAL_STATES:
        for asset in assets:
            if asset.get("crop_qa") != "pass":
                errors.append(f"asset for slide {asset.get('slide')} lacks passing crop QA")

    transaction_state = data.get("transaction", {}).get("state")
    if data.get("status") in FINAL_STATES and transaction_state not in FINAL_STATES:
        errors.append("final project status requires committed or merged transaction state")

    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        return 1
    print("Hello Agency project-state validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
