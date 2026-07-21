# AI Ready Master V2 layout catalog

Use this catalog with master `DAHP_2UkSqc`. Page numbers refer to the current 77-page V2 master. After copying pages, identify the source family from content, geometry, and structured image alt text rather than the new project-page number.

## Risk tiers

- `safe`: normal text replacement and `update_fill`, followed by standard geometry QA.
- `guarded`: use the listed group, layer, or rich-text checks after every replacement.
- `restricted`: use only when the requested content closely matches the layout and perform browser-assisted visual QA.

## Page families

| Pages | Layout family | Tier | Main use | Required handling |
|---|---|---|---|---|
| 1–3 | Instructions | reference | Master usage guidance | Never copy into project decks. |
| 4–7 | Client opener, light/dark, icon/no icon | guarded | `HELLO <client>` cover | Keep `HELLO` static. Fit the client name inside the centered name band; reduce size for long names and recheck subtitle clearance. |
| 8–11 | Section divider, light/dark, icon/no icon | guarded | Section opening | Center title element exactly at `(960,540)` after every text or typography change. |
| 12–15 | Brief and agenda variants | guarded | Brief, agenda, goals | Preserve columns and numbered-item groups. Move badge, number, label, and description together. |
| 16–17 | Team grids, 8 or 6 portraits | guarded | Team/capability overview | Image captions contain two rich-text regions. Replace label and descriptor separately. |
| 18–19 | Strategy section openers | guarded | Branded transition | Preserve static footer wordmark and foreground decorative icon. |
| 20 | Highlighted statement | guarded | Emphasized strategic statement | Use the ordinary 40 pt bold statement text box. Leave the fixed pink/yellow highlight rectangles untouched during automated editing; they are manual final-polish elements. |
| 21 | Bold statement plus three numbered principles | guarded | Emphasized statement followed by a three-part argument | Use the same ordinary 40 pt bold statement text box and geometry as page 20. Keep each number circle and text block aligned as one group. Leave the fixed pink/yellow highlight rectangles untouched for manual final placement. |
| 22–23 | Four cards | safe | Four themes/workstreams | Preserve card padding; title band is 1720 px. |
| 24–25 | Six-card model | restricted | Six-part framework | Title/body occupy the left column while six cards surround it. Keep wording compact and screenshot. |
| 26 | Four-part model | guarded | Discover/define/create/deliver | Four mixed-region blocks; never apply whole-element `format_text`. |
| 27 | Image/text split with highlighted statement | guarded | Evidence plus key statement | Title width 993 px; highlight word lengths must remain comparable. One hero image. |
| 28 | Four-part model plus two images | guarded | Process plus supporting visuals | Four mixed-region blocks; preserve two right-side image frames. |
| 29 | Hero image plus four milestones | guarded | Process, chronology, proof points | Title width 1400 px. Keep milestone anchors at y=220, 446.67, 673.33, 900 and move each circle/number/text group together. |
| 30 | Narrative plus five arrows | guarded | Principles or steps | Title width 993 px; keep five right-side title/body pairs evenly distributed. |
| 31 | Narrow left text plus wide right image | guarded | Case study/evidence | Title width 512 px. Check headline/body gutter and the right-image column clearance. |
| 32–34 | Text plus right image/media | guarded | Case study, CTA, media | Title width 848 px. Page 34 has foreground play/icon layers. |
| 35–39 | Moodboards, 5–9 images | guarded | Visual direction | Use structured slot roles. Preserve page 37 icons, page 38 attribute labels, and page 39 copy block above/between frames. |
| 40–42 | Copy plus four-image grid | guarded | Campaign/content examples | Title width 848 px. Preserve page 41 metrics and page 42 foreground decorative icon. |
| 43–45 | Full-bleed image with copy card | guarded | Opener or manifesto | Replace only the background frame. Keep copy card, border, rounding, and text above the image. Page 43 title/body width is 410 px. |
| 46–47 | Wide image | guarded | Hero visual or annotated visual | Page 46 title width 1720 px. Page 47 foreground attribute label must remain above the frame. |
| 48–50 | Image-only grids, 4/3/2 images | safe | Moodboard or gallery | Image replacement only; preserve frame geometry and crop. |
| 51 | Copy plus three-image grid | guarded | Case study/gallery | Title width 848 px; preserve left copy column. |
| 52 | Three image cards with captions | guarded | Three examples/results | Number badges and captions remain above/below their matching frames. |
| 53 | Model explainer with square visual | guarded | Conceptual/model explanation | Slot role is `model-visual`, not generic mood imagery. Protect inline emphasis in the body. |
| 54 | Needswheel model | restricted | Fixed model diagram | Protect two-level title and diagram labels; use only for matching model content. |
| 55–57 | Competitor/Needswheel diagrams | restricted | Model and competitor mapping | Page 55 contains five logo slots connected to the diagram. Preserve connectors and two-level Censydiam label. |
| 58 | Simple timeline | guarded | Five milestones | Title 1720 px; move every date/marker/body group together. |
| 59 | Dated timeline | guarded | Five dated milestones | Title 1200 px. Preserve number, ordinal suffix, and month rich-text regions separately. |
| 60–61 | Gantt/table | restricted | Detailed schedule or table | Large numbers of shape-backed cells; only use with closely matching row/column structure and full-page screenshot QA. |
| 62–63 | Top-performing posts | guarded | Social/content results | Three image slots. Preserve number badges on 62 and statistics overlay cards on 63 above each image. |
| 64–67 | KPI/overview variants | guarded | Performance summary | Headline width 1720 px. Keep metric cards aligned; preserve decorative arrows/icons above cards. |
| 68–75 | Sustainability references | reference | Hello sustainability content | Copy only when explicitly relevant. Do not treat as generic layouts. |
| 76 | Commercial offer table | restricted | Pricing/offer | Use only for an explicit offer request. Preserve table structure, currency emphasis, and right-side explanatory column. |
| 77 | Closing slide | fixed | Mandatory ending | Copy unchanged as the final slide of every project deck. |

## Role-resolution order

1. Match the copied page to this family using source content and geometry.
2. Parse every `HA_V2|` seed alt text and map image slots by `slot` and `role`.
3. Map text boxes page-locally by position, width, region count, and placeholder text.
4. Record exact current element IDs only after the project copy's editing transaction starts.
5. Apply the family-specific protected-group and QA rules before committing.
