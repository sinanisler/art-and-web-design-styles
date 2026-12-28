# FUI and HUD: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **FUI and HUD** style (1970s film screens to now).

## Art direction
Design the docking screen of a small spacecraft so that a pilot could really use it. One reticle in the centre shows the port and how far off you are. Around it, thin rings, ticks and brackets each show a real value such as distance, roll or fuel. Three levels of brightness sort the information, and orange appears only when something needs action. Let the pointer or keys steer the ship, and make the numbers respond.

## Must be visible at first glance
- Thin rings, ticks and brackets around a target
- Condensed numbers that update
- Text along curves and edges
- One warning colour over a cool base

## Colour
- Hull: `#10201c`
- Phosphor: `#b6f5d0`
- Dim: `#5f9a80`
- Warning: `#ff8a3c`

## Type
Share Tech Mono (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- Meaningless rotating circles
- Everything the same brightness
- Blue on black by reflex

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
