# Anova AlO — Sous Vide Command Suite

Browser-based sous vide command suite with a live 3D bath, recipe library,
timers, and a docking simulator that shows the Anova clamped into a 6 qt
container with the hinged lid closing over its shaft.

**Current revision:** 1.1 (see [REVISIONS.md](REVISIONS.md) and git tags `v1.0.0`, `v1.1.0`)

## Pages

- `index.html` — the command suite (Dashboard, Docking Simulator, recipes, timers, notes, BLE tools)
- `models.html` — 3D viewer for Anova, beef, chicken, container, and lid

## Files

| File | What it is |
| --- | --- |
| `index.html` | Single-file app (three.js + Tailwind via CDN) |
| `anova.glb` | Anova Precision Cooker Mini model |
| `beef.glb` | Beef model (textures resized to 1024 px WebP) |
| `chicken.glb` | Chicken model |
| `rubbermaid_6qt_square_container.glb` | Clear square container (procedural) |
| `rubbermaid_6qt_hinged_lid.glb` | Two-panel hinged lid with a round shaft hole |
| `build_container.py` / `build_lid.py` | Generators for the Rubbermaid models |
| `REVISIONS.md` | Revision history + rollback instructions |

## Run locally

```bash
python3 -m http.server 8000
# open http://localhost:8000/
```

## GitHub Pages

Settings → Pages → Source: Deploy from a branch → Branch: `main`, folder: `/ (root)`.

Site: https://spellstackstudios.github.io/anova-alo/

## Rollback

See `REVISIONS.md`. Use `git checkout v1.0.0` (or any tag) to inspect or recover a previous state.
