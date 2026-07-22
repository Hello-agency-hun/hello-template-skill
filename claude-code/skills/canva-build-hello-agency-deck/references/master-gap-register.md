# AI-ready Master V2 capability register

Use this register during preflight. Do not pretend that an unsupported structure is automated; choose a safe fallback and record the decision.

## Implemented in the master

- `HA_CLIENT_OPENER`: pages 1–4, light/dark and icon/no-icon variants of one semantic opener.
- `HA_MAIN_SECTION_DIVIDER`: pages 5–8, four visual variants of one full-slide-centered divider.
- `HA_EMPHASIS_LIGHT` / `HA_EMPHASIS_DARK`: pages 17–18 with reusable purple and yellow lower-layer highlights.
- `HA_MODEL_4`: page 23, repeatable four-item sequence with continued numbering on duplicates.
- Mirrored hero safe zones: page 28/29/31 families provide text-left/image-right; page 30 is the hardened image-left/text-right mirrored variant. Its legacy image alt text may still name the former orientation, so geometry and this register override that alt-text layout key.
- `HA_RESEARCH_EVIDENCE_MATRIX`: page 58. The title is `Research evidence`; the subtitle describes source/date/caveat fields; table headers and the first sample row cover database, query, territory/Nice class, and date/result. Duplicate for more evidence rows.
- `HA_GANTT_4_MONTH`: page 57 with editable cell labels and separately movable/resizable pink duration bars.
- `HA_CLOSER`: page 66, mandatory ending for standalone decks.

## Runtime-resolved roles

- Pages 1–8 intentionally use shared semantic roles resolved by selected page plus exact page-local element IDs. Canva rejected assigning one duplicated autofill label across all variants; autofill lookup is therefore never a prerequisite.
- Page 30's physical geometry is authoritative for mirrored orientation.
- Page 58 table cells are addressed by their page-local cell IDs (`A1`–`D7`) because table cells do not expose a reliable reusable autofill schema.

## Remaining structural gaps and safe fallback

- No universal source/date/caveat component exists on every layout. Use page 58 for evidence-heavy sections or an existing small caption/source field; never insert unstyled text on top of a crowded layout.
- No single layout safely holds an unlimited competitor or research set. Duplicate the closest compatible page and preserve numbering/column roles.
- Exact per-font rendered character capacity remains language-dependent. Use `capacity-contracts.md`, render, and visually verify at 17 pt minimum.
- Official-logo collections require authoritative assets and manual distortion checks. Do not use generated logo substitutes.
- Canva cannot reliably edit every vector color or layer via MCP. Use existing colored shapes and controlled browser fallback when the requested operation is not exposed.
