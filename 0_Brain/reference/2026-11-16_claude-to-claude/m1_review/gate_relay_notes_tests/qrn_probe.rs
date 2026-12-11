#![cfg(unix)]
//! QA-RELAY-NOTES probe (check seat's own; never committed). Uses only items `pub` at D and H.
//! Each case builds a fresh 0700 folder under std::env::temp_dir() (TMPDIR), sets up a state, and
//! runs ONE function (remove_leftovers or load_or_create) on it, printing names before/after (bytes),
//! the identity files' content hash and (dev, ino) before/after, and the answer. No key byte is printed.
//! The matcher probe writes every answer of is_temp_name_of over a generated set to $QRN_MATCH_OUT.

use std::collections::hash_map::DefaultHasher;
use std::ffi::OsStr;
use std::fs;
use std::hash::{Hash, Hasher};
use std::io::Write;
use std::os::unix::ffi::OsStrExt;
use std::os::unix::fs::{DirBuilderExt, MetadataExt, OpenOptionsExt};
use std::path::{Path, PathBuf};
use std::sync::atomic::{AtomicUsize, Ordering};

use coagent_cli::identity_file;

static SEQ: AtomicUsize = AtomicUsize::new(0);

fn fresh(tag: &str) -> PathBuf {
    let p = std::env::temp_dir().join(format!(
        "qrn-{tag}-{}-{}",
        std::process::id(),
        SEQ.fetch_add(1, Ordering::SeqCst)
    ));
    fs::DirBuilder::new().mode(0o700).create(&p).unwrap();
    p
}

fn esc(b: &[u8]) -> String {
    let mut s = String::new();
    for &c in b {
        if c.is_ascii_graphic() && c != b'\\' {
            s.push(c as char)
        } else {
            s.push_str(&format!("\\x{c:02x}"))
        }
    }
    s
}

fn names(d: &Path) -> String {
    let mut v: Vec<Vec<u8>> = fs::read_dir(d)
        .unwrap()
        .map(|e| e.unwrap().file_name().as_bytes().to_vec())
        .collect();
    v.sort();
    v.iter().map(|n| esc(n)).collect::<Vec<_>>().join(",")
}

/// For every entry not a leftover: kind, (dev, ino) and a content hash (regular files only).
fn files(d: &Path) -> String {
    let mut v: Vec<(Vec<u8>, String)> = Vec::new();
    for e in fs::read_dir(d).unwrap() {
        let e = e.unwrap();
        let n = e.file_name().as_bytes().to_vec();
        let md = fs::symlink_metadata(e.path()).unwrap();
        let ft = md.file_type();
        let kind = if ft.is_symlink() {
            format!("link->{}", esc(fs::read_link(e.path()).unwrap().as_os_str().as_bytes()))
        } else if ft.is_dir() {
            "dir".to_string()
        } else {
            let mut h = DefaultHasher::new();
            fs::read(e.path()).unwrap().hash(&mut h);
            format!("file#{:016x}", h.finish())
        };
        v.push((n, format!("{kind}@{}:{} m{:o}", md.dev(), md.ino(), md.mode() & 0o777)));
    }
    v.sort();
    v.iter()
        .map(|(n, k)| format!("{}={k}", esc(n)))
        .collect::<Vec<_>>()
        .join(" ; ")
}

#[derive(Clone, Copy)]
enum Op<'a> {
    Id(&'a [u8]),                 // a valid identity file at this name (load_or_create)
    Hard(&'a [u8], &'a [u8]),     // hard link src -> dst
    Sym(&'a [u8], &'a [u8]),      // symlink(target, at)
    Dir(&'a [u8]),
    Left(&'a [u8], u32),          // leftover file, mode
}

fn setup(d: &Path, ops: &[Op], uid: u32) -> Result<(), String> {
    let lst: std::net::SocketAddr = "127.0.0.1:0".parse().unwrap();
    for op in ops {
        let r = match *op {
            Op::Id(n) => identity_file::load_or_create(&d.join(OsStr::from_bytes(n)), uid, lst)
                .map(|_| ())
                .map_err(|e| e.to_string()),
            Op::Hard(a, b) => fs::hard_link(d.join(OsStr::from_bytes(a)), d.join(OsStr::from_bytes(b)))
                .map_err(|e| e.to_string()),
            Op::Sym(t, at) => std::os::unix::fs::symlink(OsStr::from_bytes(t), d.join(OsStr::from_bytes(at)))
                .map_err(|e| e.to_string()),
            Op::Dir(n) => fs::DirBuilder::new()
                .mode(0o700)
                .create(d.join(OsStr::from_bytes(n)))
                .map_err(|e| e.to_string()),
            Op::Left(n, m) => fs::OpenOptions::new()
                .write(true)
                .create_new(true)
                .mode(m)
                .open(d.join(OsStr::from_bytes(n)))
                .and_then(|mut f| {
                    // mode is masked by umask at create: set it exactly
                    use std::os::unix::fs::PermissionsExt;
                    f.write_all(b"x")?;
                    fs::set_permissions(d.join(OsStr::from_bytes(n)), fs::Permissions::from_mode(m))
                })
                .map_err(|e| e.to_string()),
        };
        if let Err(e) = r {
            return Err(format!("{}: {e}", match *op {
                Op::Id(n) | Op::Dir(n) | Op::Left(n, _) => esc(n),
                Op::Hard(_, b) | Op::Sym(_, b) => esc(b),
            }));
        }
    }
    Ok(())
}

fn case(id: &str, ops: &[Op], path: &[u8]) {
    let uid = tokio_uid();
    for which in ["remove_leftovers", "load_or_create"] {
        let d = fresh(id);
        if let Err(e) = setup(&d, ops, uid) {
            println!("QRN {id} {which} SETUP-FAILED({e}) => cannot exist on this file system");
            let _ = fs::remove_dir_all(&d);
            continue;
        }
        let p = d.join(OsStr::from_bytes(path));
        let nb = names(&d);
        let fb = files(&d);
        let ans = if which == "remove_leftovers" {
            match identity_file::remove_leftovers(&p, uid) {
                Ok(n) => format!("Ok(removed={n})"),
                Err(e) => format!("Err({})", e.to_string().replace(&*d.to_string_lossy(), "<d>")),
            }
        } else {
            match identity_file::load_or_create(&p, uid, "127.0.0.1:0".parse().unwrap()) {
                Ok((_, o, n)) => format!("Ok({o:?},removed={n})"),
                Err(e) => format!("Err({})", e.to_string().replace(&*d.to_string_lossy(), "<d>")),
            }
        };
        let na = names(&d);
        let fa = files(&d);
        println!("QRN {id} {which} path={} ANSWER {ans}", esc(path));
        println!("QRN {id} {which}   names before [{nb}] after [{na}]");
        println!("QRN {id} {which}   files before [{fb}]");
        println!("QRN {id} {which}   files after  [{fa}]");
        let _ = fs::remove_dir_all(&d);
    }
}

fn tokio_uid() -> u32 {
    let rt = tokio::runtime::Builder::new_current_thread().enable_all().build().unwrap();
    rt.block_on(async { identity_file::current_uid().unwrap() })
}

fn kind() -> &'static str {
    let d = fresh("kind");
    fs::write(d.join("a"), b"").unwrap();
    let k = if fs::symlink_metadata(d.join("A")).is_ok() { "case-INSENSITIVE" } else { "case-sensitive" };
    let _ = fs::remove_dir_all(&d);
    k
}

const L: &[u8] = b"relay.identity"; // the other spelling B
const U: &[u8] = b"RELAY.IDENTITY"; // the path given to the start
const LV: &[u8] = b".relay.identity.tmp-1-2"; // ASCII case-variant leftover (of B)
const LX: &[u8] = b".RELAY.IDENTITY.tmp-1-2"; // exact-name leftover (of U)

#[test]
fn qrn_probe_cases() {
    println!("QRN KIND {} TMPDIR={}", kind(), std::env::temp_dir().display());
    use Op::*;
    for (lm, ltag) in [(0o600u32, "600"), (0o644u32, "644")] {
        let v = Left(LV, lm);
        let t = |s: &str| format!("{s}-L{ltag}");
        // B states x path states
        case(&t("B-absent.P-absent"), &[v], U);
        case(&t("B-absent.P-file"), &[Id(U), v], U);
        case(&t("B-samefile-hardlink.P-file"), &[Id(U), Hard(U, L), v], U);
        case(&t("B-file-only(CI:same).P-absent"), &[Id(L), v], U);
        case(&t("B-otherfile.P-file"), &[Id(L), Id(U), v], U);
        case(&t("B-symlink-to-P.P-file"), &[Id(U), Sym(U, L), v], U);
        case(&t("B-dangling-symlink.P-absent"), &[Sym(b"nowhere", L), v], U);
        case(&t("B-dangling-symlink.P-file"), &[Id(U), Sym(b"nowhere", L), v], U);
        case(&t("B-dir.P-absent"), &[Dir(L), v], U);
        case(&t("B-dir.P-file"), &[Id(U), Dir(L), v], U);
        case(&t("P-symlink-to-B.B-file"), &[Id(L), Sym(L, U), v], U);
        case(&t("P-symlink-to-B.B-absent"), &[Sym(L, U), v], U);
        // exact name
        case(&t("exact.P-file"), &[Id(U), Left(LX, lm)], U);
        case(&t("exact.P-absent"), &[Left(LX, lm)], U);
    }
    // non-ASCII case variant and Unicode normalisation (path NFC "\xc3\xa9.id")
    case("nonascii-case.P-file", &[Id(b"\xc3\xa9.id"), Left(b".\xc3\x89.id.tmp-1-2", 0o600)], b"\xc3\xa9.id");
    case("nonascii-case.P-file-L644", &[Id(b"\xc3\xa9.id"), Left(b".\xc3\x89.id.tmp-1-2", 0o644)], b"\xc3\xa9.id");
    case("nfd-variant.P-file", &[Id(b"\xc3\xa9.id"), Left(b".e\xcc\x81.id.tmp-1-2", 0o600)], b"\xc3\xa9.id");
    case("nfd-variant.P-file-L644", &[Id(b"\xc3\xa9.id"), Left(b".e\xcc\x81.id.tmp-1-2", 0o644)], b"\xc3\xa9.id");
    case("nfc-exact.P-file", &[Id(b"\xc3\xa9.id"), Left(b".\xc3\xa9.id.tmp-1-2", 0o600)], b"\xc3\xa9.id");
    // mixed: ASCII variant AND exact, confirmed and not
    case("exact+variant.P-file", &[Id(U), Left(LX, 0o600), Left(LV, 0o600)], U);
    case("exact+variant.B-other.P-file", &[Id(L), Id(U), Left(LX, 0o600), Left(LV, 0o600)], U);
    // non-UTF-8
    let d = fresh("nonutf8");
    let r = fs::write(d.join(OsStr::from_bytes(b"a\xff")), b"x");
    println!("QRN non-utf8 create a\\xff: {:?}", r.map_err(|e| e.to_string()));
    let _ = fs::remove_dir_all(&d);
}

#[test]
fn qrn_probe_matcher() {
    let Ok(out) = std::env::var("QRN_MATCH_OUT") else {
        println!("QRN matcher: QRN_MATCH_OUT unset, skipped");
        return;
    };
    let alpha = [".", "-", "1", "2", "a", "A", "t", "\u{e9}"];
    let names = ["a", "A", "", ".", "-", "1", "a.b", "A.b", "\u{e9}", "\u{c9}", "relay.identity", "RELAY.IDENTITY"];
    let mut cands: Vec<String> = vec![String::new()];
    let mut layer: Vec<String> = vec![String::new()];
    for _ in 0..5 {
        let mut next = Vec::new();
        for s in &layer {
            for c in alpha {
                next.push(format!("{s}{c}"));
            }
        }
        cands.extend(next.iter().cloned());
        layer = next;
    }
    // shapes
    let nums = ["", "0", "1", "12", "007", "a", "1a", "-", "1-2", "\u{e9}"];
    for n in names {
        let variants: Vec<String> = vec![
            n.to_string(),
            n.to_ascii_uppercase(),
            n.to_ascii_lowercase(),
            n.to_uppercase(),
            format!("{n}x"),
            n.chars().skip(1).collect(),
        ];
        for b in &variants {
            for x in nums {
                for y in nums {
                    for pre in ["", "."] {
                        for mid in [".tmp-", ".TMP-", ".tmp", "tmp-"] {
                            cands.push(format!("{pre}{b}{mid}{x}-{y}"));
                            cands.push(format!("{pre}{b}{mid}{x}"));
                        }
                    }
                }
            }
        }
    }
    let mut f = std::io::BufWriter::new(fs::File::create(&out).unwrap());
    let mut n = 0usize;
    let mut yes = 0usize;
    for name in names {
        for c in &cands {
            let a = identity_file::is_temp_name_of(c, name);
            writeln!(f, "{}\t{}\t{}", esc(c.as_bytes()), esc(name.as_bytes()), a as u8).unwrap();
            n += 1;
            yes += a as usize;
        }
    }
    println!("QRN matcher: {n} pairs, {yes} true, written to {out}");
}
