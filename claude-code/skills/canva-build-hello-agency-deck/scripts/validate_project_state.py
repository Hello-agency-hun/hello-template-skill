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
OPEN_BATCH_STATES = {"planned", "applied_draft", "awaiting_approval", "expired", "failed"}
OPEN_GENERATION_STATES = {"queued", "running", "rate_limited"}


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

    batches = data.get("operation_batches", [])
    batch_ids = [batch.get("batch_id") for batch in batches]
    for batch_id, count in Counter(batch_ids).items():
        if batch_id and count > 1:
            errors.append(f"duplicate operation batch_id {batch_id}")
    for batch in batches:
        batch_id = batch.get("batch_id", "<missing>")
        operations = batch.get("operations", [])
        orders = [operation.get("order") for operation in operations]
        if orders != list(range(1, len(orders) + 1)):
            errors.append(f"batch {batch_id}: operation order must be contiguous from 1")
        for operation in operations:
            if not operation.get("page_id") or not operation.get("element_id"):
                errors.append(f"batch {batch_id}: operation lacks page_id or element_id")
            if "old_value" not in operation or "new_value" not in operation:
                errors.append(f"batch {batch_id}: operation lacks old_value or new_value")
        if data.get("status") in FINAL_STATES and batch.get("status") in OPEN_BATCH_STATES:
            errors.append(f"batch {batch_id}: final project contains unfinished operation batch")

    history = data.get("transaction_history", [])
    history_by_id = {item.get("transaction_id"): item for item in history if item.get("transaction_id")}
    for item in history:
        if item.get("state") == "expired":
            replacement = item.get("replacement_transaction_id")
            if not replacement or replacement not in history_by_id:
                errors.append(f"expired transaction {item.get('transaction_id')} lacks recorded replacement")
            elif history_by_id[replacement].get("state") not in {"replayed", "committed"}:
                errors.append(f"replacement transaction {replacement} is not replayed or committed")

    jobs = data.get("generation_jobs", [])
    job_keys = [job.get("job_key") for job in jobs]
    for job_key, count in Counter(job_keys).items():
        if job_key and count > 1:
            errors.append(f"duplicate generation job_key {job_key}")
    if data.get("status") in FINAL_STATES:
        for job in jobs:
            if job.get("state") in OPEN_GENERATION_STATES:
                errors.append(f"generation job {job.get('job_key')} is unfinished in final project")

    for record in data.get("research", []):
        record_id = record.get("record_id", "<missing>")
        if not record.get("source_name") or not record.get("accessed_at"):
            errors.append(f"research {record_id}: missing source_name or accessed_at")
        if record.get("kind") in {"database_search", "trademark_screening"}:
            for field in ("query", "territory", "search_type", "caveat"):
                if not record.get(field):
                    errors.append(f"research {record_id}: missing {field}")
        if record.get("kind") == "official_logo":
            if not record.get("source_url") or record.get("official_asset") is not True:
                errors.append(f"research {record_id}: official logo lacks authoritative source")

    insertion = data.get("insertion")
    if insertion and data.get("status") == "merged":
        if insertion.get("expected_final_page_count") != insertion.get("actual_final_page_count"):
            errors.append("merged chapter final page count does not match expectation")
        if insertion.get("order_verified") is not True:
            errors.append("merged chapter page order was not verified")
        if insertion.get("closer_preserved") is not True:
            errors.append("merged chapter did not verify destination closer preservation")

    if data.get("status") in FINAL_STATES and not data.get("final_report"):
        warnings.append("final project has no learning report")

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
