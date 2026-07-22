---
name: canva-build-hello-agency-deck
description: Build, populate, edit, resume, and visually QA Hello Agency presentations in Canva from a brief or outline using the AI-ready master. Use for pitch decks, project presentations, strategy decks, research evidence, case studies, moodboards, infographics, two-phase content-first deck creation, context-derived slide imagery, user-uploaded photos, ImageGen mood images, master-layout selection, rich-text preservation, text-fit correction, frame fidelity, layers, or browser-assisted frame recovery.
---

# Build a Hello Agency Canva deck

Create project decks from the AI-ready master while preserving the original layout system. Read [references/template-system.md](references/template-system.md), [references/layout-catalog.md](references/layout-catalog.md), and [references/layout-manifest.json](references/layout-manifest.json) before planning or editing. Read [references/capacity-contracts.md](references/capacity-contracts.md) before writing final slide copy. Read [references/frame-inventory.md](references/frame-inventory.md) when selecting image-heavy layouts or diagnosing missing fills. Read [references/text-risk-inventory.md](references/text-risk-inventory.md) before editing mixed-format text, long slide titles, highlighted headlines, captions, or dense text cards. Read [references/emphasis-highlights.md](references/emphasis-highlights.md) whenever a project uses master page 17 or 18. Read [references/mood-imagery.md](references/mood-imagery.md) when Phase 2 begins. Read [references/project-state.md](references/project-state.md) and [references/operation-log.schema.json](references/operation-log.schema.json) for resumable batches, transaction checkpoints, expiry recovery, semantic QA, and insertion workflows. Read [references/research-provenance.schema.json](references/research-provenance.schema.json) for any research-backed claim or official logo, and apply [references/policy-checklist.md](references/policy-checklist.md) before publishing. Read [references/design-tokens.md](references/design-tokens.md), [references/master-gap-register.md](references/master-gap-register.md), and [references/regression-test.md](references/regression-test.md) during preflight and final QA.

## Claude Code tooling map

This skill was designed for the Hello Agency Canva workflow and is tool-agnostic in its domain rules. In Claude Code, resolve the referenced capabilities to whatever is loaded in the current session:

- **Canva connector.** The Canva connector is an MCP server. Its tools appear as `mcp__<canva-server>__<tool>`. The tool names in this skill map to the Canva MCP as follows: `get_design` → `get-design`; page/element reads → `get-design`, `get-design-content`, `get-design-pages`; asset reads → `get-assets`; transactions → `start-editing-transaction`, `commit-editing-transaction`, `cancel-editing-transaction`; thumbnails/exports → `get-design-thumbnail`, `export-design`; asset upload from a public HTTPS URL → `upload-asset-from-url`. Enable the connector before starting a deck task (see this skill's `README.md`).
- **Editing operations.** The granular operation names used throughout this skill and its references — `update_fill`, `find_and_replace_text`, `replace_text`, `format_text`, `position_element`, `resize_element` — are Canva edit-operation types. In the Canva MCP they are submitted as operations through `perform-editing-operations` inside an open editing transaction. Keep the per-operation rules exactly as written; only the transport differs.
- **Browser-assisted recovery.** Where this skill says "browser-assisted" or "controlled browser session," use whatever browser-automation MCP is available in the session (for example a Chrome/Playwright browser MCP). If none is available, stop at that step and tell the user which manual browser action is needed.
- **Image generation.** Where this skill or `references/mood-imagery.md` says "ImageGen" or "the available `imagegen` skill," use whatever image-generation MCP/tool is loaded in the session. If none is available, ask the user to provide the images or enable an image-generation tool before Phase 2. Never generate logos.

If a required capability is genuinely absent from the session, say so plainly and ask the user to enable it — do not silently degrade to a lower-fidelity path.

## Canonical Canva objects

- Runtime prerequisite: use the Canva MCP connector authenticated with a Canva account that can access the shared Hello Agency designs. In Claude Code the connector is enabled per user/session (see `README.md`), not bundled into this skill folder. Use an available browser-automation MCP and image-generation MCP/tool when the workflow reaches a browser-recovery or generated-imagery step.
- Original brand template: `EAGz36qlWxA`. Never edit it.
- AI-ready master V2: `DAHP_2UkSqc` (`Hello Agency – AI Ready Master V2`), currently 66 pages. Use this for new project decks.
- Shared Canva folder: `FAHQAkWUl2U` (`Hello Agency – AI Masters`), https://www.canva.com/folder/FAHQAkWUl2U. The canonical V2 master is stored here for team-wide discovery.
- Legacy AI-ready master: `DAHP9MhUpyU`. Keep only as a rollback source; do not use it for new decks.
- Neutral seed image: `MAHP9ae86Fw` (`Hello Agency AI-ready square image placeholder`).
- Verified workflow test: `DAHP9Y5z9a4`.

Treat IDs returned by an editing transaction as session data. Rediscover element IDs after copying pages or changing structure.

At the start of a new installation's first deck task, verify `DAHP_2UkSqc` with `get-design`. If direct lookup fails or the title/page count does not match, list designs in folder `FAHQAkWUl2U`, select the exact title `Hello Agency – AI Ready Master V2`, confirm that it has 66 pages, and use the returned current design ID. Do not substitute the original brand template.

## Canva connector preflight

Before planning or editing a deck, confirm that the current session exposes the Canva MCP tools, such as `get-design` and `start-editing-transaction` (they appear as `mcp__<canva-server>__get-design`, etc.).

- If they are present, continue normally.
- If they are absent, do not claim that Canva editing is impossible or start a browser-only reconstruction. Explain that the current session has not loaded the Canva MCP connector. Ask the user to enable the Canva connector for Claude Code and authenticate with the Hello Agency workspace account — for a claude.ai connector, via their claude.ai connector settings; for a locally or remotely configured MCP server, via `claude mcp` or `/mcp` in an interactive session (see `README.md`) — then start a new session. A non-interactive session cannot run the connector's OAuth flow.
- If Canva is connected but the tools remain absent in a new session, ask the user to verify that MCP connectors are enabled and permitted by workspace/admin policy, then reconnect Canva and start another new session.
- After recovery, verify access with `get-design` on `DAHP_2UkSqc` before continuing. Connector wiring lives in the user's Claude Code MCP configuration, not in this skill folder; do not ask the user to re-copy the skill files to fix a connector problem.

## Workflow

### Phase 1: content deck

1. Run master preflight before writing: verify the master ID, title, page count, compatibility version, page editability, required layout families, image-slot metadata, and connector availability. Use stable `layout_id` values from `layout-manifest.json`; page numbers are source locators only. Record missing or risky capabilities before proceeding.
2. Choose the delivery mode: `standalone_deck` or `insertable_chapter`. A standalone deck normally uses one client opener and must end with page 66. An insertable chapter may use a main section divider, must not add its own closing slide unless explicitly requested, and must preserve the destination deck's existing closer.
3. Convert the brief into a narrative plan. For every proposed slide record its purpose, new claim/evidence, semantic type (`CLIENT_OPENER`, `MAIN_SECTION_DIVIDER`, `SECTION_TRANSITION`, `KEY_VISUAL`, or `CONTENT`), chosen `layout_id`, and a one-sentence selection rationale. Mark each page `keep`, `revise`, `merge`, or `remove` during semantic QA.
4. Apply the opening hierarchy correctly. Pages 1–4 are one semantic client-opener family with light/dark and icon/no-icon visual variants. Pages 5–8 are one semantic main-section-divider family with the same visual variants. Pages 15–16 are lower-level section transitions. Choose light or dark first for deck rhythm, then icon or no icon; do not treat these visual variants as different content layouts or independent autofill schemas.
5. Draft complete copy against the capacity contract before copying pages. Estimate Hungarian character and line counts, keep normal body copy at 17 pt or above, and split or change layouts when capacity is exceeded. Prefer more slides over smaller type. Never use `KEY_VISUAL` or divider layouts to absorb detailed explanation.
6. Select the smallest useful set of compatible master pages. Pages 1–64 are reusable according to their catalog tier; page 65 is restricted to explicit offer requests. Add page 66 only for `standalone_deck` or when explicitly requested.
7. Copy the selected pages from `DAHP_2UkSqc` into a new design. Preserve page 66 as the last page when used. Never alter either master while producing a project deck.
8. Split edits into short logical batches before opening Canva: content replacement, text-fit correction, image replacement, and structural page operations are separate batches. Write a replayable operation manifest for each batch before execution, including operation order, page ID, element ID, old value, new value, asset ID when relevant, and preconditions.
9. Start a Canva editing transaction on the copy. Build a page-local map of text elements and editable fills and persist the transaction state described in `project-state.md`. Detect expiry from an invalid transaction ID, closed status, or server failure after a previously valid transaction. On expiry, start a fresh transaction, rediscover element IDs, compare preconditions, and replay only operations not proven committed.
10. Record each target text element's original regions, formatting hierarchy, position, dimensions, capacity, and relationship to neighboring elements before editing.
11. Replace all text by exact `element_id`. Preserve rich-text regions and the original hierarchy instead of flattening the whole element to one style.
12. Compare post-edit text geometry with the original. Correct overflow, collisions, early line breaks, unresolved placeholders, and hierarchy regressions. On page-17/18-derived layouts, finalize the bold statement first, then fit the existing purple and yellow background shapes to two deliberate single-line emphasis phrases using `emphasis-highlights.md`.
13. Render and visually inspect every changed page. At this stage judge narrative, wording, slide order, emphasis, text fit, and layout function; seeded image frames may remain as neutral placeholders. Build a contact sheet or complete preview set and an issue list.
14. Before any long user-feedback pause, either commit an approved batch or persist a fully reproducible draft with the complete operation manifest and preview evidence. Never leave the only recoverable state inside an open Canva transaction.
15. Show the content-deck QA package and obtain explicit content approval.
16. Commit the content transaction only after approval. Return the saved Canva link and record this version as the content checkpoint. Perform structural cleanup, page copying/insertion, and final page-order work in a later transaction; do not mix it into the content commit.

### Phase 2: imagery and visual polish

11. Begin only after the content deck has been approved and committed, unless the user explicitly requests a single combined pass.
12. Infer the required imagery directly from the approved deck copy. Use relevant user-provided images already present in the conversation or Canva Uploads; generate the remaining visuals from slide context. Do not ask a generic “do you have images?” question.
13. Define every slot's narrative role, subject, mood, aspect ratio, focal placement, and source.
14. Reuse relevant files already present in Canva Uploads. Upload selected user and generated images to Canva Uploads before opening the image-edit transaction when possible. Use the Canva MCP `upload-asset-from-url` for assets already available at an authorized public HTTPS URL; use a supported direct Canva upload path for local files.
15. Start a fresh editing transaction on the saved content deck. Rediscover all text and fill element IDs; do not reuse IDs from the content transaction.
16. Replace images with `update_fill` on existing editable frames. Identify AI-ready image slots as editable fills whose current `asset_id` is `MAHP9ae86Fw`. In V2, parse each slot's `HA_V2|...` alt text for layout, slot, role, aspect ratio, frame style, and foreground-layer warnings.
17. Review every changed page thumbnail or browser screenshot. Check crop, frame styling, overlays, layer order, image relevance, and visual consistency.
18. Correct every weak image match, bad crop, hidden foreground element, or visual inconsistency before showing the visual draft.
19. Show the visual previews and obtain explicit approval before committing the image transaction.
20. Commit only after approval. Return the final direct Canva link.

## Image replacement rules

- Use `update_fill`; do not simulate a frame by inserting a rectangular overlay.
- Before replacing images on a page containing multiple media assets, inspect all current page assets with `get-assets` and show every returned thumbnail.
- Preserve the original frame's position, dimensions, crop behavior, corner rounding, stroke, rotation, transparency, and mask.
- Keep labels, text boxes, badges, icons, annotations, and decorative vectors above the image.
- Do not replace non-editable decorative images merely because they share the page with a seed frame.
- Use descriptive alt text for real content images.
- Before replacing a V2 seed, read its structured alt text. Preserve the declared narrative role and frame/layer constraints when writing the real image alt text.
- Upload only images already available at a public HTTPS URL through Canva's URL uploader (`upload-asset-from-url`). For local or private files, use a direct platform upload path or browser-assisted upload; never publish private files to create a temporary URL.

## Image planning

- Do not generate or source presentation imagery during Phase 1 unless the user explicitly requests a combined pass.
- Base the image plan on the approved and saved content deck, not on an early outline that may still change.
- Before generation, create a deck-wide shot list and asset registry. For every frame record the slide purpose, `layout_id`, frame/element ID, slot role, exact aspect ratio, focal point, required negative space, prompt or source, generation job ID, Canva asset ID, license/source, crop-QA status, and whether repetition is allowed.
- Treat generation as a resumable queue, not a monolithic run. Persist one job per slot with `queued`, `running`, `succeeded`, `failed`, `rate_limited`, or `placed`; record attempt count, provider job ID, output path/URL, Canva asset ID, and retry-after time. Resume only incomplete jobs, use exponential backoff for transient/rate-limit failures, and never regenerate a succeeded slot unless the user rejects it.
- Treat non-logo image reuse as an error by default. Do not place the same mood asset in multiple visible frames, and avoid visually near-identical compositions across neighboring slides. Official logos and recurring brand assets are documented exceptions.
- Infer image needs from the written presentation, not from generic moodboard assumptions.
- Decide image direction slide by slide. A strategy slide, case-study slide, team slide, process slide, and full-bleed opener may require different subjects and compositions.
- Prefer a user's own relevant image over generation. Use ImageGen to fill gaps or create scenes the user did not provide.
- Allow a mixed deck: user photography for real people, places, products, or projects; generated mood images for conceptual, atmospheric, or supporting visuals.
- Do not ask for a separate visual brief when the topic, mood, and required subject are already clear from the deck copy.
- Ask a focused follow-up only when generating without clarification could introduce the wrong person, product, location, cultural context, or regulated claim.
- Do not default to web-sourced images unless the user explicitly requests image search.
- Treat an explicit request to upload the selected files to the user's Canva account as authorization to place them in Canva Uploads. Do not create a public temporary host for local or private files.
- Generate to the frame's documented ratio and focal safe zone. After insertion, judge the image in the final frame rather than as a standalone asset; reject crops that cut the subject or collide with text.

## Infographics as image assets

- Treat every infographic, diagrammatic visual, data illustration, and similar composed graphic as an image asset. Do not rebuild it from loose Canva shapes and text inside the project slide unless the user explicitly requests an editable native diagram.
- If the infographic is the slide's primary message, select a layout with one full-slide or near-full-slide image frame. If explanatory copy must remain visible, select a split layout with text on the left and one image frame on the right; do not float the infographic over an unrelated content layout.
- Design or export the infographic for the selected frame's exact aspect ratio and intended display size. Keep labels, legends, axes, and important marks inside a crop-safe margin. Add padding to the source graphic or choose a better-matching layout instead of cropping off information or distorting the asset.
- Upload and place the infographic exactly like any other image: register its source, use `update_fill` on the existing frame, and preserve frame position, dimensions, mask, border, rounding, crop behavior, and foreground layers.
- Verify the infographic at final slide scale. All embedded text must remain readable, data and labels must be accurate, and no essential content may sit beneath slide text, badges, icons, or frame edges. If it cannot pass at normal presentation viewing size, simplify it, enlarge the image area, or split it across slides.

## Research, evidence, and official logos

- Every externally sourced claim must carry source URL or database name, exact query/search terms, access date, territory, Nice class when relevant, search type, result summary, and caveat. Persist these fields with `research-provenance.schema.json`; do not rely on slide copy as the only record.
- Use V2 page 58 (`HA_RESEARCH_EVIDENCE_MATRIX`) for structured research evidence. Its table is designed for database, query, territory/Nice class, and date/result records; the subtitle carries the source/date/caveat rule. Duplicate the page when evidence exceeds the available rows instead of shrinking text.
- Official logos must come from the rights holder, an official registry, the user's approved assets, or another explicitly recorded authoritative source. Never generate a logo with ImageGen. Record source and approval status in the provenance manifest.
- Separate facts from interpretations. Mark inferred positioning, estimated market claims, and preliminary trademark screening as caveated analysis; never present them as legal clearance.

## MCP-invisible frame recovery

Use this only if an expected frame is absent from the transaction's fills.

1. Open the copied design in a controlled browser session.
2. Navigate to a page containing a working seeded frame and select the seed directly on the canvas.
3. Copy the selected image, navigate to the affected page, paste it, and drag it into the center of the original cloud-and-grass frame until Canva snaps it into the frame.
4. Confirm that the landscape placeholder disappears and that borders, rounding, crop, and foreground layers remain intact.
5. Wait for Canva's `All changes saved` state.
6. Start a fresh MCP editing transaction and verify that the recovered frame now appears as an editable fill with seed asset `MAHP9ae86Fw`.

The cloud-and-grass artwork is Canva's empty-frame indicator, not meaningful content.

## Text rules

- Treat the source rich-text regions as a formatting template. Preserve which line or phrase is bold, regular, smaller, uppercase, colored, or emphasized.
- Treat any element with more than one returned region as `format_text`-protected. Never call whole-element `format_text` on it, including seemingly harmless font-size or line-height changes.
- When one element contains differently formatted regions, use targeted `find_and_replace_text` operations for each original region whenever possible. Avoid replacing the entire element with `replace_text`, because that can flatten mixed formatting.
- Replace every semantic placeholder region, including bold labels such as `bodytext 1`. Preserving a region's formatting does not mean preserving its placeholder copy.
- On V2 master pages 17 and 18, use the ordinary 40 pt bold statement text box for the emphasized message. Finalize its wording, size, position, and wrapping before touching the two background highlights. Then select one compact primary phrase for the purple shape and one compact secondary phrase for the yellow shape; move and resize the existing shapes to the rendered word bounds without inserting replacements. Keep both shapes behind the statement and follow `emphasis-highlights.md`.
- On V2 master page 49 (`layout=image-cards-3`), each of the three captions is one protected two-region text element. Region 1 is a short title-like bold label; region 2 is the regular descriptive body below it. Replace the regions separately with exact `find_and_replace_text`, never use whole-element `replace_text` or `format_text`, and never leave the `bodytext 1` placeholder. The matching seed alt text declares `caption=bold-title-regular-body|caption-regions=2`.
- On V2 master page 23, keep the headline above the fixed green separator as a one-line title whenever possible. The hardened baseline is 56 pt with line height 1 in the 1720 px title band; the first numbered row starts at y=319. If replacement copy still wraps across the separator, shorten it or reduce the title modestly. When clearance requires moving the first row, move each outer badge, inner number, and mixed-format text box together; do not move only one component.
- Treat page 23 as a repeatable four-item sequence, not a hard four-item content limit. When a list has 5–8 items, duplicate the page after the first four items, preserve the complete layout, and continue the visible numbering as `05`–`08`. Continue with `09`–`12` on another duplicate when needed. Keep the repeated page's title contextual but concise, preserve equal row/column spacing, and move each badge, inner number, bold label, and body as one group. Do not squeeze extra items into the original four boxes.
- Keep card-label patterns intact. If the original has a bold primary line and a regular secondary line, the replacement must keep the same two-level hierarchy.
- Keep existing font sizes whenever the new copy fits.
- Prefer left alignment. Allow centered alignment only where the chosen layout already uses it.
- Treat section-divider layouts derived from master pages 5–8 as a mandatory two-axis centered exception: the title element itself, not merely its paragraph alignment, must be centered on the full 1920 x 1080 slide regardless of title length or line count. Horizontally use the symmetric title band x=100, width=1720 and centered paragraph alignment. After every text replacement or formatting change, read the element's returned rendered height and set `top=(1080-height)/2`; verify `left+width/2=960` and `top+height/2=540`. Canva MCP does not support vertical element resize, so never try to force a title height: adjust font size or line height if needed, read the new height, and reposition again. If the centered block would collide with the logo or subtitle, reduce typography and recenter instead of offsetting the title away from the slide center.
- Never justify paragraphs.
- Match exact element IDs when placeholder strings repeat across a page; avoid broad find-and-replace operations that may affect unrelated elements.
- Autofill labels are optional optimization only. Canva may reject new labels near its dataset ceiling, and editing transactions do not reliably expose existing labels. Resolve text roles from the V2 layout catalog, page-local geometry, region structure, and visible placeholder text; never make successful autofill-label lookup a prerequisite.
- The client-opener and main-section-divider visual variants deliberately do not need separate autofill labels. Edit their shared semantic roles by exact page-local element IDs after selecting the light/dark and icon/no-icon variant.
- Before QA, search every used page for unresolved production placeholders such as `bodytext`, `Lorem ipsum`, `click to add`, `Add description`, and `Title`. Replace them region by region unless the brief explicitly requires placeholder content.
- Do not classify an empty-region `SHAPE` as irrelevant merely because MCP exposes no text. Visually inspect it: the shape may contain a styled headline, highlight, badge, number, or label that requires browser-assisted editing.

## Text-fit correction order

After replacement, compare each text box's `top`, `left`, `width`, and `height` with the pre-edit values and neighboring boxes.

1. Shorten or edit the copy without losing the intended message.
2. If unused horizontal space exists, widen the text box to the layout's safe boundary before reducing type. Preserve column gutters, image margins, card padding, and separator endpoints.
3. Reduce the affected headline or body font size modestly while preserving the original hierarchy.
4. Move the following text box downward when the layout has sufficient unused space and the original alignment can be retained.
5. Reduce body size or line height slightly when that produces a cleaner result than moving elements.
6. Choose a more suitable master layout if the content still does not fit.

Normal body copy must not be reduced below 17 pt. If the content still exceeds the capacity contract at 17 pt, split it across pages or choose a higher-capacity layout. A request for more detail should normally increase the slide count, not reduce readability.

## Semantic layout gates

- `CLIENT_OPENER`: use once at the beginning of a standalone deck. It carries `HELLO <client>` and optional short subtitle only.
- `MAIN_SECTION_DIVIDER`: pages 5–8; use for major chapter boundaries. Keep the title block geometrically centered in both axes. It is not a content page.
- `SECTION_TRANSITION`: pages 15–16; use for lower-level transitions within a chapter.
- `KEY_VISUAL`: use a short one- or two-line headline and a dominant image. Do not add body paragraphs merely because the layout appears sparse. If explanation is needed, follow with a `CONTENT` page.
- `CONTENT`: use for argument, evidence, method, comparison, audience relevance, research, or detailed explanation. Select by content capacity, image count, source/caveat needs, and comparison structure.
- A page passes semantic QA when its copy density and image dominance match its declared type. Sparse content is not a defect on a deliberate opener, divider, transition, or key visual.

Do not allow a headline's bottom edge (`top + height`) to reach or pass the next text box's top edge. Preserve the original visual gutter whenever possible. Never accept a slide merely because the editing operation returned `success`.

For standard 1920×1080 title layouts, use the tested safety profiles in `text-risk-inventory.md`. A title that grows from one line to two must trigger a fresh geometry check against separators, subtitles, and the first content row.

On layouts where a top-row card or milestone unnecessarily constrains the headline, prefer converting the title into a full-width top band and move the conflicting group downward as a unit. Do not move only the label or only its badge.

For master page 26 and project copies derived from it, treat the four right-side milestones as one distribution system. A headline-width, headline-wrap, subtitle, or image-top change can leave the milestones uneven even when no elements overlap. After any such change, redistribute the four milestone anchors evenly between the first and last approved positions; move each outer number circle, inner number, and mixed-format text box together. Recheck the rendered slide after text replacement because different body heights can make equal anchor spacing look uneven.

For master page 38 and project copies derived from it, treat each KPI value and its label as one centered metric stack. Apply centered paragraph alignment to both text elements and align their geometric horizontal centers; do not align their left edges. Canva MCP does not support vertical text-box resize, so correct these stacks with text alignment and position changes, then verify the rendered result.

## Gantt and schedule editing

On V2 master page 57, the month headers and first-column task names are editable text cells inside the table, while the pink duration indicators are separate empty-region `SHAPE` elements layered above the weekly grid.

- Replace month and task labels by their exact page-local element IDs. Preserve the four-month, sixteen-week structure unless the user explicitly requests a structural redesign.
- Rediscover every duration bar after copying the page. Move it with `position_element` and change its width with `resize_element`; preserve the target row's vertical anchor and the source bar height.
- The current 1920×1080 baseline uses `grid_left=528.119` and an approximate `week_width=81.055`. For zero-based starting week `s`, use `left=grid_left+s*week_width`. For an `n`-week duration, use `width=n*week_width-12.58` to preserve the source inset. Treat these as starting geometry and verify against the copied page.
- A three-week span beginning at the first week of the second month therefore starts near x=852.34 and has width about 230.59 px.
- Never interpret these empty-region shapes as decoration or table-cell fills. Screenshot the full schedule after each move or resize and confirm that the bar begins and ends inside the intended week cells.

## QA checklist

- Confirm every requested operation reports `success`.
- Confirm every page still matches its declared semantic type. A `KEY_VISUAL` must retain a short headline and dominant image; a divider must remain minimal; a `CONTENT` page must add a distinct claim, proof, or method. Assign `keep`, `revise`, `merge`, or `remove` with a brief reason.
- Confirm normal body copy is at least 17 pt and within the field's capacity contract. Never mark a page complete solely because Canva auto-fit the text.
- Confirm repeatable page-23 sequences contain at most four items per page, continue numbering without gaps (`01`–`04`, `05`–`08`, ...), and preserve the same row/column geometry on every duplicate.
- During Phase 2, confirm no intended image slot remains on `MAHP9ae86Fw` unless the brief intentionally leaves it empty. Seed frames are expected during Phase 1 content review.
- In the V2 master and untouched V2 copies, confirm every seed fill exposes an `HA_V2|` alt text with a page-local unique slot number. Treat page 50 as `model-visual`, not as a generic mood photo.
- Inspect representative crops for portrait, landscape, collage, full-bleed, rounded-card, annotated-image, and small-logo frames.
- Confirm every image supports the specific slide message rather than merely matching the overall topic.
- Confirm user images and generated images feel like one coherent visual system.
- Confirm generated images contain no unintended text, logos, or watermarks and remain usable under the slide's crop.
- Confirm every infographic is placed in an intentional full-image or text-left/image-right frame, preserves its aspect ratio, keeps all labels inside the crop-safe area, and remains readable at final slide scale.
- Check that foreground labels and decorations remain visible above images.
- Check that no text boxes overlap and that the original gutters between headline, subtitle, and body remain visually credible.
- On page-26-style image-plus-four-milestone layouts, confirm the four number-circle anchors are evenly distributed and that every circle remains vertically aligned with its own text block after headline edits.
- On page-23-style four-part models, confirm the title remains above the fixed separator, preferably on one line at the hardened 56 pt baseline, and the first numbered row begins no higher than y=319. Confirm each badge, number, and mixed-format text block still moves as a unit.
- On page-38-style KPI layouts, confirm every value and label share the same horizontal center. Do not accept visually offset stacks even when both elements report centered paragraph alignment.
- On page-57-style Gantt layouts, confirm all edited month/task labels are correct and each pink duration bar snaps to the intended weekly start and duration without changing row alignment or covering grid borders.
- On every section divider, confirm the title element's geometric center is `(960, 540)` within a small rounding tolerance after wrapping or font-size correction. Centered paragraph alignment alone is insufficient. Re-read the rendered height and reposition vertically after every content or typography change; do not allow the general left-alignment rule to override this layout family.
- Check whether an unexpectedly early line break is caused by an unnecessarily narrow text box. Do not treat font-size reduction as the default fix when safe horizontal space is available.
- Confirm that no unresolved template strings remain on used pages, especially bold `bodytext` labels in multi-region elements.
- Check that text stays inside its original bounds without aggressive type shrinking.
- Compare multi-region elements with the master and confirm that bold/regular, size, color, and line-level emphasis were not flattened.
- On page-49-style three-card layouts, confirm all three title regions are bold, all three description regions are regular, each badge/caption pair remains aligned with its own frame, and no placeholder `bodytext 1` remains.
- On pages derived from V2 master pages 17–18, confirm the statement remains an ordinary editable 40 pt bold text box and both existing highlight shapes sit behind intentional, contiguous, single-line phrases. Check that the purple and yellow rectangles cover the selected glyphs with even padding, do not touch neighboring words or lines, and remain below the text layer.
- Screenshot every page whose headline, body length, mixed formatting, or text-box position changed. Inspect the rendered slide rather than relying only on operation status.
- Compare high-risk pages side by side with the corresponding master layout: long headlines, image captions, full-bleed copy cards, dense grids, and annotated images.
- Retrieve a thumbnail for every changed page, not only the first page returned by the editing operation.
- Produce a complete changed-page preview set or contact sheet and a concise issue list before requesting approval.
- Keep the transaction open until the user approves; then commit or explicitly cancel it. Never claim `saved`, `complete`, or `merged` while project state is `draft` or `awaiting_approval`.
- For an inserted chapter, verify the destination position, final page count, page order, and preservation of the destination deck's own closing slide.
- When a filesystem project manifest exists, run `python scripts/validate_project_state.py <manifest.json>` before declaring the deck final. Resolve every error; warnings require an explicit documented decision.
- Run the compact regression suite in `references/regression-test.md` after any master/skill change and before team publication. A simulated transaction-expiry case must replay to the same final state without duplicated edits or lost pages.
- Produce a project-end learning report with layouts used, capacity exceptions, failed/replayed batches, image-generation retries, unresolved master gaps, user corrections, and recommended updates. Keep project-specific facts out of the reusable skill unless they generalize.

## Proven capability

The workflow was validated by copying eight representative master pages, replacing 35 seeded frames with six real photos, applying 33 text/title edits, retrieving all eight page previews, and committing the result successfully.
