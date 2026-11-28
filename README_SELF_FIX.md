# Elden Ring Quest Tracker — Self-Fix & Modding Guide

You can fix almost any quest issue yourself in **30 seconds** without recompiling Rust or needing AI credits, because the mod **hot-reloads `quests.json` live** while Elden Ring is running.

---

## 1. File Locations

- **Live Game Folder:** `<Elden Ring Game Dir>\mods\`
  - `elden_ring_quest_tracker.dll` — The compiled mod DLL
  - `quests.json` (and `data\quests.json`) — Quest database (hot-reloaded live on save!)
  - `quest_tracker.log` — Live log of every `FLAG FLIP:` and hook event
  - `quest_tracker_save.json` — Saved settings, pinned quest, and Objective Card position
  - `portraits\` — Character `.png` portraits
- **Source Project:** `<repo_root>\`
  - `src\overlay.rs` — UI, HUD, hotkeys, portraits, SVG icons
  - `src\quests.rs` — Quest loading, flag evaluation, monotonic progression
  - `data\quests.json` — Master quest database
  - `svg\` — Embedded UI SVG icons (`plus.svg`, `setteng.svg`, `traking.svg`, circles)

---

## 2. Understanding a Step in `quests.json`

Each step in `quests.json` looks like this:

```json
{
  "step_number": 3,
  "chronological_order": 27,
  "description": "Castle Morne rear beach: defeat Leonine Misbegotten...",
  "map": "m60_43_30_00",
  "pos": [-30.46, 0.48, -7.45],
  "complete_flag": 1043319207,
  "complete_any": [1043319207, 1045349256],
  "fail_flags": [3381, 3383],
  "all_locations": [
    {
      "map": "m60_43_30_00",
      "pos": [-30.46, 0.48, -7.45]
    }
  ]
}
```

- **`chronological_order`:** Controls the `100% Linear Walkthrough` order (`#001` → `#264`).
- **`map` & `pos`:** Where the 3D beacon and compass point.
- **`all_locations`:** Optional list of multiple locations (the mod picks the closest one in your current area).
- **`complete_flag` / `complete_any`:** If **any** of these event flags is `true` in your save, the step is marked **Done** (filled gold circle).
- **`fail_flags`:** If any of these is `true` *before* the step is done, the step is marked **Failed**.

---

## 3. How to Fix a Step That Won't Mark `[DONE]` (or Resets After Fast Travel)

1. Play the step in-game (talk to the NPC / defeat the boss).
2. Open `<Elden Ring Game Dir>\mods\quest_tracker.log` and scroll to the **bottom**.
3. Look for the `FLAG FLIP:` lines that appeared right when you finished the step:
   ```
   FLAG FLIP: 1051439206 = false -> true
   FLAG FLIP: 1051432706 = false -> true
   FLAG FLIP: 1051439206 = true -> false   <-- resets on fast travel!
   ```
4. Pick the flag that **stayed `true`** (e.g., `1051432706`).
5. Open `<Elden Ring Game Dir>\mods\quests.json`, find that step (search by description or `"chronological_order"`), and add the flag number to `"complete_any"`:
   ```json
   "complete_any": [1051439206, 1051432706]
   ```
6. **Save `quests.json`** — the mod reloads it automatically in-game within 1–2 seconds!

*(Tip: Also copy your updated `quests.json` to `<repo_root>\data\quests.json` so your master backup stays in sync.)*

---

## 4. How to Fix a Wrong Waypoint / Coordinate

1. Walk to the exact NPC / boss / portal in-game.
2. Read **`Map:`** and **`Coords: [X, Y, Z]`** from your Objective Card (or open `F1` menu).
3. Open `<Elden Ring Game Dir>\mods\quests.json`, find the step, and replace `"map"` and `"pos": [X, Y, Z]` (and `"all_locations"` if present).
4. **Save** — the 3D beacon and compass update immediately!

---

## 5. How to Reset a Stuck Pinned Quest

If the tracker ever gets stuck on one quest:
1. Open `<Elden Ring Game Dir>\mods\quest_tracker_save.json`.
2. Set `"pinned_quest_id": null` and `"auto_track": true`.
3. Save and restart the game (or click **Unpin Waypoint** on the Objective Card while the `F1` menu is open).

---

## 6. How to Rebuild the DLL (Only If You Edit `.rs` Source Files)

1. **Close Elden Ring** completely (Windows locks `.dll` files while the game is running).
2. Open PowerShell in `<repo_root>` and run:
   ```powershell
   cargo build --release
   ```
3. Copy `<repo_root>\target\release\elden_ring_quest_tracker.dll` to `<Elden Ring Game Dir>\mods\elden_ring_quest_tracker.dll`.

---

## 7. Default Controls & Hotkeys

- **`F1`** or **`Insert`** — Open / Close Quest Tracker Menu (changeable in **Settings**)
- **`F2`** — Hide / Show All HUD (Boss / Free Explore mode, changeable in **Settings**)
- **`Arrow Keys`** / **`Enter`** / **`Backspace`** — Navigate menu (`ESC` is left free for game menus)
- **Drag Objective Card** — While the `F1` menu is open, drag the top-right Objective Card anywhere; its position is saved automatically.
