# Low Poly: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **Low Poly** style (About 2012 to 2016, from early 3D games).

## Art direction
Fold the scene from triangles. A mountain, its snow and the lake below are one mesh of flat faces, and every face gets its tone from a single low sun at the left. Keep the number of faces small enough that the eye can count them. The colours come from one early morning: peach sky, blue-grey rock, dark pine and one clay-red tent. Leave the sky calm for the headline. Text panels are plain, with one cut corner.

## Must be visible at first glance
- Surfaces broken into flat triangles
- One light direction, one tone per face
- No outlines and no smooth shading
- Simple objects with few faces

## Colour
- Dawn: `#f7c59f`
- Ridge: `#5b7f95`
- Pine: `#1f4d45`
- Snow: `#f4f7f5`
- Clay: `#c8553d`

## Type
Outfit (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- Triangle wallpaper behind text
- Random colours per triangle
- Smooth gradients inside faces

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
