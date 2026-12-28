# Liquid Glass: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **Liquid Glass** style (2025 to now).

## Art direction
Put rich, full-bleed content first and keep glass for the controls that float above it. Each control is a thick lens: a nearly clear centre, a displaced and magnified edge, a sharp white rim highlight at the top left and a second at the bottom right. A single glass lens slides between tabs and stretches slightly while it moves. Offer a solid version when the person prefers reduced transparency.

## Must be visible at first glance
- Bright bent rim highlights
- Pill and lens shapes floating above content
- Refraction distorts what lies beneath
- Controls only, never the content

## Colour
- Sea: `#0a6c8f`
- Foam: `#dff6f2`
- Sand: `#f1d9a7`
- Coral: `#ff7b54`
- Deep: `#052c3b`

## Type
Figtree (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
- Glass behind long text
- Stacked glass on glass
- Forgetting a solid fallback for reduced transparency

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
