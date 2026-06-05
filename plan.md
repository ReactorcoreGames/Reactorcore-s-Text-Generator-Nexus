# Nexus Portal — Build Plan

## Goal Summary
Create a top-level `index.html` that acts as a visual portal/catalog for all 31 text generators in this project. Clicking a generator card opens it; the browser back button returns to the nexus. The existing launcher files already handle starting the server and opening `localhost:8000`, so the nexus at root level is all that's needed.

---

## File to Create
- `index.html` at the project root (`Cool Action/index.html`)

No other files need to be created or modified. The launcher files (`win_launch_game.bat`, `mac_launch_game.command`, `linux_launch_game.sh`, `server.exe`) are already correct — they open `localhost:8000` which will serve this new root `index.html`.

---

## Generator List
Defined as a JS array near the top of the `<script>` block. Each entry is an object with:
- `name` — display name (title-cased, human-readable)
- `folder` — exact folder name on disk (used to build the href and the cover image path)

This makes adding/removing/renaming a generator a single-line edit.

```js
const generators = [
  { name: "Ability Combat Power",              folder: "ability combat power" },
  { name: "Artstyle, Mood, Filters, Light",    folder: "artstyle, mood, filters, light" },
  { name: "Camera Pro Tricks",                 folder: "camera pro tricks" },
  { name: "Container Transparent Filled",      folder: "container transparent filled" },
  { name: "Corporate Branded Things",          folder: "corporate branded things" },
  { name: "Crosshair Reticle",                 folder: "crosshair reticle" },
  { name: "Doomsday Event",                    folder: "doomsday event" },
  { name: "Epic Superweapon",                  folder: "epic superweapon" },
  { name: "Food Yummies",                      folder: "food yummies" },
  { name: "Genemon",                           folder: "genemon" },
  { name: "Horrifying Abomination",            folder: "horrifying abomination" },
  { name: "Locations: Crazy Backgrounds",      folder: "locations, crazy backgrounds" },
  { name: "Locations: Human Made Places",      folder: "locations, human made built places" },
  { name: "Locations: Megastructures in Space",folder: "locations, megastructures in space" },
  { name: "Locations: Natural Biome Zones",    folder: "locations, natural biome zones" },
  { name: "Locations: Space & Exoplanets",     folder: "locations, space and exoplanets" },
  { name: "Loot Surprise",                     folder: "loot surprise" },
  { name: "Mecha War Robot",                   folder: "mecha war robot" },
  { name: "Particle Effect Texture",           folder: "particle effect texture" },
  { name: "Reactor Machine",                   folder: "reactor machine" },
  { name: "Structure Building Smash",          folder: "structure building smash" },
  { name: "Symbols, Emblems, Logos",           folder: "symbols, emblems, logos" },
  { name: "Texture Seamless Tiling",           folder: "texture seamless tiling" },
  { name: "Umbrella Term Things",              folder: "umbrella term things" },
  { name: "Vehicle Being Wrecked",             folder: "vehicle being wrecked" },
  { name: "Warrior Scifi Badass",              folder: "warrior scifi badass" },
  { name: "Weapon Ammo Types",                 folder: "weapon ammo types" },
  { name: "Weapon Any Complex",                folder: "weapon any complex" },
  { name: "Weapon Grenade Device",             folder: "weapon grenade device" },
  { name: "Weapon Guns Simple",                folder: "weapon guns simple" },
  { name: "Weapon Melee CQC",                  folder: "weapon melee cqc" },
];
```

Cards are rendered from this array via JS — no HTML is hardcoded per generator.

---

## Card Behavior
- Each card is an `<a>` tag linking to `./{folder}/index.html`
- Cover image src: `./{folder}/cover.jpg` (confirmed present in all 31 folders)
- Clicking opens the generator in the same tab; back button returns to nexus
- Hover effect: slight scale-up + border glow

---

## Visual Design

### Color Palette
Inherited and extended from `ability combat power/index.html`:

| Variable              | Value     | Role                        |
|-----------------------|-----------|-----------------------------|
| `--bg`                | `#1a1a2e` | Base background (Dark Void) |
| `--surface`           | `#4b5bbb` | Card surface (Arcane Purple)|
| `--primary`           | `#ff7700` | Accent / glow (Ember Orange)|
| `--primary-dark`      | `#cc4400` | Hover states (Deep Lava)    |
| `--secondary`         | `#44ccff` | Secondary accent (Sky Blue) |
| `--accent`            | `#33ff33` | Highlight (Radiant Green)   |
| `--border`            | `#ffdd00` | Border / Electric Yellow    |
| `--text`              | `#ffffff` | Primary text                |
| `--text-light`        | `#a6a6ff` | Subtitle / muted text       |

### Background
Vertical gradient on `body`:
```css
background: linear-gradient(to bottom, #0d0d1a, #1a1a2e 40%, #2a1a3e);
```
This gives a subtle purple-to-deep-void fade without departing from the palette.

### Page Header
- Large bold title, e.g. **"TEXT GENERATOR NEXUS"** or similar dramatic title
- Subtitle in `--text-light` color
- Centered, with generous top padding

### Grid Layout
- CSS Grid: `repeat(auto-fill, minmax(220px, 1fr))`
- Gap: ~16–20px
- Max width container: ~1200px, centered

### Card Structure (per generator)
```
┌─────────────────────┐
│   cover.jpg image   │  ← fixed height ~160px, object-fit: cover
│                     │
├─────────────────────┤
│  Generator Name     │  ← bold, larger font, centered
│  (optional subtext) │  ← e.g. "Text Generator" in --text-light
└─────────────────────┘
```
- Border: 2px solid `--border` (Electric Yellow)
- Border-radius: ~10px
- Background: `--surface`
- Box shadow using orange glow on hover
- Transition: scale(1.03) on hover

### Typography
- Font: system font stack (same as existing generators)
- Page title: `font-size: 3rem+`, `font-weight: 900`, `letter-spacing: 0.05em`
- Card name: `font-size: 1.1rem`, `font-weight: 700`
- All caps or title case for card names (title case preferred for readability)

---

## Excluded from Nexus
- `!template app mk3` — dev template folder, intentionally omitted from the generators array

---

## Notes for Implementation
- Pure HTML/CSS/JS, zero external dependencies, no build step
- All asset paths are relative, so the file works correctly when served from any localhost port
- The `!template app mk3` folder name starting with `!` is a natural visual cue it's special, but the nexus simply doesn't reference it
- `server.exe` (Mongoose web server) handles Windows without Python; Mac/Linux scripts use `python3 -m http.server 8000`
