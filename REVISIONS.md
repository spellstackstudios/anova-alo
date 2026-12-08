# Anova AlO — Revision History

Use git tags to roll back if something breaks.

| Rev | Tag | Date | Notes |
|-----|-----|------|-------|
| 2.7 | v2.7.0 | 2026-12-07 | WebGL shader techniques: animated water caustics/ripples + glass fresnel edge glow |
| 2.6 | v2.6.0 | 2026-12-07 | Removed extra 90° X rotation so Anova stands upright on the rim |
| 2.5 | v2.5.0 | 2026-12-07 | Shifted Anova left so it clamps on the right rim instead of sitting outside the tank |
| 2.4 | v2.4.0 | 2026-12-07 | Anova: +90° on X, scale +80%, raised ~1 inch on Y |
| 2.3 | v2.3.0 | 2026-12-07 | Anova auto-orients so longest axis is vertical; scaled and placed on right rim |
| 2.2 | v2.2.0 | 2026-12-07 | Anova stands upright on the rim (removed bad Z-up rotation); removed Rubbermaid overlay that caused bottom flickering; raised water and rack |
| 2.1 | v2.1.0 | 2026-12-07 | Fixed blank 3D bath (contGeo ReferenceError); procedural tank always renders, Rubbermaid GLB optional |
| 1.9 | v1.9.0 | 2026-12-07 | Fixed Anova + meat model scale/position on main bath; boosted lighting; added Beef/Chicken quick buttons on 3D card |
| 1.8 | v1.8.0 | 2026-12-07 | Added Shelf & Cart tab (embeds https://rafaelgiannini.github.io/shelf-and-cart/) |
| 1.7 | v1.7.0 | 2026-12-06 | Main page 3D bath now uses the real anova.glb (kept status LED + spinning impeller) |
| 1.6 | v1.6.0 | 2026-12-06 | Beef/chicken toggle in docking; real updated GLB models used in main page bath animation |
| 1.5 | v1.5.0 | 2026-12-06 | Updated beef + chicken GLBs loaded into the live docking viewer (inside the bath) |
| 1.4 | v1.4.0 | 2026-12-06 | Fix temperature display (BLE Celsius → display unit), add disconnect buttons under Connection settings |
| 1.3 | v1.3.0 | 2026-12-06 | Remote Relay: PC holds BLE, phone/other session controls via PeerJS without disconnecting |
| 1.2 | v1.2.0 | 2026-12-06 | Connected Devices panel + known device list (localStorage), phone-friendly note, live status meta |
| 1.1 | v1.1.0 | 2026-12-06 | Branding update to Anova AlO, rev display added, models.html expanded (chicken + container + lid), REVISIONS.md created |
| 1.0 | v1.0.0 | 2026-12-06 | Initial baseline push — full command suite, docking simulator, optimized beef + anova + rubbermaid models, chicken.glb included |

## How to roll back

```bash
# List tags
git tag

# Check out a previous revision (detached HEAD, safe to inspect)
git checkout v1.0.0

# Or create a recovery branch from an old tag
git checkout -b recover-from-1.0 v1.0.0
```

The live site always reflects the `main` branch. Tags are permanent checkpoints.
