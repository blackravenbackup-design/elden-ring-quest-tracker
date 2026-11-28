use crate::log_msg;
use std::sync::atomic::{AtomicBool, AtomicUsize, Ordering};
use windows::Win32::System::LibraryLoader::GetModuleHandleW;

static VM_FLAG_PTR_ADDR: AtomicUsize = AtomicUsize::new(0);
static GET_EVENT_FN: AtomicUsize = AtomicUsize::new(0);
static WORLD_CHR_MAN_ADDR: AtomicUsize = AtomicUsize::new(0);
static FIELD_AREA_ADDR: AtomicUsize = AtomicUsize::new(0);
static CACHED_INSTANCE: AtomicUsize = AtomicUsize::new(0);
static FIRST_LOCK_LOGGED: AtomicBool = AtomicBool::new(false);

#[inline(always)]
fn is_canonical_ptr(ptr: usize) -> bool {
    ptr >= 0x10000 && ptr <= 0x7FFF_FFFF_FFFF
}

unsafe fn get_main_module_slice() -> Option<&'static [u8]> {
    let base = GetModuleHandleW(None).ok()?.0 as *const u8;
    if base.is_null() {
        return None;
    }
    let e_lfanew = *(base.add(0x3C) as *const i32) as usize;
    let size_of_image = *(base.add(e_lfanew + 0x50) as *const u32) as usize;
    Some(std::slice::from_raw_parts(base, size_of_image))
}

unsafe fn resolve_rip_rel(instr_addr: usize, disp_offset: usize, instr_len: usize) -> usize {
    let disp = *(instr_addr.wrapping_add(disp_offset) as *const i32) as isize;
    ((instr_addr.wrapping_add(instr_len)) as isize + disp) as usize
}

pub fn init_flag_hook() -> bool {
    if VM_FLAG_PTR_ADDR.load(Ordering::Acquire) != 0
        && GET_EVENT_FN.load(Ordering::Acquire) != 0
        && WORLD_CHR_MAN_ADDR.load(Ordering::Acquire) != 0
        && FIELD_AREA_ADDR.load(Ordering::Acquire) != 0
    {
        return true;
    }

    unsafe {
        let base = match GetModuleHandleW(None) {
            Ok(h) if !h.0.is_null() => h.0 as usize,
            _ => return false,
        };

        let module = match get_main_module_slice() {
            Some(m) => m,
            None => return false,
        };

        // 1. VirtualMemFlag pointer (.data static pointer holding CSFD4VirtualMemoryFlag instance)
        // Verified offset for Elden Ring 2.7.2.0 (App Ver 1.17.2): moduleBase + 0x3D6F4D8
        let mut vm_flag_ptr = base + 0x3D6F4D8;
        if let Some(pos) = module.windows(12).position(|w| {
            w[0] == 0x48 && w[1] == 0x8B && w[2] == 0x3D && &w[7..12] == [0x48, 0x85, 0xFF, 0x74, 0x53]
        }) {
            let scanned = resolve_rip_rel(base + pos, 3, 7);
            log_msg(&format!(
                "MEMORY: Found VirtualMemFlag AOB at 0x{:x} -> ptr 0x{:x}",
                base + pos, scanned
            ));
            vm_flag_ptr = scanned;
        } else {
            log_msg(&format!(
                "MEMORY: Using hardcoded VirtualMemFlag at 0x{:x}",
                vm_flag_ptr
            ));
        }

        // 2. CSFD4VirtualMemoryFlag::GetEvent function
        // Verified offset for Elden Ring 2.7.2.0 (App Ver 1.17.2): moduleBase + 0x5FA700
        let mut get_event_fn = base + 0x5FA700;
        if let Some(pos) = module.windows(19).position(|w| {
            w[0] == 0xE8
                && &w[5..19]
                    == [
                        0x85, 0xC0, 0x40, 0x0F, 0x95, 0xC6, 0x40, 0x84, 0xED, 0x48, 0x8B, 0x6C,
                        0x24, 0x30,
                    ]
        }) {
            let scanned = resolve_rip_rel(base + pos, 1, 5);
            log_msg(&format!(
                "MEMORY: Found GetEvent AOB at 0x{:x} -> fn 0x{:x}",
                base + pos, scanned
            ));
            get_event_fn = scanned;
        } else {
            log_msg(&format!(
                "MEMORY: Using hardcoded GetEvent at 0x{:x}",
                get_event_fn
            ));
        }

        // 3. WorldChrMan pointer (.data static pointer holding WorldChrMan instance)
        // Exact AOB: 48 8B 05 ?? ?? ?? ?? 48 85 C0 74 0F 48 39 88 08 E5 01 00
        // Verified offset for Elden Ring 2.7.2.0: moduleBase + 0x3D6C618
        let mut world_chr_man_ptr = base + 0x3D6C618;
        if let Some(pos) = module.windows(19).position(|w| {
            w[0] == 0x48
                && w[1] == 0x8B
                && w[2] == 0x05
                && &w[7..19]
                    == [
                        0x48, 0x85, 0xC0, 0x74, 0x0F, 0x48, 0x39, 0x88, 0x08, 0xE5, 0x01, 0x00,
                    ]
        }) {
            let scanned = resolve_rip_rel(base + pos, 3, 7);
            log_msg(&format!(
                "MEMORY: Found WorldChrMan AOB at 0x{:x} -> ptr 0x{:x}",
                base + pos, scanned
            ));
            world_chr_man_ptr = scanned;
        } else {
            log_msg(&format!(
                "MEMORY: Using hardcoded WorldChrMan at 0x{:x}",
                world_chr_man_ptr
            ));
        }

        // 4. FieldArea pointer (.data static pointer holding FieldArea instance)
        // Verified offset for Elden Ring 2.7.2.0: moduleBase + 0x3D70268
        let mut field_area_ptr = base + 0x3D70268;
        if let Some(pos) = module.windows(22).position(|w| {
            w[0] == 0x48
                && w[1] == 0x8B
                && w[2] == 0x3D
                && &w[7..22]
                    == [
                        0x49, 0x8B, 0xD8, 0x48, 0x8B, 0xF2, 0x48, 0x8B, 0xE9, 0x48, 0x85, 0xFF,
                        0x0F, 0x84, 0xB3,
                    ]
        }) {
            let scanned = resolve_rip_rel(base + pos, 3, 7);
            log_msg(&format!(
                "MEMORY: Found FieldArea AOB at 0x{:x} -> ptr 0x{:x}",
                base + pos, scanned
            ));
            field_area_ptr = scanned;
        } else {
            log_msg(&format!(
                "MEMORY: Using hardcoded FieldArea at 0x{:x}",
                field_area_ptr
            ));
        }

        VM_FLAG_PTR_ADDR.store(vm_flag_ptr, Ordering::Release);
        GET_EVENT_FN.store(get_event_fn, Ordering::Release);
        WORLD_CHR_MAN_ADDR.store(world_chr_man_ptr, Ordering::Release);
        FIELD_AREA_ADDR.store(field_area_ptr, Ordering::Release);

        log_msg(&format!(
            "MEMORY: Hook initialized. VirtualMemFlag=0x{:x}, GetEvent=0x{:x}, WorldChrMan=0x{:x}, FieldArea=0x{:x}",
            vm_flag_ptr, get_event_fn, world_chr_man_ptr, field_area_ptr
        ));
        true
    }
}

#[inline(always)]
pub fn is_player_in_world() -> bool {
    let wcm_addr = WORLD_CHR_MAN_ADDR.load(Ordering::Relaxed);
    if !is_canonical_ptr(wcm_addr) {
        return false;
    }
    unsafe {
        let wcm_inst = *(wcm_addr as *const usize);
        if !is_canonical_ptr(wcm_inst) {
            return false;
        }
        // LocalPlayer is at offset 0x1E508
        let local_player = *((wcm_inst + 0x1E508) as *const usize);
        is_canonical_ptr(local_player)
    }
}

#[derive(Clone, Copy, Debug, Default)]
pub struct PlayerCoords {
    #[allow(dead_code)]
    pub local_pos: [f32; 3],
    pub map_coords: [f32; 3],
    pub angle: f32,
    pub block_id: u32,
}

pub fn get_player_coords() -> Option<PlayerCoords> {
    let wcm_addr = WORLD_CHR_MAN_ADDR.load(Ordering::Relaxed);
    if !is_canonical_ptr(wcm_addr) {
        return None;
    }
    unsafe {
        let wcm_inst = *(wcm_addr as *const usize);
        if !is_canonical_ptr(wcm_inst) {
            return None;
        }
        let local_player = *((wcm_inst + 0x1E508) as *const usize);
        if !is_canonical_ptr(local_player) {
            return None;
        }

        // PlayerIns offsets:
        // +0x6C0: CurrentMapCoords [f32; 3]
        // +0x6CC: CurrentMapAngle f32
        // +0x6D0: CurrentBlockId u32
        let map_coords_ptr = (local_player + 0x6C0) as *const f32;
        let mut mx = *map_coords_ptr;
        let mut my = *map_coords_ptr.add(1);
        let mut mz = *map_coords_ptr.add(2);
        let angle = *((local_player + 0x6CC) as *const f32);
        let block_id = *((local_player + 0x6D0) as *const u32);

        let mut lx = mx;
        let mut ly = my;
        let mut lz = mz;

        let modules = *((local_player + 0x190) as *const usize);
        if is_canonical_ptr(modules) {
            let physics = *((modules + 0x68) as *const usize);
            if is_canonical_ptr(physics) {
                let phys_coords = (physics + 0x70) as *const f32;
                lx = *phys_coords;
                ly = *phys_coords.add(1);
                lz = *phys_coords.add(2);
            }
        }

        if mx.abs() < 0.001 && my.abs() < 0.001 && mz.abs() < 0.001 {
            mx = lx;
            my = ly;
            mz = lz;
        }

        Some(PlayerCoords {
            local_pos: [lx, ly, lz],
            map_coords: [mx, my, mz],
            angle,
            block_id,
        })
    }
}

pub fn get_camera_bearing() -> Option<f32> {
    let fa_addr = FIELD_AREA_ADDR.load(Ordering::Relaxed);
    if !is_canonical_ptr(fa_addr) {
        return None;
    }
    unsafe {
        let field_area = *(fa_addr as *const usize);
        if !is_canonical_ptr(field_area) {
            return None;
        }
        let game_rend = *((field_area + 0x20) as *const usize);
        if !is_canonical_ptr(game_rend) {
            return None;
        }
        let camera = *((game_rend + 0x18) as *const usize);
        if !is_canonical_ptr(camera) {
            return None;
        }
        // Camera + 0x10 is 3x4 view matrix:
        // matrix[8]=x, matrix[9]=y, matrix[10]=z of camera forward vector
        let m = (camera + 0x10) as *const f32;
        let mut x = *m.add(8);
        let y = *m.add(9);
        let mut z = *m.add(10);
        let len_sq = x * x + y * y + z * z;
        if len_sq > 0.8 && len_sq < 1.2 {
            if x * x + z * z < 0.0001 {
                x = -(*m.add(2));
                z = *m;
            }
            return Some(x.atan2(z));
        }
        None
    }
}

#[derive(Debug, Clone, Copy)]
pub struct CameraFrame {
    pub right: [f32; 3],
    pub up: [f32; 3],
    pub forward: [f32; 3],
}

pub fn get_camera_frame() -> Option<CameraFrame> {
    let fa_addr = FIELD_AREA_ADDR.load(Ordering::Relaxed);
    if !is_canonical_ptr(fa_addr) {
        return None;
    }
    unsafe {
        let field_area = *(fa_addr as *const usize);
        if !is_canonical_ptr(field_area) {
            return None;
        }
        let game_rend = *((field_area + 0x20) as *const usize);
        if !is_canonical_ptr(game_rend) {
            return None;
        }
        let camera = *((game_rend + 0x18) as *const usize);
        if !is_canonical_ptr(camera) {
            return None;
        }
        let m = (camera + 0x10) as *const f32;
        let rx = *m.add(0);
        let ry = *m.add(1);
        let rz = *m.add(2);
        let ux = *m.add(4);
        let uy = *m.add(5);
        let uz = *m.add(6);
        let fx = *m.add(8);
        let fy = *m.add(9);
        let fz = *m.add(10);

        let flen_sq = fx * fx + fy * fy + fz * fz;
        if flen_sq > 0.8 && flen_sq < 1.2 {
            Some(CameraFrame {
                right: [rx, ry, rz],
                up: [ux, uy, uz],
                forward: [fx, fy, fz],
            })
        } else {
            None
        }
    }
}

#[allow(dead_code)]
pub fn get_world_to_screen_matrix() -> Option<[f32; 16]> {
    let fa_addr = FIELD_AREA_ADDR.load(Ordering::Relaxed);
    if !is_canonical_ptr(fa_addr) {
        return None;
    }
    unsafe {
        let field_area = *(fa_addr as *const usize);
        if !is_canonical_ptr(field_area) {
            return None;
        }
        let game_rend = *((field_area + 0x20) as *const usize);
        if !is_canonical_ptr(game_rend) {
            return None;
        }
        let camera = *((game_rend + 0x18) as *const usize);
        if !is_canonical_ptr(camera) {
            return None;
        }
        // Camera ViewProjection 4x4 matrix is located at camera + 0x270 or camera + 0x80
        let vp = (camera + 0x270) as *const f32;
        let mut mat = [0.0f32; 16];
        for i in 0..16 {
            mat[i] = *vp.add(i);
        }
        Some(mat)
    }
}

#[allow(dead_code)]
pub fn world_to_screen(world: &[f32; 3], w2s: &[f32; 16], screen_w: f32, screen_h: f32) -> Option<[f32; 2]> {
    let w = world[0] * w2s[3] + world[1] * w2s[7] + world[2] * w2s[11] + w2s[15];
    if w <= 0.1 {
        return None;
    }
    let inv_w = 1.0 / w;
    let x = (world[0] * w2s[0] + world[1] * w2s[4] + world[2] * w2s[8] + w2s[12]) * inv_w;
    let y = (world[0] * w2s[1] + world[1] * w2s[5] + world[2] * w2s[9] + w2s[13]) * inv_w;

    let sx = (x + 1.0) * 0.5 * screen_w;
    let sy = (1.0 - y) * 0.5 * screen_h;
    if sx >= 0.0 && sx <= screen_w && sy >= 0.0 && sy <= screen_h {
        Some([sx, sy])
    } else {
        None
    }
}

pub fn parse_map_id(map_str: &str) -> Option<(u8, u8, u8, u8)> {
    let s = map_str.strip_prefix('m')?;
    let parts: Vec<&str> = s.split('_').collect();
    if parts.len() >= 4 {
        let area = parts[0].parse::<u8>().ok()?;
        let gx = parts[1].parse::<u8>().ok()?;
        let gz = parts[2].parse::<u8>().ok()?;
        let sub = parts[3].parse::<u8>().ok()?;
        Some((area, gx, gz, sub))
    } else {
        None
    }
}

pub fn map_str_to_block_id(map_str: &str) -> u32 {
    if let Some((area, gx, gz, sub)) = parse_map_id(map_str) {
        ((area as u32) << 24) | ((gx as u32) << 16) | ((gz as u32) << 8) | (sub as u32)
    } else {
        0
    }
}

pub fn to_world_coords(local: [f32; 3], block_id: u32) -> [f32; 3] {
    let area = ((block_id >> 24) & 0xFF) as u8;
    // Overworld: area 60 (0x3C, Lands Between) or area 61 (0x3D, Realm of Shadow)
    if area == 60 || area == 61 {
        let gx = ((block_id >> 16) & 0xFF) as f32;
        let gz = ((block_id >> 8) & 0xFF) as f32;
        [
            local[0] + 256.0 * gx,
            local[1],
            local[2] + 256.0 * gz,
        ]
    } else {
        local
    }
}

pub fn normalize_angle(mut rad: f32) -> f32 {
    let tau = std::f32::consts::TAU;
    let pi = std::f32::consts::PI;
    rad %= tau;
    if rad > pi {
        rad -= tau;
    } else if rad < -pi {
        rad += tau;
    }
    rad
}

pub fn is_save_loaded() -> bool {
    // Only return true when player is ACTUALLY loaded into the game world controlling their character.
    if !is_player_in_world() {
        if CACHED_INSTANCE.swap(0, Ordering::Release) != 0 {
            FIRST_LOCK_LOGGED.store(false, Ordering::Release);
        }
        return false;
    }

    let vm_flag_ptr_addr = VM_FLAG_PTR_ADDR.load(Ordering::Relaxed);
    let get_event_fn = GET_EVENT_FN.load(Ordering::Relaxed);
    if vm_flag_ptr_addr == 0 || get_event_fn == 0 {
        init_flag_hook();
        return false;
    }

    unsafe {
        let instance = *(vm_flag_ptr_addr as *const usize);
        if !is_canonical_ptr(instance) {
            if CACHED_INSTANCE.swap(0, Ordering::Release) != 0 {
                FIRST_LOCK_LOGGED.store(false, Ordering::Release);
            }
            return false;
        }

        // Validate CSFD4VirtualMemoryFlag structure:
        // Divisor at offset 0x1C must be 1000
        let divisor = *((instance + 0x1C) as *const u32);
        if divisor != 1000 {
            if CACHED_INSTANCE.swap(0, Ordering::Release) != 0 {
                FIRST_LOCK_LOGGED.store(false, Ordering::Release);
            }
            return false;
        }

        // Tree root at offset 0x38 must be a valid pointer
        let tree_root = *((instance + 0x38) as *const usize);
        if !is_canonical_ptr(tree_root) {
            if CACHED_INSTANCE.swap(0, Ordering::Release) != 0 {
                FIRST_LOCK_LOGGED.store(false, Ordering::Release);
            }
            return false;
        }

        CACHED_INSTANCE.store(instance, Ordering::Release);

        if FIRST_LOCK_LOGGED
            .compare_exchange(false, true, Ordering::SeqCst, Ordering::Relaxed)
            .is_ok()
        {
            let fn_ptr: extern "C" fn(usize, u32) -> u8 = std::mem::transmute(get_event_fn);
            let v06 = (fn_ptr(instance, 1042369206) & 1) != 0;
            let v07 = (fn_ptr(instance, 1042369207) & 1) != 0;
            let v08 = (fn_ptr(instance, 1042369208) & 1) != 0;
            let f3181 = (fn_ptr(instance, 3181) & 1) != 0;
            let f3185 = (fn_ptr(instance, 3185) & 1) != 0;
            let f6000 = (fn_ptr(instance, 6000) & 1) != 0;

            log_msg(&format!(
                "MEMORY: In-World Player verified! Locked VirtualMemFlag=0x{:x} (inst=0x{:x}), GetEvent=0x{:x} | 1042369206={}, 1042369207={}, 1042369208={}, 3181={}, 3185={}, 6000={}",
                vm_flag_ptr_addr, instance, get_event_fn, v06, v07, v08, f3181, f3185, f6000
            ));
        }

        true
    }
}

#[inline(always)]
pub fn get_event_flag(flag_id: u32) -> bool {
    if flag_id == 0 {
        return false;
    }
    let instance = CACHED_INSTANCE.load(Ordering::Relaxed);
    let get_event_fn = GET_EVENT_FN.load(Ordering::Relaxed);
    if instance < 0x10000 || get_event_fn == 0 {
        return false;
    }

    unsafe {
        let fn_ptr: extern "C" fn(usize, u32) -> u8 = std::mem::transmute(get_event_fn);
        (fn_ptr(instance, flag_id) & 1) != 0
    }
}
