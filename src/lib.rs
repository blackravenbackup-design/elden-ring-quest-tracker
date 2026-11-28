#![allow(non_snake_case)]

mod memory;
mod overlay;
mod quests;

use std::ffi::c_void;
use std::io::Write;
use std::path::PathBuf;
use std::sync::atomic::AtomicBool;
use std::sync::{Mutex, OnceLock};
use std::time::Duration;
use windows::Win32::Foundation::{BOOL, HMODULE};
use windows::Win32::System::LibraryLoader::{DisableThreadLibraryCalls, GetModuleFileNameW, GetModuleHandleA};
use windows::Win32::System::Threading::{CreateThread, THREAD_CREATION_FLAGS};

pub static OVERLAY_VISIBLE: AtomicBool = AtomicBool::new(false);
pub static AUTO_TRACK_ENABLED: AtomicBool = AtomicBool::new(true);
pub static QUEST_STATE: OnceLock<Mutex<Vec<quests::Quest>>> = OnceLock::new();
pub static DLL_DIR: OnceLock<PathBuf> = OnceLock::new();

fn resolve_dll_dir(hmodule: HMODULE) -> PathBuf {
    let mut buf = [0u16; 1024];
    let len = unsafe { GetModuleFileNameW(hmodule, &mut buf) } as usize;
    if len > 0 {
        let path = PathBuf::from(String::from_utf16_lossy(&buf[..len]));
        if let Some(parent) = path.parent() {
            return parent.to_path_buf();
        }
    }
    PathBuf::from(".")
}

pub fn log_msg(msg: &str) {
    let log_path = DLL_DIR
        .get()
        .map(|d| d.join("quest_tracker.log"))
        .unwrap_or_else(|| PathBuf::from("quest_tracker.log"));
    let _ = std::fs::OpenOptions::new()
        .create(true)
        .append(true)
        .open(log_path)
        .and_then(|mut f| writeln!(f, "{msg}"));
}

#[no_mangle]
pub unsafe extern "system" fn DllMain(
    hinst_dll: HMODULE,
    fdw_reason: u32,
    _lpv_reserved: *mut c_void,
) -> BOOL {
    if fdw_reason == 1 {
        let _ = DisableThreadLibraryCalls(hinst_dll);
        let _ = CreateThread(
            None,
            0,
            Some(init_thread),
            Some(hinst_dll.0),
            THREAD_CREATION_FLAGS(0),
            None,
        );
    }
    BOOL(1)
}

unsafe extern "system" fn init_thread(param: *mut c_void) -> u32 {
    let _ = std::panic::catch_unwind(|| {
        let hmodule = HMODULE(param);
        let dir = resolve_dll_dir(hmodule);
        let _ = DLL_DIR.set(dir.clone());

        log_msg("1. init_thread started");

        match quests::load_quests(&dir) {
            Ok(q) => {
                log_msg(&format!("2. loaded {} quests", q.len()));
                let _ = QUEST_STATE.set(Mutex::new(q));
            }
            Err(e) => {
                log_msg(&format!("ERROR loading quests: {e}"));
                return;
            }
        }

        // Give Elden Ring time to finish early process initialization,
        // load dxgi.dll and d3d12.dll, and create its game window.
        for _ in 0..50 {
            let dxgi = GetModuleHandleA(windows::core::PCSTR(b"dxgi.dll\0".as_ptr()));
            let d3d12 = GetModuleHandleA(windows::core::PCSTR(b"d3d12.dll\0".as_ptr()));
            if dxgi.is_ok() && d3d12.is_ok() {
                break;
            }
            std::thread::sleep(Duration::from_millis(100));
        }
        std::thread::sleep(Duration::from_millis(2000));

        // Background thread: wait for PE decryption, resolve CSFD4VirtualMemoryFlag, and watch quests.json
        std::thread::spawn(|| {
            std::thread::sleep(Duration::from_secs(3));
            let _ = memory::init_flag_hook();
            loop {
                std::thread::sleep(Duration::from_millis(1000));
                if let Some(dll_dir) = DLL_DIR.get() {
                    if let Some(new_quests) = quests::check_and_reload(dll_dir) {
                        if let Some(state_lock) = QUEST_STATE.get() {
                            if let Ok(mut quests) = state_lock.lock() {
                                *quests = new_quests;
                                log_msg("Hot-reloaded quests.json successfully in background thread!");
                            }
                        }
                    }
                }
            }
        });

        log_msg("3. applying hudhook ImguiDx12Hooks");
        let hinst = hudhook::windows::Win32::Foundation::HINSTANCE(param);
        if let Err(e) = hudhook::Hudhook::builder()
            .with::<hudhook::hooks::dx12::ImguiDx12Hooks>(overlay::QuestOverlay::new())
            .with_hmodule(hinst)
            .build()
            .apply()
        {
            log_msg(&format!("ERROR applying hudhook: {e:?}"));
        }
    });
    0
}
