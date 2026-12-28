# Blueprint: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **Blueprint** style (1842 process, used until the 1940s).

## Art direction
Present the product as a technical drawing that someone could build from. White lines in three weights sit on a Prussian blue sheet with a faint grid. Show a front view and a cut-away with hatching, numbered callouts, centre lines and dimension arrows with plausible values. Headings sit inside the drawing like notes, and the key facts fill a proper title block at the bottom right. Selecting a part highlights it and explains it.

## Must be visible at first glance
- Fine white lines on deep blue
- Fine and coarse grid
- Dimension lines, callouts and section marks
- Title block in the lower corner

## Colour
- Prussian blue: `#0f3f7a`
- Deep blue: `#0b2f5e`
- Chalk line: `#e8f1ff`
- Pale line: `#8fb6e8`

## Type
Space Mono (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- Numbers that make no sense
- Thick decorative lines
- Handwriting that is hard to read

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
