# Fluent Design: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **Fluent Design** style (2017 to now).

## Art direction
Design a calm desktop workspace. The window base is tinted by the wallpaper behind it, like thin mica, and content sits on a lighter layer above. Corners are small, borders are one pixel and shadows are short. When the pointer comes near, a soft light runs along the borders of nearby items, which is the one special effect. Commands live in a bar at the top and places in a rail at the side. Show believable work in progress.

## Must be visible at first glance
- Tinted translucent base that picks up the wallpaper
- Light that follows the pointer along borders
- Layered panes with small radii
- Command bar and side navigation

## Colour
- Mist: `#e8eef7`
- Layer: `#fbfcfe`
- Accent: `#0f5fb8`
- Bloom: `#b9a5e6`
- Ink: `#1b1b1f`

## Type
Open Sans (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- Strong blur on every surface
- Large rounded cards
- Decorative motion

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
