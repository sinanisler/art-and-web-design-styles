# PC-98: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **PC-98** style (1982 to 1997, Japan).

## Art direction
Compose the screen of a Japanese computer adventure from around 1990. A framed scene window shows a quiet place, a train platform at sunset, drawn in sixteen colours with fine checker dithering between them. A wide text box sits below and a small menu of commands beside it. Choosing a command changes the text. The mood is melancholy, detailed and still. Pixels are small and crisp, and the frame is decorated like a jewellery box.

## Must be visible at first glance
- High-resolution pixels in only sixteen colours
- Checker dithering for light and skies
- Ornate frame around a scene window
- Text box with a command menu

## Colour
- Night: `#111133`
- Violet: `#553377`
- Rose: `#cc6688`
- Amber: `#ffbb77`
- Teal: `#228899`
- Bone: `#eeeedd`

## Type
VT323, Silkscreen (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- Chunky 8-bit pixels
- Smooth gradients
- Copying characters from real games

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
