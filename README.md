# coloring

SVG assets for the Color-by-Number game in `tmk_games`. Served via jsDelivr CDN.

## Structure

```
svg/<category>/<id>.svg
```

`<category>` slug: `animal`, `art`, `food`, `nature`, `travel`.

## URL CDN

```
manifest: https://cdn.jsdelivr.net/gh/tmkgroup/coloring/manifest.json
svg:      https://cdn.jsdelivr.net/gh/tmkgroup/coloring/svg/<category>/<id>.svg
```

## Adding new SVGs

1. Drop file `<id>.svg` into `svg/<category>/` (use simple numeric names: `1.svg`, `2.svg`...).
2. Double-click `build.bat` → auto generate manifest + git push.

> Repo MUST be public (jsDelivr requirement).
