# Minimalism: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **Minimalism** style (1960s art, on the web since the 2000s).

## Art direction
Remove until it breaks, then put one thing back. Place a single product on a near-white field, off centre, with space on every side. Use one typeface in two sizes and one weight. Let one small spot of colour belong to the product itself, never to the interface. The page should feel silent and certain, like a room with one chair.

## Must be visible at first glance
- One focal object on an empty field
- Two text sizes only
- Margins far larger than feels normal
- No boxes, lines or shadows

## Colour
- Paper: `#f7f7f5`
- Ink: `#161616`
- Stone: `#6b6b66`
- Lamp: `#ffb000`

## Type
Hanken Grotesk (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- Empty space with nothing worth looking at
- Pale grey text that fails contrast
- Hiding navigation people need

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
