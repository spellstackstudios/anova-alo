# Anova Dock — Sous Vide Command Suite

A browser-based sous vide command suite with a live 3D bath, recipe library,
timers, and a docking simulator that shows the Anova clamped into a 6 qt
container with the hinged lid closing over its shaft.

## Pages

- `index.html` — the command suite (Dashboard, Docking Simulator, recipes, timers, notes, BLE tools)
- `models.html` — 3D viewer for the Anova and beef models

## Files

| File | What it is |
| --- | --- |
| `index.html` | Single-file app (three.js + Tailwind via CDN) |
| `anova.glb` | Anova Precision Cooker Mini model |
| `beef.glb` | Beef model (textures resized to 1024 px WebP) |
| `rubbermaid_6qt_square_container.glb` | Clear square container (procedural, see `tools/`) |
| `rubbermaid_6qt_hinged_lid.glb` | Two-panel hinged lid with a round shaft hole |
| `tools/build_container.py` | Generates the container model (trimesh) |
| `tools/build_lid.py` | Generates the lid model (trimesh + manifold3d) |

## Run locally

The page loads `.glb` files, so it has to be served over HTTP:

```bash
python3 -m http.server 8000
# open http://localhost:8000/
```

## Rebuilding the models

```bash
pip install trimesh numpy manifold3d
python3 tools/build_container.py
python3 tools/build_lid.py
```

Both scripts write to `/mnt/user-data/outputs/`; change the output path at the
bottom of each script if you run them elsewhere.

## GitHub Pages

Settings → Pages → Build and deployment → Source: *Deploy from a branch* →
Branch: `main`, folder: `/ (root)`. The site then lives at
`https://<your-username>.github.io/<repo-name>/`.
