use serde::Deserialize;
use std::path::Path;
use std::sync::atomic::{AtomicU64, Ordering};
use std::time::SystemTime;

static LAST_LOADED_MODIFIED: AtomicU64 = AtomicU64::new(0);

fn deserialize_null_as_default<'de, D, T>(deserializer: D) -> Result<T, D::Error>
where
    D: serde::Deserializer<'de>,
    T: Default + Deserialize<'de>,
{
    let opt = Option::deserialize(deserializer)?;
    Ok(opt.unwrap_or_default())
}

#[derive(Debug, Clone, Deserialize)]
pub struct QuestLocation {
    pub map: String,
    pub pos: [f32; 3],
    #[serde(default)]
    pub entity_id: u32,
}

#[derive(Debug, Clone, Deserialize)]
pub struct QuestStep {
    #[serde(default)]
    pub step_index: usize,
    #[serde(default)]
    pub script: String,
    #[serde(default)]
    pub talk_id: u32,
    pub description: String,
    pub map: String,
    pub pos: [f32; 3],
    #[serde(default)]
    pub entity_id: u32,
    #[serde(default)]
    pub all_locations: Vec<QuestLocation>,
    #[serde(default)]
    pub complete_flag: u32,
    #[serde(default)]
    pub set_flags: Vec<u32>,
    #[serde(default)]
    pub complete_any: Vec<u32>,
    #[serde(default)]
    pub unlock_flags: Vec<u32>,
    #[serde(default)]
    pub spawn_conditions: Vec<u32>,
    #[serde(default)]
    pub fail_flags: Vec<u32>,
    #[serde(default)]
    pub fail_any: Vec<u32>,
    #[serde(default, deserialize_with = "deserialize_null_as_default")]
    pub warning: String,
    #[serde(default)]
    pub step_type: String,
    #[serde(default)]
    pub is_subtask: bool,
    #[serde(default)]
    pub chronological_order: u32,

    #[serde(skip)]
    pub is_done: bool,
    #[serde(skip)]
    pub is_step_failed: bool,
    #[serde(skip)]
    pub matched_flag: u32,
}

impl QuestStep {
    pub fn is_completed<F>(&self, mut is_flag_set: F) -> bool
    where
        F: FnMut(u32) -> bool,
    {
        (self.complete_flag != 0 && is_flag_set(self.complete_flag))
            || self.complete_any.iter().any(|&f| f != 0 && is_flag_set(f))
            || self.set_flags.iter().any(|&f| f != 0 && is_flag_set(f))
    }

    pub fn is_failed<F>(&self, mut is_flag_set: F) -> bool
    where
        F: FnMut(u32) -> bool,
    {
        self.fail_any.iter().any(|&f| f != 0 && is_flag_set(f))
            || self.fail_flags.iter().any(|&f| f != 0 && is_flag_set(f))
    }
}

#[derive(Debug, Clone, Deserialize)]
pub struct Quest {
    pub id: String,
    #[serde(default)]
    pub npc_prefix: String,
    pub name: String,
    #[serde(default = "default_category")]
    pub category: String,
    #[serde(default)]
    pub linear_order: u32,
    #[serde(default)]
    pub chapter: String,
    #[serde(default, deserialize_with = "deserialize_null_as_default")]
    pub connected_quests: Vec<String>,
    #[serde(default, deserialize_with = "deserialize_null_as_default")]
    pub missable_warning: String,
    #[serde(default, deserialize_with = "deserialize_null_as_default")]
    pub key_rewards: Vec<String>,
    #[serde(default)]
    pub routes: Vec<String>,
    #[serde(default)]
    pub has_subtasks: bool,
    #[serde(default)]
    pub is_folder: bool,
    pub steps: Vec<QuestStep>,
    #[serde(skip)]
    pub current_step: usize,
    #[serde(skip)]
    pub completed_steps_count: usize,
    #[serde(skip)]
    pub failed: bool,
}

fn default_category() -> String {
    "Base Game NPCs".to_string()
}

impl Quest {
    pub fn display_name(&self) -> &str {
        &self.name
    }

    pub fn is_completed(&self) -> bool {
        !self.steps.is_empty() && self.completed_steps_count >= self.steps.len()
    }

    pub fn refresh_progress<F>(&mut self, mut is_flag_set: F)
    where
        F: FnMut(u32) -> bool,
    {
        for step in self.steps.iter_mut() {
            let mut matched = 0;
            if step.complete_flag != 0 && is_flag_set(step.complete_flag) {
                matched = step.complete_flag;
            } else if let Some(&f) = step.complete_any.iter().find(|&&f| f != 0 && is_flag_set(f)) {
                matched = f;
            }

            step.is_done = matched != 0;
            step.matched_flag = matched;

            step.is_step_failed = step.fail_any.iter().any(|&f| f != 0 && is_flag_set(f))
                || step.fail_flags.iter().any(|&f| f != 0 && is_flag_set(f));
        }

        // Monotonic progression resolution for linear questlines:
        // If the player reached or completed a later step in a questline, all previous steps
        // were either completed or naturally advanced/bypassed by world progression.
        let mut highest_done = None;
        for (i, step) in self.steps.iter().enumerate() {
            if step.is_done {
                highest_done = Some(i);
            }
        }

        if let Some(h) = highest_done {
            for (i, step) in self.steps.iter_mut().enumerate() {
                if i < h {
                    step.is_done = true;
                    // An earlier step cannot be considered failed if the quest successfully progressed past it
                    step.is_step_failed = false;
                }
            }
        }

        let total_steps = self.steps.len();
        let completed_count = self.steps.iter().filter(|s| s.is_done).count();
        self.completed_steps_count = completed_count;

        let next_step = self.steps.iter().position(|s| !s.is_done).unwrap_or(total_steps);
        self.current_step = next_step;

        // Only mark quest as failed if an uncompleted step has failed
        self.failed = self.steps.iter().any(|s| !s.is_done && s.is_step_failed);
    }

    pub fn update_progress<F>(&mut self, is_flag_set: F)
    where
        F: FnMut(u32) -> bool,
    {
        self.refresh_progress(is_flag_set);
    }
}

fn get_best_quests_file(dll_dir: &Path) -> Option<(std::path::PathBuf, u64)> {
    let p1 = dll_dir.join("data").join("quests.json");
    let p2 = dll_dir.join("quests.json");
    let mut candidates = Vec::new();
    for p in [p1, p2] {
        if let Ok(meta) = std::fs::metadata(&p) {
            if let Ok(modified) = meta.modified() {
                let time = modified
                    .duration_since(SystemTime::UNIX_EPOCH)
                    .ok()
                    .map(|d| d.as_millis() as u64)
                    .unwrap_or(0);
                candidates.push((p, time));
            }
        }
    }
    candidates.into_iter().max_by_key(|(_, t)| *t)
}

pub fn load_quests(dll_dir: &Path) -> Result<Vec<Quest>, String> {
    let best = get_best_quests_file(dll_dir);
    let (raw, mod_time) = if let Some((path, time)) = best {
        let s = std::fs::read_to_string(&path)
            .map_err(|e| format!("Failed reading {}: {e}", path.display()))?;
        (s, time)
    } else {
        (include_str!("../data/quests.json").to_string(), 0)
    };

    let quests: Vec<Quest> = serde_json::from_str(&raw)
        .map_err(|e| format!("Failed parsing quests.json: {e}"))?;
    LAST_LOADED_MODIFIED.store(mod_time, Ordering::SeqCst);
    Ok(quests)
}

pub fn check_and_reload(dll_dir: &Path) -> Option<Vec<Quest>> {
    let Some((path, current_time)) = get_best_quests_file(dll_dir) else {
        return None;
    };
    let last_time = LAST_LOADED_MODIFIED.load(Ordering::SeqCst);
    if current_time != 0 && current_time != last_time {
        match std::fs::read_to_string(&path) {
            Ok(raw) => match serde_json::from_str::<Vec<Quest>>(&raw) {
                Ok(quests) => {
                    LAST_LOADED_MODIFIED.store(current_time, Ordering::SeqCst);
                    return Some(quests);
                }
                Err(e) => {
                    crate::log_msg(&format!("Error parsing reloaded quests.json: {e}"));
                }
            },
            Err(e) => {
                crate::log_msg(&format!("Error reading quests.json for reload: {e}"));
            }
        }
    }
    None
}
