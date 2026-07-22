# Hello Agency template system

## Preservation rules

- Work in a copied project deck, never in the original brand template or AI-ready master.
- Preserve the template's typography scale. Change layouts instead of shrinking type aggressively.
- Keep body copy left-aligned unless the layout explicitly centers emphasized content. Never justify text.
- Keep black Hello brand elements black.
- Recolor complementary vectors and icons only when adapting the deck to a client brand.
- Treat rulers and guides as part of the layout system.

## Rich-text hierarchy

- Read the original text regions before editing. Region boundaries often encode deliberate hierarchy, such as bold title plus regular descriptor, or uppercase eyebrow plus larger headline.
- Preserve region-level emphasis by replacing each region's text separately. Whole-element replacement is unsafe when the element contains mixed formatting.
- Follow the source ordering and emphasis rules instead of inventing a new hierarchy from the replacement copy.
- Preserve the number and purpose of levels in image captions and cards. A two-level caption must remain a two-level caption.
- Never use whole-element `format_text` when the transaction returns more than one region. See `text-risk-inventory.md` for the protected master patterns.

## Text geometry and overflow

- Record original text-box positions and dimensions before replacement, then compare them with the post-edit response.
- Treat `headline.top + headline.height >= body.top` as a collision requiring correction.
- Preserve the original gutter between vertically stacked text elements when possible.
- Resolve fit problems by shortening copy, then modestly reducing type, repositioning the following box, adjusting body size/line height, or selecting another layout.
- Use screenshots to verify the final rendered result. Operation success does not prove that the layout remains intact.
- Give special attention to long headlines, full-bleed copy cards, dense grids, and any element whose source contains multiple formatted regions.
- Check separator lines as collision targets, not only neighboring text boxes. A wrapped title can cross a rule even when the subtitle is moved down.
- Use the tested page-family sizes and positions in `text-risk-inventory.md` before inventing new geometry.

## Frame fidelity

- Fill original Canva frames rather than covering them with new rectangles.
- Preserve exact position, dimensions, mask, crop behavior, focal framing, corner radius, stroke, rotation, and transparency.
- Keep original stacking order. Text, labels, badges, numbers, icons, and annotations placed above a frame must remain above the replacement image.
- Treat the purple and yellow rectangles on pages 17–18 as semantic emphasis layers. Reuse, move, and resize them only after the statement layout is final; keep them directly behind the selected words and below the statement text.
- Treat the cloud-and-grass artwork as disposable Canva placeholder UI.

## Editability policy

- The current V2 master has 66 pages. The former usage-guidance and sustainability-reference pages have been removed.
- Pages 1–4 are one client-opener semantic family (`HA_CLIENT_OPENER`) expressed as light/dark and icon/no-icon visual variants.
- Pages 5–8 are one main-section-divider family (`HA_MAIN_SECTION_DIVIDER`) expressed with the same visual variants. They are not alternate client openers and must not carry detailed content.
- Pages 15–16 are lower-level section transitions (`HA_SECTION_TRANSITION`).
- Pages 1–64 are usable layout pages according to the tiers in `layout-catalog.md`.
- Page 65 is a restricted commercial-offer layout; use it only for an explicit offer or pricing-table request.
- Page 66 is mandatory and unchanged for a standalone Hello Agency deck. It is optional for an insertable chapter, which must preserve the destination deck's own closing slide.
- Prioritize useful fields over exhaustive labeling because the design has a practical 500-field autofill ceiling.
- The text autofill labels on pages 1–8 are intentionally omitted: visual variants share semantic roles and are edited by exact page-local element IDs. This frees 20 redundant fields without changing appearance or editability.
- Direct image editing by `element_id` is sufficient; image slots do not all need dataset labels.
- Missing image autofill labels do not imply that nearby text is unimportant. Inspect empty-region shapes visually before classifying them as decorative.
- Empty-region shapes may also encode functional data, such as the pink duration bars on page 57. Preserve their layer order and edit their position/width as schedule geometry rather than treating them as decorative fills.
- Page 23 is a repeatable four-item sequence. When content exceeds four items, duplicate the full page and continue the numbering while preserving every badge/text group and the title/separator geometry.
- Page 30 is the mirrored hero-safe-zone variant: preserve its image-left/text-right geometry even though the seed image's legacy alt text may still describe the former right-image orientation.
- Page 58 is the dedicated research-evidence matrix. Treat its table cells as semantic evidence fields and pair them with a validated research-provenance record.

## Semantic contracts

- `CLIENT_OPENER`: client name and optional short subtitle; one per standalone deck.
- `MAIN_SECTION_DIVIDER`: major chapter boundary; minimal copy and exact two-axis title centering.
- `SECTION_TRANSITION`: lower-level transition inside a chapter.
- `KEY_VISUAL`: one- or two-line headline plus dominant image; no body expansion.
- `CONTENT`: claim, evidence, method, comparison, audience relevance, or detailed explanation.

Choose layouts by semantic contract and capacity, not by apparent empty space. If detailed copy does not fit a content layout at 17 pt body size, split the material or select another layout.

## Verified identifiers

- AI-ready master V2 design: `DAHP_2UkSqc`
- Shared Canva folder: `FAHQAkWUl2U` (`Hello Agency – AI Masters`), https://www.canva.com/folder/FAHQAkWUl2U
- Legacy master design: `DAHP9MhUpyU`
- Neutral seed asset: `MAHP9ae86Fw`
- V2 contains 96 editable seed fills with structured `HA_V2|` alt metadata; the current 66-page structure, page-17/18 emphasis-layer geometry, page-30 mirrored hero, and page-58 research matrix were re-audited on 2026-07-22.
- On a newly installed machine, verify the canonical design by ID first. If unavailable, list the shared folder and resolve the exact 66-page title `Hello Agency – AI Ready Master V2`; never fall back to a similarly named copy without checking its page count.
- Use `layout-catalog.md` and `frame-inventory.md` as the current page map. The older workspace placeholder manifest uses pre-V2 page numbering and is geometry evidence only.
