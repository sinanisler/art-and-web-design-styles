# Newspaper: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **Newspaper** style (17th century to now).

## Art direction
Lay out a real front page. The nameplate spans the top between rules, with date and price beside it. One lead story takes most columns, and its size alone says that it is the most important. Smaller stories, a weather box and classified notices pack in around it, separated by hairlines, with text justified and hyphenated. Pictures are fine line engravings. Use black on cool newsprint, and one spot colour at most. Write true headlines with verbs.

## Must be visible at first glance
- Narrow justified columns with thin rules
- Blackletter or serif nameplate
- Headline sizes that rank the news
- Dense page with tiny notices

## Colour
- Newsprint: `#f1f0ec`
- Ink: `#141414`
- Rule: `#8b8a86`
- Spot: `#9c1c1c`

## Type
Old Standard TT, UnifrakturCook (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- Yellowed paper texture
- Every story at the same size
- Columns that force readers up and down on phones

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
