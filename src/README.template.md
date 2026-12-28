# Art and Web Design Styles

{{N}} art and web design styles. They run from Gothic (1140) to Liquid Glass (2025). Every style has a working example page and a prompt you can paste into an AI tool.

**[Open the catalog](https://prototype.sinan.im/art-and-web-design-styles/)**

## What is inside

| Path | What it is |
| --- | --- |
| `index.html` | The catalog: search, filters, saved styles and all prompts |
| `styles/<name>/index.html` | The example page: plain HTML, CSS and a little JavaScript |
| `styles/<name>/prompt.md` | The prompt for that style |
| `PROMPTS.md` | All prompts in one file |
| `styles.json` | Everything as data: era, traits, colours, fonts, prompt |

Everything works offline. Download the repo and open `index.html`. The fonts are included, and no page loads anything from another server.

## Use a prompt

1. In the catalog, write your project, for example "a family bakery in Hamburg". It goes into every prompt.
2. Open a style and press **Prompt**. There is a full and a short version.
3. Paste it into your AI tool. Add the example page as a reference if you want a closer match.

## Styles

{{LIST}}

## Add a style

1. Add a block to one of the files in `src/`. The format is explained at the top of `build.py`. Add its name to the moods in `src/tags.json` so that search finds it.
2. Run `python3 build.py`.
3. Run `python3 tools/thumbs.py /path/to/chrome your-style` for the preview picture.

Edit the files in `src/`, not the ones in `styles/`: the build overwrites those.

## Sources

Each entry in `styles.json` links to a background article. The list of styles was put together from these catalogs and guides:

- [daisyUI, UI design trends](https://trends.daisyui.com/)
- [Consumer Aesthetics Research Institute](https://cari.institute/)
- [Fashionsnap, 50 design styles](https://www.fashionsnap.com/article/2026-04-06/50-design-styles/)
- [Kittl, design styles visual guide](https://www.kittl.com/blogs/design-styles-name-stl/)
- [Wbcom Designs, 30 design styles explained](https://wbcomdesigns.com/design-styles/)
- [Artsper, 20th century design movements](https://blog.artsper.com/en/a-closer-look/art-movements-en/20th-century-design-movements/)
- [Tilda, web design trends 2026](https://tilda.education/en/web-design-trends-2026)

All companies, people and products on the example pages are invented.

## Fonts

The fonts in `assets/fonts` come from [Fontsource](https://fontsource.org/) and are open source. Most use the SIL Open Font License 1.1, and a few use Apache 2.0.
