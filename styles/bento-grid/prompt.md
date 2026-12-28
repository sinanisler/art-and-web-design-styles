# Bento Grid: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **Bento Grid** style (2022 to now).

## Art direction
Think of a real lunch box. One dark tray holds compartments of clearly different sizes, and each compartment carries exactly one thing: a big claim, a live clock, a tiny chart, a picture, a switch. Fill at least half of the cells with something you can see or use, not text. Gaps and radii never change. On phones the tray becomes two columns and the large cell still leads.

## Must be visible at first glance
- Cells of different sizes in one strict grid
- One idea per cell
- Equal gaps and shared corner radius
- At least one cell that does something

## Colour
- Rice: `#fffdf7`
- Nori: `#16241c`
- Salmon: `#ff8a6b`
- Egg: `#ffd84d`
- Shiso: `#7fbf6a`

## Type
Bricolage Grotesque (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- Equal-sized cells, which is only a card list
- Filling cells with icons and slogans
- Losing the reading order on phones

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
