# Gene Drives & De-Extinction — topic art brief

Deliverable: `static/img/topics/genetic-engineering-of-nature-gene-drives-de-extinction.png`, 1035×690 on white.

## Scene
one compact wild island scene grouped in the center with wide white margins, nothing touching the edges: a large plump flightless dodo-like bird in calm side profile as the dominant focal mass, filled, standing on a small rounded green island whose curved shoreline ends well inside the frame on both sides; a medium broadleaf tree behind the bird, its trunk overlapped by the bird's back; a small pond with reeds in front, a small mosquito hovering above the reeds; a small mouse in the grass near the shore; gentle sea ripples curve across the whole frame around the island as the connective element.

## Negatives
DNA double helix, test tubes, petri dishes, microscopes, syringes, pipettes, lab benches, scissors, fossils, bones, skeletons, skulls, dead or crossed-out animals, tombstones, warning signs, cages, fences, stitches or patchwork animals, glowing or mutant creatures, spray clouds, swatters, a symmetric left-right split, a dividing wall down the middle

## Prompt

> A minimalist flat vector-style icon illustration, in a clean editorial line-art style: one compact wild island scene grouped in the center with wide white margins, nothing touching the edges: a large plump flightless dodo-like bird in calm side profile as the dominant focal mass, filled, standing on a small rounded green island whose curved shoreline ends well inside the frame on both sides; a medium broadleaf tree behind the bird, its trunk overlapped by the bird's back; a small pond with reeds in front, a small mosquito hovering above the reeds; a small mouse in the grass near the shore; gentle sea ripples curve across the whole frame around the island as the connective element.
>
> Composition: one dominant focal mass with smaller supporting elements at clearly different scales (big, medium, small); at least one element overlaps another so the scene has depth; the ground is a gentle curve, never a flat line; one connective element runs across the frame to tie the pieces together. A single coherent scene, not a row of separate objects. Centered with generous, even padding.
>
> Style: monoline line art with ONE uniform stroke weight on every element, including the thinnest wisps and lines. Rounded line caps and corners. Confident, slightly bold strokes so it stays legible when small. No fussy internal detail.
>
> Color: a single hue, two tones only. Draw all lines in solid #7d8a4e, and give every major mass a clearly visible soft fill of the same hue at about 15-18% opacity, so the duotone is obviously present rather than white interiors. No other colors, no gradients, no shadows, no 3D, no texture.
>
> Important: NO border, NO frame, NO box or outline around the scene, just the illustration on a plain white background. No text, letters, or numbers. No human figures or faces. Calm, neutral, editorial mood: show the subject plainly, neither celebrating nor warning. Also avoid: DNA double helix, test tubes, petri dishes, microscopes, syringes, pipettes, lab benches, scissors, fossils, bones, skeletons, skulls, dead or crossed-out animals, tombstones, warning signs, cages, fences, stitches or patchwork animals, glowing or mutant creatures, spray clouds, swatters, a symmetric left-right split, a dividing wall down the middle

## Selection
Round 1 not run: Gemini returned HTTP 402 (prepaid credits depleted) on the first generate call, $0 spent. Brief written; glyph set to bird (food-land siblings use barn, mountains, dna, cow, tractor, bag, fire, drop): de-extinction's best-known targets are birds (dodo, passenger pigeon) and gene drives are proposed to save Hawaii's honeycreepers. Planned round 1: this scene (mammoth) plus an alternative island scene (a dodo-like flightless bird under a broadleaf tree on a small rounded island, mosquito over a pond, a mouse, shoreline curve). Resume once credit is topped up with `.venv/bin/python manage.py generate_icon generate --slug genetic-engineering-of-nature-gene-drives-de-extinction --round 1 --n 2` (and `--scene "..."` for the island scene), then pick, normalize, paste the `brief` output under Prompt, write `primary_image_prompt`, and rerun `load_universe --slug genetic-engineering-of-nature-gene-drives-de-extinction`.

Resume, round 1 (credit refilled), scene A (mammoth on a hill with pond, mosquito, mouse, stream) and scene B (dodo-like bird on an island with tree, pond, mosquito, mouse, sea ripples), two samples each, $0.57. Picked r1-c: the island reads as the whole topic (a lost bird for de-extinction, island mice and mosquitoes as gene-drive targets), the bird overlaps the tree, fills match the category art, no frame or text. Mammoth r1-a/b render cleanly but the mammoth is the revival camp's emblem; r1-d's tree floats with a doubled offset fill. No edit round needed; 40px thumbnail reads as a bird beside a tree on a mound. Scene above updated to scene B.
