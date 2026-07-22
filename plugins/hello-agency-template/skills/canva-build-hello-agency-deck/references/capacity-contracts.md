# Content-capacity contracts

Apply these gates before writing into Canva and again after rendering.

## Global limits

- Normal body copy must remain at least 17 pt on a 1920×1080 slide.
- Prefer the source font size. A reduction is a last fit correction, not a content strategy.
- Hungarian copy requires extra margin for long compounds and suffixes. Stress-test with words such as `infrastruktúra-szolgáltatás`, `skálázhatóság`, and `védjegy-adatbázis`.
- A text field exceeds capacity when it clips, collides, crosses a separator or safe zone, drops below 17 pt, or needs a materially different hierarchy.
- Overflow resolution order: edit for clarity, use safe horizontal space, choose a higher-capacity layout, split the page, then make a modest type adjustment. Never solve requested detail by shrinking below the minimum.

## Semantic budgets

| Type | Copy budget | Overflow action |
|---|---|---|
| `CLIENT_OPENER` | Client name up to two lines; subtitle up to two short lines | Reduce client-name type modestly, then shorten subtitle. Never add body copy. |
| `MAIN_SECTION_DIVIDER` | One centered title, up to three lines; optional short subtitle | Reduce title modestly and recenter. Move detailed explanation to the next content slide. |
| `SECTION_TRANSITION` | Short transition title; no evidence or paragraphs | Follow with a content slide. |
| `KEY_VISUAL` | One- or two-line headline; only the layout's designed support copy | Preserve image dominance. Move explanation to a separate content slide. |
| `CONTENT` | Use the chosen family's field and item limits | Change layout or split content. |

## Repeatable four-item contract

`HA_NUMBERED_MODEL_4` has exactly four item groups per page. Each group retains a short bold label and a regular explanation. For more items, duplicate the page and continue numbers `05`–`08`, then `09`–`12`. The duplicated page keeps equal spacing, title/separator clearance, and the same typography; it is not compressed.

## Preflight record

For every target field record `recommended_chars`, `max_chars`, `recommended_lines`, `max_lines`, `minimum_font_pt`, `fixed_or_flexible_height`, and `overflow_fallback`. When an exact field value is not yet measured, mark it `unverified` and require a rendered stress test before production use.
