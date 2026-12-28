# Scrollytelling: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **Scrollytelling** style (2012 to now).

## Art direction
Tie one continuous picture to the scroll. The visitor sinks from the surface of the sea to the bottom. The picture stays fixed, the water darkens, a depth meter counts, and different creatures pass at their true depth. Text comes in short steps of one or two sentences on solid plates. Never change the scroll speed, and let people go back up just as easily. With reduced motion, the scenes simply switch.

## Must be visible at first glance
- A picture that stays while the text moves
- Each step changes one thing
- Progress you can feel
- One short thought per step

## Colour
- Surface: `#9fdbe6`
- Twilight: `#1c5d8c`
- Midnight: `#071a33`
- Abyss: `#02060f`
- Glow: `#ffe27a`

## Type
Bricolage Grotesque (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- Taking over the scroll speed
- Animation that explains nothing
- Long paragraphs over the picture

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
