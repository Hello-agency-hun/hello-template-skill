# Image-frame inventory

The AI-ready master V2 contains 96 seeded image frames on the following current pages:

| Pages | Frame counts |
|---|---|
| 16, 17 | 8, 6 |
| 27–29 | 1, 2, 1 |
| 31–34 | 1 each |
| 35–38 | 6, 5, 5, 5 |
| 39–42 | 9, 4, 4, 4 |
| 43–47 | 1 each |
| 48–52 | 4, 3, 2, 3, 3 |
| 53 | 1 special `model-visual` slot |
| 55 | 5 logo slots |
| 62–63 | 3 each |

## Representative QA layouts

- Page 16: eight small bordered portrait cards.
- Page 34: large image with foreground icon/annotation.
- Page 38: moodboard collage with foreground attribute labels.
- Page 39: dense nine-frame collage.
- Page 43: full-bleed background frame with foreground copy card.
- Page 52: three aligned cards with numbered badges and body copy.
- Page 55: five very small logo/competitor frames inside a diagram.
- Page 63: three post-performance cards with statistics overlays.

Every V2 seed uses structured alt text:

`HA_V2|layout=<family>|slot=<nn>|role=<role>|ratio=<w/h>|frame=<style>|layers=<warning>`

Parse this metadata before image planning. Keep page 53's `model-visual` classification and do not fill it with a generic mood image.

After copying selected pages, their page numbers change. Match layouts by content, geometry, and transaction page order rather than assuming the master page number remains valid.
