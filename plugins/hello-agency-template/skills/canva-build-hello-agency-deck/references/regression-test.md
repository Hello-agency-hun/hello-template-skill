# Compact regression test

Run after changing the master, manifests, layout rules, or transaction workflow. Use a disposable copy, never the master itself.

1. Build a 10–15 page test deck containing: opener, main divider, long two-line headline, mixed bold/regular card, page-23 repeatable sequence, page-30 mirrored hero, page-38 KPI stack, page-49 caption cards, page-57 Gantt, page-58 research matrix, and closer.
2. Confirm every body field remains at least 17 pt, no headline collides with the next element, and dividers are geometrically centered at `(960, 540)`.
3. Replace at least one landscape, portrait, rounded-card, and full-bleed seed; verify crop, border, rounding, foreground layers, alt text, and no non-logo duplication.
4. Change one Gantt task/month label and resize/move one duration bar to a three-week span.
5. Populate one research row with source, query, territory/Nice class, date, result, and caveat; validate provenance.
6. Simulate transaction expiry after an `applied_draft` content batch: discard or invalidate the transaction, start a new one, rediscover IDs, and replay the saved operations. Operations already visible must be skipped as `skipped_already_applied`; unexpected state must stop as `conflict`.
7. Verify the recovered deck matches the intended preview exactly once: no duplicate text, assets, shapes, or pages; same page order and final count.
8. Commit content, then perform page insertion/reordering in a separate structural transaction. Confirm the closer remains last.
9. Run `python scripts/validate_project_state.py <manifest.json>`. The test passes only with zero errors and all warnings explicitly resolved.
