# Text-risk inventory

Read this reference before formatting mixed-region text, inserting long titles, or editing text rendered inside shapes.

## Whole-element `format_text` protection

The current 66-page master contains 45 multi-region elements across these MCP page indices:

| Pages | Count | Pattern | Rule |
|---|---:|---|---|
| 13 | 8 | Bold card label + regular descriptor | Replace each region separately; never use whole-element `format_text`. |
| 14 | 6 | Bold card label + regular descriptor | Same as page 13. |
| 15–16 | 1 each | `HELLO` + `Agency` footer wordmark | Static brand element; do not edit or format. |
| 23, 25, 26 | 4 each | Small `bodytext 1` label + regular body | Replace the label and body separately. Preserve formatting, but never leave `bodytext 1` in a project deck. |
| 37 | 1 | Two differently emphasized paragraphs | Preserve paragraph-level styling. |
| 49 | 3 | Bold title-like card label + regular caption body | Replace the two regions separately with exact `find_and_replace_text`; never use whole-element `replace_text` or `format_text`. Match each caption to its badge and frame. |
| 50 | 1 | Inline emphasized phrases in a long paragraph | Use exact `find_and_replace_text`; never flatten formatting. |
| 51 | 2 | Two-level model titles | Preserve bold/regular line hierarchy. |
| 52–54 | 1 each | `Censydiam` + `Target Group Model` | Preserve two-level hierarchy. |
| 56 | 5 | Date number + ordinal suffix + month | Protect superscript/suffix styling; replace regions separately. |
| 66 | 2 | Two-level closing statement and `HELLO` + `Agency` wordmark | Static closing-slide hierarchy; copy the page unchanged and do not edit or format these elements. |

Region count is a warning boundary, not proof that a box is ordinary text. Whole-element `format_text` applies the requested property to every region and can make descriptors bold, remove hierarchy, or destroy ordinal styling.

## Long-title safety profiles

Use the available horizontal space before shrinking type. The AI-ready master uses these corrected reusable title widths:

- Pages 5–8 main section dividers (`HA_MAIN_SECTION_DIVIDER`): title band x=100, width=1720 px, horizontal text alignment centered. The master baseline is top=278.6, height=522.8, whose element center is exactly `(960, 540)`. Derived copies may return a different rendered height after replacement or formatting; always calculate `top=(1080-height)/2` from the returned height and reposition the element. Do not vertically resize through MCP. Preserve exact two-axis centering for one-line and wrapped titles of any length; only reduce font size after the full symmetric band is used, then re-read height and recenter.
- Page 23 four-part model: 1720 px, hardened to 56 pt with line height 1. Keep the headline on one line above the fixed separator whenever possible; the first numbered row baseline is y=319. If the title still wraps, shorten or reduce it before moving downstream groups. Never leave the title crossing the separator.
- Page 23 capacity is exactly four numbered items per page. For items 5–8, duplicate the complete layout and replace the badge values with `05`–`08`; for items 9–12, duplicate again. Do not add a fifth box, compress vertical spacing, or shrink body copy to keep one page. Every duplicate must retain the source title band, separator, equal grid, and mixed-region label/body hierarchy.
- Page 25 compact four-part model: 1720 px.
- Page 13 narrow team grid: 557 px.
- Pages 17–20 full-width content layouts: 1720 px.
- Page 24 image/text split: 993 px, ending before the image-column gutter.
- Page 26 split four-part model: 1400 px full-width top band; subtitle begins at y=280. Keep the four right-side milestone anchors at y=220, 446.67, 673.33, and 900, giving an even 226.67 px distribution. Move each group's outer number circle, inner number, and mixed-format text box together. Any headline-width, wrapping, subtitle, or image-top edit must trigger redistribution and a fresh screenshot check.
- Page 27 split text/model layout: 993 px.
- Page 28 image/text split: 512 px, ending before the image-column gutter.
- Pages 29–32 image/text layouts: 848 px.
- Pages 33–35 moodboard layouts: 993 px.
- Pages 37–39 image-grid layouts: 848 px.
- Page 40 full-bleed copy card: 410 px title/body inside a correspondingly widened card.
- Page 43 full-width image layout: 1720 px.
- Page 48 split image-grid layout: 848 px.
- Page 50 model explainer: 1720 px.
- Pages 55, 57, and 58 timeline/table layouts: 1720 px.
- Page 56 timeline: 1200 px.
- Pages 59–63 performance/overview: 1720 px.
- Page 64 split overview: 1720 px because the card grid begins below the title band.

- Narrow team grid, page 13: headline 72 pt, line height 1; body begins at y=424.
- Wide team grid, page 14: headline 64 pt, line height 1; body begins at y=280.
- Full-bleed copy card, page 40: title 40 pt, width 410; body begins at y=665.
- Performance and overview family, pages 59–64: headline 64 pt, line height 1.

For every other layout, keep the source size when the replacement fits. If the title becomes taller, verify:

1. `title.top + title.height < next_text.top`.
2. The title does not cross a separator rule or decorative line.
3. The subtitle ends before the first image, chart, or card row.
4. The visual gutter is at least comparable to the source layout.

If any check fails, shorten the title, reduce its size modestly, move downstream elements together, or choose another layout. Moving only the subtitle is insufficient when a separator line also intersects the title.

## Page 38 metric-stack geometry

The three KPI values and their labels are separate text elements. Center paragraph alignment alone does not guarantee that a value and label look centered together when their box widths differ.

- Apply `text_align:center` to both elements in every value/label pair.
- Align the two elements by geometric horizontal center, not by left edge.
- Correct offsets with `position_element`. Canva MCP rejects vertical text-box resizing, so do not use height changes as an alignment method.
- Recheck the rendered page because short values such as `95K` make even small offsets noticeable.

## Page 57 Gantt geometry

The schedule is a hybrid object: month and task labels are editable table-cell text, while the pink time spans are independent empty-region shapes above the grid.

- Baseline weekly grid: left edge `528.119`, 16 columns, approximate week width `81.055` px.
- Start at zero-based week `s`: `left=528.119+s*81.055`.
- Duration of `n` weeks: `width=n*81.055-12.58`, preserving the source horizontal inset.
- Preserve the chosen task row's top coordinate and the source bar height. Rediscover element IDs in every copied project deck.
- A tested three-week bar beginning in the second month's first week uses approximately `left=852.34`, `width=230.59`.
- Always verify full-page rendering after changing table text or duration geometry; operation success does not prove cell alignment.

## MCP-invisible text inside shapes

Visible text can appear as a `SHAPE` with `regions: []`. Do not treat it as decorative or irrelevant without a screenshot.

- Current master V2 pages 17 and 18 both contain the same ordinary editable 40 pt, bold statement text box with matching geometry. Page 18 places it above the three numbered principle groups.
- Both layouts also contain purple and yellow highlight rectangles exposed by MCP as empty-region shapes. They are functional dependencies of the statement layout even though they have no text regions or autofill labels.
- Replace the bold statement through its ordinary text element, preserve its bold/uppercase hierarchy and master geometry, and keep it above the body copy or numbered groups. Finalize wrapping before moving highlights.
- Identify the purple short and yellow long shapes by the verified geometry in `emphasis-highlights.md`, then move and resize them behind two intentional single-line phrases. Never stretch one rectangle across a line break.
- Autofill labeling was tested on 2026-07-22 and rejected because the master is at Canva's field ceiling; resolve these elements by page family, type, position, dimensions, and screenshot instead.
- Never edit the master with project-specific copy; copy the chosen page into the project deck first.

## Label coverage clarification

The 500-field limit primarily prevented additional autofill labels on later image frames; it did not make nearby text boxes irrelevant. All seeded frames remain editable by `element_id` through `update_fill`.

The current V2 has no instruction or sustainability-reference pages. Page 65 is restricted and page 66 is the mandatory closing slide. Autofill labeling is not a reliable runtime dependency in V2; use the layout catalog, element geometry, rich-text regions, and structured image alt metadata. On page 49, the three matching seed fills explicitly declare `caption=bold-title-regular-body|caption-regions=2`. Empty-region shapes elsewhere may be meaningful foreground text, badges, highlights, or annotations and require visual inspection.
