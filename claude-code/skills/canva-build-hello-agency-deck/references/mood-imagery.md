# Context-derived presentation imagery

Read this reference during Phase 2, after the complete content deck has been approved and committed.

## Phase boundary

Do not begin image generation, image search, asset upload, or frame replacement while the content deck is still being written or reviewed, unless the user explicitly requests a combined pass. Use neutral seeded frames during content review. Build the image plan only from the approved slide copy and saved slide order.

## Image-source selection

Infer image needs from the approved deck without asking a generic source question. Reuse relevant user-provided images already available in the conversation or Canva Uploads. Generate the missing conceptual or atmospheric visuals from slide context. Ask only when a specific real person, product, place, or proprietary asset cannot be represented accurately without user input.

## Build a slide-level image plan

Derive image needs from the completed narrative and slide copy. For every image slot, record:

- slide purpose and message;
- subject or scene;
- narrative role: evidence, atmosphere, people, product, place, process, texture, or transition;
- frame aspect ratio and crop tolerance;
- preferred focal placement and required negative space;
- visual mood and realism;
- source: user upload or ImageGen.

Do not use one generic image prompt for the whole deck. Multiple frames may share a visual system but require different scenes and compositions.

## Use user images

1. Check Canva Uploads for already available relevant files before requesting another upload.
2. Ask the user to upload inaccessible files when needed.
3. Inspect every image before placement.
4. Match by relevance first, then by orientation, aspect ratio, focal point, resolution, and crop tolerance.
5. Prefer user images for real team members, actual projects, products, venues, events, and client-specific evidence.
6. Preserve the original Canva frame's position, dimensions, border, corner radius, mask, crop behavior, and layer order.
7. Treat the user's explicit Canva upload request as authorization to upload the selected files to their Canva account. Never publish a private file merely to create a temporary public URL.

Do not force every uploaded image into the deck. Use only the images that strengthen the narrative and tell the user when a required visual is still missing.

## Generate missing images

Invoke the available `imagegen` skill and follow its built-in-first workflow. Create one generation call per distinct asset or variant.

Generate only after the content checkpoint is approved. Upload the selected finals to Canva Uploads together, then open a fresh image-edit transaction and place them into frames. This avoids spending time on visuals for slides whose wording or order may still change.

Use the slide context to shape a concise production prompt:

```text
Use case: photorealistic-natural or stylized-concept
Asset type: Hello Agency presentation image for <slide role and frame aspect ratio>
Primary request: <specific scene inferred from the slide message>
Subject: <people, place, object, process, or atmosphere>
Style/medium: <photography, illustration, 3D, collage>
Composition/framing: <landscape, portrait, square, full-bleed; focal placement; negative space>
Lighting/mood: <mood inferred from the deck>
Color palette: <colors already present in the deck or client assets>
Constraints: no unintended text, logos, or watermark; crop-safe for the target frame
Avoid: <context-specific exclusions>
```

Do not invent brand names, claims, recognizable client products, or specific real people when the slide does not authorize them. Ask a focused question if those details are essential.

## Mixed-source consistency

When user and generated images appear together:

- align lighting, contrast, saturation, camera distance, and subject treatment;
- avoid mixing highly polished CGI with candid documentary photography unless the narrative intentionally calls for contrast;
- reuse a small number of visual motifs instead of repeating the same scene;
- inspect the images inside their final Canva crops, not only as standalone assets.

## QA

- Every seeded frame is replaced unless intentionally left empty.
- Every image has a clear slide-specific purpose.
- Faces, products, places, and gestures crop correctly.
- Foreground labels, icons, and text remain above the image.
- Generated images contain no unintended text, logos, watermarks, or factual misrepresentation.
- The deck remains visually coherent across uploaded and generated assets.
