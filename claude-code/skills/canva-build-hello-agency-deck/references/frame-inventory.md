# Image-frame inventory

The AI-ready master V2 contains 96 seeded image frames on the following current pages:

| Pages | Frame counts |
|---|---|
| 13, 14 | 8, 6 |
| 24–26 | 1, 2, 1 |
| 28–31 | 1 each |
| 32–35 | 6, 5, 5, 5 |
| 36–39 | 9, 4, 4, 4 |
| 40–44 | 1 each |
| 45–49 | 4, 3, 2, 3, 3 |
| 50 | 1 special `model-visual` slot |
| 52 | 5 logo slots |
| 59–60 | 3 each |

## Representative QA layouts

- Page 13: eight small bordered portrait cards.
- Page 31: large image with foreground icon/annotation.
- Page 35: moodboard collage with foreground attribute labels.
- Page 36: dense nine-frame collage.
- Page 40: full-bleed background frame with foreground copy card.
- Page 49: three aligned cards with numbered badges and protected two-region captions: bold title plus regular body.
- Page 52: five very small logo/competitor frames inside a diagram.
- Page 60: three post-performance cards with statistics overlays.

Every V2 seed uses structured alt text:

`HA_V2|layout=<family>|slot=<nn>|role=<role>|ratio=<w/h>|frame=<style>|layers=<warning>`

Optional layout-specific keys extend the base schema. Page 49 uses `caption=bold-title-regular-body|caption-regions=2` on all three frames so the matching caption elements can be handled safely.

Parse this metadata before image planning. Keep page 50's `model-visual` classification and do not fill it with a generic mood image.

After copying selected pages, their page numbers change. Match layouts by content, geometry, and transaction page order rather than assuming the master page number remains valid.
