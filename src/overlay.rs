use crate::log_msg;
use hudhook::imgui;
use hudhook::windows::Win32::Foundation::{HWND, LPARAM, WPARAM};
use hudhook::{BeforeWndProc, ImguiRenderLoop, MessageFilter};
use std::collections::HashMap;
use std::sync::atomic::{AtomicBool, Ordering};
use std::time::{Duration, Instant};

const WM_KEYDOWN: u32 = 0x0100;
const WM_SYSKEYDOWN: u32 = 0x0104;
const WM_INPUT: u32 = 0x00FF;
const WM_SETCURSOR: u32 = 0x0020;

static FIRST_FRAME_LOGGED: AtomicBool = AtomicBool::new(false);
pub static TOGGLE_HOTKEY_VK: std::sync::atomic::AtomicU32 = std::sync::atomic::AtomicU32::new(0x70);
pub static HIDE_HUD_HOTKEY_VK: std::sync::atomic::AtomicU32 = std::sync::atomic::AtomicU32::new(0x71);
pub static HUD_HIDDEN: AtomicBool = AtomicBool::new(false);
const HOTKEY_CHOICES: &[(u32, &str)] = &[
    (0x70, "F1"),
    (0x71, "F2"),
    (0x72, "F3"),
    (0x73, "F4"),
    (0x74, "F5"),
    (0x75, "F6"),
    (0x77, "F8"),
    (0x2D, "Insert"),
];

#[derive(serde::Deserialize)]
struct GraceEntry {
    name: String,
    region: String,
    map: String,
    pos: [f32; 3],
}

fn nearest_grace(target_map: &str, target_pos: [f32; 3]) -> Option<(&'static str, &'static str)> {
    static GRACES: std::sync::OnceLock<Vec<GraceEntry>> = std::sync::OnceLock::new();
    let graces = GRACES.get_or_init(|| {
        serde_json::from_str(include_str!("../data/graces.json")).unwrap_or_default()
    });
    let target_block = crate::memory::map_str_to_block_id(target_map);
    if target_block == 0 {
        return None;
    }
    let target_area = ((target_block >> 24) & 0xFF) as u8;
    let target_world = crate::memory::to_world_coords(target_pos, target_block);

    let mut best: Option<(f32, &GraceEntry)> = None;
    for g in graces {
        let b = crate::memory::map_str_to_block_id(&g.map);
        let a = ((b >> 24) & 0xFF) as u8;
        let same_realm = (a == 60 && target_area == 60)
            || (a == 61 && target_area == 61)
            || (a == target_area && a > 0);
        if !same_realm {
            continue;
        }
        let gw = crate::memory::to_world_coords(g.pos, b);
        let dx = gw[0] - target_world[0];
        let dy = gw[1] - target_world[1];
        let dz = gw[2] - target_world[2];
        let d2 = dx * dx + dy * dy + dz * dz;
        if best.as_ref().map_or(true, |b| d2 < b.0) {
            best = Some((d2, g));
        }
    }
    best.map(|(_, g)| (g.name.as_str(), g.region.as_str()))
}

const CATEGORIES: [&str; 6] = [
    "All",
    "Main Story",
    "Base Game NPCs",
    "Roundtable Hold",
    "Remembrance Bosses",
    "Shadow of the Erdtree",
];

const SORT_MODES: [&str; 4] = ["100% Linear Walkthrough", "A - Z", "In Progress", "Default"];

const VIEW_MODES: [&str; 2] = ["Chronological Walkthrough", "By NPC Questline"];

const ROUTES: [&str; 7] = [
    "All Quests (100% Single Run)",
    "Age of the Stars (Ranni)",
    "Lord of Frenzied Flame",
    "Age of Duskborn (Fia)",
    "Age of Order (Goldmask)",
    "Blessing of Despair (Dung Eater)",
    "Age of Fracture (Elden Lord)",
];

fn route_matches(route_idx: usize, q: &crate::quests::Quest) -> bool {
    let key = match route_idx {
        0 => "all_100",
        1 => "stars",
        2 => "frenzied_flame",
        3 => "duskborn",
        4 => "order",
        5 => "despair",
        6 => "fracture",
        _ => "all_100",
    };
    if key == "all_100" {
        return true;
    }
    q.routes.is_empty() || q.routes.iter().any(|r| r == key)
}

#[derive(serde::Serialize, serde::Deserialize, Default, Debug, Clone)]
pub struct TrackerSaveState {
    pub pinned_quest_id: Option<String>,
    pub pinned_step_idx: usize,
    pub last_tracked_quest_id: Option<String>,
    pub auto_track: Option<bool>,
    pub spoiler_protection: Option<bool>,
    pub show_compass: Option<bool>,
    pub show_beacon: Option<bool>,
    pub show_objective_card: Option<bool>,
    pub show_portraits: Option<bool>,
    pub card_pos: Option<[f32; 2]>,
}

fn get_save_path() -> Option<std::path::PathBuf> {
    crate::DLL_DIR.get().map(|d| d.join("quest_tracker_save.json"))
}

fn load_save_state() -> TrackerSaveState {
    if let Some(path) = get_save_path() {
        if let Ok(content) = std::fs::read_to_string(&path) {
            if let Ok(state) = serde_json::from_str::<TrackerSaveState>(&content) {
                log_msg(&format!("LOAD SAVE: pinned={:?}, step={}", state.pinned_quest_id, state.pinned_step_idx));
                return state;
            }
        }
    }
    TrackerSaveState::default()
}

fn save_tracker_state(
    pinned_id: &Option<String>,
    pinned_step: usize,
    last_tracked_id: &Option<String>,
    auto_track: bool,
    spoiler: bool,
    compass: bool,
    beacon: bool,
    objective_card: bool,
    portraits: bool,
    card_pos: Option<[f32; 2]>,
) {
    if let Some(path) = get_save_path() {
        let state = TrackerSaveState {
            pinned_quest_id: pinned_id.clone(),
            pinned_step_idx: pinned_step,
            last_tracked_quest_id: last_tracked_id.clone(),
            auto_track: Some(auto_track),
            spoiler_protection: Some(spoiler),
            show_compass: Some(compass),
            show_beacon: Some(beacon),
            show_objective_card: Some(objective_card),
            show_portraits: Some(portraits),
            card_pos,
        };
        if let Ok(json) = serde_json::to_string_pretty(&state) {
            let _ = std::fs::write(path, json);
        }
    }
}

fn category_matches(active_cat: &str, q: &crate::quests::Quest) -> bool {
    if active_cat == "All" {
        return true;
    }
    if q.category.eq_ignore_ascii_case(active_cat) {
        return true;
    }
    let q_lower = q.category.to_lowercase();
    let name_lower = q.name.to_lowercase();
    match active_cat {
        "Main Story" => {
            q_lower.contains("main") || q_lower.contains("story")
        }
        "Base Game NPCs" => {
            q_lower.contains("npc") || q_lower.contains("base") || q_lower.contains("side") || q_lower.contains("ending") || q_lower.contains("invader") || q_lower.contains("challenge")
        }
        "Shadow of the Erdtree" => {
            q_lower.contains("shadow") || q_lower.contains("sote") || q_lower.contains("erdtree") || q_lower.contains("dlc")
        }
        "Roundtable Hold" => {
            q_lower.contains("roundtable") || q_lower.contains("hub") || q.id.contains("roundtable") || name_lower.contains("roundtable")
        }
        "Remembrance Bosses" => {
            q_lower.contains("remembrance") || q_lower.contains("boss")
        }
        _ => false,
    }
}

#[derive(Clone)]
struct ChronoStepRef {
    quest_idx: usize,
    step_idx: usize,
    order: u32,
    quest_name: String,
    short_title: String,
    is_done: bool,
    is_active: bool,
    is_failed: bool,
    has_subtasks: bool,
}

pub struct QuestOverlay {
    pub visible: AtomicBool,
    search: String,
    view_mode_idx: usize,
    route_idx: usize,
    category_idx: usize,
    sort_idx: usize,
    selected_idx: usize,
    selected_step_idx: usize,
    scroll_to_selected: bool,
    pinned_quest_id: Option<String>,
    pinned_step_idx: usize,
    last_tracked_quest_id: Option<String>,
    last_poll: Instant,
    flag_cache: HashMap<u32, bool>,
    recent_flips: Vec<(Instant, u32, bool)>,
    save_loaded: bool,
    show_debug_flags: bool,
    pub spoiler_protection: bool,
    pub show_compass: bool,
    pub show_beacon: bool,
    pub show_objective_card: bool,
    pub show_portraits: bool,
    card_pos: Option<[f32; 2]>,
    show_settings: bool,
    was_visible: bool,
    portraits: HashMap<String, Vec<(String, imgui::TextureId)>>,
    icon_empty_circle: Option<imgui::TextureId>,
    icon_gold_circle: Option<imgui::TextureId>,
    icon_white_circle: Option<imgui::TextureId>,
    icon_plus: Option<imgui::TextureId>,
    icon_settings: Option<imgui::TextureId>,
    icon_tracking: Option<imgui::TextureId>,
}

impl QuestOverlay {
    pub fn new() -> Self {
        log_msg("Overlay initialized. Supported hotkeys: F1, F6, Insert, F5.");
        let saved = load_save_state();
        if let Some(at) = saved.auto_track {
            crate::AUTO_TRACK_ENABLED.store(at, Ordering::Relaxed);
        }
        let last_tracked = saved.last_tracked_quest_id.clone().or_else(|| saved.pinned_quest_id.clone());
        Self {
            visible: AtomicBool::new(false),
            search: String::new(),
            view_mode_idx: 0,
            route_idx: 0,
            category_idx: 0,
            sort_idx: 0,
            selected_idx: 0,
            selected_step_idx: 0,
            scroll_to_selected: false,
            pinned_quest_id: saved.pinned_quest_id,
            pinned_step_idx: saved.pinned_step_idx,
            last_tracked_quest_id: last_tracked,
            last_poll: Instant::now()
                .checked_sub(Duration::from_secs(10))
                .unwrap_or_else(Instant::now),
            flag_cache: HashMap::new(),
            recent_flips: Vec::new(),
            save_loaded: false,
            show_debug_flags: false,
            spoiler_protection: saved.spoiler_protection.unwrap_or(true),
            show_compass: saved.show_compass.unwrap_or(true),
            show_beacon: saved.show_beacon.unwrap_or(true),
            show_objective_card: saved.show_objective_card.unwrap_or(true),
            show_portraits: saved.show_portraits.unwrap_or(true),
            card_pos: saved.card_pos,
            show_settings: false,
            was_visible: false,
            portraits: HashMap::new(),
            icon_empty_circle: None,
            icon_gold_circle: None,
            icon_white_circle: None,
            icon_plus: None,
            icon_settings: None,
            icon_tracking: None,
        }
    }

    fn find_portrait(&self, quest_name: &str, step_desc: &str) -> Option<imgui::TextureId> {
        // Strip "[STEP #XXX] " prefix if present
        let clean_name = if let Some(rest) = quest_name.strip_prefix("[STEP #") {
            rest.split_once("] ").map(|(_, n)| n).unwrap_or(quest_name)
        } else {
            quest_name
        };
        let sanitized: String = clean_name
            .trim()
            .chars()
            .map(|c| if "<>:\"/\\|?*".contains(c) { '_' } else { c })
            .collect();
        let sanitized = sanitized.trim_matches(|c| c == '.' || c == ' ');
        let list = self.portraits.get(sanitized)?;
        if list.len() == 1 {
            return Some(list[0].1);
        }
        let desc_lower = step_desc.to_lowercase();
        for (stem, tex) in list {
            let key = stem.split("_150x150").next().unwrap_or(stem).trim();
            if !key.is_empty() && desc_lower.contains(key) {
                return Some(*tex);
            }
        }
        list.first().map(|(_, tex)| *tex)
    }

    pub fn persist_state(&self) {
        save_tracker_state(
            &self.pinned_quest_id,
            self.pinned_step_idx,
            &self.last_tracked_quest_id,
            crate::AUTO_TRACK_ENABLED.load(Ordering::Relaxed),
            self.spoiler_protection,
            self.show_compass,
            self.show_beacon,
            self.show_objective_card,
            self.show_portraits,
            self.card_pos,
        );
    }

    pub fn set_pinned(&mut self, quest_id: Option<String>, step_idx: usize) {
        self.pinned_quest_id = quest_id.clone();
        self.pinned_step_idx = step_idx;
        if quest_id.is_some() {
            self.last_tracked_quest_id = quest_id;
        }
        self.persist_state();
    }

    pub fn toggle_visibility(&self) {
        static LAST_TOGGLE: std::sync::Mutex<Option<Instant>> = std::sync::Mutex::new(None);
        let now = Instant::now();
        if let Ok(mut last) = LAST_TOGGLE.lock() {
            if let Some(prev) = *last {
                if now.duration_since(prev) < Duration::from_millis(300) {
                    return;
                }
            }
            *last = Some(now);
        }

        let new_vis = !self.visible.load(Ordering::SeqCst);
        self.visible.store(new_vis, Ordering::SeqCst);
        crate::OVERLAY_VISIBLE.store(new_vis, Ordering::SeqCst);
        crate::log_msg(&format!("HOTKEY TRIGGERED: Overlay visibility toggled to: {}", new_vis));
        if new_vis {
            unsafe {
                let _ = windows::Win32::UI::WindowsAndMessaging::ClipCursor(None);
            }
        }
    }
}

impl ImguiRenderLoop for QuestOverlay {
    fn initialize<'a>(
        &'a mut self,
        ctx: &mut imgui::Context,
        render_context: &'a mut dyn hudhook::RenderContext,
    ) {
        log_msg("4. ImGui context initialized");
        ctx.set_ini_filename(None);

        ctx.fonts().add_font(&[imgui::FontSource::TtfData {
            data: include_bytes!("../lemon_milk/LEMONMILK-Bold.otf"),
            size_pixels: 16.5,
            config: None,
        }]);
        log_msg("Loaded embedded LEMONMILK-Bold 16.5px font.");

        let mut load_svg = |svg_bytes: &[u8], size: u32| -> Option<imgui::TextureId> {
            let opt = resvg::usvg::Options::default();
            let tree = resvg::usvg::Tree::from_data(svg_bytes, &opt).ok()?;
            let mut pixmap = resvg::tiny_skia::Pixmap::new(size, size)?;
            let sx = size as f32 / tree.size().width();
            let sy = size as f32 / tree.size().height();
            let transform = resvg::tiny_skia::Transform::from_scale(sx, sy);
            resvg::render(&tree, transform, &mut pixmap.as_mut());
            // tiny_skia produces premultiplied RGBA; unpremultiply for ImGui DX12
            let mut rgba = pixmap.take();
            for chunk in rgba.chunks_exact_mut(4) {
                let a = chunk[3] as f32 / 255.0;
                if a > 0.001 {
                    chunk[0] = ((chunk[0] as f32 / a).min(255.0)) as u8;
                    chunk[1] = ((chunk[1] as f32 / a).min(255.0)) as u8;
                    chunk[2] = ((chunk[2] as f32 / a).min(255.0)) as u8;
                }
            }
            render_context.load_texture(&rgba, size, size).ok()
        };

        self.icon_empty_circle = load_svg(include_bytes!("../svg/epmty circle.svg"), 32);
        self.icon_gold_circle = load_svg(include_bytes!("../svg/gold circle.svg"), 32);
        self.icon_white_circle = load_svg(include_bytes!("../svg/white circle.svg"), 32);
        self.icon_plus = load_svg(include_bytes!("../svg/plus.svg"), 32);
        self.icon_settings = load_svg(include_bytes!("../svg/setteng.svg"), 32);
        self.icon_tracking = load_svg(include_bytes!("../svg/traking.svg"), 32);
        log_msg("Loaded embedded SVG UI icons.");

        let dll_dir = crate::DLL_DIR.get().cloned().unwrap_or_else(|| std::path::PathBuf::from("."));
        let candidates = [
            dll_dir.join("portraits"),
            dll_dir.join("assets").join("portraits"),
        ];
        if let Some(portraits_dir) = candidates.into_iter().find(|p| p.is_dir()) {
            let mut loaded_count = 0usize;
            if let Ok(entries) = std::fs::read_dir(&portraits_dir) {
                for entry in entries.flatten() {
                    let path = entry.path();
                    if !path.is_dir() {
                        continue;
                    }
                    let folder_name = entry.file_name().to_string_lossy().to_string();
                    let mut textures = Vec::new();
                    if let Ok(files) = std::fs::read_dir(&path) {
                        for f in files.flatten() {
                            let fpath = f.path();
                            if fpath.extension().and_then(|e| e.to_str()).map(|e| e.eq_ignore_ascii_case("png")).unwrap_or(false) {
                                if let Ok(bytes) = std::fs::read(&fpath) {
                                    if let Ok(img) = image::load_from_memory(&bytes) {
                                        let mut rgba = img.to_rgba8();
                                        let (w, h) = rgba.dimensions();
                                        // Apply smooth circular alpha mask so black corners become transparent
                                        let cx = w as f32 * 0.5;
                                        let cy = h as f32 * 0.5;
                                        let r = cx.min(cy) - 1.0;
                                        for (x, y, px) in rgba.enumerate_pixels_mut() {
                                            let dx = x as f32 + 0.5 - cx;
                                            let dy = y as f32 + 0.5 - cy;
                                            let dist = (dx * dx + dy * dy).sqrt();
                                            if dist > r + 1.0 {
                                                px[3] = 0;
                                            } else if dist > r - 1.0 {
                                                let t = ((r + 1.0 - dist) * 0.5).clamp(0.0, 1.0);
                                                px[3] = (px[3] as f32 * t) as u8;
                                            }
                                        }
                                        if let Ok(tex_id) = render_context.load_texture(rgba.as_raw(), w, h) {
                                            let stem = fpath.file_stem().and_then(|s| s.to_str()).unwrap_or("").to_lowercase();
                                            textures.push((stem, tex_id));
                                            loaded_count += 1;
                                        }
                                    }
                                }
                            }
                        }
                    }
                    if !textures.is_empty() {
                        self.portraits.insert(folder_name, textures);
                    }
                }
            }
            log_msg(&format!("Loaded {} character portrait(s) from {}", loaded_count, portraits_dir.display()));
        } else {
            log_msg("No portraits directory found; skipping portrait loading.");
        }
    }

    fn before_render<'a>(
        &'a mut self,
        ctx: &mut imgui::Context,
        _render_context: &'a mut dyn hudhook::RenderContext,
    ) {
        static mut LAST_KEY_POLL: Option<Instant> = None;
        let now = Instant::now();
        let ready = unsafe {
            match LAST_KEY_POLL {
                Some(last) => now.duration_since(last) >= Duration::from_millis(250),
                None => true,
            }
        };

        if ready {
            let is_down = |vk: i32| -> bool {
                unsafe {
                    (windows::Win32::UI::Input::KeyboardAndMouse::GetAsyncKeyState(vk) as u16 & 0x8000) != 0
                }
            };
            // 0x2D = Insert, 0x75 = F6, 0x70 = F1, 0x74 = F5
            if is_down(0x2D) || is_down(0x75) || is_down(0x70) || is_down(0x74) {
                unsafe { LAST_KEY_POLL = Some(now); }
                self.toggle_visibility();
            }
        }

        let is_vis = self.visible.load(Ordering::SeqCst);
        ctx.io_mut().mouse_draw_cursor = is_vis;
        if is_vis {
            unsafe {
                let _ = windows::Win32::UI::WindowsAndMessaging::ClipCursor(None);
            }
        }
    }

    fn before_wnd_proc(
        &self,
        _hwnd: HWND,
        umsg: u32,
        wparam: WPARAM,
        _lparam: LPARAM,
    ) -> BeforeWndProc {
        if umsg == WM_KEYDOWN || umsg == WM_SYSKEYDOWN {
            let toggle_vk = TOGGLE_HOTKEY_VK.load(Ordering::Relaxed) as usize;
            let hide_vk = HIDE_HUD_HOTKEY_VK.load(Ordering::Relaxed) as usize;
            if wparam.0 == hide_vk {
                let prev = HUD_HIDDEN.load(Ordering::SeqCst);
                HUD_HIDDEN.store(!prev, Ordering::SeqCst);
                log_msg(&format!("HOTKEY TRIGGERED: HUD hidden = {}", !prev));
                return BeforeWndProc::Continue;
            }
            if wparam.0 == toggle_vk || wparam.0 == 0x2D {
                self.toggle_visibility();
                return BeforeWndProc::Break;
            }
        }
        if self.visible.load(Ordering::SeqCst) {
            if umsg == WM_INPUT {
                return BeforeWndProc::Break;
            }
            if umsg == WM_SETCURSOR {
                unsafe {
                    let arrow = windows::Win32::UI::WindowsAndMessaging::LoadCursorW(
                        None,
                        windows::Win32::UI::WindowsAndMessaging::IDC_ARROW,
                    );
                    if let Ok(hcursor) = arrow {
                        windows::Win32::UI::WindowsAndMessaging::SetCursor(hcursor);
                    }
                }
                return BeforeWndProc::Break;
            }
        }
        BeforeWndProc::Continue
    }

    fn message_filter(&self, _io: &imgui::Io) -> MessageFilter {
        if !self.visible.load(Ordering::SeqCst) {
            return MessageFilter::empty();
        }
        MessageFilter::InputMouse | MessageFilter::InputKeyboard
    }

    fn render(&mut self, ui: &mut imgui::Ui) {
        if FIRST_FRAME_LOGGED
            .compare_exchange(false, true, Ordering::SeqCst, Ordering::Relaxed)
            .is_ok()
        {
            log_msg("5. First ImGui frame rendered!");
        }

        let Some(state_lock) = crate::QUEST_STATE.get() else {
            return;
        };
        let Ok(mut quests) = state_lock.try_lock() else {
            return;
        };

        let now = Instant::now();
        if now.duration_since(self.last_poll) >= Duration::from_millis(300) {
            self.last_poll = now;
            if let Some(dll_dir) = crate::DLL_DIR.get() {
                if let Some(new_quests) = crate::quests::check_and_reload(dll_dir) {
                    *quests = new_quests;
                    crate::log_msg("Hot-reloaded quests.json successfully in overlay!");
                }
            }
            self.save_loaded = crate::memory::is_save_loaded();
            if self.save_loaded {
                let auto_track = crate::AUTO_TRACK_ENABLED.load(Ordering::Relaxed);
                if auto_track {
                    let mut tick_checked: HashMap<u32, bool> = HashMap::with_capacity(256);
                    for q in quests.iter_mut() {
                        q.refresh_progress(|f| {
                            if f == 0 {
                                return false;
                            }
                            if let Some(&cached) = tick_checked.get(&f) {
                                return cached;
                            }
                            let val = crate::memory::get_event_flag(f);
                            tick_checked.insert(f, val);

                            if let Some(&old_val) = self.flag_cache.get(&f) {
                                if old_val != val {
                                    crate::log_msg(&format!("FLAG FLIP: {f} = {old_val} -> {val}"));
                                    self.recent_flips.push((now, f, val));
                                    if self.recent_flips.len() > 6 {
                                        self.recent_flips.remove(0);
                                    }
                                }
                            }
                            self.flag_cache.insert(f, val);
                            val
                        });
                    }
                }
            } else {
                self.flag_cache.clear();
                self.recent_flips.clear();
                for q in quests.iter_mut() {
                    q.refresh_progress(|_| false);
                }
            }
        }

        // ====================================================================
        // ACTIVE WAYPOINT TRACKING CALCULATION
        // ====================================================================
        struct TrackedObjective {
            quest_name: String,
            step_idx: usize,
            total_steps: usize,
            step_desc: String,
            map_str: String,
            pos: [f32; 3],
            is_done: bool,
        }

        let player_opt = crate::memory::get_player_coords();
        let mut tracked_obj: Option<TrackedObjective> = None;

        if let Some(ref pin_id) = self.pinned_quest_id {
            if let Some(q) = quests.iter().find(|q| &q.id == pin_id) {
                // Auto-advance pinned step if it's already completed and Auto-Track is enabled
                if crate::AUTO_TRACK_ENABLED.load(Ordering::Relaxed) {
                    if let Some(cur_pinned) = q.steps.get(self.pinned_step_idx) {
                        if cur_pinned.is_done {
                            // Completed pinned step: release the pin so the tracker seamlessly
                            // continues the 100% Linear Chronological Walkthrough!
                            self.set_pinned(None, 0);
                        }
                    }
                }
            }
        }

        let mut active_pin = None;
        if let Some(ref pin_id) = self.pinned_quest_id {
            if let Some(q) = quests.iter().find(|q| &q.id == pin_id) {
                let step_idx = self.pinned_step_idx.min(q.steps.len().saturating_sub(1));
                if let Some(step) = q.steps.get(step_idx) {
                    if step.is_done {
                        // The pinned step is finished! Release pin so auto-tracking continues
                        // the 100% Linear Chronological Walkthrough smoothly without jumping into future endgame steps.
                        self.set_pinned(None, 0);
                    } else {
                        active_pin = Some((q.clone(), step_idx));
                    }
                }
            }
        }

        if let Some((q, step_idx)) = active_pin {
            if let Some(step) = q.steps.get(step_idx) {
                let (chosen_map, chosen_pos) = if let Some(ref player) = player_opt {
                    let player_area = ((player.block_id >> 24) & 0xFF) as u8;
                    let player_world = crate::memory::to_world_coords(player.map_coords, player.block_id);
                    let mut best_loc: Option<(f32, String, [f32; 3])> = None;

                    for loc in &step.all_locations {
                        let b = crate::memory::map_str_to_block_id(&loc.map);
                        let a = ((b >> 24) & 0xFF) as u8;
                        let is_same = (a == 60 && player_area == 60)
                            || (a == 61 && player_area == 61)
                            || (a == player_area && a > 0);
                        if is_same {
                            let loc_world = crate::memory::to_world_coords(loc.pos, b);
                            let dx = loc_world[0] - player_world[0];
                            let dy = loc_world[1] - player_world[1];
                            let dz = loc_world[2] - player_world[2];
                            let dist_sq = dx * dx + dy * dy + dz * dz;
                            if best_loc.as_ref().map_or(true, |b| dist_sq < b.0) {
                                best_loc = Some((dist_sq, loc.map.clone(), loc.pos));
                            }
                        }
                    }
                    best_loc.map(|(_, m, p)| (m, p)).unwrap_or_else(|| (step.map.clone(), step.pos))
                } else {
                    (step.map.clone(), step.pos)
                };

                let mut chosen_map = chosen_map;
                let mut chosen_pos = chosen_pos;
                let mut chosen_desc = step.description.clone();

                if q.id == "quest_kenneth" {
                    if step_idx == 1 {
                        if crate::memory::get_event_flag(1046360705) {
                            chosen_map = "m60_45_38_00".to_string();
                            chosen_pos = [-88.56, 41.69, -29.2];
                            chosen_desc = "Fort Haight cleared! Return to Kenneth atop the ruined arch to receive the Erdsteel Dagger and choose to enter into his service".to_string();
                        }
                    } else if step_idx == 2 {
                        if !crate::memory::get_event_flag(1045389220) {
                            chosen_map = "m60_45_38_00".to_string();
                            chosen_pos = [-88.56, 41.69, -29.2];
                            chosen_desc = "Kenneth is still at the ruined arch! Return to Mistwood outskirts, receive the Erdsteel Dagger, choose 'Enter his service', then rest at a Grace for him to move to Fort Haight.".to_string();
                        } else if !crate::memory::get_event_flag(1046360706) {
                            chosen_map = "m60_45_38_00".to_string();
                            chosen_pos = [-88.56, 41.69, -29.2];
                            chosen_desc = "Speak to Kenneth at the ruined arch again, choose 'Enter his service', then rest at a Site of Grace to reload Fort Haight.".to_string();
                        }
                    }
                }

                tracked_obj = Some(TrackedObjective {
                    quest_name: format!("[STEP #{:03}] {}", step.chronological_order, q.display_name()),
                    step_idx,
                    total_steps: q.steps.len(),
                    step_desc: chosen_desc,
                    map_str: chosen_map,
                    pos: chosen_pos,
                    is_done: step.is_done,
                });
            }
        } else if crate::AUTO_TRACK_ENABLED.load(Ordering::Relaxed) {
            // Find the first incomplete step in the 100% Linear Chronological Walkthrough!
            let mut linear_steps: Vec<(u32, usize, usize, bool)> = Vec::with_capacity(quests.len() * 4);
            for (q_idx, q) in quests.iter().enumerate() {
                if !route_matches(self.route_idx, q) {
                    continue;
                }
                for (s_idx, s) in q.steps.iter().enumerate() {
                    linear_steps.push((s.chronological_order, q_idx, s_idx, s.is_done));
                }
            }
            linear_steps.sort_by_key(|e| e.0);

            let next_linear = linear_steps.iter().find(|e| !e.3);

            if let Some(&(_, q_idx, step_idx, _)) = next_linear {
                let q = &quests[q_idx];
                if let Some(step) = q.steps.get(step_idx) {
                    let (chosen_map, chosen_pos) = if let Some(ref player) = player_opt {
                        let player_area = ((player.block_id >> 24) & 0xFF) as u8;
                        let player_world = crate::memory::to_world_coords(player.map_coords, player.block_id);
                        let mut best_loc: Option<(f32, String, [f32; 3])> = None;

                        for loc in &step.all_locations {
                            let b = crate::memory::map_str_to_block_id(&loc.map);
                            let a = ((b >> 24) & 0xFF) as u8;
                            let is_same = (a == 60 && player_area == 60)
                                || (a == 61 && player_area == 61)
                                || (a == player_area && a > 0);
                            if is_same {
                                let loc_world = crate::memory::to_world_coords(loc.pos, b);
                                let dx = loc_world[0] - player_world[0];
                                let dy = loc_world[1] - player_world[1];
                                let dz = loc_world[2] - player_world[2];
                                let dist_sq = dx * dx + dy * dy + dz * dz;
                                if best_loc.as_ref().map_or(true, |b| dist_sq < b.0) {
                                    best_loc = Some((dist_sq, loc.map.clone(), loc.pos));
                                }
                            }
                        }
                        best_loc.map(|(_, m, p)| (m, p)).unwrap_or_else(|| (step.map.clone(), step.pos))
                    } else {
                        (step.map.clone(), step.pos)
                    };

                    let mut chosen_map = chosen_map;
                    let mut chosen_pos = chosen_pos;
                    let mut chosen_desc = step.description.clone();

                    if q.id == "quest_kenneth" {
                        if step_idx == 1 {
                            if crate::memory::get_event_flag(1046360705) {
                                chosen_map = "m60_45_38_00".to_string();
                                chosen_pos = [-88.56, 41.69, -29.2];
                                chosen_desc = "Fort Haight cleared! Return to Kenneth atop the ruined arch to receive the Erdsteel Dagger and choose to enter into his service".to_string();
                            }
                        } else if step_idx == 2 {
                            if !crate::memory::get_event_flag(1045389220) {
                                chosen_map = "m60_45_38_00".to_string();
                                chosen_pos = [-88.56, 41.69, -29.2];
                                chosen_desc = "Kenneth is still at the ruined arch! Return to Mistwood outskirts, receive the Erdsteel Dagger, choose 'Enter his service', then rest at a Grace for him to move to Fort Haight.".to_string();
                            } else if !crate::memory::get_event_flag(1046360706) {
                                chosen_map = "m60_45_38_00".to_string();
                                chosen_pos = [-88.56, 41.69, -29.2];
                                chosen_desc = "Speak to Kenneth at the ruined arch again, choose 'Enter his service', then rest at a Site of Grace to reload Fort Haight.".to_string();
                            }
                        }
                    }

                    tracked_obj = Some(TrackedObjective {
                        quest_name: format!("[STEP #{:03}] {}", step.chronological_order, q.display_name()),
                        step_idx,
                        total_steps: q.steps.len(),
                        step_desc: chosen_desc,
                        map_str: chosen_map,
                        pos: chosen_pos,
                        is_done: step.is_done,
                    });
                }
            }
        }

        let display_size = ui.io().display_size;
        let screen_w = display_size[0];
        let screen_h = display_size[1];

        let cam_bearing_opt = crate::memory::get_camera_bearing();
        let view_angle = cam_bearing_opt
            .or_else(|| player_opt.as_ref().map(|p| p.angle))
            .unwrap_or(0.0);

        // Precompute spatial tracking metrics
        let mut target_dist_h = -1.0f32;
        let mut target_dist_3d = -1.0f32;
        let mut target_dy = 0.0f32;
        let mut target_rel_angle = 0.0f32;
        let mut dir_arrow = "*";
        let mut dir_text = "Tracking";
        let mut is_same_realm = false;

        if let (Some(ref obj), Some(ref player)) = (&tracked_obj, &player_opt) {
            let target_block = crate::memory::map_str_to_block_id(&obj.map_str);
            let target_world = crate::memory::to_world_coords(obj.pos, target_block);
            let player_world = crate::memory::to_world_coords(player.map_coords, player.block_id);

            let target_area = ((target_block >> 24) & 0xFF) as u8;
            let player_area = ((player.block_id >> 24) & 0xFF) as u8;

            is_same_realm = (target_area == 60 && player_area == 60)
                || (target_area == 61 && player_area == 61)
                || (target_area == player_area && target_area > 0);

            if is_same_realm {
                let dx = target_world[0] - player_world[0];
                let dy = target_world[1] - player_world[1];
                let dz = target_world[2] - player_world[2];
                let dh = (dx * dx + dz * dz).sqrt();
                let d3 = (dx * dx + dy * dy + dz * dz).sqrt();
                let bearing = dx.atan2(dz);
                let rel = crate::memory::normalize_angle(bearing - view_angle);

                let (arr, txt) = if rel.abs() < 0.25 {
                    ("^", "Ahead")
                } else if rel >= 0.25 && rel < 1.0 {
                    ("^>", "Ahead-Right")
                } else if rel >= 1.0 && rel < 2.2 {
                    (">", "Right")
                } else if rel >= 2.2 {
                    ("v>", "Behind-Right")
                } else if rel <= -0.25 && rel > -1.0 {
                    ("<^", "Ahead-Left")
                } else if rel <= -1.0 && rel > -2.2 {
                    ("<", "Left")
                } else {
                    ("<v", "Behind-Left")
                };

                target_dist_h = dh;
                target_dist_3d = d3;
                target_dy = dy;
                target_rel_angle = rel;
                dir_arrow = arr;
                dir_text = txt;
            } else {
                dir_arrow = "🗺";
                dir_text = "Fast Travel Needed";
            }
        }

        let hud_hidden = HUD_HIDDEN.load(Ordering::Relaxed);

        // ====================================================================
        // 1. IN-GAME 3D TOP COMPASS HUD
        // ====================================================================
        if !hud_hidden && self.show_compass && self.save_loaded {
            let bar_w = 460.0f32;
            let bar_h = 44.0f32;
            let bar_x = (screen_w - bar_w) * 0.5;
            let bar_y = 16.0f32;

            let _bg = ui.push_style_color(imgui::StyleColor::WindowBg, [0.04, 0.05, 0.07, 0.72]);
            let _border = ui.push_style_color(imgui::StyleColor::Border, [0.75, 0.60, 0.18, 0.55]);
            let _rounding = ui.push_style_var(imgui::StyleVar::WindowRounding(4.0));
            let _padding = ui.push_style_var(imgui::StyleVar::WindowPadding([0.0, 0.0]));

            let mut comp_win = ui.window("##TopCompassHUD")
                .position([bar_x, bar_y], imgui::Condition::Always)
                .size([bar_w, bar_h], imgui::Condition::Always)
                .title_bar(false)
                .resizable(false)
                .movable(false)
                .scroll_bar(false)
                .collapsible(false)
                .no_nav();
            if !self.visible.load(Ordering::SeqCst) {
                comp_win = comp_win.no_inputs();
            }
            comp_win.build(|| {
                    let draw_list = ui.get_window_draw_list();
                    let cx = bar_x + bar_w * 0.5;
                    let cy = bar_y + bar_h * 0.5;

                    // Baseline guide line
                    draw_list
                        .add_line(
                            [bar_x + 10.0, cy + 2.0],
                            [bar_x + bar_w - 10.0, cy + 2.0],
                            [0.45, 0.50, 0.58, 0.45],
                        )
                        .build();

                    // Center camera reticle tick
                    draw_list
                        .add_line([cx, bar_y + 4.0], [cx, bar_y + 14.0], [1.0, 1.0, 1.0, 0.95])
                        .build();

                    // Cardinal directions (Angle in radians, Label)
                    let pi = std::f32::consts::PI;
                    let cardinals = [
                        (0.0f32, "N"),
                        (pi * 0.25, "NE"),
                        (pi * 0.5, "E"),
                        (pi * 0.75, "SE"),
                        (pi, "S"),
                        (-pi * 0.75, "SW"),
                        (-pi * 0.5, "W"),
                        (-pi * 0.25, "NW"),
                    ];

                    let half_fov = 1.05f32; // ~60 degrees each side = 120 degree compass span
                    for (rad, label) in cardinals {
                        let diff = crate::memory::normalize_angle(rad - view_angle);
                        if diff.abs() <= half_fov {
                            let tx = cx + (diff / half_fov) * (bar_w * 0.44);
                            let color = if label == "N" {
                                [1.0, 0.35, 0.35, 0.95]
                            } else if label.len() == 1 {
                                [0.95, 0.95, 0.95, 0.85]
                            } else {
                                [0.65, 0.70, 0.78, 0.60]
                            };
                            draw_list
                                .add_line([tx, cy - 3.0], [tx, cy + 2.0], color)
                                .build();
                            draw_list.add_text([tx - 5.0, cy + 4.0], color, label);
                        }
                    }

                    // Render Waypoint Diamond on Compass Ribbon
                    if tracked_obj.is_some() {
                        if target_dist_3d >= 0.0 {
                            if target_rel_angle.abs() <= half_fov {
                                let wx = cx + (target_rel_angle / half_fov) * (bar_w * 0.44);
                                // Golden diamond marker
                                draw_list
                                    .add_rect(
                                        [wx - 5.0, cy - 8.0],
                                        [wx + 5.0, cy + 2.0],
                                        [1.0, 0.84, 0.0, 1.0],
                                    )
                                    .rounding(1.0)
                                    .build();
                                // Distance text above
                                let dist_str = format!("{:.0}m", target_dist_3d);
                                draw_list.add_text(
                                    [wx - (dist_str.len() as f32 * 3.5), bar_y + 2.0],
                                    [1.0, 0.92, 0.4, 1.0],
                                    dist_str,
                                );
                            } else if target_rel_angle > half_fov {
                                draw_list.add_text(
                                    [bar_x + bar_w - 48.0, bar_y + 10.0],
                                    [1.0, 0.84, 0.0, 1.0],
                                    format!("{:.0}m ▶", target_dist_3d),
                                );
                            } else {
                                draw_list.add_text(
                                    [bar_x + 8.0, bar_y + 10.0],
                                    [1.0, 0.84, 0.0, 1.0],
                                    format!("◀ {:.0}m", target_dist_3d),
                                );
                            }
                        }
                    }
                });
        }

        // ====================================================================
        // 2. IN-WORLD 3D WAYPOINT BEACON & SCREEN INDICATOR
        // ====================================================================
        if !hud_hidden && self.show_beacon && self.save_loaded {
            if let Some(ref obj) = tracked_obj {
                if target_dist_3d >= 0.0 {
                    let fg = ui.get_foreground_draw_list();
                    let cam_frame_opt = crate::memory::get_camera_frame();

                    let (screen_pos_opt, in_front) = if let (Some(frame), Some(ref player)) = (cam_frame_opt, &player_opt) {
                        let target_block = crate::memory::map_str_to_block_id(&obj.map_str);
                        let target_world = crate::memory::to_world_coords(obj.pos, target_block);
                        let player_world = crate::memory::to_world_coords(player.map_coords, player.block_id);

                        // Offset camera position ~3.5m behind player along reverse forward vector, +1.2m up
                        let cam_x = player_world[0] - frame.forward[0] * 3.5;
                        let cam_y = player_world[1] + 1.2 - frame.forward[1] * 3.5;
                        let cam_z = player_world[2] - frame.forward[2] * 3.5;

                        let dx = target_world[0] - cam_x;
                        let dy = target_world[1] - cam_y;
                        let dz = target_world[2] - cam_z;

                        let dot_f = dx * frame.forward[0] + dy * frame.forward[1] + dz * frame.forward[2];
                        let dot_r = dx * frame.right[0] + dy * frame.right[1] + dz * frame.right[2];
                        let dot_u = dx * frame.up[0] + dy * frame.up[1] + dz * frame.up[2];

                        if dot_f > 0.5 {
                            let fov_tan_x = 0.84f32; // Elden Ring standard 80 deg horizontal FOV tangent (tan(40 deg) = 0.839)
                            let fov_tan_y = fov_tan_x * (screen_h / screen_w);
                            let sx = screen_w * 0.5 + (dot_r / dot_f) * (screen_w * 0.5 / fov_tan_x);
                            let sy = screen_h * 0.5 - (dot_u / dot_f) * (screen_h * 0.5 / fov_tan_y);
                            (Some([sx, sy]), true)
                        } else {
                            (None, false)
                        }
                    } else if target_rel_angle.abs() < 1.25 {
                        let px = screen_w * 0.5 + (target_rel_angle / 1.25) * (screen_w * 0.44);
                        let pitch = (target_dy / target_dist_h.max(1.0)).atan();
                        let py = screen_h * 0.5 - (pitch / 0.75) * (screen_h * 0.38);
                        (Some([px, py]), true)
                    } else {
                        (None, false)
                    };

                    if let Some([px, py]) = screen_pos_opt {
                        let is_on_screen = px >= 40.0 && px <= screen_w - 40.0 && py >= 40.0 && py <= screen_h - 40.0;
                        if is_on_screen {
                            let clamped_x = px;
                            let clamped_y = py;

                            if let Some(tex) = self.icon_tracking {
                                fg.add_image(tex, [clamped_x - 14.0, clamped_y - 14.0], [clamped_x + 14.0, clamped_y + 14.0]).build();
                            } else {
                                // Outer diamond fallback
                                fg.add_rect(
                                    [clamped_x - 7.0, clamped_y - 7.0],
                                    [clamped_x + 7.0, clamped_y + 7.0],
                                    [1.0, 0.84, 0.0, 0.95],
                                )
                                .rounding(2.0)
                                .build();

                                // Inner solid diamond fallback
                                fg.add_rect(
                                    [clamped_x - 3.5, clamped_y - 3.5],
                                    [clamped_x + 3.5, clamped_y + 3.5],
                                    [1.0, 1.0, 0.5, 1.0],
                                )
                                .filled(true)
                                .build();
                            }

                            // Portrait above beacon if available
                            if self.show_portraits {
                                if let Some(tex_id) = self.find_portrait(&obj.quest_name, &obj.step_desc) {
                                    let icon_sz = 28.0f32;
                                    fg.add_image(
                                        tex_id,
                                        [clamped_x - icon_sz * 0.5, clamped_y - 28.0 - icon_sz],
                                        [clamped_x + icon_sz * 0.5, clamped_y - 28.0],
                                    )
                                    .build();
                                }
                            }

                            // Objective label above (clean character/quest name without [STEP #XXX])
                            let label = if let Some(rest) = obj.quest_name.strip_prefix("[STEP #") {
                                rest.split_once("] ").map(|(_, n)| n.to_string()).unwrap_or_else(|| obj.quest_name.clone())
                            } else {
                                obj.quest_name.clone()
                            };
                            let text_w = ui.calc_text_size(&label)[0];
                            fg.add_text(
                                [clamped_x - text_w * 0.5, clamped_y - 26.0],
                                [1.0, 0.88, 0.2, 1.0],
                                &label,
                            );

                            // Distance badge below
                            let dist_str = format!("{:.1}m", target_dist_3d);
                            let dist_w = dist_str.len() as f32 * 7.0;
                            fg.add_text(
                                [clamped_x - dist_w * 0.5, clamped_y + 11.0],
                                [0.3, 1.0, 0.4, 1.0],
                                dist_str,
                            );
                        } else if in_front {
                            let cx = px.clamp(60.0, screen_w - 60.0);
                            let cy = py.clamp(60.0, screen_h - 60.0);
                            let dist_str = format!("{:.0}m", target_dist_3d);
                            fg.add_text([cx - 20.0, cy], [1.0, 0.84, 0.0, 0.85], dist_str);
                        }
                    } else {
                        // Off-screen indicator arrows on edges
                        if target_rel_angle > 0.0 {
                            fg.add_text(
                                [screen_w - 110.0, screen_h * 0.5],
                                [1.0, 0.84, 0.0, 0.95],
                                format!("{:.0}m >", target_dist_3d),
                            );
                        } else {
                            fg.add_text(
                                [16.0, screen_h * 0.5],
                                [1.0, 0.84, 0.0, 0.95],
                                format!("< {:.0}m", target_dist_3d),
                            );
                        }
                    }
                }
            }
        }

        // ====================================================================
        // 3. PINNED OBJECTIVE HUD CARD (Always Visible During Gameplay)
        // ====================================================================
        if !hud_hidden && self.show_objective_card && self.save_loaded && tracked_obj.is_some() {
            let obj = tracked_obj.as_ref().unwrap();
            let is_menu_open = self.visible.load(Ordering::SeqCst);

            let _bg = ui.push_style_color(imgui::StyleColor::WindowBg, [0.07, 0.08, 0.10, 0.78]);
            let _border = ui.push_style_color(imgui::StyleColor::Border, [0.75, 0.60, 0.18, 0.65]);
            let _rounding = ui.push_style_var(imgui::StyleVar::WindowRounding(5.0));
            let _padding = ui.push_style_var(imgui::StyleVar::WindowPadding([10.0, 8.0]));

            let default_card_pos = self.card_pos.unwrap_or([screen_w - 450.0, 20.0]);
            let mut card_win = ui.window("##PinnedObjectiveHUDCard")
                .position(default_card_pos, imgui::Condition::FirstUseEver)
                .size([430.0, 0.0], imgui::Condition::Always)
                .title_bar(false)
                .resizable(false)
                .movable(is_menu_open)
                .scroll_bar(false)
                .collapsible(false)
                .no_nav();
            if !is_menu_open {
                card_win = card_win.no_inputs();
            }
            card_win.build(|| {
                    if is_menu_open {
                        let cur_p = ui.window_pos();
                        if self.card_pos.map_or(true, |old| (old[0] - cur_p[0]).abs() > 1.0 || (old[1] - cur_p[1]).abs() > 1.0) {
                            self.card_pos = Some(cur_p);
                            self.persist_state();
                        }
                    }
                    if self.show_portraits {
                        if let Some(tex_id) = self.find_portrait(&obj.quest_name, &obj.step_desc) {
                            imgui::Image::new(tex_id, [42.0, 42.0]).build(ui);
                            ui.same_line_with_spacing(0.0, 8.0);
                        }
                    }
                    ui.group(|| {
                    let status_tag = if obj.is_done { "[DONE]" } else { "[ACTIVE]" };
                    ui.text_colored(
                        [1.0, 0.84, 0.0, 1.0],
                        format!(
                            "[TRACKED] {} (Step {}/{} {})",
                            obj.quest_name,
                            obj.step_idx + 1,
                            obj.total_steps,
                            status_tag
                        ),
                    );

                    if target_dist_3d >= 0.0 {
                        let elev_str = if target_dy > 5.0 {
                            "^ Above"
                        } else if target_dy < -5.0 {
                            "v Below"
                        } else {
                            "Level"
                        };
                        ui.text_colored(
                            [0.25, 1.0, 0.35, 1.0],
                            format!(
                                "> {:.1}m {} ({}) | {}",
                                target_dist_3d, dir_arrow, dir_text, elev_str
                            ),
                        );
                    } else if !is_same_realm {
                        ui.text_colored(
                            [0.85, 0.75, 0.55, 1.0],
                            "Fast Travel / Exit to Overworld",
                        );
                    }

                    if let Some((grace_name, region)) = nearest_grace(&obj.map_str, obj.pos) {
                        ui.text_colored(
                            [0.55, 0.85, 1.0, 1.0],
                            format!("Fast Travel: {} ({})", grace_name, region),
                        );
                    }

                    ui.text_wrapped(&obj.step_desc);
                    ui.text_disabled(format!(
                        "Map: {} | Coords: [{:.1}, {:.1}, {:.1}]",
                        obj.map_str, obj.pos[0], obj.pos[1], obj.pos[2]
                    ));
                    if is_menu_open {
                        if let Some(ref p) = player_opt {
                            let [b0, b1, b2, b3] = p.block_id.to_be_bytes();
                            ui.text_colored(
                                [0.65, 0.90, 0.65, 1.0],
                                format!(
                                    "You: m{:02}_{:02}_{:02}_{:02} | [{:.2}, {:.2}, {:.2}]",
                                    b0, b1, b2, b3, p.map_coords[0], p.map_coords[1], p.map_coords[2]
                                ),
                            );
                        }
                    }
                    });

                    if is_menu_open {
                        if let Some(ref p) = player_opt {
                            if ui.small_button("Log My Coords") {
                                let [b0, b1, b2, b3] = p.block_id.to_be_bytes();
                                crate::log_msg(&format!(
                                    "PLAYER COORDS: map=m{:02}_{:02}_{:02}_{:02} pos=[{:.2}, {:.2}, {:.2}]",
                                    b0, b1, b2, b3, p.map_coords[0], p.map_coords[1], p.map_coords[2]
                                ));
                            }
                            if self.pinned_quest_id.is_some() {
                                ui.same_line();
                            }
                        }
                        if self.pinned_quest_id.is_some() {
                            if ui.small_button("Unpin Waypoint") {
                                self.set_pinned(None, 0);
                            }
                        }
                    }
                });
        }

        // ====================================================================
        // 4. MAIN QUEST TRACKER MENU (When F6 / Insert is Open)
        // ====================================================================
        let is_vis = self.visible.load(Ordering::SeqCst);
        if !is_vis {
            self.was_visible = false;
            return;
        }
        if !self.was_visible {
            self.was_visible = true;
            if let Some(ref obj) = tracked_obj {
                if let Some((q_idx, _)) = quests.iter().enumerate().find(|(_, q)| obj.quest_name.ends_with(q.display_name())) {
                    self.selected_idx = q_idx;
                    self.selected_step_idx = obj.step_idx;
                    self.scroll_to_selected = true;
                }
            }
        }

        let _style_bg = ui.push_style_color(imgui::StyleColor::WindowBg, [0.04, 0.05, 0.07, 0.72]);
        let _style_border = ui.push_style_color(imgui::StyleColor::Border, [0.78, 0.62, 0.20, 0.85]);
        let _style_frame = ui.push_style_color(imgui::StyleColor::FrameBg, [0.12, 0.11, 0.09, 0.85]);
        let _style_frame_h = ui.push_style_color(imgui::StyleColor::FrameBgHovered, [0.22, 0.19, 0.13, 0.90]);
        let _style_btn = ui.push_style_color(imgui::StyleColor::Button, [0.20, 0.17, 0.11, 0.90]);
        let _style_btn_h = ui.push_style_color(imgui::StyleColor::ButtonHovered, [0.78, 0.62, 0.20, 0.45]);
        let _style_btn_a = ui.push_style_color(imgui::StyleColor::ButtonActive, [0.78, 0.62, 0.20, 0.75]);
        let _style_chk = ui.push_style_color(imgui::StyleColor::CheckMark, [1.0, 0.84, 0.0, 1.0]);
        let _style_hdr = ui.push_style_color(imgui::StyleColor::Header, [0.78, 0.62, 0.20, 0.35]);
        let _style_hdr_h = ui.push_style_color(imgui::StyleColor::HeaderHovered, [0.78, 0.62, 0.20, 0.55]);
        let _style_rounding = ui.push_style_var(imgui::StyleVar::WindowRounding(4.0));
        let _style_border_sz = ui.push_style_var(imgui::StyleVar::WindowBorderSize(1.5));
        let _style_padding = ui.push_style_var(imgui::StyleVar::WindowPadding([14.0, 12.0]));
        let _style_item_spacing = ui.push_style_var(imgui::StyleVar::ItemSpacing([8.0, 6.0]));

        let panel_w = (screen_w * 0.36).max(460.0);
        let panel_h = (screen_h * 0.66).max(460.0);

        ui.window("##QuestTrackerMainPanel")
            .size([panel_w, panel_h], imgui::Condition::Always)
            .position([16.0, 16.0], imgui::Condition::Always)
            .title_bar(false)
            .movable(false)
            .resizable(false)
            .build(|| {
                ui.set_next_item_width(130.0);
                ui.input_text("Search", &mut self.search).build();
                ui.same_line();
                ui.set_next_item_width(170.0);
                ui.combo_simple_string("View", &mut self.view_mode_idx, &VIEW_MODES);
                ui.same_line();
                ui.set_next_item_width(190.0);
                ui.combo_simple_string("Route", &mut self.route_idx, &ROUTES);
                ui.same_line();
                ui.set_next_item_width(120.0);
                ui.combo_simple_string("Category", &mut self.category_idx, &CATEGORIES);
                if self.view_mode_idx == 1 {
                    ui.same_line();
                    ui.set_next_item_width(110.0);
                    ui.combo_simple_string("Sort", &mut self.sort_idx, &SORT_MODES);
                }

                // Row 2 of controls: Settings page toggle + Hook status
                if let Some(tex) = self.icon_settings {
                    if ui.image_button("settings_btn", tex, [18.0, 18.0]) {
                        self.show_settings = !self.show_settings;
                    }
                    if ui.is_item_hovered() {
                        ui.tooltip_text(if self.show_settings { "Back to Quests" } else { "Settings" });
                    }
                } else if ui.button(if self.show_settings { "< Back to Quests" } else { "Settings" }) {
                    self.show_settings = !self.show_settings;
                }
                ui.same_line();
                if self.save_loaded {
                    ui.text_colored([0.2, 1.0, 0.2, 1.0], "Hook: LOCKED");
                } else {
                    ui.text_colored([1.0, 0.8, 0.2, 1.0], "Hook: WAITING (Enter Game World)");
                }

                if self.show_settings {
                    ui.separator();
                    ui.child_window("settings_page")
                        .size([0.0, 0.0])
                        .border(false)
                        .build(|| {
                            let draw = ui.get_window_draw_list();
                            let avail_w = ui.content_region_avail()[0];
                            let row_h = 42.0f32;

                            let mut auto_track = crate::AUTO_TRACK_ENABLED.load(Ordering::Relaxed);
                            let mut changed = false;

                            let mut items: Vec<(&str, &mut bool)> = vec![
                                ("Spoiler Protection", &mut self.spoiler_protection),
                                ("Auto-Track (100% Linear)", &mut auto_track),
                                ("Compass HUD", &mut self.show_compass),
                                ("3D Beacon", &mut self.show_beacon),
                                ("Objective Card", &mut self.show_objective_card),
                                ("Character Portraits", &mut self.show_portraits),
                                ("Debug Mode", &mut self.show_debug_flags),
                            ];

                            for (idx, (label, val)) in items.iter_mut().enumerate() {
                                let p = ui.cursor_screen_pos();
                                if ui.invisible_button(&format!("##set_{}", idx), [avail_w, row_h]) {
                                    **val = !**val;
                                    changed = true;
                                }
                                let hovered = ui.is_item_hovered();
                                if hovered {
                                    draw.add_rect(
                                        [p[0], p[1] + 2.0],
                                        [p[0] + avail_w, p[1] + row_h - 2.0],
                                        [0.86, 0.84, 0.78, 0.88],
                                    )
                                    .filled(true)
                                    .rounding(2.0)
                                    .build();
                                } else {
                                    draw.add_line(
                                        [p[0] + 4.0, p[1] + row_h - 1.0],
                                        [p[0] + avail_w - 4.0, p[1] + row_h - 1.0],
                                        [0.78, 0.62, 0.20, 0.18],
                                    )
                                    .build();
                                }
                                let tcol = if hovered { [0.08, 0.08, 0.08, 1.0] } else { [0.95, 0.94, 0.90, 1.0] };
                                let vcol = if hovered {
                                    [0.08, 0.08, 0.08, 1.0]
                                } else if **val {
                                    [1.0, 0.84, 0.0, 1.0]
                                } else {
                                    [0.55, 0.58, 0.62, 0.85]
                                };
                                draw.add_text([p[0] + 12.0, p[1] + (row_h - 16.0) * 0.5], tcol, label);
                                let state_str = if **val { "ON" } else { "OFF" };
                                draw.add_text([p[0] + avail_w - 42.0, p[1] + (row_h - 16.0) * 0.5], vcol, state_str);
                            }

                            if changed {
                                crate::AUTO_TRACK_ENABLED.store(auto_track, Ordering::Relaxed);
                                self.persist_state();
                            }

                            // Clickable Menu Hotkey selector row
                            let cur_vk = TOGGLE_HOTKEY_VK.load(Ordering::Relaxed);
                            let cur_idx = HOTKEY_CHOICES.iter().position(|(vk, _)| *vk == cur_vk).unwrap_or(0);
                            let cur_name = HOTKEY_CHOICES[cur_idx].1;
                            let p = ui.cursor_screen_pos();
                            if ui.invisible_button("##set_hotkey", [avail_w, row_h]) {
                                let next_idx = (cur_idx + 1) % HOTKEY_CHOICES.len();
                                TOGGLE_HOTKEY_VK.store(HOTKEY_CHOICES[next_idx].0, Ordering::Relaxed);
                            }
                            let hk_hovered = ui.is_item_hovered();
                            if hk_hovered {
                                draw.add_rect(
                                    [p[0], p[1] + 2.0],
                                    [p[0] + avail_w, p[1] + row_h - 2.0],
                                    [0.86, 0.84, 0.78, 0.88],
                                )
                                .filled(true)
                                .rounding(2.0)
                                .build();
                            } else {
                                draw.add_line(
                                    [p[0] + 4.0, p[1] + row_h - 1.0],
                                    [p[0] + avail_w - 4.0, p[1] + row_h - 1.0],
                                    [0.78, 0.62, 0.20, 0.18],
                                )
                                .build();
                            }
                            let hk_tcol = if hk_hovered { [0.08, 0.08, 0.08, 1.0] } else { [0.95, 0.94, 0.90, 1.0] };
                            let hk_vcol = if hk_hovered { [0.08, 0.08, 0.08, 1.0] } else { [1.0, 0.84, 0.0, 1.0] };
                            draw.add_text([p[0] + 12.0, p[1] + (row_h - 16.0) * 0.5], hk_tcol, "Menu Hotkey (Click to Change)");
                            draw.add_text([p[0] + avail_w - 85.0, p[1] + (row_h - 16.0) * 0.5], hk_vcol, format!("< {} >", cur_name));

                            // Clickable Hide-All-HUD Hotkey selector row (for bosses / free explore)
                            let cur_hide_vk = HIDE_HUD_HOTKEY_VK.load(Ordering::Relaxed);
                            let cur_hide_idx = HOTKEY_CHOICES.iter().position(|(vk, _)| *vk == cur_hide_vk).unwrap_or(1);
                            let cur_hide_name = HOTKEY_CHOICES[cur_hide_idx].1;
                            let p2 = ui.cursor_screen_pos();
                            if ui.invisible_button("##set_hide_hotkey", [avail_w, row_h]) {
                                let next_idx = (cur_hide_idx + 1) % HOTKEY_CHOICES.len();
                                HIDE_HUD_HOTKEY_VK.store(HOTKEY_CHOICES[next_idx].0, Ordering::Relaxed);
                            }
                            let hh_hovered = ui.is_item_hovered();
                            if hh_hovered {
                                draw.add_rect(
                                    [p2[0], p2[1] + 2.0],
                                    [p2[0] + avail_w, p2[1] + row_h - 2.0],
                                    [0.86, 0.84, 0.78, 0.88],
                                )
                                .filled(true)
                                .rounding(2.0)
                                .build();
                            } else {
                                draw.add_line(
                                    [p2[0] + 4.0, p2[1] + row_h - 1.0],
                                    [p2[0] + avail_w - 4.0, p2[1] + row_h - 1.0],
                                    [0.78, 0.62, 0.20, 0.18],
                                )
                                .build();
                            }
                            let hh_tcol = if hh_hovered { [0.08, 0.08, 0.08, 1.0] } else { [0.95, 0.94, 0.90, 1.0] };
                            let hh_vcol = if hh_hovered { [0.08, 0.08, 0.08, 1.0] } else { [1.0, 0.84, 0.0, 1.0] };
                            draw.add_text([p2[0] + 12.0, p2[1] + (row_h - 16.0) * 0.5], hh_tcol, "Hide All HUD Hotkey (Boss/Explore)");
                            draw.add_text([p2[0] + avail_w - 85.0, p2[1] + (row_h - 16.0) * 0.5], hh_vcol, format!("< {} >", cur_hide_name));
                        });
                    return;
                }

                if self.save_loaded {
                    let is_flag = |f: u32| crate::memory::get_event_flag(f);
                    let rykard_dead = is_flag(16000800) || is_flag(9122);
                    let forge_burned = is_flag(302) || is_flag(1054539205);
                    let ashen_capital = is_flag(13000800) || is_flag(303);

                    ui.text_colored([0.7, 0.7, 0.7, 1.0], "World Gates:");
                    ui.same_line();
                    if rykard_dead {
                        ui.text_colored([1.0, 0.35, 0.35, 1.0], "[Rykard: DEFEATED (Manor Closed)]");
                    } else {
                        ui.text_colored([0.3, 1.0, 0.4, 1.0], "[Rykard: ALIVE (Manor Safe)]");
                    }
                    ui.same_line();
                    if ashen_capital {
                        ui.text_colored([1.0, 0.35, 0.35, 1.0], "[Leyndell: ASHEN CAPITAL]");
                    } else if forge_burned {
                        ui.text_colored([1.0, 0.6, 0.2, 1.0], "[Forge: BURNED (Point of No Return)]");
                    } else {
                        ui.text_colored([0.3, 1.0, 0.4, 1.0], "[Erdtree: UNBURNED (Royal Capital Safe)]");
                    }
                }

                if !self.recent_flips.is_empty() {
                    ui.same_line();
                    let flips_str: Vec<String> = self
                        .recent_flips
                        .iter()
                        .map(|(_, f, val)| format!("{}:{}", f, if *val { "ON" } else { "OFF" }))
                        .collect();
                    ui.text_colored([0.4, 0.85, 1.0, 1.0], format!("Live: [{}]", flips_str.join(", ")));
                }

                if let Some(ref pinned_id) = self.pinned_quest_id {
                    if let Some(q) = quests.iter().find(|q| &q.id == pinned_id) {
                        let step_idx = self.pinned_step_idx.min(q.steps.len().saturating_sub(1));
                        if let Some(step) = q.steps.get(step_idx) {
                            let tag = if step.is_done { "[DONE]" } else { "[ACTIVE]" };
                            let dist_str = if target_dist_3d >= 0.0 {
                                format!(" | Dist: {:.1}m {}", target_dist_3d, dir_arrow)
                            } else {
                                String::new()
                            };
                            ui.text_colored(
                                [1.0, 0.84, 0.0, 1.0],
                                format!(
                                    "PINNED: {} | Step {}/{} {}{} | Map: {} | Pos: [{:.1}, {:.1}, {:.1}]",
                                    q.display_name(),
                                    step_idx + 1,
                                    q.steps.len(),
                                    tag,
                                    dist_str,
                                    step.map,
                                    step.pos[0],
                                    step.pos[1],
                                    step.pos[2],
                                ),
                            );
                            ui.same_line();
                            if ui.small_button("Unpin Waypoint") {
                                self.set_pinned(None, 0);
                            }
                        }
                    }
                }

                ui.separator();

                let needle = self.search.to_lowercase();
                let active_cat = CATEGORIES[self.category_idx];

                // Build chronological step references
                let mut chrono_steps: Vec<ChronoStepRef> = Vec::new();
                for (q_idx, q) in quests.iter().enumerate() {
                    if !category_matches(active_cat, q) || !route_matches(self.route_idx, q) {
                        continue;
                    }
                    for (s_idx, s) in q.steps.iter().enumerate() {
                        if !needle.is_empty() {
                            let n_match = q.display_name().to_lowercase().contains(&needle)
                                || s.description.to_lowercase().contains(&needle)
                                || s.map.to_lowercase().contains(&needle);
                            if !n_match {
                                continue;
                            }
                        }
                        let is_active = !s.is_done && s_idx == q.current_step;
                        let short = s.description.split(':').next().unwrap_or(&s.description).trim();
                        chrono_steps.push(ChronoStepRef {
                            quest_idx: q_idx,
                            step_idx: s_idx,
                            order: s.chronological_order,
                            quest_name: q.display_name().to_string(),
                            short_title: short.to_string(),
                            is_done: s.is_done,
                            is_active,
                            is_failed: s.is_step_failed,
                            has_subtasks: q.has_subtasks,
                        });
                    }
                }
                chrono_steps.sort_by_key(|e| e.order);

                let mut filtered: Vec<usize> = quests
                    .iter()
                    .enumerate()
                    .filter(|(_, q)| category_matches(active_cat, q))
                    .filter(|(_, q)| route_matches(self.route_idx, q))
                    .filter(|(_, q)| {
                        needle.is_empty()
                            || q.display_name().to_lowercase().contains(&needle)
                            || q.category.to_lowercase().contains(&needle)
                            || q.id.to_lowercase().contains(&needle)
                    })
                    .map(|(i, _)| i)
                    .collect();

                match self.sort_idx {
                    0 => {
                        filtered.sort_by(|&a, &b| quests[a].linear_order.cmp(&quests[b].linear_order));
                    }
                    1 => {
                        filtered.sort_by(|&a, &b| {
                            quests[a].display_name().to_lowercase().cmp(&quests[b].display_name().to_lowercase())
                        });
                    }
                    2 => {
                        filtered.sort_by(|&a, &b| {
                            let rank = |q: &crate::quests::Quest| -> u8 {
                                if q.failed { 4 }
                                else if q.is_completed() { 3 }
                                else if q.current_step > 0 { 1 }
                                else { 2 }
                            };
                            rank(&quests[a]).cmp(&rank(&quests[b]))
                                .then_with(|| quests[a].display_name().to_lowercase().cmp(&quests[b].display_name().to_lowercase()))
                        });
                    }
                    _ => {}
                }

                // Keyboard navigation: Arrow keys, Enter (Pin/Select), Backspace (Close) - No ESC!
                let is_typing = ui.io().want_text_input;
                if !is_typing {
                    if ui.is_key_pressed(imgui::Key::DownArrow) {
                        if self.view_mode_idx == 0 {
                            if let Some(pos) = chrono_steps.iter().position(|e| e.quest_idx == self.selected_idx && e.step_idx == self.selected_step_idx) {
                                if pos + 1 < chrono_steps.len() {
                                    self.selected_idx = chrono_steps[pos + 1].quest_idx;
                                    self.selected_step_idx = chrono_steps[pos + 1].step_idx;
                                    self.scroll_to_selected = true;
                                }
                            } else if !chrono_steps.is_empty() {
                                self.selected_idx = chrono_steps[0].quest_idx;
                                self.selected_step_idx = chrono_steps[0].step_idx;
                                self.scroll_to_selected = true;
                            }
                        } else {
                            if let Some(pos) = filtered.iter().position(|&i| i == self.selected_idx) {
                                if pos + 1 < filtered.len() {
                                    self.selected_idx = filtered[pos + 1];
                                    self.selected_step_idx = 0;
                                    self.scroll_to_selected = true;
                                }
                            } else if !filtered.is_empty() {
                                self.selected_idx = filtered[0];
                                self.selected_step_idx = 0;
                                self.scroll_to_selected = true;
                            }
                        }
                    } else if ui.is_key_pressed(imgui::Key::UpArrow) {
                        if self.view_mode_idx == 0 {
                            if let Some(pos) = chrono_steps.iter().position(|e| e.quest_idx == self.selected_idx && e.step_idx == self.selected_step_idx) {
                                if pos > 0 {
                                    self.selected_idx = chrono_steps[pos - 1].quest_idx;
                                    self.selected_step_idx = chrono_steps[pos - 1].step_idx;
                                    self.scroll_to_selected = true;
                                }
                            } else if !chrono_steps.is_empty() {
                                self.selected_idx = chrono_steps[0].quest_idx;
                                self.selected_step_idx = chrono_steps[0].step_idx;
                                self.scroll_to_selected = true;
                            }
                        } else {
                            if let Some(pos) = filtered.iter().position(|&i| i == self.selected_idx) {
                                if pos > 0 {
                                    self.selected_idx = filtered[pos - 1];
                                    self.selected_step_idx = 0;
                                    self.scroll_to_selected = true;
                                }
                            } else if !filtered.is_empty() {
                                self.selected_idx = filtered[0];
                                self.selected_step_idx = 0;
                                self.scroll_to_selected = true;
                            }
                        }
                    } else if ui.is_key_pressed(imgui::Key::LeftArrow) || ui.is_key_pressed(imgui::Key::RightArrow) {
                        self.view_mode_idx = if self.view_mode_idx == 0 { 1 } else { 0 };
                        self.scroll_to_selected = true;
                    }

                    if ui.is_key_pressed(imgui::Key::Enter) || ui.is_key_pressed(imgui::Key::KeypadEnter) {
                        if self.view_mode_idx == 0 {
                            if let Some(pos) = chrono_steps.iter().position(|e| e.quest_idx == self.selected_idx && e.step_idx == self.selected_step_idx) {
                                let entry = &chrono_steps[pos];
                                if let Some(q) = quests.get(entry.quest_idx) {
                                    let is_pinned = self.pinned_quest_id.as_deref() == Some(&q.id) && self.pinned_step_idx == entry.step_idx;
                                    if is_pinned {
                                        self.set_pinned(None, 0);
                                    } else {
                                        self.set_pinned(Some(q.id.clone()), entry.step_idx);
                                    }
                                }
                            }
                        } else {
                            if let Some(q) = quests.get(self.selected_idx) {
                                let is_pinned = self.pinned_quest_id.as_deref() == Some(&q.id);
                                if is_pinned {
                                    self.set_pinned(None, 0);
                                } else {
                                    let step = q.current_step.min(q.steps.len().saturating_sub(1));
                                    self.set_pinned(Some(q.id.clone()), step);
                                }
                            }
                        }
                    }

                    if ui.is_key_pressed(imgui::Key::Backspace) {
                        self.visible.store(false, Ordering::SeqCst);
                        crate::OVERLAY_VISIBLE.store(false, Ordering::SeqCst);
                    }
                }

                ui.child_window("left_list")
                    .size([panel_w * 0.48, 0.0])
                    .border(false)
                    .build(|| {
                        let draw = ui.get_window_draw_list();
                        let row_h = 52.0f32;
                        let avail_w = ui.content_region_avail()[0];

                        if self.view_mode_idx == 0 {
                            // Chronological Walkthrough List (Spacious, Circle Status, Parchment Highlight!)
                            for entry in &chrono_steps {
                                let is_selected = self.selected_idx == entry.quest_idx && self.selected_step_idx == entry.step_idx;
                                let p = ui.cursor_screen_pos();
                                let id_str = format!("##c_{}_{}", entry.quest_idx, entry.step_idx);
                                if ui.invisible_button(&id_str, [avail_w, row_h]) {
                                    self.selected_idx = entry.quest_idx;
                                    self.selected_step_idx = entry.step_idx;
                                }
                                let is_hovered = ui.is_item_hovered();

                                if is_selected || is_hovered {
                                    draw.add_rect(
                                        [p[0], p[1] + 2.0],
                                        [p[0] + avail_w, p[1] + row_h - 2.0],
                                        [0.86, 0.84, 0.78, if is_selected { 0.92 } else { 0.45 }],
                                    )
                                    .filled(true)
                                    .rounding(2.0)
                                    .build();
                                } else {
                                    draw.add_line(
                                        [p[0] + 4.0, p[1] + row_h - 1.0],
                                        [p[0] + avail_w - 4.0, p[1] + row_h - 1.0],
                                        [0.78, 0.62, 0.20, 0.16],
                                    )
                                    .build();
                                }

                                // Status Circle: SVG icons (Gold = Done, White = Currently Tracked, Empty = Todo)
                                let is_tracked_row = tracked_obj.as_ref().map_or(false, |t| {
                                    t.quest_name.ends_with(&entry.quest_name) && t.step_idx == entry.step_idx
                                });
                                let cx = p[0] + 14.0;
                                let cy = p[1] + row_h * 0.5;
                                let circle_tex = if entry.is_done {
                                    self.icon_gold_circle
                                } else if is_tracked_row {
                                    self.icon_white_circle
                                } else {
                                    self.icon_empty_circle
                                };
                                if let Some(tex) = circle_tex {
                                    draw.add_image(tex, [cx - 7.0, cy - 7.0], [cx + 7.0, cy + 7.0]).build();
                                } else if entry.is_done {
                                    draw.add_circle([cx, cy], 5.0, [1.0, 0.84, 0.0, 1.0]).filled(true).build();
                                } else if is_tracked_row {
                                    draw.add_circle([cx, cy], 5.0, [1.0, 1.0, 1.0, 1.0]).filled(true).build();
                                } else {
                                    let ring_col = if is_selected { [0.25, 0.25, 0.25, 0.85] } else { [0.55, 0.58, 0.62, 0.75] };
                                    draw.add_circle([cx, cy], 5.0, ring_col).thickness(1.4).build();
                                }

                                let text_col = if is_selected {
                                    [0.08, 0.08, 0.08, 1.0]
                                } else if entry.is_failed {
                                    [1.0, 0.35, 0.35, 1.0]
                                } else if entry.is_done {
                                    [0.78, 0.76, 0.70, 0.75]
                                } else {
                                    [0.95, 0.94, 0.90, 1.0]
                                };

                                let title = format!("{}: {}", entry.quest_name, entry.short_title);
                                let max_px = (avail_w - 68.0).max(80.0);
                                if ui.calc_text_size(&title)[0] <= max_px {
                                    draw.add_text([p[0] + 28.0, p[1] + (row_h - 17.0) * 0.5], text_col, &title);
                                } else {
                                    // Pixel-accurate 2-line word wrap so text never touches the '+' icon
                                    let mut line1 = String::new();
                                    let mut line2 = String::new();
                                    for word in title.split_whitespace() {
                                        let cand1 = if line1.is_empty() { word.to_string() } else { format!("{} {}", line1, word) };
                                        if line2.is_empty() && ui.calc_text_size(&cand1)[0] <= max_px {
                                            line1 = cand1;
                                        } else {
                                            let cand2 = if line2.is_empty() { word.to_string() } else { format!("{} {}", line2, word) };
                                            if ui.calc_text_size(&cand2)[0] <= max_px {
                                                line2 = cand2;
                                            }
                                        }
                                    }
                                    draw.add_text([p[0] + 28.0, p[1] + 8.0], text_col, &line1);
                                    draw.add_text([p[0] + 28.0, p[1] + 27.0], text_col, &line2);
                                }

                                if entry.has_subtasks {
                                    let bx1 = p[0] + avail_w - 28.0;
                                    let by1 = p[1] + (row_h - 20.0) * 0.5;
                                    if let Some(tex) = self.icon_plus {
                                        draw.add_image(tex, [bx1, by1], [bx1 + 20.0, by1 + 20.0]).build();
                                    } else {
                                        let box_col = if is_selected { [0.15, 0.15, 0.15, 0.85] } else { [0.78, 0.62, 0.20, 0.85] };
                                        draw.add_rect([bx1, by1], [bx1 + 20.0, by1 + 20.0], box_col).rounding(3.0).thickness(1.2).build();
                                        draw.add_text([bx1 + 6.0, by1 + 2.0], box_col, "+");
                                    }
                                }

                                if self.scroll_to_selected && is_selected {
                                    ui.set_scroll_here_y_with_ratio(0.5);
                                }
                            }
                        } else {
                            // By NPC Questline List (Spacious, Circle Status, Parchment Highlight!)
                            for &idx in &filtered {
                                let q = &quests[idx];
                                let is_selected = self.selected_idx == idx;
                                let p = ui.cursor_screen_pos();
                                let id_str = format!("##npc_{}", q.id);
                                if ui.invisible_button(&id_str, [avail_w, row_h]) {
                                    self.selected_idx = idx;
                                    self.selected_step_idx = 0;
                                }
                                let is_hovered = ui.is_item_hovered();

                                if is_selected || is_hovered {
                                    draw.add_rect(
                                        [p[0], p[1] + 2.0],
                                        [p[0] + avail_w, p[1] + row_h - 2.0],
                                        [0.86, 0.84, 0.78, if is_selected { 0.92 } else { 0.45 }],
                                    )
                                    .filled(true)
                                    .rounding(2.0)
                                    .build();
                                } else {
                                    draw.add_line(
                                        [p[0] + 4.0, p[1] + row_h - 1.0],
                                        [p[0] + avail_w - 4.0, p[1] + row_h - 1.0],
                                        [0.78, 0.62, 0.20, 0.16],
                                    )
                                    .build();
                                }

                                let all_done = q.completed_steps_count == q.steps.len() && !q.steps.is_empty();
                                let is_tracked_npc = tracked_obj.as_ref().map_or(false, |t| t.quest_name.ends_with(q.display_name()));
                                let cx = p[0] + 14.0;
                                let cy = p[1] + row_h * 0.5;
                                if all_done {
                                    draw.add_circle([cx, cy], 5.0, [1.0, 0.84, 0.0, 1.0]).filled(true).build();
                                } else if is_tracked_npc {
                                    draw.add_circle([cx, cy], 5.0, [1.0, 1.0, 1.0, 1.0]).filled(true).build();
                                } else {
                                    let ring_col = if is_selected { [0.25, 0.25, 0.25, 0.85] } else { [0.55, 0.58, 0.62, 0.75] };
                                    draw.add_circle([cx, cy], 5.0, ring_col).thickness(1.4).build();
                                }

                                let text_col = if is_selected {
                                    [0.08, 0.08, 0.08, 1.0]
                                } else if q.failed {
                                    [1.0, 0.35, 0.35, 1.0]
                                } else if all_done {
                                    [0.78, 0.76, 0.70, 0.75]
                                } else {
                                    [0.95, 0.94, 0.90, 1.0]
                                };
                                let mut npc_title = q.display_name().to_string();
                                let max_chars = ((avail_w - 72.0) / 8.0).max(16.0) as usize;
                                if npc_title.chars().count() > max_chars {
                                    npc_title = format!("{}...", npc_title.chars().take(max_chars.saturating_sub(3)).collect::<String>());
                                }
                                draw.add_text([p[0] + 28.0, p[1] + (row_h - 16.0) * 0.5], text_col, &npc_title);

                                if q.has_subtasks {
                                    let bx1 = p[0] + avail_w - 30.0;
                                    let by1 = p[1] + (row_h - 22.0) * 0.5;
                                    let bx2 = p[0] + avail_w - 8.0;
                                    let by2 = by1 + 22.0;
                                    let box_col = if is_selected { [0.15, 0.15, 0.15, 0.85] } else { [0.78, 0.62, 0.20, 0.85] };
                                    draw.add_rect([bx1, by1], [bx2, by2], box_col)
                                        .rounding(3.0)
                                        .thickness(1.2)
                                        .build();
                                    draw.add_text([bx1 + 6.5, by1 + 2.5], box_col, "+");
                                }

                                if self.scroll_to_selected && is_selected {
                                    ui.set_scroll_here_y_with_ratio(0.5);
                                }
                            }
                        }
                        self.scroll_to_selected = false;
                    });

                ui.same_line();

                ui.child_window("step_list")
                    .size([0.0, 0.0])
                    .border(true)
                    .build(|| {
                        if let Some(quest) = quests.get_mut(self.selected_idx) {
                            let total = quest.steps.len();
                            let done = quest.completed_steps_count;
                            let progress = if total > 0 { done as f32 / total as f32 } else { 0.0 };

                            if self.view_mode_idx == 0 && !quest.has_subtasks {
                                // Clean 1-step view for individual chronological steps
                                let s_idx = self.selected_step_idx.min(total.saturating_sub(1));
                                if let Some(step) = quest.steps.get(s_idx) {
                                    let header_title = format!("[STEP #{:03}] {}: Step {} of {}", step.chronological_order, quest.display_name(), s_idx + 1, total);
                                    let _hcol = ui.push_style_color(imgui::StyleColor::Text, [1.0, 0.84, 0.0, 1.0]);
                                    ui.text_wrapped(&header_title);
                                    drop(_hcol);
                                    ui.text_disabled(format!("[{}]", quest.category));
                                    if total > 1 {
                                        ui.same_line();
                                        if ui.small_button(format!("View All {} Steps##view_full", total)) {
                                            self.view_mode_idx = 1;
                                        }
                                    }

                                    let (tag, tag_color) = if step.is_done {
                                        ("[DONE]", [0.2, 1.0, 0.2, 1.0])
                                    } else if step.is_step_failed {
                                        ("[FAILED]", [1.0, 0.35, 0.35, 1.0])
                                    } else {
                                        ("[CURRENT OBJECTIVE]", [1.0, 0.84, 0.0, 1.0])
                                    };
                                    ui.text_colored(tag_color, tag);
                                    ui.same_line();
                                    ui.text(format!("Map: {}", step.map));
                                    ui.same_line();

                                    let is_this_pinned = self.pinned_quest_id.as_deref() == Some(&quest.id)
                                        && self.pinned_step_idx == s_idx;
                                    let track_label = if is_this_pinned {
                                        format!("Unpin Waypoint##{}", s_idx)
                                    } else {
                                        format!("Track Waypoint##{}", s_idx)
                                    };
                                    if ui.small_button(track_label) {
                                        if is_this_pinned {
                                            self.set_pinned(None, 0);
                                        } else {
                                            self.set_pinned(Some(quest.id.clone()), s_idx);
                                        }
                                    }

                                    if !quest.missable_warning.is_empty() {
                                        ui.text_colored([1.0, 0.35, 0.25, 1.0], format!("* WARNING / MISSABLE: {}", quest.missable_warning));
                                    }

                                    ui.separator();
                                    ui.text_wrapped(&step.description);
                                    if !step.warning.is_empty() {
                                        ui.text_colored([1.0, 0.45, 0.25, 1.0], format!("* STEP WARNING: {}", step.warning));
                                    }
                                    let mut info_parts = Vec::new();
                                    if self.show_debug_flags {
                                        info_parts.push(format!("ESD: {}", step.script));
                                    }
                                    if step.pos != [0.0, 0.0, 0.0] {
                                        info_parts.push(format!("Coords: [{:.1}, {:.1}, {:.1}]", step.pos[0], step.pos[1], step.pos[2]));
                                    }
                                    if step.entity_id != 0 {
                                        info_parts.push(format!("Entity: {}", step.entity_id));
                                    }
                                    if !info_parts.is_empty() {
                                        ui.text_disabled(info_parts.join(" | "));
                                    }
                                }
                            } else {
                                // Full Task / Folder view
                                let header_title = if quest.has_subtasks || quest.is_folder {
                                    if quest.linear_order > 0 {
                                        format!("[TASK / FOLDER #{:02}] {}", quest.linear_order, quest.display_name())
                                    } else {
                                        format!("[TASK / FOLDER] {}", quest.display_name())
                                    }
                                } else {
                                    if quest.linear_order > 0 {
                                        format!("[STEP #{:02}] {}", quest.linear_order, quest.display_name())
                                    } else {
                                        format!("[STEP] {}", quest.display_name())
                                    }
                                };
                                ui.text_colored([1.0, 0.84, 0.0, 1.0], header_title);
                                ui.same_line();
                                ui.text_disabled(format!("[{}]", quest.category));
                                ui.same_line();

                                if quest.failed {
                                    ui.text_colored([1.0, 0.35, 0.35, 1.0], "(Status: FAILED - NPC Dead)");
                                } else if done == total && total > 0 {
                                    ui.text_colored([0.4, 0.9, 0.4, 1.0], "(Status: ALL STEPS COMPLETED)");
                                } else if done > 0 {
                                    ui.text_colored(
                                        [1.0, 0.84, 0.0, 1.0],
                                        format!("(Status: IN PROGRESS - {} of {} Steps Done)", done, total),
                                    );
                                } else {
                                    ui.text_colored([0.7, 0.7, 0.7, 1.0], "(Status: NOT STARTED)");
                                }

                                if !quest.chapter.is_empty() {
                                    ui.text_colored([0.4, 0.85, 1.0, 1.0], format!("Phase / Timeline: {}", quest.chapter));
                                }
                                if !quest.connected_quests.is_empty() {
                                    ui.text_colored([0.3, 0.9, 0.9, 1.0], format!("Connected Quests: {}", quest.connected_quests.join(" -> ")));
                                }
                                if !quest.missable_warning.is_empty() {
                                    ui.text_colored([1.0, 0.35, 0.25, 1.0], format!("* WARNING / MISSABLE: {}", quest.missable_warning));
                                }
                                if !quest.key_rewards.is_empty() {
                                    ui.text_colored([0.88, 0.75, 1.0, 1.0], format!("Key Rewards: {}", quest.key_rewards.join(" | ")));
                                }

                                let progress_label = format!("{}/{} Steps Completed ({:.0}%)", done, total, progress * 100.0);
                                imgui::ProgressBar::new(progress)
                                    .size([0.0, 16.0])
                                    .overlay_text(&progress_label)
                                    .build(ui);

                                ui.separator();

                                let max_done = quest.steps.iter().rposition(|s| s.is_done);

                                for (s_idx, step) in quest.steps.iter().enumerate() {
                                    if self.spoiler_protection && !step.is_done {
                                        let hidden_count = total - s_idx;
                                        ui.text_colored([0.7, 0.7, 0.7, 1.0], format!("* [{} Upcoming Steps Hidden by Spoiler Protection]", hidden_count));
                                        ui.same_line();
                                        if ui.small_button("Reveal Spoilers##reveal_steps") {
                                            self.spoiler_protection = false;
                                        }
                                        break;
                                    }
                                    let (tag, tag_color) = if step.is_done {
                                        if step.matched_flag != 0 {
                                            (format!("[DONE: {}]", step.matched_flag), [0.2, 1.0, 0.2, 1.0])
                                        } else {
                                            ("[DONE]".to_string(), [0.2, 1.0, 0.2, 1.0])
                                        }
                                    } else if step.is_step_failed {
                                        ("[FAILED]".to_string(), [1.0, 0.35, 0.35, 1.0])
                                    } else if s_idx == quest.current_step && quest.current_step < total {
                                        ("[NEXT OBJECTIVE]".to_string(), [1.0, 0.84, 0.0, 1.0])
                                    } else if max_done.is_some() && s_idx < max_done.unwrap() {
                                        ("[SKIPPED / ADVANCED]".to_string(), [0.45, 0.75, 0.85, 1.0])
                                    } else {
                                        ("[TODO]".to_string(), [0.6, 0.6, 0.6, 1.0])
                                    };

                                    ui.text_colored(tag_color, &tag);
                                    ui.same_line();
                                    ui.text(format!("Step {} | Map: {}", s_idx + 1, step.map));

                                    let is_this_pinned = self.pinned_quest_id.as_deref() == Some(&quest.id)
                                        && self.pinned_step_idx == s_idx;
                                    let track_label = if is_this_pinned {
                                        format!("Unpin Waypoint##{}", s_idx)
                                    } else {
                                        format!("Track Waypoint##{}", s_idx)
                                    };

                                    if ui.small_button(track_label) {
                                        if is_this_pinned {
                                            self.set_pinned(None, 0);
                                        } else {
                                            self.set_pinned(Some(quest.id.clone()), s_idx);
                                        }
                                    }

                                    ui.text_wrapped(&step.description);
                                    if !step.warning.is_empty() {
                                        ui.text_colored([1.0, 0.45, 0.25, 1.0], format!("* WARNING: {}", step.warning));
                                    }

                                    let mut info_parts = Vec::new();
                                    if self.show_debug_flags {
                                        info_parts.push(format!("ESD: {}", step.script));
                                    }
                                    if step.pos != [0.0, 0.0, 0.0] {
                                        info_parts.push(format!("Coords: [{:.1}, {:.1}, {:.1}]", step.pos[0], step.pos[1], step.pos[2]));
                                    }
                                    if step.entity_id != 0 {
                                        info_parts.push(format!("Entity: {}", step.entity_id));
                                    }
                                    if !info_parts.is_empty() {
                                        ui.text_disabled(info_parts.join(" | "));
                                    }

                                if self.show_debug_flags {
                                    if !step.complete_any.is_empty() {
                                        let flags_str: Vec<String> = step.complete_any.iter().map(|f| f.to_string()).collect();
                                        ui.text_disabled(format!("Complete Any: [{}]", flags_str.join(", ")));
                                    }
                                    if !step.spawn_conditions.is_empty() {
                                        let spawns_str: Vec<String> = step.spawn_conditions.iter().map(|f| f.to_string()).collect();
                                        ui.text_disabled(format!("Spawn Req: [{}]", spawns_str.join(", ")));
                                    }
                                    if !step.fail_any.is_empty() {
                                        let fails_str: Vec<String> = step.fail_any.iter().map(|f| f.to_string()).collect();
                                        ui.text_disabled(format!("Fail Any: [{}]", fails_str.join(", ")));
                                    }
                                }

                                if !step.all_locations.is_empty() && step.all_locations.len() > 1 {
                                    let alt_maps: Vec<String> = step
                                        .all_locations
                                        .iter()
                                        .map(|l| format!("{} [{:.0}, {:.0}, {:.0}]", l.map, l.pos[0], l.pos[1], l.pos[2]))
                                        .collect();
                                    ui.text_disabled(format!("All Spawns: {}", alt_maps.join(" | ")));
                                }
                                ui.separator();
                            }
                        }
                    }
                });
                ui.separator();
                ui.text_colored([0.85, 0.75, 0.55, 1.0], "Controls: Up/Down: Navigate | Left/Right: Switch View | Enter: Pin Waypoint | Backspace: Close");
            });
    }
}
