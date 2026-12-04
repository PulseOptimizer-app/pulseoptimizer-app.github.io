# Vanta website

The website for [Vanta](https://github.com/haisakie/pulse), served by GitHub Pages at https://vanta-gg.github.io/.

- `index.html`: the home page, self-contained (inline CSS and JS, self-hosted font). Download buttons point at the newest release that has the exe, and the "What's new" card reads that release live from GitHub. The recent-changes list under it is written by hand: add a line for each release worth mentioning.
- `img/shots/`: app screenshots. They come from the Vanta repo's "UI screenshots" workflow (pictures on the `ui-shots-out` branch), touched up by `python tools/polish_shots.py SHOTS_DIR SCENE_DIR VERSION FONTS_DIR`: the version under the logo, clip thumbnails and the clip editor's picture (frames of the home page's demo arena), and a build-machine-only warning.
- `fps-calculator/`: the FPS calculator. It reads Vanta's own `hardware.json` from the app repo (falls back to `data/hardware.json`).
- `guides/`: FPS guides, built by `python tools/build_guides.py` (edit the content there, then run it).
- `stats.html`: live download counts and stars from GitHub, and a link to the GoatCounter visits dashboard.
- `guide/guide.json`: live data for the app's PC guide, refreshed nightly by `.github/workflows/refresh-guide.yml`.
