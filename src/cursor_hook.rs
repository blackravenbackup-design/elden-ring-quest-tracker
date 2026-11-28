use std::sync::atomic::Ordering;
use windows::Win32::Foundation::{BOOL, RECT};
use windows::Win32::System::LibraryLoader::{GetModuleHandleA, GetProcAddress};
use windows::Win32::System::Memory::{VirtualProtect, PAGE_EXECUTE_READWRITE, PAGE_PROTECTION_FLAGS};
use windows::core::PCSTR;

static mut REAL_SET_CURSOR_POS: Option<unsafe extern "system" fn(i32, i32) -> BOOL> = None;
static mut REAL_CLIP_CURSOR: Option<unsafe extern "system" fn(*const RECT) -> BOOL> = None;

unsafe extern "system" fn hk_SetCursorPos(x: i32, y: i32) -> BOOL {
    if crate::OVERLAY_VISIBLE.load(Ordering::SeqCst) {
        // Overlay is open: suppress game centering/locking the mouse cursor
        return BOOL(1);
    }
    if let Some(orig) = REAL_SET_CURSOR_POS {
        orig(x, y)
    } else {
        BOOL(1)
    }
}

unsafe extern "system" fn hk_ClipCursor(rect: *const RECT) -> BOOL {
    if crate::OVERLAY_VISIBLE.load(Ordering::SeqCst) {
        // Overlay is open: unclip cursor completely so user can freely reach any menu
        if let Some(orig) = REAL_CLIP_CURSOR {
            let _ = orig(std::ptr::null());
        }
        return BOOL(1);
    }
    if let Some(orig) = REAL_CLIP_CURSOR {
        orig(rect)
    } else {
        BOOL(1)
    }
}

pub fn install_cursor_hooks() {
    unsafe {
        let user32 = GetModuleHandleA(PCSTR(b"user32.dll\0".as_ptr()));
        if user32.is_err() {
            crate::log_msg("Failed to get user32.dll handle");
            return;
        }
        let user32 = user32.unwrap();

        // 1. Hook SetCursorPos
        if let Some(proc) = GetProcAddress(user32, PCSTR(b"SetCursorPos\0".as_ptr())) {
            let addr = proc as usize;
            let bytes = std::slice::from_raw_parts(addr as *const u8, 16);
            if bytes[0] == 0xff && bytes[1] == 0x25 {
                // jmp qword ptr [rip + disp32]
                let disp = i32::from_le_bytes([bytes[2], bytes[3], bytes[4], bytes[5]]) as isize;
                let target_ptr_addr = (addr + 6).wrapping_add_signed(disp) as *mut usize;
                
                let mut old_protect = PAGE_PROTECTION_FLAGS(0);
                if VirtualProtect(
                    target_ptr_addr as *const _,
                    std::mem::size_of::<usize>(),
                    PAGE_EXECUTE_READWRITE,
                    &mut old_protect,
                ).is_ok() {
                    let orig = *target_ptr_addr;
                    REAL_SET_CURSOR_POS = Some(std::mem::transmute(orig));
                    *target_ptr_addr = hk_SetCursorPos as *const () as usize;
                    let mut temp = PAGE_PROTECTION_FLAGS(0);
                    let _ = VirtualProtect(target_ptr_addr as *const _, std::mem::size_of::<usize>(), old_protect, &mut temp);
                    crate::log_msg("Successfully hooked SetCursorPos via IAT pointer!");
                }
            }
        }

        // 2. Hook ClipCursor
        if let Some(proc) = GetProcAddress(user32, PCSTR(b"ClipCursor\0".as_ptr())) {
            let addr = proc as usize;
            let bytes = std::slice::from_raw_parts(addr as *const u8, 16);
            if bytes[0] == 0xff && bytes[1] == 0x25 {
                let disp = i32::from_le_bytes([bytes[2], bytes[3], bytes[4], bytes[5]]) as isize;
                let target_ptr_addr = (addr + 6).wrapping_add_signed(disp) as *mut usize;
                
                let mut old_protect = PAGE_PROTECTION_FLAGS(0);
                if VirtualProtect(
                    target_ptr_addr as *const _,
                    std::mem::size_of::<usize>(),
                    PAGE_EXECUTE_READWRITE,
                    &mut old_protect,
                ).is_ok() {
                    let orig = *target_ptr_addr;
                    REAL_CLIP_CURSOR = Some(std::mem::transmute(orig));
                    *target_ptr_addr = hk_ClipCursor as *const () as usize;
                    let mut temp = PAGE_PROTECTION_FLAGS(0);
                    let _ = VirtualProtect(target_ptr_addr as *const _, std::mem::size_of::<usize>(), old_protect, &mut temp);
                    crate::log_msg("Successfully hooked ClipCursor via IAT pointer!");
                }
            }
        }
    }
}
