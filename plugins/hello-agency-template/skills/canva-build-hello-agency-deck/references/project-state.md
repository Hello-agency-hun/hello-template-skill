# Project state, QA, and insertion workflow

Maintain a project manifest during any multi-step deck build. Store it in the active workspace when filesystem access is available; otherwise keep the same structure in task state.

## Required state

- `project_id`, mode (`standalone_deck` or `insertable_chapter`), master design ID and compatibility version.
- Per slide: purpose, semantic type, `layout_id`, source master page, selection rationale, text budget, element IDs, frame IDs, QA status, and `keep|revise|merge|remove` decision.
- Per visual: prompt/source, frame ratio, focal safe zone, generation job ID, Canva asset ID, license/source, deduplication status, and crop-QA status.
- Transaction: design ID, transaction ID, logical batch, `draft|awaiting_approval|committed|merged|cancelled`, and last verified page.
- Insertion: destination design ID, requested insertion point, expected and actual final page count, final order check, and closer preservation.

## Checkpoints

1. `preflight_complete`: master and required layout families verified.
2. `narrative_approved`: every page has a purpose and layout rationale.
3. `content_draft`: text edited; placeholders and overflow checked.
4. `awaiting_content_approval`: every changed page has a preview/contact sheet and issue list.
5. `content_committed`: commit succeeded and direct Canva link recorded.
6. `visual_draft`: all intended images inserted, deduplicated, and crop-checked.
7. `awaiting_visual_approval`: complete changed-page preview package shown.
8. `committed`: final save succeeded.
9. `merged`: optional chapter insertion, order, final count, and destination closer verified.

Never report a later state before its required operation succeeds. Detect and resume an open transaction before starting a new batch; if it cannot be resumed safely, cancel it explicitly and restart from the last committed checkpoint.

## Semantic QA

For every page answer:

1. Does it add a new claim, proof, method, decision, or purposeful transition?
2. Does copy density match its semantic type?
3. Is the selected layout within capacity at 17 pt or above?
4. Does it repeat the previous page?
5. Should it be kept, revised, merged, or removed?

A sparse key visual or divider can pass. A key visual expanded into body copy fails.

## Visual QA

Retrieve a preview for every changed page and check clipping, hierarchy, crop, text–image collision, layer order, frame balance, duplicate imagery, excessive empty space, crowding, logo distortion, and section boundaries. Present a complete preview set or contact sheet plus a concise issue list before asking for save approval.

## Insertable chapters

Do not append `HA_CLOSER` by default. Insert the approved pages at the exact requested position, preserve the destination deck's closing slide, then verify the actual page count and order. Use the Canva API where supported and a controlled browser fallback for page duplication, deletion, reordering, or multi-page insertion when required. Re-read the final design after the fallback.
