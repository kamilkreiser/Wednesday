//! The ONE writer of `<CoAgent>/settings.json` (ADDENDUM-2 A3: `crate::settings` only reads).
//! Lane WIZARD calls [`write`], then `Service::reload`.

use std::fs;
use std::io::Write;
use std::path::Path;
use std::sync::atomic::{AtomicU64, Ordering};

use crate::settings::{encode, Settings, SettingsError, FILE};

static TMP_COUNTER: AtomicU64 = AtomicU64::new(0);

/// Write `<coagent_dir>/settings.json` (a temporary file, mode 0600, in the same folder, then one
/// rename). Refused, with nothing written, if a rule is broken or the target is a link or not a
/// plain file. A failed write can leave its temporary file (`.settings.json.<n>.tmp`); the next
/// write uses a new name; the target is only ever replaced whole.
pub fn write(coagent_dir: &Path, s: &Settings) -> Result<(), SettingsError> {
    write_on(coagent_dir, s, cfg!(target_os = "macos"))
}

/// [`write`] with the system's rules given (so a test can run the Mac rules anywhere).
pub fn write_on(coagent_dir: &Path, s: &Settings, mac: bool) -> Result<(), SettingsError> {
    let body = encode(s, mac)?;
    // ADDENDUM-5 R-N2: the CoAgent folder itself must be a real folder of the owner (a link to
    // it is never written through).
    super::record::folders_ok(coagent_dir, 0).map_err(|_| SettingsError::Io)?;
    let target = coagent_dir.join(FILE);
    match fs::symlink_metadata(&target) {
        Ok(m) if !m.file_type().is_file() => return Err(SettingsError::NotAFile),
        Ok(_) => {}
        Err(e) if e.kind() == std::io::ErrorKind::NotFound => {}
        Err(_) => return Err(SettingsError::Io),
    }
    let n = TMP_COUNTER.fetch_add(1, Ordering::SeqCst);
    let tmp = coagent_dir.join(format!(".{FILE}.{}-{n}.tmp", std::process::id()));
    let mut o = fs::OpenOptions::new();
    o.write(true).create_new(true);
    #[cfg(unix)]
    {
        use std::os::unix::fs::OpenOptionsExt;
        o.mode(0o600);
    }
    let mut f = o.open(&tmp).map_err(|_| SettingsError::Io)?;
    f.write_all(&body).map_err(|_| SettingsError::Io)?;
    f.sync_all().map_err(|_| SettingsError::Io)?;
    drop(f);
    fs::rename(&tmp, &target).map_err(|_| SettingsError::Io)
}
