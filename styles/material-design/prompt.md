# Material Design: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **Material Design** style (2014 to now).

## Art direction
Generate the whole palette from a single seed green and name colours by role: primary, container, surface, on-surface. Lay content on tonal surfaces with large 28px corners. Provide one floating action button for the main task, a navigation rail on desktop that becomes a bottom bar on phones, chips for filters and lists with clear states. Press feedback is a ripple that starts where the finger lands.

## Must be visible at first glance
- Tonal colour roles from one seed colour
- Big pill buttons and a floating action button
- Elevation shown by tone and soft shadow
- Ripple on press

## Colour
- Primary: `#37693d`
- Container: `#b9f0b8`
- Surface: `#f7fbf2`
- Surface high: `#e6eae0`
- On surface: `#181d18`

## Type
Roboto Flex (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- Random shadow depths
- More than one floating button
- Mixing square and round shapes without a rule

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
