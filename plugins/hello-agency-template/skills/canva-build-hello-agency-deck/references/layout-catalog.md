# AI Ready Master V2 layout catalog

Use this catalog with master `DAHP_2UkSqc`. Page numbers refer to the current 66-page V2 master after removal of the former instruction and sustainability-reference pages. After copying pages, identify the source family from content, geometry, stable `layout_id`, and structured image alt text rather than the new project-page number. Machine-readable IDs and capacity metadata live in `layout-manifest.json`.

## Opening hierarchy and visual variants

The first eight pages contain two semantic layouts, not eight independent content layouts.

1. Pages 1–4: `HA_CLIENT_OPENER`. This is the true deck opener and carries `HELLO <client>` plus an optional short subtitle.
2. Pages 5–8: `HA_MAIN_SECTION_DIVIDER`. This introduces a major chapter. It is lower in hierarchy than the client opener and higher than the ordinary branded transition on pages 15–16.
3. Pages 15–16: `HA_SECTION_TRANSITION`. This is the lower-level divider used inside a chapter.

For the first two families, select light or dark background first, then icon or no icon as a visual variant. The optional icon is a visual layer, not a new semantic role, and the variants do not require separate autofill fields.

## Risk tiers

- `safe`: normal text replacement and `update_fill`, followed by standard geometry QA.
- `guarded`: use the listed group, layer, or rich-text checks after every replacement.
- `restricted`: use only when the requested content closely matches the layout and perform browser-assisted visual QA.

## Page families

| Pages | Layout family | Tier | Main use | Required handling |
|---|---|---|---|---|
| 1–4 | `HA_CLIENT_OPENER` — client opener; light/dark × icon/no icon | guarded | `HELLO <client>` cover | One semantic layout with four visual variants. Keep `HELLO` static. Fit the client name inside the centered name band; reduce size for long names and recheck subtitle clearance. |
| 5–8 | `HA_MAIN_SECTION_DIVIDER` — main section divider; light/dark × icon/no icon | guarded | Major chapter opening | One semantic layout with four visual variants. Center title element exactly at `(960,540)` after every text or typography change. Do not use as a detailed content page. |
| 9–12 | Brief and agenda variants | guarded | Brief, agenda, goals | Preserve columns and numbered-item groups. Move badge, number, label, and description together. |
| 13–14 | Team grids, 8 or 6 portraits | guarded | Team/capability overview | Image captions contain two rich-text regions. Replace label and descriptor separately. |
| 15–16 | `HA_SECTION_TRANSITION` — lower-level section transition | guarded | Branded transition inside a chapter | Preserve static footer wordmark and foreground decorative icon. This is below pages 5–8 in hierarchy. |
| 17 | Highlighted statement | guarded | Emphasized strategic statement | Finalize the ordinary 40 pt bold statement first, then fit the existing purple short and yellow long background shapes to two intentional single-line phrases. Preserve their lower layer. |
| 18 | Bold statement plus three numbered principles | guarded | Emphasized statement followed by a three-part argument | Use the same statement/highlight system as page 17. Keep each number circle and text block aligned as one group; distinguish highlight shapes above y=600 from the numbered-circle shapes below. |
| 19–20 | Four cards | safe | Four themes/workstreams | Preserve card padding; title band is 1720 px. |
| 21–22 | Six-card model | restricted | Six-part framework | Title/body occupy the left column while six cards surround it. Keep wording compact and screenshot. |
| 23 | `HA_NUMBERED_MODEL_4` — repeatable four-part model | guarded | Discover/define/create/deliver or any ordered sequence | Four mixed-region blocks; never apply whole-element `format_text`. Keep the 1720 px title one line at the hardened 56 pt baseline above the fixed separator; top row anchor is y=319. For 5+ items, duplicate the page and continue numbering `05`–`08`, then `09`–`12`; never squeeze extra items into the four boxes. |
| 24 | Image/text split with highlighted statement | guarded | Evidence plus key statement | Title width 993 px; highlight word lengths must remain comparable. One hero image. |
| 25 | Four-part model plus two images | guarded | Process plus supporting visuals | Four mixed-region blocks; preserve two right-side image frames. |
| 26 | Hero image plus four milestones | guarded | Process, chronology, proof points | Title width 1400 px. Keep milestone anchors at y=220, 446.67, 673.33, 900 and move each circle/number/text group together. |
| 27 | Narrative plus five arrows | guarded | Principles or steps | Title width 993 px; keep five right-side title/body pairs evenly distributed. |
| 28 | Narrow left text plus wide right image | guarded | Case study/evidence | Title width 512 px. Check headline/body gutter and the right-image column clearance. |
| 29, 31 | Text plus right image/media | guarded | Case study, CTA, media | Title width 848 px. Page 31 has foreground play/icon layers. |
| 30 | `HA_HERO_IMAGE_LEFT` — mirrored hero | guarded | Case study/evidence needing a left-side subject or right-side copy safe zone | Image begins at x=100; title band begins at x=972 and body/source fields at x=1117. Geometry overrides the legacy seed alt-text orientation. |
| 32–36 | Moodboards, 5–9 images | guarded | Visual direction | Use structured slot roles. Preserve page 34 icons, page 35 attribute labels, and page 36 copy block above/between frames. |
| 37–39 | Copy plus four-image grid | guarded | Campaign/content examples | Title width 848 px. On page 38, center each KPI value and label on the same geometric axis; preserve page 39 foreground decorative icon. |
| 40–42 | Full-bleed image with copy card | guarded | Opener or manifesto | Replace only the background frame. Keep copy card, border, rounding, and text above the image. Page 40 title/body width is 410 px. |
| 43–44 | Wide image | guarded | Hero visual or annotated visual | Page 43 title width 1720 px. Page 44 foreground attribute label must remain above the frame. |
| 45–47 | Image-only grids, 4/3/2 images | safe | Moodboard or gallery | Image replacement only; preserve frame geometry and crop. |
| 48 | Copy plus three-image grid | guarded | Case study/gallery | Title width 848 px; preserve left copy column. |
| 49 | Three image cards with captions | guarded | Three examples/results | Each caption is one protected two-region element: short bold title, then regular body. Replace regions separately. Keep each number badge and caption aligned with its matching frame. Parse `caption=bold-title-regular-body|caption-regions=2` from the frame metadata. |
| 50 | Model explainer with square visual | guarded | Conceptual/model explanation | Slot role is `model-visual`, not generic mood imagery. Protect inline emphasis in the body. |
| 51 | Needswheel model | restricted | Fixed model diagram | Protect two-level title and diagram labels; use only for matching model content. |
| 52–54 | Competitor/Needswheel diagrams | restricted | Model and competitor mapping | Page 52 contains five logo slots connected to the diagram. Preserve connectors and two-level Censydiam label. |
| 55 | Simple timeline | guarded | Five milestones | Title 1720 px; move every date/marker/body group together. |
| 56 | Dated timeline | guarded | Five dated milestones | Title 1200 px. Preserve number, ordinal suffix, and month rich-text regions separately. |
| 57 | `HA_GANTT_16_WEEK` | restricted | Detailed four-month schedule | Headers/tasks are table text cells and pink durations are separate movable/resizable shapes snapped to the 16-week grid. |
| 58 | `HA_RESEARCH_EVIDENCE_MATRIX` | guarded | Source log, database research, preliminary trademark screening | Four semantic columns: database, query, territory/Nice class, date/result. Preserve the source/date/caveat subtitle and duplicate the page when more evidence rows are needed. |
| 59–60 | Top-performing posts | guarded | Social/content results | Three image slots. Preserve number badges on 59 and statistics overlay cards on 60 above each image. |
| 61–64 | KPI/overview variants | guarded | Performance summary | Headline width 1720 px. Keep metric cards aligned; preserve decorative arrows/icons above cards. |
| 65 | Commercial offer table | restricted | Pricing/offer | Use only for an explicit offer request. Preserve table structure, currency emphasis, and right-side explanatory column. |
| 66 | Closing slide | fixed | Mandatory ending | Copy unchanged as the final slide of every project deck. |

## Role-resolution order

1. Match the copied page to this family using source content and geometry.
2. Parse every `HA_V2|` seed alt text and map image slots by `slot` and `role`.
3. Map text boxes page-locally by position, width, region count, and placeholder text.
4. Record exact current element IDs only after the project copy's editing transaction starts.
5. Apply the family-specific protected-group and QA rules before committing.
