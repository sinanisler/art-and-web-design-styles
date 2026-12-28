# Dithering and 1-Bit: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **Dithering and 1-Bit** style (1970s printers and screens, revived since 2022).

## Art direction
Limit the page to two colours, pale paper and one deep blue. All pictures are rendered live and reduced to pure on or off pixels with an ordered matrix, so the shades become woven patterns. The hero is a slowly lit sphere above a rippling sea. Pixels are large, equal and aligned to a grid. Panels use fixed fill patterns instead of tints. Type is clean and small next to them, always on solid colour.

## Must be visible at first glance
- Images made of two colours and ordered dots
- Visible square pixels at one size
- Patterns instead of grey
- Sharp small type beside grainy pictures

## Colour
- Paper: `#e9edf0`
- Ultramarine: `#1a1aa6`

## Type
Space Grotesk, Pixelify Sans (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- Dither as a faint overlay
- Mixing dot sizes
- Dither behind text

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
