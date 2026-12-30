# Aetherwild Prism

Aetherwild Prism is a single-player monster-taming RPG set in the Astra Region. Pick a starter, build a team and explore with a companion that turns and moves with you.

**Pixel Edition · v5.6.17** | [Release and downloads](https://github.com/KrustyDabz/Aetherwild-Pixel-Edition/releases/tag/v5.6.17)

## Play offline

1. Download the [standalone HTML](https://github.com/KrustyDabz/Aetherwild-Pixel-Edition/releases/download/v5.6.17/Aetherwild_Prism_v5.6.17.html) or the [game ZIP](https://github.com/KrustyDabz/Aetherwild-Pixel-Edition/releases/download/v5.6.17/Aetherwild_Prism_v5.6.17.zip). If you chose the ZIP, extract it first.
2. Open `Aetherwild_Prism_v5.6.17.html` in a desktop browser. The first load may take a few seconds while the browser decodes the artwork.
3. Keep the HTML file. It includes the game and all follower graphics.

**Moving a save** — Use **Export Save** in your previous game and keep a copy of the JSON file. Open the new version and choose **Import Save**. Browser storage may change when you move or rename an HTML file.

## Eight directions for every companion

![Six Aetherlings shown in all eight directions](preview.png)

All 201 Aetherlings have front, back, profile and diagonal artwork. The game mirrors the three rightward views for leftward movement. Walk cycles use different motion for wings, bodies and feet.

The [optional sprite pack](https://github.com/KrustyDabz/Aetherwild-Pixel-Edition/releases/download/v5.6.17/Aetherwild_Sprites_v5.6.17.zip) includes a species index, transparent base strips and walking sheets. Read the columns from right through down-right, down, down-left, left, up-left, up and up-right. Each walking column loops through eight rows.

## Build from the repository

Download the repository source or clone it. Run `python3 build.py` from the project folder (on Windows, `py build.py`). Python 3.9 or newer is sufficient. The script joins the numbered files in `dist/`, checks their SHA-256 digests and writes the playable HTML, archives, preview and checksums to `build/`. The numbered files belong together.

[Release notes](RELEASE.md) · [Previous v0.1 build](https://github.com/KrustyDabz/Aetherwild-Pixel-Edition/blob/b6e1d09501d46d4ab1cddfbbb22e034b3be680ca/Aetherwild_Prism_v0.1.html)
