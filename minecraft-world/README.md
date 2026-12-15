# Event Horizon — A Lost World

A cinematic sci-fi exploration prototype built with HTML, CSS, JavaScript and Three.js.

## Experience
- A dramatic black hole with a dark event-horizon core, glowing accretion disc and animated halo
- Alien valley with jagged mesas, fractured rocks and glowing bioluminescent spires
- Distant gas giant, deep star field, atmospheric fog and cinematic lighting
- First-person exploration with desktop and mobile controls
- Nine luminous fragments to discover and collect
- Suit-power meter that responds to movement and fragment collection

## Run locally
Serve this folder with any static web server and open index.html. Three.js is loaded from jsDelivr, so an internet connection is required.

## Controls
- **WASD / Arrow keys**: move
- **Mouse**: look around (click the world to capture the mouse)
- **Shift**: sprint
- **Space**: hop
- **Mobile**: directional pad, drag to look and hop button

## Publish with GitHub Pages
The repository includes .github/workflows/deploy-minecraft-demo.yml, which publishes this folder when it changes on main. The expected public URL is:

https://rayha445.github.io/World-Scope-/

This is an evolving browser-game prototype. Performance and appearance can vary by device; a modern browser and internet connection are recommended.


## Voxel Overworld visual direction

The browser demo uses an original Minecraft-inspired visual direction: pixel-sized grass texture, stepped block mountain silhouettes, cubic drifting clouds, block-built village structures, simple readable silhouettes, and a bright Overworld sky. The black-hole landmark remains a separate science-fiction discovery in the distance.

The environment borrows broad visual principles from Minecraft's official Vibrant Visuals discussion—directional sunlight, atmospheric fog, reflective water and readable block shadows—without copying Minecraft's proprietary textures or assets. Mountain forms follow a seeded procedural placement approach inspired by the documented terrain/biome/feature generation passes.

Research references:
- Minecraft Vibrant Visuals: https://www.minecraft.net/en-us/article/minecraft-vibrant-visuals
- Minecraft world generation overview: https://learn.microsoft.com/en-us/minecraft/creator/documents/world-generation?view=minecraft-bedrock-stable
- Three.js InstancedMesh documentation: https://threejs.org/docs/#api/en/objects/InstancedMesh
