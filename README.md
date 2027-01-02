# Aetherwild Pixel Edition

Aetherwild Pixel Edition is a single-player monster-taming RPG set in the Astra Region. Pick a starter, build a team and explore with a companion that turns and moves with you.

**Pixel Edition · v5.7.25** | [Release and downloads](https://github.com/KrustyDabz/Aetherwild-Pixel-Edition/releases/tag/v5.7.25)

## Play offline

1. Download the [standalone HTML](https://github.com/KrustyDabz/Aetherwild-Pixel-Edition/releases/download/v5.7.25/Aetherwild_Pixel_Edition_v5.7.25.html) or the [game ZIP](https://github.com/KrustyDabz/Aetherwild-Pixel-Edition/releases/download/v5.7.25/Aetherwild_Pixel_Edition_v5.7.25.zip). If you chose the ZIP, extract it first.
2. Open `Aetherwild_Pixel_Edition_v5.7.25.html` in a desktop browser. The first load may take a few seconds while the browser decodes the artwork.
3. Keep the HTML file. It includes the game and all follower graphics.

**Moving a save** — Use **Export Save** in your previous game and keep a copy of the JSON file. Open the new version and choose **Import Save**. Browser storage may change when you move or rename an HTML file.

## What is in the game

- Aetherwild Pixel Edition v5.7.25: 19 caves, Gilt Coil and the Battle Tower.
- Explore the Astra Region, tame Aetherlings and collect 10 Emblems.
- Field Journal, Gallery, Export Save and Import Save are built in.
- One HTML file. All code, art and sound are inside it.

## Followers and swimming

All 201 Aetherlings have animated follower sprites scaled to their mounted size. Both trainers have swimming animations for eligible partners. For Android, see the [separate APK release](https://github.com/KrustyDabz/aetherwild-mobile/releases/latest).

## Riding and flying

Press **V** on a route to choose a partner and travel mode. All 201 Aetherlings have four-frame mounted animations for both trainers. Running follows your travel speed. Flying partners keep beating their wings while hovering.

![Riding Nebulastag](riding.png) ![Flying with Galeowl](flying.png)

## Eight directions for every companion

![Six Aetherlings shown in all eight directions](preview.png)

Every Aetherling has front, back, profile and diagonal artwork for following you. The game mirrors the rightward views for leftward movement. Companions turn as they follow your path. Use the separate mount button to switch travel modes.

## Build from the repository

Download the repository source or clone it. Run `python3 build.py` from the project folder (on Windows, `py build.py`). Python 3.9 or newer is sufficient. The script joins the numbered files in `dist/`, checks their SHA-256 digest and writes the playable HTML, ZIP archive and checksums to `build/`. The numbered files belong together.

[Release notes](RELEASE.md) · [Previous v5.7.23 release](https://github.com/KrustyDabz/Aetherwild-Pixel-Edition/releases/tag/v5.7.23) · [v0.1 build](https://github.com/KrustyDabz/Aetherwild-Pixel-Edition/blob/b6e1d09501d46d4ab1cddfbbb22e034b3be680ca/Aetherwild_Prism_v0.1.html)
