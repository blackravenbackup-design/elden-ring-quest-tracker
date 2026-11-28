use crate::log_msg;
use hudhook::imgui;
use hudhook::windows::Win32::Foundation::{HWND, LPARAM, WPARAM};
use hudhook::{BeforeWndProc, ImguiRenderLoop, MessageFilter};
use std::collections::{HashMap, HashSet};
use std::sync::atomic::{AtomicBool, Ordering};
use std::time::{Duration, Instant};

const WM_KEYDOWN: u32 = 0x0100;
const WM_KEYUP: u32 = 0x0101;
const WM_CHAR: u32 = 0x0102;
const WM_SYSKEYDOWN: u32 = 0x0104;
const WM_SYSKEYUP: u32 = 0x0105;
const WM_INPUT: u32 = 0x00FF;
const WM_SETCURSOR: u32 = 0x0020;

static FIRST_FRAME_LOGGED: AtomicBool = AtomicBool::new(false);

// --- Elden Ring Native Color Palette ---
const COL_BG: [f32; 4] = [0.08, 0.08, 0.06, 0.93];
const COL_ROW_HOVER: [f32; 4] = [0.36, 0.32, 0.22, 0.30];
const COL_ROW_ACTIVE: [f32; 4] = [0.45, 0.39, 0.26, 0.44];
const COL_GOLD: [f32; 4] = [0.84, 0.74, 0.45, 1.0];
const COL_GOLD_BRIGHT: [f32; 4] = [0.96, 0.84, 0.44, 1.0];
const COL_GOLD_DIM: [f32; 4] = [0.62, 0.54, 0.34, 0.65];
const COL_WHITE: [f32; 4] = [0.96, 0.96, 0.94, 1.0];
const COL_TEXT: [f32; 4] = [0.89, 0.87, 0.80, 1.0];
const COL_TEXT_DIM: [f32; 4] = [0.54, 0.52, 0.46, 1.0];
const COL_MISSABLE: [f32; 4] = [0.95, 0.34, 0.32, 1.0];   // Crimson red
const COL_CONFLICT: [f32; 4] = [0.96, 0.62, 0.24, 1.0];   // Amber / Orange
const COL_BLUE: [f32; 4] = [0.36, 0.76, 0.98, 1.0];       // Glintstone Blue
const COL_SEP: [f32; 4] = [0.55, 0.48, 0.30, 0.25];
const COL_PONR_BG: [f32; 4] = [0.35, 0.08, 0.08, 0.42];

const TABS: [&str; 4] = ["All", "Endings", "NPCs", "Settings"];

struct EndingInfo {
    name: &'static str,
    desc: &'static str,
    route_key: &'static str,
}

const ENDINGS_INFO: [EndingInfo; 6] = [
    EndingInfo {
        name: "Age of Fracture",
        desc: "Default main story ending — repair the Elden Ring.",
        route_key: "fracture",
    },
    EndingInfo {
        name: "Age of Stars",
        desc: "Ranni the Witch's questline (Nokron, Astel, Moonlight Altar).",
        route_key: "stars",
    },
    EndingInfo {
        name: "Lord of Frenzied Flame",
        desc: "Hyetta & the Three Fingers beneath Leyndell.",
        route_key: "frenzied_flame",
    },
    EndingInfo {
        name: "Age of the Duskborn",
        desc: "Fia's questline & Mending Rune of the Death-Prince.",
        route_key: "duskborn",
    },
    EndingInfo {
        name: "Age of Order",
        desc: "Goldmask & Brother Corhyn's Mending Rune of Perfect Order.",
        route_key: "order",
    },
    EndingInfo {
        name: "Blessing of Despair",
        desc: "Dung Eater's questline & 5 Seedbed Curses.",
        route_key: "despair",
    },
];

fn infer_region(map_str: &str, category: &str, desc: &str) -> &'static str {
    if category.contains("Shadow") || map_str.starts_with("m61") || map_str.starts_with("m28") || map_str.starts_with("m40") || map_str.starts_with("m41") {
        return "Shadow of Erdtree";
    }
    let lower = desc.to_lowercase();
    if lower.contains("roundtable") {
        return "Roundtable Hold";
    }
    if lower.contains("farum azula") || map_str.starts_with("m13") {
        return "Farum Azula";
    }
    if lower.contains("haligtree") || lower.contains("elphael") || map_str.starts_with("m15") {
        return "Haligtree";
    }
    if lower.contains("mountaintop") || lower.contains("flame peak") || lower.contains("snow valley") || lower.contains("forge of the giants") {
        return "Mountaintops";
    }
    if lower.contains("consecrated") || lower.contains("snowfield") {
        return "Snowfield";
    }
    if lower.contains("volcano manor") || lower.contains("gelmir") || lower.contains("audience pathway") {
        return "Mt. Gelmir";
    }
    if lower.contains("leyndell") || lower.contains("capital") || lower.contains("shunning-grounds") || map_str.starts_with("m11") {
        return "Leyndell";
    }
    if lower.contains("altus") || lower.contains("windmill") || lower.contains("shaded castle") {
        return "Altus Plateau";
    }
    if lower.contains("deeproot") || lower.contains("prince of death") || map_str.starts_with("m26") {
        return "Deeproot Depths";
    }
    if lower.contains("nokron") || lower.contains("siofra") || map_str.starts_with("m20") {
        return "Nokron / Siofra";
    }
    if lower.contains("nokstella") || lower.contains("ainsel") || lower.contains("lake of rot") || map_str.starts_with("m21") || map_str.starts_with("m22") {
        return "Ainsel / Nokstella";
    }
    if lower.contains("mohgwyn") || lower.contains("mausoleum") || map_str.starts_with("m25") {
        return "Mohgwyn Palace";
    }
    if lower.contains("caelid") || lower.contains("sellia") || lower.contains("redmane") || lower.contains("radahn") {
        return "Caelid";
    }
    if lower.contains("liurnia") || lower.contains("caria manor") || lower.contains("raya lucaria") || lower.contains("ranni's rise") || map_str.starts_with("m14") {
        return "Liurnia";
    }
    if lower.contains("weeping") || lower.contains("castle morne") {
        return "Weeping Peninsula";
    }
    if lower.contains("stormveil") || map_str.starts_with("m10") {
        return "Stormveil Castle";
    }
    if lower.contains("limgrave") || lower.contains("first step") || lower.contains("gatefront") || lower.contains("elleh") || lower.contains("mistwood") || lower.contains("murkwater") {
        return "Limgrave";
    }

    let block = crate::memory::map_str_to_block_id(map_str);
    let area = ((block >> 24) & 0xFF) as u8;
    match area {
        61 => "Shadow of Erdtree",
        10 => "Stormveil Castle",
        11 | 12 => "Leyndell",
        13 => "Farum Azula",
        14 => "Raya Lucaria",
        15 => "Haligtree",
        16 => "Volcano Manor",
        20 => "Nokron / Siofra",
        21 => "Ainsel / Nokstella",
        22 => "Lake of Rot",
        25 => "Mohgwyn Palace",
        26 => "Deeproot Depths",
        _ => "Lands Between",
    }
}

fn get_ponr_banner_before(step_order: u32) -> Option<&'static str> {
    match step_order {
        60 => Some("PONR: Entering Altus Plateau (Activates Radahn Festival & Moves Corhyn)"),
        158 => Some("PONR: Defeating Rykard (Volcano Manor Empties & Quests Terminate)"),
        195 => Some("PONR: Igniting Forge of the Giants (Burning the Erdtree)"),
        204 => Some("PONR: Defeating Maliketh (Leyndell Becomes Ashen Capital)"),
        210 => Some("Shadow of the Erdtree — Realm of Shadow"),
        _ => None,
    }
}

fn get_npc_timeline(npc: &str) -> Option<&'static [(&'static str, &'static str)]> {
    let lower = npc.to_lowercase();
    if lower.contains("roderika") {
        Some(&[
            ("Stormhill Shack", "Initial meeting; get Spirit Jellyfish Ashes"),
            ("Roundtable Hold", "Enter Liurnia or deliver Chrysalids' Memento"),
            ("Spirit Tuning", "Converse with Hewg & Roderika back-and-forth"),
        ])
    } else if lower.contains("ranni") {
        Some(&[
            ("Church of Elleh", "Nighttime after Torrent; Spirit Calling Bell"),
            ("Ranni's Rise", "Clear Caria Manor; pledge service to Ranni"),
            ("Ainsel River", "Deliver Fingerslayer Blade from Nokron"),
            ("Moonlight Altar", "Defeat Astel & present Dark Moon Ring"),
        ])
    } else if lower.contains("patches") {
        Some(&[
            ("Murkwater Cave", "Lower to 50% HP and spare him"),
            ("Scenic Isle (Liurnia)", "Reload after sparing; mentions Rya"),
            ("Volcano Manor", "Entrance corridor contracts"),
            ("Shaded Castle", "Elemer bridge after Rykard defeat"),
        ])
    } else if lower.contains("fia") {
        Some(&[
            ("Roundtable Hold", "Initial meeting; Baldachin's Blessing"),
            ("Roundtable Hold", "Receive Weathered Dagger for D"),
            ("Deeproot Depths", "Prince of Death's Throne; Lichdragon Fortissax"),
        ])
    } else if lower.contains("corhyn") || lower.contains("goldmask") {
        Some(&[
            ("Roundtable Hold", "Incantations teacher"),
            ("Altus Highway Junction", "Road north to find Goldmask"),
            ("Forest-Spanning Greatbridge", "Reunite Corhyn with Goldmask"),
            ("Leyndell Colosseum", "Cast Law of Regression at statue"),
            ("Mountaintops Bridge", "Stargazer Ruins bridge"),
            ("Leyndell Ashen Capital", "Mending Rune of Perfect Order"),
        ])
    } else if lower.contains("hyetta") {
        Some(&[
            ("Lake-Facing Cliffs", "1st Shabriri Grape (after Irina)"),
            ("Purified Ruins", "2nd Shabriri Grape"),
            ("Gate Town Bridge", "3rd Shabriri Grape"),
            ("Bellum Church", "Fingerprint Grape from Vyke"),
            ("Frenzied Flame Proscription", "Beneath Subterranean Shunning-Grounds"),
        ])
    } else if lower.contains("dung eater") {
        Some(&[
            ("Roundtable Hold", "Show Seedbed Curse; receive Sewer-Gaol Key"),
            ("Subterranean Shunning-Grounds", "Unlock cell & free him"),
            ("Outer Moat", "Defeat red phantom invasion"),
            ("Sewer Cell", "Feed 5 Seedbed Curses; Mending Rune of Fell Curse"),
        ])
    } else if lower.contains("alexander") {
        Some(&[
            ("Northern Limgrave", "Unstick with heavy attack"),
            ("Gael Tunnel", "Rear exit door to Caelid"),
            ("Redmane Castle", "Radahn Festival champion"),
            ("Liurnia (Jarburg Cliffs)", "Unstick with Oil Pot"),
            ("Mt. Gelmir (Lava Lake)", "Magma Wyrm lake; Jar helmet reward"),
            ("Crumbling Farum Azula", "Dragon Temple duel; Alexander's Shard"),
        ])
    } else if lower.contains("millicent") || lower.contains("gowry") {
        Some(&[
            ("Gowry's Shack", "Needle request in Caelid"),
            ("Church of the Plague", "Cure with Unalloyed Gold Needle"),
            ("Gowry's Shack", "Exhaust dialogue & learn sorceries"),
            ("Erdtree-Gazing Hill", "Deliver Valkyrie's Prosthesis from Shaded Castle"),
            ("Dominula Windmill Village", "After Godskin Apostle defeat"),
            ("Ancient Snow Valley Ruins", "Mountaintops summit grace"),
            ("Prayer Room (Haligtree)", "Drainage Channel assist/betray summon signs"),
        ])
    } else if lower.contains("yura") {
        Some(&[
            ("Seaside Ruins", "Under bridge south of Agheel Lake"),
            ("Murkwater Coast", "Assist against Nerijus"),
            ("Raya Lucaria Main Gate", "Assist summon against Ravenmount"),
            ("Second Church of Marika", "Eleonora; obtain Nagakiba"),
            ("Zamor Ruins", "Shabriri possession; Ronin Armor Set"),
        ])
    } else if lower.contains("nepheli") {
        Some(&[
            ("Stormveil Castle", "Cell before Godrick boss arena"),
            ("Roundtable Hold", "Gideon's daughter; Arsenal Charm"),
            ("Village of the Albinaurics", "Omenkiller assist"),
            ("Roundtable Hold (Basement)", "Depressed; give Stormhawk King ashes"),
            ("Stormveil Throne Room", "Lord of Limgrave with Kenneth & Gostoc"),
        ])
    } else if lower.contains("boc") {
        Some(&[
            ("Agheel Lake North", "Disguised as small bush"),
            ("Coastal Cave", "Deliver Sewing Needle"),
            ("Lake-Facing Cliffs", "Free tailoring service"),
            ("East Raya Lucaria Gate", "Tailoring dialogue"),
            ("Altus Highway Junction", "Desire to be reborn"),
            ("East Capital Rampart", "Use Prattling Pate 'You're Beautiful'"),
        ])
    } else if lower.contains("diallos") {
        Some(&[
            ("Roundtable Hold", "Searching for Lanya"),
            ("Academy Gate Town", "Mourning over Lanya's body"),
            ("Volcano Manor", "Drawing room recruit"),
            ("Jarburg", "Potentate guardian; heroic defense"),
        ])
    } else if lower.contains("varré") || lower.contains("varre") {
        Some(&[
            ("The First Step", "Guidance of grace & Two Fingers"),
            ("Rose Church (Liurnia)", "Festering Bloody Fingers; 3 invasions"),
            ("Church of Inhibition", "Soak Lord of Blood's Favor in maiden blood"),
            ("Rose Church", "Pureblood Knight's Medal; early Mohgwyn access"),
            ("Mohgwyn Dynasty Mausoleum", "Invade Varre's red sign; Varré's Bouquet"),
        ])
    } else if lower.contains("sellen") {
        Some(&[
            ("Waypoint Ruins", "Cellar master sorceress"),
            ("Hermit Village", "Show Comet Azur from Primeval Sorcerer Azur"),
            ("Sellia Hideaway", "Find Master Lusat; Stars of Ruin"),
            ("Witchbane Ruins", "Extract Sellen's Primal Glintstone"),
            ("Three Sisters (Seluvis Cellar)", "Implant Primal Glintstone into puppet"),
            ("Raya Lucaria Grand Library", "Assist Sellen vs Jerren duel"),
        ])
    } else {
        None
    }
}

fn route_matches_ending(ending_key: &str, s: &ChronoStepRef) -> bool {
    match ending_key {
        "fracture" => {
            s.routes.iter().any(|r| r == "fracture") || s.quest_id.starts_with("boss_")
        }
        "stars" => {
            s.routes.iter().any(|r| r == "stars")
                || s.quest_id == "quest_ranni"
                || s.quest_id == "quest_blaidd"
                || s.quest_id == "quest_seluvis"
                || s.quest_id == "quest_iji"
                || s.quest_id == "boss_astel"
        }
        "frenzied_flame" => {
            s.routes.iter().any(|r| r == "frenzied_flame")
                || s.quest_id == "quest_hyetta"
                || s.quest_id == "quest_three_fingers"
                || s.quest_id == "quest_vyke"
        }
        "duskborn" => {
            s.routes.iter().any(|r| r == "duskborn")
                || s.quest_id == "quest_fia"
                || s.quest_id == "quest_rogier"
                || s.quest_id == "quest_d"
                || s.quest_id == "boss_fortissax"
        }
        "order" => {
            s.routes.iter().any(|r| r == "order") || s.quest_id == "quest_corhyn"
        }
        "despair" => {
            s.routes.iter().any(|r| r == "despair") || s.quest_id == "quest_dung_eater"
        }
        _ => false,
    }
}

fn draw_diamond(draw: &imgui::DrawListMut, cx: f32, cy: f32, r: f32, col: [f32; 4]) {
    draw.add_triangle([cx, cy - r], [cx - r, cy], [cx + r, cy], col)
        .filled(true)
        .build();
    draw.add_triangle([cx, cy + r], [cx - r, cy], [cx + r, cy], col)
        .filled(true)
        .build();
}

fn draw_padlock(draw: &imgui::DrawListMut, cx: f32, cy: f32, col: [f32; 4]) {
    draw.add_circle([cx, cy - 1.6], 2.5, col)
        .thickness(1.3)
        .num_segments(12)
        .build();
    draw.add_rect([cx - 3.8, cy - 0.6], [cx + 3.8, cy + 4.4], col)
        .filled(true)
        .rounding(1.2)
        .build();
}

#[derive(Clone)]
struct ChronoStepRef {
    quest_idx: usize,
    step_idx: usize,
    order: u32,
    quest_id: String,
    quest_name: String,
    short_title: String,
    full_desc: String,
    map: String,
    pos: [f32; 3],
    region: String,
    warning: String,
    is_done: bool,
    is_active: bool,
    is_failed: bool,
    is_missable: bool,
    has_subtasks: bool,
    routes: Vec<String>,
}

pub struct QuestOverlay {
    pub visible: AtomicBool,
    search: String,
    tab_idx: usize, // 0: All, 1: Endings, 2: NPCs, 3: Settings
    cursor: usize,
    selected_ending: Option<String>,
    selected_npc: Option<String>,
    scroll_to_selected: bool,
    hovered_step_idx: Option<usize>,
    pinned_quest_id: Option<String>,
    pinned_step_idx: usize,
    last_poll: Instant,
    flag_cache: HashMap<u32, bool>,
    recent_flips: Vec<(Instant, u32, bool)>,
    save_loaded: bool,
    pub spoiler_protection: bool,
    pub show_compass: bool,
    pub show_beacon: bool,
    pub show_objective_card: bool,
    pub hide_completed: bool,
    revealed_orders: HashSet<u32>,
}

impl QuestOverlay {
    pub fn new() -> Self {
        log_msg("Overlay initialized. Supported hotkeys: F6, Insert, F8, F5.");
        Self {
            visible: AtomicBool::new(false),
            search: String::new(),
            tab_idx: 0,
            cursor: 0,
            selected_ending: None,
            selected_npc: None,
            scroll_to_selected: false,
            hovered_step_idx: None,
            pinned_quest_id: None,
            pinned_step_idx: 0,
            last_poll: Instant::now()
                .checked_sub(Duration::from_secs(10))
                .unwrap_or_else(Instant::now),
            flag_cache: HashMap::new(),
            recent_flips: Vec::new(),
            save_loaded: false,
            spoiler_protection: true,
            show_compass: true,
            show_beacon: true,
            show_objective_card: true,
            hide_completed: false,
            revealed_orders: HashSet::new(),
        }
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
        _render_context: &'a mut dyn hudhook::RenderContext,
    ) {
        log_msg("4. ImGui context initialized");
        ctx.set_ini_filename(None);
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
            // 0x2D = Insert, 0x75 = F6, 0x77 = F8, 0x74 = F5
            if is_down(0x2D) || is_down(0x75) || is_down(0x77) || is_down(0x74) {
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
            // VK_INSERT = 0x2D, VK_F6 = 0x75, VK_F8 = 0x77, VK_F5 = 0x74
            if wparam.0 == 0x2D || wparam.0 == 0x75 || wparam.0 == 0x77 || wparam.0 == 0x74 {
                self.toggle_visibility();
                return BeforeWndProc::Break;
            }
        }
        if self.visible.load(Ordering::SeqCst) {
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

        let mut tracked_obj: Option<TrackedObjective> = None;

        if let Some(ref pin_id) = self.pinned_quest_id {
            if let Some(q) = quests.iter().find(|q| &q.id == pin_id) {
                if crate::AUTO_TRACK_ENABLED.load(Ordering::Relaxed) {
                    if q.is_completed() {
                        self.pinned_quest_id = None;
                    } else if let Some(cur_pinned) = q.steps.get(self.pinned_step_idx) {
                        if cur_pinned.is_done {
                            self.pinned_step_idx = q.current_step.min(q.steps.len().saturating_sub(1));
                        }
                    }
                }
            }
        }

        if let Some(ref pin_id) = self.pinned_quest_id {
            if let Some(q) = quests.iter().find(|q| &q.id == pin_id) {
                let step_idx = self.pinned_step_idx.min(q.steps.len().saturating_sub(1));
                if let Some(step) = q.steps.get(step_idx) {
                    tracked_obj = Some(TrackedObjective {
                        quest_name: q.display_name().to_string(),
                        step_idx,
                        total_steps: q.steps.len(),
                        step_desc: step.description.clone(),
                        map_str: step.map.clone(),
                        pos: step.pos,
                        is_done: step.is_done,
                    });
                }
            }
        } else if crate::AUTO_TRACK_ENABLED.load(Ordering::Relaxed) {
            let auto_q = quests.iter().find(|q| !q.failed && !q.is_completed() && q.completed_steps_count > 0)
                .or_else(|| quests.iter().find(|q| !q.failed && !q.is_completed()));

            if let Some(q) = auto_q {
                let step_idx = q.current_step.min(q.steps.len().saturating_sub(1));
                if let Some(step) = q.steps.get(step_idx) {
                    tracked_obj = Some(TrackedObjective {
                        quest_name: q.display_name().to_string(),
                        step_idx,
                        total_steps: q.steps.len(),
                        step_desc: step.description.clone(),
                        map_str: step.map.clone(),
                        pos: step.pos,
                        is_done: step.is_done,
                    });
                }
            }
        }

        let display_size = ui.io().display_size;
        let screen_w = display_size[0];
        let screen_h = display_size[1];

        let player_opt = crate::memory::get_player_coords();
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

        // ====================================================================
        // 1. IN-GAME 3D TOP COMPASS HUD
        // ====================================================================
        if self.show_compass && self.save_loaded {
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

                draw_list
                    .add_line(
                        [bar_x + 10.0, cy + 2.0],
                        [bar_x + bar_w - 10.0, cy + 2.0],
                        [0.45, 0.50, 0.58, 0.45],
                    )
                    .build();

                draw_list
                    .add_line([cx, bar_y + 4.0], [cx, bar_y + 14.0], [1.0, 1.0, 1.0, 0.95])
                    .build();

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

                let half_fov = 1.05f32;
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
                        draw_list.add_line([tx, cy - 3.0], [tx, cy + 2.0], color).build();
                        draw_list.add_text([tx - 5.0, cy + 4.0], color, label);
                    }
                }

                if tracked_obj.is_some() && is_same_realm {
                    let diff = target_rel_angle;
                    let clamped_diff = diff.clamp(-half_fov, half_fov);
                    let marker_x = cx + (clamped_diff / half_fov) * (bar_w * 0.44);
                    let is_in_fov = diff.abs() <= half_fov;

                    let (marker_col, marker_label) = if is_in_fov {
                        ([1.0, 0.84, 0.0, 0.95], "v")
                    } else if diff > 0.0 {
                        ([1.0, 0.55, 0.10, 0.90], ">")
                    } else {
                        ([1.0, 0.55, 0.10, 0.90], "<")
                    };

                    draw_list.add_text([marker_x - 4.0, bar_y + 2.0], marker_col, marker_label);

                    let dist_lbl = if target_dist_3d < 1000.0 {
                        format!("{:.0}m", target_dist_3d)
                    } else {
                        format!("{:.1}k", target_dist_3d / 1000.0)
                    };
                    draw_list.add_text([marker_x - 10.0, cy + 6.0], marker_col, dist_lbl);
                }
            });
        }

        // ====================================================================
        // 2. 3D IN-WORLD OBJECTIVE BEACON
        // ====================================================================
        if self.show_beacon && self.save_loaded && tracked_obj.is_some() && is_same_realm && target_dist_3d >= 0.0 {
            let obj = tracked_obj.as_ref().unwrap();
            let target_block = crate::memory::map_str_to_block_id(&obj.map_str);
            let target_world = crate::memory::to_world_coords(obj.pos, target_block);

            if let Some(w2s) = crate::memory::get_world_to_screen_matrix() {
                if let Some([sx, sy]) = crate::memory::world_to_screen(&target_world, &w2s, screen_w, screen_h) {
                    let fg = ui.get_foreground_draw_list();
                    let beacon_col = [1.0, 0.84, 0.0, 0.85];

                    fg.add_line([sx, 0.0], [sx, sy], [1.0, 0.84, 0.0, 0.35]).thickness(1.5).build();
                    fg.add_circle([sx, sy], 6.0, beacon_col).filled(true).build();
                    fg.add_circle([sx, sy], 12.0, [1.0, 0.84, 0.0, 0.45]).thickness(1.5).build();

                    let tag = format!("{} ({:.0}m)", obj.quest_name, target_dist_3d);
                    fg.add_text([sx + 14.0, sy - 8.0], [1.0, 1.0, 1.0, 0.95], tag);
                } else {
                    let fg = ui.get_foreground_draw_list();
                    if target_dist_3d < 600.0 {
                        if target_rel_angle > 0.0 {
                            fg.add_text([screen_w - 110.0, screen_h * 0.5], [1.0, 0.84, 0.0, 0.95], format!("{:.0}m >", target_dist_3d));
                        } else {
                            fg.add_text([16.0, screen_h * 0.5], [1.0, 0.84, 0.0, 0.95], format!("< {:.0}m", target_dist_3d));
                        }
                    }
                }
            }
        }

        // ====================================================================
        // 3. PINNED OBJECTIVE HUD CARD (Always Visible During Gameplay)
        // ====================================================================
        if self.show_objective_card && tracked_obj.is_some() {
            let obj = tracked_obj.as_ref().unwrap();
            let is_menu_open = self.visible.load(Ordering::SeqCst);

            let _bg = ui.push_style_color(imgui::StyleColor::WindowBg, [0.07, 0.08, 0.10, 0.78]);
            let _border = ui.push_style_color(imgui::StyleColor::Border, [0.75, 0.60, 0.18, 0.65]);
            let _rounding = ui.push_style_var(imgui::StyleVar::WindowRounding(5.0));
            let _padding = ui.push_style_var(imgui::StyleVar::WindowPadding([10.0, 8.0]));

            let mut card_win = ui.window("##PinnedObjectiveHUDCard")
                .position([screen_w - 380.0, 20.0], imgui::Condition::FirstUseEver)
                .size([360.0, 0.0], imgui::Condition::FirstUseEver)
                .title_bar(false)
                .resizable(false)
                .movable(is_menu_open)
                .scroll_bar(false)
                .collapsible(false)
                .no_nav()
                .always_auto_resize(true);
            if !is_menu_open {
                card_win = card_win.no_inputs();
            }
            card_win.build(|| {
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
                        [1.0, 0.45, 0.25, 1.0],
                        format!("Fast Travel to Map: {}", obj.map_str),
                    );
                }

                ui.text_wrapped(&obj.step_desc);
                ui.text_disabled(format!(
                    "Map: {} | Coords: [{:.1}, {:.1}, {:.1}]",
                    obj.map_str, obj.pos[0], obj.pos[1], obj.pos[2]
                ));

                if is_menu_open && self.pinned_quest_id.is_some() {
                    if ui.small_button("Unpin Waypoint") {
                        self.pinned_quest_id = None;
                    }
                }
            });
        }

        // ====================================================================
        // 4. MAIN ELDEN RING SYSTEM QUEST OVERLAY (When F6 / Insert is Open)
        // ====================================================================
        if !self.visible.load(Ordering::SeqCst) {
            return;
        }

        // Precompute all chronological steps from the real 264-step database
        let mut chrono_steps: Vec<ChronoStepRef> = Vec::with_capacity(264);
        for (q_idx, q) in quests.iter().enumerate() {
            for (s_idx, s) in q.steps.iter().enumerate() {
                let is_active = !s.is_done && s_idx == q.current_step;
                let short = s.description.split(':').next().unwrap_or(&s.description).trim();
                let reg = infer_region(&s.map, &q.category, &s.description);
                let is_missable = !s.warning.is_empty() || !q.missable_warning.is_empty();
                chrono_steps.push(ChronoStepRef {
                    quest_idx: q_idx,
                    step_idx: s_idx,
                    order: s.chronological_order,
                    quest_id: q.id.clone(),
                    quest_name: q.display_name().to_string(),
                    short_title: short.to_string(),
                    full_desc: s.description.clone(),
                    map: s.map.clone(),
                    pos: s.pos,
                    region: reg.to_string(),
                    warning: if !s.warning.is_empty() { s.warning.clone() } else { q.missable_warning.clone() },
                    is_done: s.is_done,
                    is_active,
                    is_failed: s.is_step_failed || q.failed,
                    is_missable,
                    has_subtasks: q.has_subtasks,
                    routes: q.routes.clone(),
                });
            }
        }
        chrono_steps.sort_by_key(|e| e.order);

        // Precompute unique NPCs list
        let mut unique_npcs: Vec<String> = Vec::new();
        for s in &chrono_steps {
            if !unique_npcs.contains(&s.quest_name) {
                unique_npcs.push(s.quest_name.clone());
            }
        }

        // Check if Frenzied Flame is locked in
        let is_frenzied_locked = quests.iter().any(|q| {
            q.id == "quest_three_fingers" && (q.completed_steps_count > 0 || q.is_completed())
        });

        // Window Positioning: docked on the left screen with Elden Ring proportion
        let win_w = 520.0f32.min(screen_w * 0.45);
        let win_h = (screen_h - 100.0).clamp(620.0, 780.0);
        let win_x = 24.0f32;
        let win_y = 60.0f32;

        let _style_bg = ui.push_style_color(imgui::StyleColor::WindowBg, COL_BG);
        let _style_border = ui.push_style_color(imgui::StyleColor::Border, COL_GOLD_DIM);
        let _style_sep = ui.push_style_color(imgui::StyleColor::Separator, COL_SEP);
        let _style_rounding = ui.push_style_var(imgui::StyleVar::WindowRounding(0.0));
        let _style_padding = ui.push_style_var(imgui::StyleVar::WindowPadding([16.0, 14.0]));
        let _style_border_sz = ui.push_style_var(imgui::StyleVar::WindowBorderSize(1.0));

        ui.window("##EldenRingSystemQuestLog")
            .position([win_x, win_y], imgui::Condition::Always)
            .size([win_w, win_h], imgui::Condition::Always)
            .flags(
                imgui::WindowFlags::NO_TITLE_BAR
                | imgui::WindowFlags::NO_RESIZE
                | imgui::WindowFlags::NO_MOVE
                | imgui::WindowFlags::NO_COLLAPSE
                | imgui::WindowFlags::NO_SCROLLBAR
                | imgui::WindowFlags::NO_SCROLL_WITH_MOUSE,
            )
            .build(|| {
                // --- Top Header: Quests [Tarnished]        X / 264 Done ---
                ui.text_colored(COL_GOLD, "Quests");
                ui.same_line();
                ui.text_colored(COL_TEXT_DIM, "[Tarnished]");

                let done_count = chrono_steps.iter().filter(|s| s.is_done).count();
                let prog_str = format!("{} / {} Done", done_count, chrono_steps.len());
                let pw = ui.calc_text_size(&prog_str)[0];
                ui.set_cursor_pos([win_w - pw - 18.0, ui.cursor_pos()[1]]);
                ui.text_colored(COL_TEXT_DIM, &prog_str);

                let line_y = ui.cursor_screen_pos()[1] + 4.0;
                ui.get_window_draw_list()
                    .add_line([win_x + 14.0, line_y], [win_x + win_w - 14.0, line_y], COL_GOLD_DIM)
                    .thickness(1.2)
                    .build();
                ui.dummy([0.0, 8.0]);

                // --- 4-Tab Bar: All, Endings, NPCs, Settings ---
                for (idx, tab_name) in TABS.iter().enumerate() {
                    if idx > 0 {
                        ui.same_line_with_spacing(0.0, 18.0);
                    }
                    let p = ui.cursor_screen_pos();
                    let tsize = ui.calc_text_size(tab_name);
                    let is_sel = self.tab_idx == idx;

                    if ui.invisible_button(&format!("##tab_{}", tab_name), [tsize[0] + 8.0, tsize[1] + 6.0]) {
                        self.tab_idx = idx;
                        self.selected_ending = None;
                        self.selected_npc = None;
                        self.cursor = 0;
                        self.scroll_to_selected = true;
                    }
                    let is_hov = ui.is_item_hovered();
                    let col = if is_sel || is_hov { COL_GOLD } else { COL_TEXT_DIM };
                    ui.get_window_draw_list().add_text([p[0] + 4.0, p[1] + 2.0], col, tab_name);
                    if is_sel {
                        ui.get_window_draw_list()
                            .add_line([p[0], p[1] + tsize[1] + 5.0], [p[0] + tsize[0] + 8.0, p[1] + tsize[1] + 5.0], COL_GOLD)
                            .thickness(1.6)
                            .build();
                    }
                }

                let tab_line_y = ui.cursor_screen_pos()[1] + 2.0;
                ui.get_window_draw_list()
                    .add_line([win_x + 14.0, tab_line_y], [win_x + win_w - 14.0, tab_line_y], COL_SEP)
                    .thickness(1.0)
                    .build();
                ui.dummy([0.0, 6.0]);

                // --- Search Bar (on All, and NPCs overview) ---
                let show_search = self.tab_idx == 0 || (self.tab_idx == 2 && self.selected_npc.is_none());
                if show_search {
                    ui.set_next_item_width(win_w - 32.0);
                    let hint = if self.tab_idx == 0 { "Search quest, NPC, or region..." } else { "Search NPC name..." };
                    ui.input_text("##search", &mut self.search).hint(hint).build();
                    ui.dummy([0.0, 4.0]);
                }

                let needle = self.search.trim().to_lowercase();

                // Compute Visible Item Indices for the current tab / drill-down
                let mut visible_indices: Vec<usize> = Vec::new();
                if self.tab_idx == 0 {
                    for (i, s) in chrono_steps.iter().enumerate() {
                        if self.hide_completed && s.is_done {
                            continue;
                        }
                        if !needle.is_empty() {
                            let matches = s.quest_name.to_lowercase().contains(&needle)
                                || s.full_desc.to_lowercase().contains(&needle)
                                || s.region.to_lowercase().contains(&needle)
                                || s.warning.to_lowercase().contains(&needle);
                            if !matches {
                                continue;
                            }
                        }
                        visible_indices.push(i);
                    }
                } else if self.tab_idx == 1 {
                    if let Some(ref ending_name) = self.selected_ending {
                        let ending_info = ENDINGS_INFO.iter().find(|e| e.name == ending_name.as_str());
                        let route_key = ending_info.map(|e| e.route_key).unwrap_or("");
                        for (i, s) in chrono_steps.iter().enumerate() {
                            if route_matches_ending(route_key, s) {
                                if self.hide_completed && s.is_done {
                                    continue;
                                }
                                visible_indices.push(i);
                            }
                        }
                    }
                } else if self.tab_idx == 2 {
                    if let Some(ref npc_name) = self.selected_npc {
                        for (i, s) in chrono_steps.iter().enumerate() {
                            if s.quest_name == *npc_name {
                                if self.hide_completed && s.is_done {
                                    continue;
                                }
                                visible_indices.push(i);
                            }
                        }
                    } else {
                        // NPC overview list
                        for (i, npc) in unique_npcs.iter().enumerate() {
                            if needle.is_empty() || npc.to_lowercase().contains(&needle) {
                                visible_indices.push(i);
                            }
                        }
                    }
                }

                // Determine total navigable rows for keyboard navigation
                let total_rows = if self.tab_idx == 0 {
                    visible_indices.len()
                } else if self.tab_idx == 1 {
                    if self.selected_ending.is_some() { visible_indices.len() } else { ENDINGS_INFO.len() }
                } else if self.tab_idx == 2 {
                    if self.selected_npc.is_some() { visible_indices.len() } else { visible_indices.len() }
                } else {
                    7 // Settings rows count
                };

                // Clamp cursor
                if total_rows > 0 && self.cursor >= total_rows {
                    self.cursor = total_rows - 1;
                }

                // --- Keyboard Navigation Handler ---
                let is_typing = ui.io().want_text_input;
                if !is_typing {
                    if ui.is_key_pressed(imgui::Key::DownArrow) {
                        if total_rows > 0 {
                            self.cursor = (self.cursor + 1) % total_rows;
                            self.scroll_to_selected = true;
                        }
                    } else if ui.is_key_pressed(imgui::Key::UpArrow) {
                        if total_rows > 0 {
                            self.cursor = if self.cursor == 0 { total_rows - 1 } else { self.cursor - 1 };
                            self.scroll_to_selected = true;
                        }
                    }

                    if ui.is_key_pressed(imgui::Key::LeftArrow) {
                        if self.tab_idx == 3 {
                            // Toggle settings option
                            match self.cursor {
                                0 => self.spoiler_protection = !self.spoiler_protection,
                                1 => self.show_compass = !self.show_compass,
                                2 => self.show_beacon = !self.show_beacon,
                                3 => self.show_objective_card = !self.show_objective_card,
                                4 => self.hide_completed = !self.hide_completed,
                                5 => {
                                    let c = crate::AUTO_TRACK_ENABLED.load(Ordering::Relaxed);
                                    crate::AUTO_TRACK_ENABLED.store(!c, Ordering::Relaxed);
                                }
                                _ => {}
                            }
                        } else {
                            self.tab_idx = if self.tab_idx == 0 { 3 } else { self.tab_idx - 1 };
                            self.selected_ending = None;
                            self.selected_npc = None;
                            self.cursor = 0;
                            self.scroll_to_selected = true;
                        }
                    } else if ui.is_key_pressed(imgui::Key::RightArrow) {
                        if self.tab_idx == 3 {
                            // Toggle settings option
                            match self.cursor {
                                0 => self.spoiler_protection = !self.spoiler_protection,
                                1 => self.show_compass = !self.show_compass,
                                2 => self.show_beacon = !self.show_beacon,
                                3 => self.show_objective_card = !self.show_objective_card,
                                4 => self.hide_completed = !self.hide_completed,
                                5 => {
                                    let c = crate::AUTO_TRACK_ENABLED.load(Ordering::Relaxed);
                                    crate::AUTO_TRACK_ENABLED.store(!c, Ordering::Relaxed);
                                }
                                _ => {}
                            }
                        } else {
                            self.tab_idx = (self.tab_idx + 1) % 4;
                            self.selected_ending = None;
                            self.selected_npc = None;
                            self.cursor = 0;
                            self.scroll_to_selected = true;
                        }
                    }

                    if ui.is_key_pressed(imgui::Key::Enter) || ui.is_key_pressed(imgui::Key::KeypadEnter) {
                        if self.tab_idx == 0 {
                            if let Some(&step_idx) = visible_indices.get(self.cursor) {
                                let s = &chrono_steps[step_idx];
                                let is_pinned = self.pinned_quest_id.as_deref() == Some(&s.quest_id)
                                    && self.pinned_step_idx == s.step_idx;
                                if is_pinned {
                                    self.pinned_quest_id = None;
                                } else {
                                    self.pinned_quest_id = Some(s.quest_id.clone());
                                    self.pinned_step_idx = s.step_idx;
                                    self.revealed_orders.insert(s.order);
                                }
                            }
                        } else if self.tab_idx == 1 {
                            if self.selected_ending.is_none() {
                                if let Some(e) = ENDINGS_INFO.get(self.cursor) {
                                    self.selected_ending = Some(e.name.to_string());
                                    self.cursor = 0;
                                    self.scroll_to_selected = true;
                                }
                            } else {
                                if let Some(&step_idx) = visible_indices.get(self.cursor) {
                                    let s = &chrono_steps[step_idx];
                                    let is_pinned = self.pinned_quest_id.as_deref() == Some(&s.quest_id)
                                        && self.pinned_step_idx == s.step_idx;
                                    if is_pinned {
                                        self.pinned_quest_id = None;
                                    } else {
                                        self.pinned_quest_id = Some(s.quest_id.clone());
                                        self.pinned_step_idx = s.step_idx;
                                        self.revealed_orders.insert(s.order);
                                    }
                                }
                            }
                        } else if self.tab_idx == 2 {
                            if self.selected_npc.is_none() {
                                if let Some(&npc_idx) = visible_indices.get(self.cursor) {
                                    if let Some(npc) = unique_npcs.get(npc_idx) {
                                        self.selected_npc = Some(npc.clone());
                                        self.cursor = 0;
                                        self.scroll_to_selected = true;
                                    }
                                }
                            } else {
                                if let Some(&step_idx) = visible_indices.get(self.cursor) {
                                    let s = &chrono_steps[step_idx];
                                    let is_pinned = self.pinned_quest_id.as_deref() == Some(&s.quest_id)
                                        && self.pinned_step_idx == s.step_idx;
                                    if is_pinned {
                                        self.pinned_quest_id = None;
                                    } else {
                                        self.pinned_quest_id = Some(s.quest_id.clone());
                                        self.pinned_step_idx = s.step_idx;
                                        self.revealed_orders.insert(s.order);
                                    }
                                }
                            }
                        } else if self.tab_idx == 3 {
                            match self.cursor {
                                0 => self.spoiler_protection = !self.spoiler_protection,
                                1 => self.show_compass = !self.show_compass,
                                2 => self.show_beacon = !self.show_beacon,
                                3 => self.show_objective_card = !self.show_objective_card,
                                4 => self.hide_completed = !self.hide_completed,
                                5 => {
                                    let c = crate::AUTO_TRACK_ENABLED.load(Ordering::Relaxed);
                                    crate::AUTO_TRACK_ENABLED.store(!c, Ordering::Relaxed);
                                }
                                _ => {}
                            }
                        }
                    }

                    if ui.is_key_pressed(imgui::Key::Backspace) {
                        if self.tab_idx == 1 && self.selected_ending.is_some() {
                            self.selected_ending = None;
                            self.cursor = 0;
                            self.scroll_to_selected = true;
                        } else if self.tab_idx == 2 && self.selected_npc.is_some() {
                            self.selected_npc = None;
                            self.cursor = 0;
                            self.scroll_to_selected = true;
                        } else {
                            self.visible.store(false, Ordering::SeqCst);
                            crate::OVERLAY_VISIBLE.store(false, Ordering::SeqCst);
                        }
                    }

                    if ui.is_key_pressed(imgui::Key::Tab) {
                        self.tab_idx = (self.tab_idx + 1) % 4;
                        self.selected_ending = None;
                        self.selected_npc = None;
                        self.cursor = 0;
                        self.scroll_to_selected = true;
                    }

                    if ui.is_key_pressed(imgui::Key::Escape) {
                        self.visible.store(false, Ordering::SeqCst);
                        crate::OVERLAY_VISIBLE.store(false, Ordering::SeqCst);
                    }
                }

                // Reset hovered index before frame pass
                self.hovered_step_idx = None;

                // --- Main Scrollable List Area ---
                let info_h = 136.0f32;
                let footer_h = 34.0f32;
                let cur_y = ui.cursor_pos()[1];
                let list_h = (win_h - cur_y - info_h - footer_h - 10.0).max(160.0);

                ui.child_window("##main_content_list")
                    .size([0.0, list_h])
                    .build(|| {
                        let avail_w = ui.content_region_avail()[0];

                        // TAB 0: ALL 264 STEPS
                        if self.tab_idx == 0 {
                            for (vis_pos, &i) in visible_indices.iter().enumerate() {
                                let s = &chrono_steps[i];
                                let is_cur = vis_pos == self.cursor;
                                let is_pinned = self.pinned_quest_id.as_deref() == Some(&s.quest_id)
                                    && self.pinned_step_idx == s.step_idx;

                                // Optional Point of No Return Banner
                                if needle.is_empty() {
                                    if let Some(ponr) = get_ponr_banner_before(s.order) {
                                        let bp = ui.cursor_screen_pos();
                                        let bh = 24.0f32;
                                        let cdraw = ui.get_window_draw_list();
                                        cdraw.add_rect(bp, [bp[0] + avail_w, bp[1] + bh], COL_PONR_BG)
                                            .filled(true)
                                            .rounding(2.0)
                                            .build();
                                        cdraw.add_line(bp, [bp[0] + avail_w, bp[1]], COL_MISSABLE)
                                            .thickness(1.0)
                                            .build();
                                        cdraw.add_line([bp[0], bp[1] + bh], [bp[0] + avail_w, bp[1] + bh], COL_MISSABLE)
                                            .thickness(1.0)
                                            .build();
                                        let ts = ui.calc_text_size(ponr);
                                        cdraw.add_text([bp[0] + (avail_w - ts[0]) * 0.5, bp[1] + 5.0], COL_MISSABLE, ponr);
                                        ui.dummy([avail_w, bh + 4.0]);
                                    }
                                }

                                let row_h = 30.0f32;
                                let p = ui.cursor_screen_pos();
                                let q_size = 18.0f32;
                                let q_x = p[0] + avail_w - q_size - 6.0;
                                let q_y = p[1] + (row_h - q_size) * 0.5;

                                let row_id = format!("##row_all_{}_{}", s.quest_idx, s.step_idx);
                                if ui.invisible_button(&row_id, [avail_w - q_size - 10.0, row_h]) {
                                    self.cursor = vis_pos;
                                    self.hovered_step_idx = Some(i);
                                    if is_pinned {
                                        self.pinned_quest_id = None;
                                    } else {
                                        self.pinned_quest_id = Some(s.quest_id.clone());
                                        self.pinned_step_idx = s.step_idx;
                                        self.revealed_orders.insert(s.order);
                                    }
                                }
                                if ui.is_item_hovered() {
                                    self.hovered_step_idx = Some(i);
                                }

                                let cdraw = ui.get_window_draw_list();
                                if is_cur || is_pinned {
                                    cdraw.add_rect(p, [p[0] + avail_w, p[1] + row_h - 1.0], COL_ROW_ACTIVE)
                                        .filled(true)
                                        .rounding(2.0)
                                        .build();
                                    if is_cur {
                                        cdraw.add_rect(p, [p[0] + 3.0, p[1] + row_h - 1.0], COL_GOLD)
                                            .filled(true)
                                            .build();
                                    }
                                } else if ui.is_item_hovered() {
                                    cdraw.add_rect(p, [p[0] + avail_w, p[1] + row_h - 1.0], COL_ROW_HOVER)
                                        .filled(true)
                                        .rounding(2.0)
                                        .build();
                                }

                                cdraw.add_line([p[0], p[1] + row_h], [p[0] + avail_w, p[1] + row_h], COL_SEP)
                                    .thickness(1.0)
                                    .build();

                                // Status Icon: Padlock (Failed), Solid Gold (Done), Solid White (Active/Pinned), Hollow Circle (TODO)
                                let cx = p[0] + 17.0;
                                let cy = p[1] + row_h * 0.5;
                                if s.is_failed {
                                    draw_padlock(&cdraw, cx, cy, COL_MISSABLE);
                                } else if s.is_done {
                                    cdraw.add_circle([cx, cy], 4.8, COL_GOLD).filled(true).num_segments(16).build();
                                } else if is_pinned || s.is_active {
                                    cdraw.add_circle([cx, cy], 4.8, COL_WHITE).filled(true).num_segments(16).build();
                                } else {
                                    cdraw.add_circle([cx, cy], 4.8, COL_GOLD_DIM).thickness(1.3).num_segments(16).build();
                                }

                                // Text with spoiler masking
                                let is_masked = self.spoiler_protection
                                    && !s.is_done
                                    && !s.is_active
                                    && !is_pinned
                                    && !self.revealed_orders.contains(&s.order);

                                let row_label = if is_masked {
                                    format!("{:03}. {}  [Hidden]", s.order, s.quest_name)
                                } else {
                                    format!("{:03}. {}: {}", s.order, s.quest_name, s.short_title)
                                };

                                let display_text = if row_label.chars().count() > 38 {
                                    format!("{}...", row_label.chars().take(35).collect::<String>())
                                } else {
                                    row_label
                                };

                                let name_col = if s.is_failed {
                                    COL_MISSABLE
                                } else if s.is_done {
                                    COL_TEXT_DIM
                                } else if s.is_missable {
                                    COL_MISSABLE
                                } else if is_pinned || s.is_active {
                                    COL_WHITE
                                } else {
                                    COL_TEXT
                                };
                                cdraw.add_text([p[0] + 32.0, p[1] + 7.0], name_col, display_text);

                                // Region tag
                                let rw = ui.calc_text_size(&s.region)[0];
                                cdraw.add_text([q_x - rw - 8.0, p[1] + 7.0], COL_TEXT_DIM, &s.region);

                                // Help '?' circle
                                ui.set_cursor_screen_pos([q_x, q_y]);
                                let help_id = format!("##help_{}_{}", s.quest_idx, s.step_idx);
                                ui.invisible_button(&help_id, [q_size, q_size]);
                                if ui.is_item_hovered() {
                                    self.hovered_step_idx = Some(i);
                                }
                                let q_col = if ui.is_item_hovered() { COL_GOLD } else { COL_TEXT_DIM };
                                cdraw.add_circle([q_x + q_size * 0.5, q_y + q_size * 0.5], 7.5, q_col)
                                    .thickness(1.0)
                                    .num_segments(16)
                                    .build();
                                let q_ts = ui.calc_text_size("?");
                                cdraw.add_text([q_x + (q_size - q_ts[0]) * 0.5, q_y + (q_size - q_ts[1]) * 0.5], q_col, "?");

                                if self.scroll_to_selected && is_cur {
                                    ui.set_scroll_here_y_with_ratio(0.5);
                                }

                                ui.set_cursor_screen_pos([p[0], p[1] + row_h + 1.0]);
                                ui.dummy([0.0, 0.0]);
                            }
                        }

                        // TAB 1: ENDINGS (Overview or Drill-Down)
                        else if self.tab_idx == 1 {
                            if self.selected_ending.is_none() {
                                // Live Route Summary Banner
                                if is_frenzied_locked {
                                    ui.text_colored(COL_CONFLICT, "Active Route: Lord of Frenzied Flame (Overrides all other endings)");
                                } else {
                                    let mut ready_routes = Vec::new();
                                    let mut active_routes = Vec::new();
                                    for e in ENDINGS_INFO.iter() {
                                        let matching: Vec<&ChronoStepRef> = chrono_steps.iter().filter(|s| route_matches_ending(e.route_key, s)).collect();
                                        let done_e = matching.iter().filter(|s| s.is_done).count();
                                        if !matching.is_empty() && done_e == matching.len() {
                                            ready_routes.push(e.name);
                                        } else if done_e > 0 {
                                            active_routes.push(e.name);
                                        }
                                    }
                                    if !ready_routes.is_empty() {
                                        ui.text_colored(COL_GOLD_BRIGHT, format!("Ready Endings: {}", ready_routes.join(", ")));
                                    } else if !active_routes.is_empty() {
                                        ui.text_colored(COL_GOLD, format!("Tracking: {}", active_routes.join(", ")));
                                    } else {
                                        ui.text_colored(COL_TEXT_DIM, "Tracking: Age of Fracture (Default)");
                                    }
                                }
                                ui.separator();

                                for (e_idx, ending) in ENDINGS_INFO.iter().enumerate() {
                                    let p = ui.cursor_screen_pos();
                                    let row_h = 46.0f32;
                                    let is_cur = e_idx == self.cursor;

                                    let matching: Vec<&ChronoStepRef> = chrono_steps.iter().filter(|s| route_matches_ending(ending.route_key, s)).collect();
                                    let done_e = matching.iter().filter(|s| s.is_done).count();
                                    let total_e = matching.len();
                                    let any_failed = matching.iter().any(|s| s.is_failed);
                                    let all_done = total_e > 0 && done_e == total_e;
                                    let in_prog = done_e > 0 && !all_done;

                                    let (status_code, status_label, badge_col) = if ending.route_key == "frenzied_flame" && is_frenzied_locked {
                                        ("LOCKED_IN", "Locked In (Overrides Others)", COL_CONFLICT)
                                    } else if any_failed {
                                        ("FAILED", "Locked Out", COL_MISSABLE)
                                    } else if all_done {
                                        ("READY", "Ready", COL_GOLD_BRIGHT)
                                    } else if in_prog {
                                        ("IN_PROGRESS", "In Progress", COL_GOLD)
                                    } else {
                                        ("NOT_STARTED", "Not Started", COL_TEXT_DIM)
                                    };

                                    let btn_id = format!("##end_btn_{}", ending.route_key);
                                    if ui.invisible_button(&btn_id, [avail_w, row_h]) {
                                        self.cursor = 0;
                                        self.selected_ending = Some(ending.name.to_string());
                                        self.scroll_to_selected = true;
                                    }
                                    let is_hov = ui.is_item_hovered();

                                    let cdraw = ui.get_window_draw_list();
                                    if is_cur {
                                        cdraw.add_rect(p, [p[0] + avail_w, p[1] + row_h - 1.0], COL_ROW_ACTIVE)
                                            .filled(true)
                                            .rounding(2.0)
                                            .build();
                                        cdraw.add_rect(p, [p[0] + 3.0, p[1] + row_h - 1.0], COL_GOLD)
                                            .filled(true)
                                            .build();
                                    } else if is_hov {
                                        cdraw.add_rect(p, [p[0] + avail_w, p[1] + row_h - 1.0], COL_ROW_HOVER)
                                            .filled(true)
                                            .rounding(2.0)
                                            .build();
                                    }

                                    cdraw.add_line([p[0], p[1] + row_h], [p[0] + avail_w, p[1] + row_h], COL_SEP)
                                        .thickness(1.0)
                                        .build();

                                    let cx = p[0] + 17.0;
                                    let cy = p[1] + 15.0;
                                    if status_code == "FAILED" {
                                        draw_padlock(&cdraw, cx, cy, COL_MISSABLE);
                                    } else if status_code == "READY" {
                                        cdraw.add_circle([cx, cy], 4.8, COL_GOLD_BRIGHT).filled(true).num_segments(16).build();
                                    } else if status_code == "LOCKED_IN" {
                                        draw_diamond(&cdraw, cx, cy, 5.5, COL_CONFLICT);
                                    } else if status_code == "IN_PROGRESS" {
                                        cdraw.add_circle([cx, cy], 4.8, COL_WHITE).filled(true).num_segments(16).build();
                                    } else {
                                        cdraw.add_circle([cx, cy], 4.8, COL_GOLD_DIM).thickness(1.3).num_segments(16).build();
                                    }

                                    let title_col = if status_code == "FAILED" { COL_TEXT_DIM } else { COL_GOLD_BRIGHT };
                                    cdraw.add_text([p[0] + 32.0, p[1] + 6.0], title_col, ending.name);
                                    cdraw.add_text([p[0] + 32.0, p[1] + 25.0], COL_TEXT_DIM, ending.desc);

                                    let badge = format!("{} ({}/{})", status_label, done_e, total_e);
                                    let bw = ui.calc_text_size(&badge)[0];
                                    cdraw.add_text([p[0] + avail_w - bw - 10.0, p[1] + 6.0], badge_col, badge);

                                    if self.scroll_to_selected && is_cur {
                                        ui.set_scroll_here_y_with_ratio(0.5);
                                    }

                                    ui.set_cursor_screen_pos([p[0], p[1] + row_h + 1.0]);
                                    ui.dummy([0.0, 0.0]);
                                }
                            } else {
                                // Drill-down mode for selected ending
                                if ui.button("< Back (Backspace)") {
                                    self.selected_ending = None;
                                    self.cursor = 0;
                                    self.scroll_to_selected = true;
                                }
                                ui.same_line();
                                ui.text_colored(COL_GOLD_BRIGHT, format!("  {}", self.selected_ending.as_deref().unwrap_or("")));
                                ui.separator();

                                for (vis_pos, &i) in visible_indices.iter().enumerate() {
                                    let s = &chrono_steps[i];
                                    let is_cur = vis_pos == self.cursor;
                                    let is_pinned = self.pinned_quest_id.as_deref() == Some(&s.quest_id)
                                        && self.pinned_step_idx == s.step_idx;

                                    let row_h = 30.0f32;
                                    let p = ui.cursor_screen_pos();
                                    let q_size = 18.0f32;
                                    let q_x = p[0] + avail_w - q_size - 6.0;
                                    let q_y = p[1] + (row_h - q_size) * 0.5;

                                    let row_id = format!("##row_end_step_{}_{}", s.quest_idx, s.step_idx);
                                    if ui.invisible_button(&row_id, [avail_w - q_size - 10.0, row_h]) {
                                        self.cursor = vis_pos;
                                        self.hovered_step_idx = Some(i);
                                        if is_pinned {
                                            self.pinned_quest_id = None;
                                        } else {
                                            self.pinned_quest_id = Some(s.quest_id.clone());
                                            self.pinned_step_idx = s.step_idx;
                                            self.revealed_orders.insert(s.order);
                                        }
                                    }
                                    if ui.is_item_hovered() {
                                        self.hovered_step_idx = Some(i);
                                    }

                                    let cdraw = ui.get_window_draw_list();
                                    if is_cur || is_pinned {
                                        cdraw.add_rect(p, [p[0] + avail_w, p[1] + row_h - 1.0], COL_ROW_ACTIVE).filled(true).rounding(2.0).build();
                                        if is_cur {
                                            cdraw.add_rect(p, [p[0] + 3.0, p[1] + row_h - 1.0], COL_GOLD).filled(true).build();
                                        }
                                    } else if ui.is_item_hovered() {
                                        cdraw.add_rect(p, [p[0] + avail_w, p[1] + row_h - 1.0], COL_ROW_HOVER).filled(true).rounding(2.0).build();
                                    }

                                    cdraw.add_line([p[0], p[1] + row_h], [p[0] + avail_w, p[1] + row_h], COL_SEP).thickness(1.0).build();

                                    let cx = p[0] + 17.0;
                                    let cy = p[1] + row_h * 0.5;
                                    if s.is_failed {
                                        draw_padlock(&cdraw, cx, cy, COL_MISSABLE);
                                    } else if s.is_done {
                                        cdraw.add_circle([cx, cy], 4.8, COL_GOLD).filled(true).num_segments(16).build();
                                    } else if is_pinned || s.is_active {
                                        cdraw.add_circle([cx, cy], 4.8, COL_WHITE).filled(true).num_segments(16).build();
                                    } else {
                                        cdraw.add_circle([cx, cy], 4.8, COL_GOLD_DIM).thickness(1.3).num_segments(16).build();
                                    }

                                    let label = format!("{:03}. {}: {}", s.order, s.quest_name, s.short_title);
                                    let display_label = if label.chars().count() > 38 {
                                        format!("{}...", label.chars().take(35).collect::<String>())
                                    } else {
                                        label
                                    };
                                    let tcol = if s.is_failed { COL_MISSABLE } else if s.is_done { COL_TEXT_DIM } else { COL_TEXT };
                                    cdraw.add_text([p[0] + 32.0, p[1] + 7.0], tcol, display_label);

                                    let rw = ui.calc_text_size(&s.region)[0];
                                    cdraw.add_text([q_x - rw - 8.0, p[1] + 7.0], COL_TEXT_DIM, &s.region);

                                    ui.set_cursor_screen_pos([q_x, q_y]);
                                    let help_id = format!("##help_end_{}_{}", s.quest_idx, s.step_idx);
                                    ui.invisible_button(&help_id, [q_size, q_size]);
                                    if ui.is_item_hovered() {
                                        self.hovered_step_idx = Some(i);
                                    }
                                    let q_col = if ui.is_item_hovered() { COL_GOLD } else { COL_TEXT_DIM };
                                    cdraw.add_circle([q_x + q_size * 0.5, q_y + q_size * 0.5], 7.5, q_col).thickness(1.0).num_segments(16).build();
                                    let q_ts = ui.calc_text_size("?");
                                    cdraw.add_text([q_x + (q_size - q_ts[0]) * 0.5, q_y + (q_size - q_ts[1]) * 0.5], q_col, "?");

                                    if self.scroll_to_selected && is_cur {
                                        ui.set_scroll_here_y_with_ratio(0.5);
                                    }

                                    ui.set_cursor_screen_pos([p[0], p[1] + row_h + 1.0]);
                                    ui.dummy([0.0, 0.0]);
                                }
                            }
                        }

                        // TAB 2: NPCS (Overview or Movement Timeline Drill-Down)
                        else if self.tab_idx == 2 {
                            if self.selected_npc.is_none() {
                                for (vis_pos, &npc_idx) in visible_indices.iter().enumerate() {
                                    let npc = &unique_npcs[npc_idx];
                                    let matching: Vec<&ChronoStepRef> = chrono_steps.iter().filter(|s| s.quest_name == *npc).collect();
                                    let done_n = matching.iter().filter(|s| s.is_done).count();
                                    let total_n = matching.len();
                                    let any_failed = matching.iter().any(|s| s.is_failed);
                                    let all_done = total_n > 0 && done_n == total_n;
                                    let is_cur = vis_pos == self.cursor;

                                    let p = ui.cursor_screen_pos();
                                    let row_h = 30.0f32;

                                    let btn_id = format!("##npc_row_{}", npc_idx);
                                    if ui.invisible_button(&btn_id, [avail_w, row_h]) {
                                        self.cursor = 0;
                                        self.selected_npc = Some(npc.clone());
                                        self.scroll_to_selected = true;
                                    }
                                    let is_hov = ui.is_item_hovered();

                                    let cdraw = ui.get_window_draw_list();
                                    if is_cur {
                                        cdraw.add_rect(p, [p[0] + avail_w, p[1] + row_h - 1.0], COL_ROW_ACTIVE).filled(true).rounding(2.0).build();
                                        cdraw.add_rect(p, [p[0] + 3.0, p[1] + row_h - 1.0], COL_GOLD).filled(true).build();
                                    } else if is_hov {
                                        cdraw.add_rect(p, [p[0] + avail_w, p[1] + row_h - 1.0], COL_ROW_HOVER).filled(true).rounding(2.0).build();
                                    }

                                    cdraw.add_line([p[0], p[1] + row_h], [p[0] + avail_w, p[1] + row_h], COL_SEP).thickness(1.0).build();

                                    let cx = p[0] + 17.0;
                                    let cy = p[1] + row_h * 0.5;
                                    if any_failed {
                                        draw_padlock(&cdraw, cx, cy, COL_MISSABLE);
                                    } else if all_done {
                                        cdraw.add_circle([cx, cy], 4.8, COL_GOLD).filled(true).num_segments(16).build();
                                    } else {
                                        cdraw.add_circle([cx, cy], 4.8, COL_GOLD_DIM).thickness(1.3).num_segments(16).build();
                                    }

                                    let tcol = if any_failed { COL_MISSABLE } else if all_done { COL_TEXT_DIM } else { COL_TEXT };
                                    cdraw.add_text([p[0] + 32.0, p[1] + 7.0], tcol, npc);

                                    let prog_str = format!("{} / {}", done_n, total_n);
                                    let pw = ui.calc_text_size(&prog_str)[0];
                                    cdraw.add_text([p[0] + avail_w - pw - 12.0, p[1] + 7.0], COL_TEXT_DIM, prog_str);

                                    if self.scroll_to_selected && is_cur {
                                        ui.set_scroll_here_y_with_ratio(0.5);
                                    }

                                    ui.set_cursor_screen_pos([p[0], p[1] + row_h + 1.0]);
                                    ui.dummy([0.0, 0.0]);
                                }
                            } else {
                                // Drill-down mode with NPC movement timeline
                                if ui.button("< Back (Backspace)") {
                                    self.selected_npc = None;
                                    self.cursor = 0;
                                    self.scroll_to_selected = true;
                                }
                                ui.same_line();
                                let npc_name = self.selected_npc.clone().unwrap_or_default();
                                ui.text_colored(COL_GOLD, format!("  {}", npc_name));

                                if let Some(tl) = get_npc_timeline(&npc_name) {
                                    ui.dummy([0.0, 2.0]);
                                    ui.text_colored(COL_TEXT_DIM, "Movement Timeline:");
                                    let path_str = tl.iter().map(|(loc, trig)| format!("{} ({})", loc, trig)).collect::<Vec<_>>().join("  ->  ");
                                    ui.text_colored(COL_GOLD, path_str);
                                }
                                ui.separator();

                                for (vis_pos, &i) in visible_indices.iter().enumerate() {
                                    let s = &chrono_steps[i];
                                    let is_cur = vis_pos == self.cursor;
                                    let is_pinned = self.pinned_quest_id.as_deref() == Some(&s.quest_id)
                                        && self.pinned_step_idx == s.step_idx;

                                    let row_h = 30.0f32;
                                    let p = ui.cursor_screen_pos();
                                    let q_size = 18.0f32;
                                    let q_x = p[0] + avail_w - q_size - 6.0;
                                    let q_y = p[1] + (row_h - q_size) * 0.5;

                                    let row_id = format!("##row_npc_step_{}_{}", s.quest_idx, s.step_idx);
                                    if ui.invisible_button(&row_id, [avail_w - q_size - 10.0, row_h]) {
                                        self.cursor = vis_pos;
                                        self.hovered_step_idx = Some(i);
                                        if is_pinned {
                                            self.pinned_quest_id = None;
                                        } else {
                                            self.pinned_quest_id = Some(s.quest_id.clone());
                                            self.pinned_step_idx = s.step_idx;
                                            self.revealed_orders.insert(s.order);
                                        }
                                    }
                                    if ui.is_item_hovered() {
                                        self.hovered_step_idx = Some(i);
                                    }

                                    let cdraw = ui.get_window_draw_list();
                                    if is_cur || is_pinned {
                                        cdraw.add_rect(p, [p[0] + avail_w, p[1] + row_h - 1.0], COL_ROW_ACTIVE).filled(true).rounding(2.0).build();
                                        if is_cur {
                                            cdraw.add_rect(p, [p[0] + 3.0, p[1] + row_h - 1.0], COL_GOLD).filled(true).build();
                                        }
                                    } else if ui.is_item_hovered() {
                                        cdraw.add_rect(p, [p[0] + avail_w, p[1] + row_h - 1.0], COL_ROW_HOVER).filled(true).rounding(2.0).build();
                                    }

                                    cdraw.add_line([p[0], p[1] + row_h], [p[0] + avail_w, p[1] + row_h], COL_SEP).thickness(1.0).build();

                                    let cx = p[0] + 17.0;
                                    let cy = p[1] + row_h * 0.5;
                                    if s.is_failed {
                                        draw_padlock(&cdraw, cx, cy, COL_MISSABLE);
                                    } else if s.is_done {
                                        cdraw.add_circle([cx, cy], 4.8, COL_GOLD).filled(true).num_segments(16).build();
                                    } else if is_pinned || s.is_active {
                                        cdraw.add_circle([cx, cy], 4.8, COL_WHITE).filled(true).num_segments(16).build();
                                    } else {
                                        cdraw.add_circle([cx, cy], 4.8, COL_GOLD_DIM).thickness(1.3).num_segments(16).build();
                                    }

                                    let label = format!("{:03}. {}", s.order, s.short_title);
                                    let display_label = if label.chars().count() > 38 {
                                        format!("{}...", label.chars().take(35).collect::<String>())
                                    } else {
                                        label
                                    };
                                    let tcol = if s.is_failed { COL_MISSABLE } else if s.is_done { COL_TEXT_DIM } else { COL_TEXT };
                                    cdraw.add_text([p[0] + 32.0, p[1] + 7.0], tcol, display_label);

                                    let rw = ui.calc_text_size(&s.region)[0];
                                    cdraw.add_text([q_x - rw - 8.0, p[1] + 7.0], COL_TEXT_DIM, &s.region);

                                    ui.set_cursor_screen_pos([q_x, q_y]);
                                    let help_id = format!("##help_npc_{}_{}", s.quest_idx, s.step_idx);
                                    ui.invisible_button(&help_id, [q_size, q_size]);
                                    if ui.is_item_hovered() {
                                        self.hovered_step_idx = Some(i);
                                    }
                                    let q_col = if ui.is_item_hovered() { COL_GOLD } else { COL_TEXT_DIM };
                                    cdraw.add_circle([q_x + q_size * 0.5, q_y + q_size * 0.5], 7.5, q_col).thickness(1.0).num_segments(16).build();
                                    let q_ts = ui.calc_text_size("?");
                                    cdraw.add_text([q_x + (q_size - q_ts[0]) * 0.5, q_y + (q_size - q_ts[1]) * 0.5], q_col, "?");

                                    if self.scroll_to_selected && is_cur {
                                        ui.set_scroll_here_y_with_ratio(0.5);
                                    }

                                    ui.set_cursor_screen_pos([p[0], p[1] + row_h + 1.0]);
                                    ui.dummy([0.0, 0.0]);
                                }
                            }
                        }

                        // TAB 3: SETTINGS & TOGGLES
                        else if self.tab_idx == 3 {
                            let settings_rows: [(&str, String); 7] = [
                                ("Spoiler-Free Mode", format!("<  {}  >", if self.spoiler_protection { "On" } else { "Off" })),
                                ("Top Compass HUD", format!("<  {}  >", if self.show_compass { "On" } else { "Off" })),
                                ("3D In-World Beacon", format!("<  {}  >", if self.show_beacon { "On" } else { "Off" })),
                                ("HUD Objective Card", format!("<  {}  >", if self.show_objective_card { "On" } else { "Off" })),
                                ("Hide Completed Steps", format!("<  {}  >", if self.hide_completed { "On" } else { "Off" })),
                                ("Auto-Track Closest / Active", format!("<  {}  >", if crate::AUTO_TRACK_ENABLED.load(Ordering::Relaxed) { "On" } else { "Off" })),
                                ("Open / Close Hotkeys", "[ F6 / Insert / F8 / F5 ]".to_string()),
                            ];

                            for (s_idx, (label, val_str)) in settings_rows.iter().enumerate() {
                                let p = ui.cursor_screen_pos();
                                let row_h = 30.0f32;
                                let is_cur = s_idx == self.cursor;

                                let btn_id = format!("##set_{}", s_idx);
                                if ui.invisible_button(&btn_id, [avail_w, row_h]) {
                                    self.cursor = s_idx;
                                    match s_idx {
                                        0 => self.spoiler_protection = !self.spoiler_protection,
                                        1 => self.show_compass = !self.show_compass,
                                        2 => self.show_beacon = !self.show_beacon,
                                        3 => self.show_objective_card = !self.show_objective_card,
                                        4 => self.hide_completed = !self.hide_completed,
                                        5 => {
                                            let c = crate::AUTO_TRACK_ENABLED.load(Ordering::Relaxed);
                                            crate::AUTO_TRACK_ENABLED.store(!c, Ordering::Relaxed);
                                        }
                                        _ => {}
                                    }
                                }
                                let is_hov = ui.is_item_hovered();

                                let cdraw = ui.get_window_draw_list();
                                if is_cur {
                                    cdraw.add_rect(p, [p[0] + avail_w, p[1] + row_h - 1.0], COL_ROW_ACTIVE).filled(true).rounding(2.0).build();
                                    cdraw.add_rect(p, [p[0] + 3.0, p[1] + row_h - 1.0], COL_GOLD).filled(true).build();
                                } else if is_hov {
                                    cdraw.add_rect(p, [p[0] + avail_w, p[1] + row_h - 1.0], COL_ROW_HOVER).filled(true).rounding(2.0).build();
                                }

                                cdraw.add_line([p[0], p[1] + row_h], [p[0] + avail_w, p[1] + row_h], COL_SEP).thickness(1.0).build();

                                cdraw.add_text([p[0] + 16.0, p[1] + 7.0], COL_TEXT, *label);

                                let vw = ui.calc_text_size(val_str)[0];
                                cdraw.add_text([p[0] + avail_w - vw - 14.0, p[1] + 7.0], COL_GOLD, val_str);

                                if self.scroll_to_selected && is_cur {
                                    ui.set_scroll_here_y_with_ratio(0.5);
                                }

                                ui.set_cursor_screen_pos([p[0], p[1] + row_h + 1.0]);
                                ui.dummy([0.0, 0.0]);
                            }
                        }

                        self.scroll_to_selected = false;
                    });

                // --- Expanded Scrollable Info Box (bottom panel) ---
                let info_top = win_y + win_h - footer_h - info_h - 4.0;
                ui.get_window_draw_list()
                    .add_line([win_x + 14.0, info_top], [win_x + win_w - 14.0, info_top], COL_GOLD_DIM)
                    .thickness(1.2)
                    .build();

                ui.set_cursor_screen_pos([win_x + 16.0, info_top + 6.0]);
                ui.child_window("##info_scroll")
                    .size([win_w - 32.0, info_h - 10.0])
                    .build(|| {
                        // Find preview item
                        let preview_idx = if let Some(hov_idx) = self.hovered_step_idx {
                            Some(hov_idx)
                        } else if self.tab_idx == 0 || (self.tab_idx == 1 && self.selected_ending.is_some()) || (self.tab_idx == 2 && self.selected_npc.is_some()) {
                            visible_indices.get(self.cursor).copied()
                        } else {
                            None
                        };

                        if let Some(idx) = preview_idx {
                            if let Some(s) = chrono_steps.get(idx) {
                                ui.text_colored(COL_GOLD, format!("{}  —  {}", s.quest_name, s.region));

                                let is_masked = self.spoiler_protection
                                    && !s.is_done
                                    && !s.is_active
                                    && self.pinned_quest_id.as_deref() != Some(&s.quest_id)
                                    && !self.revealed_orders.contains(&s.order);

                                if is_masked {
                                    ui.dummy([0.0, 4.0]);
                                    if ui.button("Reveal Spoiler Details (or Press Enter)") {
                                        self.revealed_orders.insert(s.order);
                                    }
                                } else {
                                    ui.text_wrapped(&s.full_desc);
                                    if !s.warning.is_empty() {
                                        ui.dummy([0.0, 2.0]);
                                        ui.text_colored(COL_MISSABLE, format!("* Failure / Missable: {}", s.warning));
                                    }

                                    let dist_str = if target_dist_3d >= 0.0 && self.pinned_quest_id.as_deref() == Some(&s.quest_id) {
                                        format!(" | Dist: {:.1}m {}", target_dist_3d, dir_arrow)
                                    } else {
                                        String::new()
                                    };

                                    ui.text_colored(
                                        COL_GOLD_DIM,
                                        format!("Map: {}  |  Coords: [{:.1}, {:.1}, {:.1}]{}", s.map, s.pos[0], s.pos[1], s.pos[2], dist_str)
                                    );
                                }
                            }
                        } else if self.tab_idx == 1 && self.selected_ending.is_none() {
                            if let Some(e) = ENDINGS_INFO.get(self.cursor) {
                                ui.text_colored(COL_GOLD_BRIGHT, format!("Ending: {}", e.name));
                                ui.text_wrapped(e.desc);
                                ui.text_colored(COL_TEXT_DIM, "Press [ENTER] to view chronological steps for this ending.");
                            }
                        } else if self.tab_idx == 2 && self.selected_npc.is_none() {
                            if let Some(&npc_idx) = visible_indices.get(self.cursor) {
                                if let Some(npc) = unique_npcs.get(npc_idx) {
                                    ui.text_colored(COL_GOLD, format!("NPC: {}", npc));
                                    ui.text_wrapped("Press [ENTER] to drill down into this NPC's full questline & movement timeline.");
                                }
                            }
                        } else if self.tab_idx == 3 {
                            ui.text_colored(COL_GOLD, "Settings & Preferences");
                            ui.text_wrapped("Use [Arrow Up/Down] to navigate settings, and [Arrow Left/Right] or [ENTER] to toggle.");
                        }
                    });

                // --- Bottom Keybind Footer ---
                let foot_y = win_y + win_h - footer_h;
                ui.get_window_draw_list()
                    .add_line([win_x + 14.0, foot_y], [win_x + win_w - 14.0, foot_y], COL_GOLD_DIM)
                    .thickness(1.0)
                    .build();

                let footer_text = "Arrows: Navigate | Enter: Select/Pin | Backspace: Back | Tab: Switch Tab | Insert/F6: Close";
                ui.set_cursor_screen_pos([win_x + 16.0, foot_y + 9.0]);
                ui.text_colored(COL_TEXT_DIM, footer_text);
            });
    }
}
