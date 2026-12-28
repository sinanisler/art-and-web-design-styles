# Art and Web Design Styles

{{N}} art and web design styles. Every style has a working example page and a prompt you can paste into an AI tool.

**[Open the catalog](https://prototype.sinan.im/art-and-web-design-styles/)**

## What is inside

| Path | What it is |
| --- | --- |
| `index.html` | The catalog, with search, sorting and all prompts |
| `styles/<name>/index.html` | The example page: plain HTML, CSS and a little JavaScript |
| `styles/<name>/prompt.md` | The prompt for that style |
| `PROMPTS.md` | All prompts in one file |
| `styles.json` | Everything as data: era, traits, colours, fonts, prompt |

Everything works offline. Download the repo and open `index.html`. The fonts are included, and no page loads anything from another server.

## Use a prompt

1. Open a style and press **Prompt**.
2. Copy it and replace the text in square brackets with your product.
3. Paste it into your AI tool. Add the example page as a reference if you want a closer match.

## Styles

{{LIST}}

## Add a style

1. Add a block to one of the files in `src/`. The format is explained at the top of `build.py`.
2. Run `python3 build.py`.
3. Run `python3 tools/thumbs.py /path/to/chrome your-style` for the preview picture.

Edit the files in `src/`, not the ones in `styles/`: the build overwrites those.

## Styles for a next round

These came up in the research and are not built yet: Afrofuturism, American Kitsch, Arts and Crafts, Atompunk, Azulejo, Biophilic, Botanical Plate, Chalkboard, Coquette, Cottagecore, Cross-Stitch, Cubism, Cybercore, Dada, Dark Academia, Deconstructivism, Dieselpunk, Dithering, Dopamine Design, Expressionism, Fluent Design, Futurism, Gen X Soft Club, Global Village Coffeehouse, Illuminated Manuscript, Indie Sleaze, Islamic Geometric, Kidcore, Letterpress, Linocut, Lo-fi, Low Poly, McBling, Metalheart, Newspaper, New Wave, Organic Blobs, PC-98, Polish Poster School, Receipt, Rubber Hose, Scandinavian, Scrollytelling, Seapunk, Steampunk, Stencil and Graffiti, Streamline Moderne, Superflat, Suprematism, Surrealism, Utopian Scholastic, Vienna Secession, Watercolour, Western, Whimsigothic.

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
