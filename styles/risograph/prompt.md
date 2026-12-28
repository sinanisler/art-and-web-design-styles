# Risograph Print: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **Risograph Print** style (1986 machine, art revival since the 2000s).

## Art direction
Think in ink drums, not in screen colours. Choose fluorescent pink, teal and a little yellow, and let every other colour come from multiplying them. Draw a simple scene of large flat shapes with coarse grain, and shift each ink layer a few pixels so that slim white gaps and dark overlaps appear at the edges. The headline is printed twice, once per ink. Small text uses the dark teal alone so it stays sharp.

## Must be visible at first glance
- Two spot colours that mix where they overlap
- Misregistration of a few pixels
- Visible grain and halftone
- Uncoated paper white

## Colour
- Fluorescent pink: `#ff48b0`
- Teal: `#00838a`
- Yellow: `#ffe800`
- Paper: `#f8f6ee`

## Type
Work Sans, Bagel Fat One (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- Full-colour gradients
- Perfect registration
- Grain over the reading text

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
