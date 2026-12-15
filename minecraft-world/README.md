# Black Hole: Lost World

A browser-based, Minecraft-inspired 3D open-world demo built with HTML, CSS, JavaScript and Three.js.

## Features
- Stylized voxel-like green valley, trees, flowers and rolling hills
- European-inspired cottage with roof, windows, door and chimney
- Giant black hole with animated glowing accretion rings
- Continuous day, golden-hour and night cycle with stars, sun and moon
- First-person movement, mouse look and basic solid-block collision
- Three-slot inventory with Grass, Wood and Stone blocks
- Mine blocks to collect materials; place blocks using the selected inventory slot
- Mobile direction pad, touch-look, mine and place buttons
- Reflective pond landmark

## Run locally
Open this folder with a local static web server, then visit `index.html`. The Three.js module is loaded from jsDelivr, so an internet connection is required.

## Controls
- **WASD / Arrow keys**: move
- **Mouse**: look around (click the world to capture the mouse)
- **Left click**: mine a block and collect it
- **Right click**: place the selected block (uses one inventory item)
- **1 / 2 / 3**: select Grass, Wood or Stone
- **Shift**: run
- **Mobile**: direction pad and drag to look; use the pickaxe and plus buttons to mine/place

## Publish with GitHub Pages
A GitHub Actions workflow is included at `.github/workflows/deploy-minecraft-demo.yml`. It publishes this folder whenever files in `minecraft-world/` are pushed to `main`.

One-time setup:
1. Open the repository **Settings → Pages**.
2. Under **Build and deployment**, set **Source** to **GitHub Actions**.
3. Open the **Actions** tab and check the **Deploy Minecraft World Demo** workflow.
4. After a successful run, the site will be available at `https://rayha445.github.io/World-Scope-/`.

This is a small playable prototype, not a full Minecraft clone. Advanced crafting, survival mechanics, world saving and multiplayer are not included yet.
