# Hello Agency presentation design tokens

Use semantic roles instead of recoloring elements ad hoc. Preserve the exact sampled master color for every `master-native-*` token; do not invent replacement hex values.

| Token | Value/source | Intended use |
|---|---|---|
| `brand-pink` | `#FF2DC7` | Primary Hello accent, badges, timeline bars |
| `ink-black` | `#000000` | Primary text, outlines, dark backgrounds |
| `paper-white` | `#FFFFFF` | Light backgrounds and reversed text |
| `master-native-green` | sample from existing master element | Rules, positive/launch accents, selected cards |
| `master-native-yellow` | sample from existing master element | Secondary emphasis behind text |
| `master-native-purple` | sample from existing master element | Primary emphasis behind text |

## Contrast contract

- Use black text on white, yellow, green, and light image placeholders.
- Use white text on black or sufficiently dark imagery.
- Pink and purple are accents, not body-text colors. If used behind text, visually check contrast at the actual font size.
- Never recolor logos unless the rights holder supplies an approved monochrome variant.
- Preserve a chosen token consistently within one semantic component: all badges in a sequence, all duration bars in a schedule, or both instances of the same divider variant.
- Because Canva editing transactions do not always expose vector fill colors, use existing master shapes as the color source. Browser-assisted recoloring is allowed only after screenshot verification.
