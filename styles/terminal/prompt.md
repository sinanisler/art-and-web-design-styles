# Terminal and ASCII: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **Terminal and ASCII** style (1970s screens, revived in the 2020s).

## Art direction
Lock the entire page to a monospaced character grid. Use amber phosphor on a warm black tube instead of the usual green. Draw the hero as animated ASCII, a slowly turning ring shaded with characters from light to dense. Frame sections with line characters, invert the colours for hover and focus, and give the visitor a working prompt with a handful of commands that reveal the content.

## Must be visible at first glance
- Every element sits on a character grid
- Boxes drawn with line characters
- ASCII picture as the hero
- A prompt you can really type into

## Colour
- Tube: `#1a1300`
- Amber: `#ffb52e`
- Dim amber: `#b67f1c`
- Highlight: `#ffe2a3`

## Type
IBM Plex Mono (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- Green Matrix rain
- Fake typing that delays reading
- Mixing in a second typeface

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
