# Data-Dense Utility: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **Data-Dense Utility** style (Trading screens since the 1980s).

## Art direction
Serve someone who looks at this screen for eight hours. Fill the viewport with ruled panes: a sortable table with 24px rows, tabular figures and sparklines, a queue, a log and a map of gates. Use black on white, thin grey rules and only two status colours, each paired with a symbol. Column headers stay fixed and sort on click. Density is the feature, so remove every pixel that does not inform.

## Must be visible at first glance
- Compact tables with aligned numbers
- Colour used only for meaning
- Tiny charts inside rows
- Several panes sharing thin rules

## Colour
- White: `#ffffff`
- Ink: `#111827`
- Rule: `#c9ced6`
- Late: `#b42318`
- Early: `#175cd3`
- Band: `#f2f4f7`

## Type
IBM Plex Sans Condensed (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- Hiding numbers behind clicks
- Decorative cards and icons
- Red and green as the only signal

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
