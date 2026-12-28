# Neumorphism: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **Neumorphism** style (2019 to 2021).

## Art direction
Mould the entire interface from one pale blue-grey material. Raised controls carry a white shadow at the top left and a darker one at the bottom right. Pressed or active controls invert to inset shadows. Because the surfaces are so soft, keep text dark and use one hot orange for everything that is on. Show a thermostat as the centrepiece, with a real working dial.

## Must be visible at first glance
- Element and background share one colour
- A light shadow top left and a dark shadow bottom right
- Pressed states use inset shadows
- One small accent colour for active things

## Colour
- Surface: `#e3e8ef`
- Dark shadow: `#b7c0ce`
- Light shadow: `#ffffff`
- Text: `#37445a`
- Active: `#d9480f`

## Type
Nunito (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- Text or icons too close to the background
- Relying on shadow alone to show state
- Long reading pages

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
