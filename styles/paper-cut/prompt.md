# Layered Paper Cut: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **Layered Paper Cut** style (Traditional craft, on the web since about 2015).

## Art direction
Build a paper theatre. Six or seven sheets of card, each a single flat colour, are cut into wavy openings and stacked so that you look through them into a small lit scene. Shadows get softer and longer toward the front, which creates the depth. When the pointer moves, near layers move more than far ones. The title is cut from cream card and glued on. Text sits on its own sheet with a slightly uneven edge.

## Must be visible at first glance
- Stacked layers with real drop shadows
- Each layer one flat paper colour
- Depth through size and shade
- Layers shift gently with the pointer

## Colour
- Deep teal: `#0d3b4c`
- Lagoon: `#1d6f7d`
- Mist: `#7cc0b8`
- Coral: `#f2785c`
- Cream: `#fbeedb`

## Type
Nunito, Titan One (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- Same shadow on every layer
- Outlines
- Shiny surfaces

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
