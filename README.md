# overcli avatars

Portraits for [overcli](https://github.com/overcodelions/overcli) workers: 59 stylised 3D characters on transparent backgrounds, in three groups (people, cyberpunk, aliens).

`manifest.json` lists them: `id`, `label`, `group`.

## Using them

Served through jsDelivr, pinned to a tag so a picture never changes under a link:

```
https://cdn.jsdelivr.net/gh/overcodelions/overcli-avatars@v1/dist/512/<id>.png    # Slack icons, large faces
https://cdn.jsdelivr.net/gh/overcodelions/overcli-avatars@v1/dist/512/<id>.webp
https://cdn.jsdelivr.net/gh/overcodelions/overcli-avatars@v1/dist/128/<id>.webp   # small faces
```

The backgrounds are transparent. overcli draws each worker's own colour behind them.

## Layout

- `originals/<group>/<id>.png`: the source images, 1254×1254
- `dist/512`, `dist/128`: what apps load, built from the originals
- `scripts/build.py`: rebuilds `dist/` and `manifest.json` (needs Pillow)

To add a portrait, drop a square transparent PNG into `originals/<group>/`, run `python3 scripts/build.py`, commit, and tag a new version.

## Licence

[CC0 1.0](LICENSE): no rights reserved. Use them for anything.

## Slack icons

`dist/slack/` has each portrait as Slack shows it: cropped to the face and on a muted colour of its own, as a solid 256px PNG, since Slack draws a see-through icon on white. They're made by overcli's `npm run portraits:tints` from the 512px portraits, with the same colours the app draws behind them. Regenerate them after adding portraits, then tag.
