# Pixel Art and 8-Bit: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **Pixel Art and 8-Bit** style (1980s consoles, ongoing).

## Art direction
Build the page like a scene from a 1980s console game. Choose one pixel size and never break it. Draw a night landscape, a hero and a house from small character maps rendered to crisp squares, using about ten colours. Content appears in stepped dialogue boxes that type out when the visitor presses the button, and the hero walks in hard two-frame steps. Let the page be playable in a tiny way.

## Must be visible at first glance
- One visible pixel size across the page
- Limited palette per scene
- Stepped borders and dialogue boxes
- Animation in a few hard frames

## Colour
- Night: `#1d2b53`
- Grass: `#00a35a`
- Gold: `#ffcc33`
- Bone: `#fff1e8`
- Rose: `#ff4d6d`

## Type
VT323, Press Start 2P (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- Mixed pixel sizes
- Smooth shadows and curves
- Long text in tiny pixel fonts

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
