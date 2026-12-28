# Receipt: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **Receipt** style (1970s tills, a web look since 2020).

## Art direction
Print the page. A narrow strip of thermal paper comes out of a slot at the top of the screen and rolls down line by line. Everything is set in one monospaced face, with dotted leaders to the prices, rules made from characters and a bar code that carries the call to action. The print is slightly uneven, and one rubber stamp breaks the order. The items are the content: what the person did, bought or achieved. The total is the punch line.

## Must be visible at first glance
- One long narrow paper strip
- Monospaced lines with dots to the price
- Torn zigzag edge and faded print
- Totals, codes and thank-you lines

## Colour
- Counter: `#3f6f5f`
- Thermal: `#fdfdfb`
- Print: `#26262b`
- Stamp: `#c2304a`

## Type
Cutive Mono, Courier Prime (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- Tiny grey text
- Paper on a wooden table photo
- Forgetting the total

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
