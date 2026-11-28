# Agent Context & Ground-Truth Reference (`<repo_root>`)

Read this file at the start of any new session to avoid repeating past mistakes.

## 1. Environment & Paths
- **Workspace:** `<repo_root>` (Windows, PowerShell — use `;` instead of `&&` to chain commands; avoid complex inline quotes in `python -c`, write `.py` scripts in `tools/` when needed).
- **Live Game Mods Folder:** `<Elden Ring Game Dir>\mods\`
  - `elden_ring_quest_tracker.dll` (locked while Elden Ring is running)
  - `quests.json` & `data\quests.json` (**hot-reloaded live** by the DLL within 1–2s; keep both + `<repo_root>\data\quests.json` in sync)
  - `quest_tracker.log` (contains `FLAG FLIP: <id> = false -> true` for live debugging)
  - `quest_tracker_save.json` (`pinned_quest_id`, `pinned_step_idx`, `card_pos`, `auto_track`, `spoiler_protection`, `show_compass`, `show_beacon`, `show_objective_card`, `show_portraits`)
  - `portraits\` (101 circular-masked `.png` portraits, 150x150)
- **Shareable Release:** `<repo_root>\EldenRing_QuestTracker_v1.0.zip` (rebuilt via `python tools/create_shareable_zip.py`).

## 2. Build & Deploy Workflow
1. Ensure Elden Ring is closed before overwriting the DLL.
2. `cargo build --release`
3. `python tools/deploy_and_verify.py` (copies DLL + `quests.json` to `mods\` and resets `pinned_quest_id: null`).
4. `python tools/create_shareable_zip.py` (updates `EldenRing_QuestTracker_v1.0.zip`).

## 3. Architecture Summary
- **`src\overlay.rs`:** DX12 `hudhook` + `imgui` (`0.12.0`).
  - Font: Default ImGui font (`FontSource::DefaultFontData`, `16.5px`).
  - Embedded SVGs (`resvg 0.44`): `svg\epmty circle.svg`, `gold circle.svg`, `white circle.svg`, `plus.svg`, `setteng.svg`, `traking.svg`.
  - **Hotkeys:** Configurable `TOGGLE_HOTKEY_VK` (default `F1` + `Insert` backup) and `HIDE_HUD_HOTKEY_VK` (default `F2`, hides Compass/Beacon/Card for boss fights). **`ESC` must remain unhooked.**
  - **Auto-Track:** Evaluates all steps sorted by `chronological_order` and picks the first `!s.is_done`. When a pinned step completes (`step.is_done`), the pin is automatically cleared.
  - **Multi-location:** Picks the nearest location in `step.all_locations` within the player's current realm (`to_world_coords`).
  - **Nearest Grace:** Embedded `data\graces.json` (319 Graces) powers `Fast Travel: <Grace> (<Region>)` on the Objective Card.
  - **Strict Spoiler Protection:** In folder view, hides all `!step.is_done` steps when `spoiler_protection` is `true`.
- **`src\quests.rs`:** Evaluates `complete_flag` / `complete_any` + `fail_flags` / `fail_any`, and applies **monotonic progression** (if a later step in a questline is done, earlier steps are marked done).

## 4. Ground-Truth Data Rules (NO GUESSING)
- **NEVER guess coordinates.** Always check:
  1. `data\game_msb_master.json` (`by_map` / `by_entity_id`)
  2. `data\graces.json` (exact Grace `map` and `pos`)
  3. `tools\NPC\*.py` (decompiled ESD scripts for exact `SetEventFlag` / `GetEventFlag` IDs)
  4. Note: `m60_43_37_00.msb.dcx` (Boc's bush) and `m60_43_35_00.msb.dcx` (Yura's campfire) are not unpacked in `extracted\msb\` and are missing from `game_msb_master.json`.
- **Temporary vs. Permanent Flags:** Some `10XXYY92XX` talk flags reset on fast travel (e.g. Gurranq `1051439206` -> use permanent `1051432706` / `1051439205`). Always verify against `quest_tracker.log` or `tools\NPC\*.py`.
