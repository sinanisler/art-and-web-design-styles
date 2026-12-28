# De Stijl: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **De Stijl** style (1917 to 1931, Netherlands).

## Art direction
Construct the page from thick black lines that meet only at right angles. Most fields stay white, and a few carry red, blue or yellow, always near the edge and never next to each other. Line widths differ slightly so the balance is felt, not measured. Content lives inside the fields and respects them. Set the headline in blocky square letters. The grid must be asymmetric and must rearrange, not shrink, on phones.

## Must be visible at first glance
- Thick black lines crossing at right angles
- Large white fields with small primary blocks
- Strict asymmetry
- Square, blocky lettering

## Colour
- White: `#f8f7f2`
- Black: `#0d0d0d`
- Red: `#d6201f`
- Blue: `#1b4b9b`
- Yellow: `#f5cf12`

## Type
Archivo, Rubik Mono One (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- Even grids
- Filling every cell with colour
- Diagonals and curves

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
