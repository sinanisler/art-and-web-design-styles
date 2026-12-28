# Scrapbook Collage: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **Scrapbook Collage** style (Collage since 1912, on the web since the 2000s).

## Art direction
Lay out the page as a double spread from a travel scrapbook. Pictures have white borders, one has a torn edge and one is cut out around its subject. Add a train ticket, a receipt, a pressed leaf and squared paper with real notes. Everything overlaps at small, different angles and is held by different things: tape, a pin, a paper clip. Scraps can be picked up and moved. Long text is typed, and only the comments are handwritten.

## Must be visible at first glance
- Overlapping scraps at slight angles
- Tape, pins and torn edges
- Mixed papers: grid, kraft, tickets
- Handwritten notes in the margins

## Colour
- Kraft: `#c9a574`
- Page: `#f4efe4`
- Tape: `#f3d768`
- Ink blue: `#2a4b8d`
- Tomato: `#d8452e`

## Type
Courier Prime, Caveat (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- The same tape on every item
- Neat equal spacing
- Handwriting for long text

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
