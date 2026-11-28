# Elden Ring Quest Tracker DLL Mod

A standalone Windows Rust DLL mod that tracks all quest progression in Elden Ring and renders accurate 3D waypoint markers.

> **Verification Status:** The **first 53 chronological steps** are fully checked and playtested in-game (coordinates, event flags, and ordering). Later steps are still being verified.

## Features

- **Comprehensive Quest Tracking**: Main Story, NPC Quests, Side/World Quests, and Endings
- **Auto-Tracking via Event Flags**: Reads CSFD4VirtualMemoryFlag in real-time
- **Accurate 3D Markers**: World-to-screen projection with live distance readouts
- **In-Game ImGui UI**: Dark-mode toggleable overlay with category tabs and filters

## Screenshots

![Screenshot 1](screenshots/screenshot_1.png)
![Screenshot 2](screenshots/screenshot_2.png)
![Screenshot 3](screenshots/screenshot_3.png)
![Screenshot 4](screenshots/screenshot_4.png)

## Project Structure

- Cargo.toml - Rust project configuration
- src/lib.rs - Main DLL implementation
- tools/extract_quests.py - Python extraction pipeline
- extracted/ - Extracted game data (do not modify)
- data/quests.json - Quest database
- mods/ - Output directory for game

## Tool Locations

- Game Directory: <Elden Ring Game Dir>
- Mod Output: <Elden Ring Game Dir>\mods
- esdtool: <tools_dir>\esdtool.exe
- WitchyBND: <tools_dir>\WitchyBND.exe

## Building

cargo build --release

The compiled DLL will be at: target\release\elden_ring_quest_tracker.dll

## Deployment

Copy to <Elden Ring Game Dir>\mods:
- target\release\*.dll
- data\quests.json

## Usage

1. Enable mods in Elden Rings mod loader config
2. Launch the game
3. The quest tracker overlay will appear automatically


## Open Source & Building from Source

- **License:** MIT (see `LICENSE`) for all mod source code, `quests.json`, and documentation.
- **Game Data Disclaimer:** Extracted game data (`data/game_msb_master.json`, `data/chests_master.json`, `data/graces.json`, `tools/NPC/`) and character portraits (`mods/portraits/`) belong to **FromSoftware / Bandai Namco** and are included strictly for mod compatibility and reference.
