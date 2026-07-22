# Page 17–18 emphasis highlights

Read this reference whenever using AI Ready Master V2 page 17 or 18.

## Verified master contract

Both pages use one ordinary 40 pt bold statement text box at approximately `x=100`, `y=366.23`, `w=1276.48`, `h=187.60`. Two empty-region shapes sit below that text layer:

| Role | Page 17 baseline | Page 18 baseline |
|---|---|---|
| Purple short highlight | `x=295.91 y=360.97 w=197.93 h=71.30` | `x=295.91 y=346.25 w=197.93 h=71.30` |
| Yellow long highlight | `x=604.30 y=484.87 w=355.70 h=73.13` | `x=604.30 y=470.15 w=355.70 h=73.13` |

Current master audit IDs:

- Page 17 statement `PBbCdB1RbFLlngJK-LB041ZxWLhm0q74f`; purple `PBbCdB1RbFLlngJK-LBlZskTG2FbwXg0p`; yellow `PBbCdB1RbFLlngJK-LBjBd2mvKYgbdhMt`.
- Page 18 statement `PBJ050sgVNXPlmTz-LB5nZbkM41R1jvBf`; purple `PBJ050sgVNXPlmTz-LBTq9X1Ft8rPKlS4`; yellow `PBJ050sgVNXPlmTz-LB0fSCXRpCnS8XzQ`.

Copied pages receive new element IDs. Identify the statement by its text type and geometry. Identify highlight candidates as the two empty-region `SHAPE` elements above y=600 and near the statement. On page 18, do not confuse them with the six numbered-circle shapes beginning near y=667.

Canva autofill labels cannot be added because the master is at its field ceiling. Geometry and rendered QA are the runtime contract.

## Placement procedure

1. Replace the statement copy and preserve its 40 pt bold styling.
2. Resolve all wrapping, width, position, font-size, and line-height changes. Do not place highlights before the text geometry is final.
3. Choose two meaningful contiguous phrases: a compact primary phrase for purple and a compact secondary phrase for yellow. Prefer 1–2 words for purple and 1–4 words for yellow. Each target must remain wholly on one rendered line.
4. Retrieve a fresh page thumbnail. Measure each target phrase's rendered bounding rectangle. If measuring a scaled thumbnail of width `W` and height `H`, convert image coordinates with `slide_x=image_x*1920/W` and `slide_y=image_y*1080/H`.
5. Move the matching existing shape with `position_element` and resize it with `resize_element`. Start with 4–8 px horizontal padding and 5–10 px vertical overhang; preserve the source heights near 71–73 px for unchanged 40 pt typography.
6. Retrieve another fresh thumbnail. Iterate until the fill sits evenly behind the selected glyphs, does not touch neighboring words or lines, and the black statement remains clearly above it.
7. If a target wraps, choose another phrase or revise the statement. Never use one rectangle across two lines. Never insert a replacement shape while the reusable lower-layer shapes still exist.

Moving and resizing the existing shapes preserves their z-order. If the text becomes hidden, stop and repair the layer order with browser-assisted Canva editing before approval.

## QA evidence

- Confirm both shapes are visible and aligned to semantically deliberate phrases.
- Confirm purple is used for the shorter primary emphasis and yellow for the longer secondary emphasis.
- Confirm neither shape extends into punctuation unless the punctuation is intentionally part of the phrase.
- Compare at full-slide scale, not only a small thumbnail; small offsets are conspicuous at 40 pt.
