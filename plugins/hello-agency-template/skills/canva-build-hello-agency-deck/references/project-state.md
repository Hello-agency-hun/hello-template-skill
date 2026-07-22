# Project state, QA, and insertion workflow

Maintain a project manifest during any multi-step deck build. Store it in the active workspace when filesystem access is available; otherwise keep the same structure in task state.

## Required state

- `project_id`, mode (`standalone_deck` or `insertable_chapter`), master design ID and compatibility version.
- Per slide: purpose, semantic type, `layout_id`, source master page, selection rationale, text budget, element IDs, frame IDs, QA status, and `keep|revise|merge|remove` decision.
- Per visual: prompt/source, frame ratio, focal safe zone, generation job ID, Canva asset ID, license/source, deduplication status, and crop-QA status.
- Transaction: design ID, transaction ID, logical batch, `draft|awaiting_approval|committed|expired|replayed|merged|cancelled`, opened/closed timestamps, and last verified page.
- Operation batches: stable batch ID, purpose, status, ordered replayable operations, page ID, element ID, old/new value, asset ID, preconditions, result, and preview evidence. Conform to `operation-log.schema.json`.
- Research: source/database, URL, exact query, access date, territory, Nice class, search type, result, caveat, and approval/provenance state. Conform to `research-provenance.schema.json`.
- Generation jobs: one record per visual slot, queue state, attempt count, provider job ID, output, Canva asset ID, retry time, and failure reason.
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

## Replayable transaction batches

1. Prepare the full ordered operation list before the Canva call. Capture the current value/geometry and a precondition fingerprint for every target.
2. Keep content, image, and structural operations in separate batches. A content batch must be committed before page deletion, copying, insertion, reordering, source-chapter cleanup, or final page-count work begins.
3. After every operation call, record the returned result and preview URL. Mark a batch `applied_draft` only when every required operation reports success; mark it `committed` only after Canva confirms commit.
4. Before a user-feedback pause, either commit an approved batch or persist the complete operation list and previews. An open transaction ID alone is not a checkpoint.
5. Treat invalid/closed transaction IDs, explicit expiry responses, or a server failure after a previously valid call as possible expiry. Start a fresh transaction, rediscover elements, and compare preconditions.
6. Replay only an uncommitted batch. Skip an operation when its desired new value is already present; stop on an unexpected third value, missing page, or ambiguous element instead of duplicating or overwriting.
7. Link the expired transaction and replacement transaction in `transaction_history`, then mark the replacement batch `replayed`. Verify the same visual result, page order, and page count.
8. Never retry a commit blindly. If commit outcome is unknown, re-read the design first and reconcile the operation manifest against actual state.

The invariant is idempotence: replaying an interrupted batch produces the same visible deck once, without duplicate text, assets, shapes, or pages.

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

## Project closeout

At `committed` or `merged`, save a short learning report: layouts used, capacity exceptions, rejected/replayed operations, generation retries, unresolved master gaps, user corrections, and concrete reusable improvements. Do not promote project-specific client facts into the global skill.
