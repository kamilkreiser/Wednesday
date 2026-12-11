#!/usr/bin/env python3
"""Red controls for the M1 relay / cli (brief section 5: "show the red control for each").

For every property under test this applies ONE targeted mutation that breaks exactly that property to
the source, runs the test(s) that must catch it, and requires them to FAIL ("RED"). The source is
restored from a backup in a `finally` block and verified byte-identical at the end. A mutation whose
anchor text is not found exactly once, or whose tests stay green, is reported as a PROBLEM and the
script exits non-zero.

Usage (from the repo root, with the toolchain env set as scripts/env.sh does):
    python3 crates/coagent-relay/red-controls/run.py            # everything except the dependency mutation
    python3 crates/coagent-relay/red-controls/run.py --only M05 M10
    python3 crates/coagent-relay/red-controls/run.py --with-dep # also the Cargo.toml dependency mutation
"""
import os, re, subprocess, sys, hashlib, shutil

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
R = "crates/coagent-relay/src/"
C = "crates/coagent-cli/src/"

# (id, test-no, property, file, old, new, cargo-args)
M = [
 ("M01", 1, "a frame for slot B is delivered only to slot B (mutation: deliver to the wrong slot)", R+"state.rs",
  "let dest = ch.slots[to_slot as usize]\n            .as_ref()\n            .and_then(|s| s.conn.clone());",
  "let dest = ch.slots[(to_slot as usize + 1) % 3]\n            .as_ref()\n            .and_then(|s| s.conn.clone());",
  ["-p","coagent-relay","--test","routing"]),
 ("M02", 1, "from_slot is stamped by the relay (mutation: trust the client's from_slot byte)", R+"server.rs",
  "                    self.id,\n                    slot,\n                    df.to_slot,", "                    self.id,\n                    df.from_slot,\n                    df.to_slot,",
  ["-p","coagent-relay","--test","routing"]),
 ("M03", 2, "mailbox is two-slot (mutation: allow a joiner when one is already there)", R+"state.rs",
  "if mb.joiner.is_some() {", "if false {", ["-p","coagent-relay","--test","mailbox"]),
 ("M04", 2, "mailbox is single-use (mutation: do not end the mailbox when a party disconnects)", R+"server.rs",
  "Mode::Mailbox(mb) => st.mailbox_end(*mb, self.id),", "Mode::Mailbox(_) => {}", ["-p","coagent-relay","--test","mailbox"]),
 ("M05", 2, "mailbox expires (mutation: sweeper never expires mailboxes)", R+"state.rs",
  ".filter(|(_, m)| clk.now >= m.expires)", ".filter(|(_, m)| clk.now >= m.expires && false)", ["-p","coagent-relay","--test","mailbox","a_mailbox_expires"]),
 ("M06", 3, "pin is enforced (mutation: verifier accepts any certificate)", R+"tls.rs",
  "let same = got\n            .0\n            .iter()\n            .zip(&self.pin.0)\n            .fold(0u8, |a, (x, y)| a | (x ^ y))\n            == 0;",
  "let same = got.0.len() == 32;", ["-p","coagent-relay","--test","pinning"]),
 ("M07", 3, "a pin mismatch is reported as such (mutation: flag never set)", R+"tls.rs",
  "self.mismatch.store(true, Ordering::SeqCst);", "self.mismatch.store(false, Ordering::SeqCst);", ["-p","coagent-relay","--test","pinning"]),
 ("M08", 4, "candidates fall through (mutation: only the first candidate is tried)", R+"client.rs",
  "for (index, c) in candidates.iter().enumerate() {", "for (index, c) in candidates.iter().enumerate().take(1) {", ["-p","coagent-relay","--test","candidates"]),
 ("M09", 4, "timeouts are reported as timeouts (mutation: timed_out always false)", R+"client.rs",
  "budget.as_millis()),\n                true,", "budget.as_millis()),\n                false,", ["-p","coagent-relay","--test","candidates"]),
 ("M10", 5, "oversize frames are cut at the WebSocket layer before allocation (mutation: no WS size limits)", R+"server.rs",
  ".max_message_size(Some(l.max_frame_bytes))\n        .max_frame_size(Some(l.max_frame_bytes))", ".max_message_size(None)\n        .max_frame_size(None)", ["-p","coagent-relay","--test","abuse","oversize"]),
 ("M11", 5, "per-connection frame budget (mutation: never charged)", R+"meter.rs",
  "if !i.conn_frames.take(now, 1) {", "if false {", ["-p","coagent-relay","--test","abuse","per_connection_frame_flood"]),
 ("M12", 5, "per-connection byte budget (mutation: never charged)", R+"meter.rs",
  "if !i.conn_bytes.take(now, n as u64) {", "if false {", ["-p","coagent-relay","--test","abuse","per_connection_byte_flood"]),
 ("M13", 5, "per-address frame budget (mutation: never charged)", R+"meter.rs",
  "if !self.ip.take_frame(now) {", "if false {", ["-p","coagent-relay","--test","abuse","per_ip_budget"]),
 ("M14", 5, "per-address connection cap (mutation: cap disabled)", R+"meter.rs",
  ">= self.limits.max_conns_per_ip {", ">= usize::MAX {", ["-p","coagent-relay","--test","abuse","connection_cap"]),
 ("M15", 5, "slow-loris deadline (mutation: partial messages never time out)", R+"meter.rs",
  "if now.duration_since(t) > deadline {", "if false {", ["-p","coagent-relay","--test","abuse","slow_loris"]),
 ("M16", 5, "idle timeout (mutation: never idle)", R+"meter.rs",
  "if now.duration_since(i.last_rx) > idle {", "if false {", ["-p","coagent-relay","--test","abuse","silent_client"]),
 ("M17", 5, "handshake time budget (mutation: one hour)", R+"server.rs",
  "tokio::time::timeout(sh.limits.handshake_timeout, hs)", "tokio::time::timeout(std::time::Duration::from_secs(3600), hs)", ["-p","coagent-relay","--test","abuse","handshake"]),
 ("M18", 5, "handshake byte budget (mutation: unlimited)", R+"meter.rs",
  "if self.handshake_read.fetch_add(n, Ordering::SeqCst) + n > self.handshake_max {", "if false {", ["-p","coagent-relay","--test","abuse","handshake"]),
 ("M19", 5, "DQ7 revised: a full pair buffer never cuts the receiver (mutation: cut it again)", R+"state.rs",
  "if frames >= l.pair_max_frames || bytes + len > l.pair_max_bytes {",
  "if frames >= l.pair_max_frames || bytes + len > l.pair_max_bytes {\n                if let Some(c) = ch.slots[to_slot as usize].as_ref().and_then(|s| s.conn.as_ref()) {\n                    c.cut(CutReason::NeverAcks);\n                }",
  ["-p","coagent-relay","--test","abuse","--","back_pressures"]),
 ("M20", 5, "per-pair buffer cap (mutation: no cap, memory unbounded)", R+"state.rs",
  "if frames >= l.pair_max_frames || bytes + len > l.pair_max_bytes {", "if false {",
  ["-p","coagent-relay","--test","abuse","--","offline_slot","back_pressures"]),
 ("M21", 6, "decoder allocates only within the cap (mutation: decode_data wastes 512 KiB)", R+"frame.rs",
  "if buf.len() < DATA_HEADER_LEN {", "let _waste = vec![7u8; 2 * crate::limits::MAX_FRAME_BYTES];\n    if buf.len() < DATA_HEADER_LEN {", ["-p","coagent-relay","--test","fuzz_decode"]),
 ("M22", 6, "decoder never panics (mutation: short-frame check removed, buf[0] indexes an empty slice)", R+"frame.rs",
  "if buf.len() < DATA_HEADER_LEN {", "if false {", ["-p","coagent-relay","--test","fuzz_decode"]),
 ("M23", 7, "the log never holds a payload (mutation: payload written to the log)", R+"server.rs",
  "self.account(r.is_ok(), df.payload.len());", "self.account(r.is_ok(), df.payload.len());\n                (self.sh.log)(&format!(\"data {:?}\", df.payload));", ["-p","coagent-relay","--test","hygiene","the_log"]),
 ("M24", 7, "the log never holds a full channel id (mutation: full id logged)", R+"server.rs",
  "self.id,\n                            chan_id.short()\n                        ));\n                        self.mode = Mode::Chan(chan_id, slot);",
  "self.id,\n                            crate::frame::to_hex(&chan_id.0)\n                        ));\n                        self.mode = Mode::Chan(chan_id, slot);", ["-p","coagent-relay","--test","hygiene","the_log"]),
 ("M27", 5, "outbound queue is bounded in BYTES (mutation: only the item count bounds it)", R+"state.rs",
  "if mine > self.budget.conn_cap\n            || all > self.budget.total_cap\n            || self.tx.try_send(o).is_err()\n        {", "if self.tx.try_send(o).is_err() {",
  ["-p","coagent-relay","--lib","acks_everything_but_never_reads"]),
 ("M25", "bind", "loopback only unless the flag is given (mutation: any address allowed)", R+"server.rs",
  "addr.ip().is_loopback() || allow_non_loopback", "true", ["-p","coagent-relay","--test","upgrade","--lib","--","only_loopback","non_loopback_bind"]),
 ("M30", 9, "CLI exits cleanly on SIGINT (mutation: signal never awaited)", C+"relay_cmd.rs",
  "w = wait_for_signal() => w,", "w = std::future::pending::<&'static str>() => w,", ["-p","coagent-cli","--test","cli","relay_starts"]),
 ("M31", 9, "CLI prints the fingerprint (mutation: label changed)", C+"relay_cmd.rs",
  'println!("fingerprint: {}", h.fingerprint());', 'println!("fp: {}", h.fingerprint());', ["-p","coagent-cli","--test","cli","relay_starts"]),
 ("M32", 9, "CLI leaves no temp file (mutation: writes one)", C+"relay_cmd.rs",
  "print_banner(&handle, &opts);", 'let _ = std::fs::write(std::env::temp_dir().join("coagent-relay.tmp"), b"x");\n    print_banner(&handle, &opts);', ["-p","coagent-cli","--test","cli","relay_starts"]),
 ("M33", "cli", "--version says beta (not independently reviewed) (mutation: text removed)", C+"lib.rs",
  '"coagent {} beta (not independently reviewed)"', '"coagent {} release"', ["-p","coagent-cli","--test","cli","version"]),
 ("M34", "cli", "doctor net admits it cannot test reachability (mutation: sentence removed)", C+"doctor.rs",
  '"This reports only what can be determined on THIS machine. It CANNOT test whether anyone"', '"This reports what it can. It does test whether anyone"', ["-p","coagent-cli","--lib","report_says"]),
 ("M35", "cli", "doctor net classifies private addresses (mutation: RFC 1918 check removed)", C+"doctor.rs",
  "} else if a.is_private() {", "} else if false {", ["-p","coagent-cli","--lib","address_classes"]),
 ("M36", "cli", "relay defaults to loopback (mutation: default 0.0.0.0)", C+"args.rs",
  "listen: SocketAddr::from(([127, 0, 0, 1], 0)),", "listen: SocketAddr::from(([0, 0, 0, 0], 0)),", ["-p","coagent-cli","--lib","commands"]),
 ("M40", "G1", "a full channel table evicts a pending channel (mutation: nothing is ever evicted)", R+"state.rs",
  "&& !self.evict_pending_channel() {", "&& false {", ["-p","coagent-relay","--lib","a_full_table_evicts"]),
 ("M41", "G1", "gate G1 attack: one address takes every channel (mutation: no eviction)", R+"state.rs",
  "if self.channels.len() >= self.limits.max_channels && !self.evict_pending_channel() {",
  "if self.channels.len() >= self.limits.max_channels {", ["-p","coagent-relay","--test","gate_attacks","g1_"]),
 ("M42", "G1", "per-address cap on live channels (mutation: cap disabled)", R+"state.rs",
  ">= self.limits.max_channels_per_ip", ">= usize::MAX", ["-p","coagent-relay","--lib","live_channels"]),
 ("M43", "G1", "per-address cap on mailboxes (mutation: cap disabled)", R+"state.rs",
  ">= self.limits.max_mailboxes_per_ip", ">= usize::MAX", ["-p","coagent-relay","--lib","so_many_mailboxes"]),
 ("M44", "G1", "short life for a channel that never got a slot (mutation: no pending TTL)", R+"state.rs",
  "if !ch.registered && clk.now.saturating_duration_since(ch.created) > pending_ttl {", "if false {",
  ["-p","coagent-relay","--lib","pending_channels_are_forgotten"]),
 ("M46", "G3", "control frames do not restart the slow-loris clock (mutation: they do)", R+"meter.rs",
  "if !self.data_message_unfinished() {", "if true {", ["-p","coagent-relay","--test","gate_attacks","--lib","--","g3_","control_frames_inside"]),
 ("M47", "G3", "fragmentation tracker (mutation: a data frame never opens a fragmented message)", R+"meter.rs",
  "self.in_frag = !fin;", "self.in_frag = false;", ["-p","coagent-relay","--lib","tracker_follows"]),
 ("M48", "G4", "pair_seq must increase (mutation: check removed)", R+"state.rs",
  ".is_some_and(|last| pair_seq <= *last)", ".is_some_and(|last| false && pair_seq <= *last)",
  ["-p","coagent-relay","--test","gate_attacks","--lib","--","g4_","pair_seq_must_increase"]),
 ("M49", "R1", "chan_data checks the calling connection holds the slot (mutation: check removed)", R+"state.rs",
  "if !self.holds(id, from_slot, conn_id) {", "if false {", ["-p","coagent-relay","--lib","token_rotation_evicts"]),
 ("M50", "R1", "chan_ack checks the calling connection holds the slot (mutation: check removed)", R+"state.rs",
  "if self.holds(id, me, conn_id) {", "if true {", ["-p","coagent-relay","--lib","token_rotation_evicts"]),
 ("M51", "T2", "token rotation evicts the old holder (mutation: it is detached but not cut)", R+"state.rs",
  "if let Some(c) = old {\n                                c.cut(CutReason::Retired);\n                            }", "if let Some(c) = old {\n                                let _ = &c;\n                            }",
  ["-p","coagent-relay","--lib","--test","hardening","--","token_rotation_evicts","rotating_a_slot_token"]),
 ("M52", "T1", "per-address control-op budget (mutation: never charged)", R+"server.rs",
  "if self.meter.ip().take_op(Instant::now()) {", "if true {", ["-p","coagent-relay","--test","hardening","control_op_budget"]),
 ("M53", "T1", "channel-table cap with every channel live (mutation: cap removed)", R+"state.rs",
  "if self.channels.len() >= self.limits.max_channels && !self.evict_pending_channel() {", "if false {",
  ["-p","coagent-relay","--test","hardening","channel_table_cap"]),
 ("M54", "T1", "relay-wide connection cap (mutation: cap removed)", R+"server.rs",
  ">= sh.limits.max_conns_total {", ">= usize::MAX {", ["-p","coagent-relay","--test","hardening","connection_cap"]),
 ("M55", "I1", "IPC single-instance guard is a lock (mutation: the lock is never actually taken)", "crates/coagent-ipc/src/unix.rs",
  "match f.try_lock() {", "match Ok::<(), TryLockError>(()) {", ["-p","coagent-ipc","--test","gate_ipc","--lib","--","i1_","lock_file_is_the_guard"]),
 ("M56", "I1", "IPC refuses a symlinked lock file (mutation: check removed)", "crates/coagent-ipc/src/unix.rs",
  "if md.file_type().is_symlink() {\n                return Err(IpcError::PathIsSymlink {\n                    path: lp.to_path_buf(),", "if false {\n                return Err(IpcError::PathIsSymlink {\n                    path: lp.to_path_buf(),",
  ["-p","coagent-ipc","--lib","--","symlink_at_the_lock_path"]),
 ("M57", "N6", "recv_json_line with max_bytes = usize::MAX does not overflow (mutation: plain + 1)", "crates/coagent-ipc/src/stream.rs",
  "max_bytes.saturating_add(1) - stream.pending.len()", "max_bytes + 1 - stream.pending.len()", ["-p","coagent-ipc","--lib","usize_max"]),
 ("M58", "N1", "non-UTF-8 argument is a usage error (mutation: args() panics instead)", C+"main.rs",
  "std::env::args_os().skip(1)", "std::env::args().skip(1).map(std::ffi::OsString::from)", ["-p","coagent-cli","--test","cli","non_utf8"]),
 ("M59", "N2", "non-loopback relay cannot silence its hosting line (mutation: check removed)", C+"args.rs",
  "&& !(1..=MAX_NON_LOOPBACK_STATUS_SECS).contains(&o.status_secs)", "&& false", ["-p","coagent-cli","--test","cli","--lib","--","cannot_turn","refusals"]),
 ("M60", "G2", "reservation holds back the unused guarantee of EXISTING channels (mutation: term dropped)", R+"state.rs",
  "existing.saturating_add(absent.saturating_mul(g))", "absent.saturating_mul(g)", ["-p","coagent-relay","--lib","--","reservation_boundaries","reservation_invariant","a_refused_frame"]),
 ("M61", "G2", "reservation holds back the guarantee of channels not yet created (mutation: term dropped)", R+"state.rs",
  "existing.saturating_add(absent.saturating_mul(g))", "existing", ["-p","coagent-relay","--lib","--test","gate_attacks","--","reservation_boundaries","reservation_invariant","g2_"]),
 ("M62", "G2", "guarantee is total / (2 * max_channels) (mutation: total / max_channels)", R+"state.rs",
  "self.limits.total_buffer_bytes / (2 * self.limits.max_channels.max(1))", "self.limits.total_buffer_bytes / (self.limits.max_channels.max(1))",
  ["-p","coagent-relay","--lib","--","reservation_boundaries","reservation_invariant"]),
 ("M64", "G2", "spare above the guarantee is admitted exactly at the limit (mutation: < instead of <=)", R+"state.rs",
  "self.buffered_bytes + len + self.reserved_for_others(id) <= self.limits.total_buffer_bytes", "self.buffered_bytes + len + self.reserved_for_others(id) < self.limits.total_buffer_bytes",
  ["-p","coagent-relay","--lib","--","reservation_boundaries"]),
 ("M65", "G2", "gate G2 and G2-r2a: no reservation, first come first served (mutation: spare check ignores others' guarantees)", R+"state.rs",
  "self.buffered_bytes + len + self.reserved_for_others(id) <= self.limits.total_buffer_bytes", "self.buffered_bytes + len <= self.limits.total_buffer_bytes",
  ["-p","coagent-relay","--lib","--test","gate_attacks","--","g2_","reservation_boundaries","r2_g2_attacker_forces","a_refused_frame"]),
 ("M66", "G1", "eviction ranks owners by PENDING channels (mutation: counts live ones too)", R+"state.rs",
  "for c in self.channels.values().filter(|c| !c.registered) {", "for c in self.channels.values() {",
  ["-p","coagent-relay","--lib","--","a_busy_honest_address","r2_g1_eviction_targets"]),
 ("M67", "T-r2a", "eviction choice never depends on hash-map order (mutation: id tie-break removed)", R+"state.rs",
  "std::cmp::Reverse(**id),", "0u8,", ["-p","coagent-relay","--lib","--","eviction_victim_is_deterministic"]),
 ("M68", "G4", "token rotation resets the slot's counters and mail (mutation: rotation no longer forgets)", R+"state.rs",
  "if let Some(had_conn) = rotated {", "if let Some(had_conn) = rotated.filter(|_| false) {",
  ["-p","coagent-relay","--lib","--","token_rotation_evicts","r2_g4_rotation"]),
 ("M69", "I1", "a deleted lock file cannot make a live socket look stale (mutation: exclusive directory lock always granted)", "crates/coagent-ipc/src/unix.rs",
  "match dir_lock.try_lock() {", "match Ok::<(), TryLockError>(()) {", ["-p","coagent-ipc","--test","gate_r2_ipc","--","r2_i1_live_listener"]),
 ("M70", "I1", "X16 lock re-check compares inodes (mutation: comparison removed)", "crates/coagent-ipc/src/unix.rs",
  "if md.file_type().is_file() && (md.dev(), md.ino()) == (mine.dev(), mine.ino()) =>", "if md.file_type().is_file() =>",
  ["-p","coagent-ipc","--lib","--","a_lock_on_a_replaced_inode"]),
 ("M71", "I1", "X17 Drop unlinks only our own lock file (mutation: inode check removed)", "crates/coagent-ipc/src/unix.rs",
  "if md.file_type().is_file() && (md.dev(), md.ino()) == self.lock_identity {", "if md.file_type().is_file() {",
  ["-p","coagent-ipc","--lib","--","drop_does_not_unlink_a_lock_path"]),
 ("M72", "I1", "X20 lock file must be ours (mutation: owner check removed)", "crates/coagent-ipc/src/unix.rs",
  "check_owner(lp, md.uid(), our_uid).map_err(io::Error::from)", "Ok(())", ["-p","coagent-ipc","--lib","--","a_lock_file_owned_by_someone_else"]),
 ("M73", "I1", "I-r2b exhausted retries are the retryable AddrInUse (mutation: Other again)", "crates/coagent-ipc/src/unix.rs",
  "    Err(IpcError::AddrInUse {\n        path: path.to_path_buf(),\n    }\n    .into())\n}\n\n/// A listening local-IPC endpoint.", "    Err(io::Error::other(\"retries exhausted\"))\n}\n\n/// A listening local-IPC endpoint.",
  ["-p","coagent-ipc","--lib","--","exhausted_retries_report"]),
 # ---- RELAY-IDENTITY seat (brief 2026-11-17, section 5.2) ----
 ("M80", "ID1", "default is fresh (mutation: a default start uses a fixed identity file in its working directory)", C+"relay_cmd.rs",
  "IdentitySource::Fresh => Ok((None, None)),",
  'IdentitySource::Fresh => file_identity(Path::new("fixed-relay.identity"), opts.listen).await.map(|(i, _)| (i, None)),',
  ["-p","coagent-cli","--test","identity_cli","default_starts_are_fresh"]),
 ("M81", "ID1", "banner unchanged by default (mutation: a default run prints an identity: line)", C+"relay_cmd.rs",
  "IdentitySource::Fresh => Ok((None, None)),", 'IdentitySource::Fresh => Ok((None, Some("identity: fresh".to_string()))),',
  ["-p","coagent-cli","--test","identity_cli","default_starts_are_fresh"]),
 ("M82", "ID1", "no file by default (mutation: a default run writes a file)", C+"relay_cmd.rs",
  "IdentitySource::Fresh => Ok((None, None)),", 'IdentitySource::Fresh => { let _ = std::fs::write("relay.identity", b"x"); Ok((None, None)) }',
  ["-p","coagent-cli","--test","identity_cli","default_starts_are_fresh"]),
 ("M83", "ID2", "pin survives a restart (mutation: import regenerates the certificate from the key)", R+"tls.rs",
  "let cert = CertificateDer::from(cert.to_vec());",
  "let cert = { let _ = cert; let kp = rcgen::KeyPair::try_from(key).map_err(|_| IdentityBlobError::UnusableKey)?; rcgen::CertificateParams::new(Vec::<String>::new()).map_err(|_| IdentityBlobError::UnusableCertificate)?.self_signed(&kp).map_err(|_| IdentityBlobError::UnusableCertificate)?.der().clone() };",
  ["-p","coagent-cli","--test","identity_cli","a_saved_identity_survives"]),
 ("M84", "ID2", "file untouched on load (mutation: the second start rewrites the file)", C+"identity_file.rs",
  "Ok(md) => load_checked(path, &md, uid).map(|id| (id, Outcome::Loaded, removed)),",
  "Ok(md) => load_checked(path, &md, uid).map(|id| { let _ = std::fs::write(path, id.to_blob().unwrap().as_bytes()); (id, Outcome::Loaded, removed) }),",
  ["-p","coagent-cli","--test","identity_cli","a_saved_identity_survives"]),
 ("M85", "ID3", "created 0600 (mutation: created with group and other read bits)", C+"identity_file.rs",
  ".mode(0o600)", ".mode(0o644)", ["-p","coagent-cli","--test","identity_cli","a_created_identity_file"]),
 ("M86", "ID3", "no temporary file left (mutation: the temporary name is never removed)", C+"identity_file.rs",
  "let _ = std::fs::remove_file(&self.0);", "let _ = &self.0;", ["-p","coagent-cli","--test","identity_cli","a_created_identity_file"]),
 ("M87", "ID4", "never overwritten (mutation: rename(2) instead of link(2), which replaces an existing name)", C+"identity_file.rs",
  "match fs::hard_link(&tmp.0, path) {", "match fs::rename(&tmp.0, path) {", ["-p","coagent-cli","--test","identity_file","create_never_replaces"]),
 ("M88", "ID4", "never repaired (mutation: a refused load sets the mode to 0600)", C+"identity_file.rs",
  "return Err(FileError::FileOpen {",
  "let _ = std::fs::set_permissions(path, <std::fs::Permissions as std::os::unix::fs::PermissionsExt>::from_mode(0o600));\n        return Err(FileError::FileOpen {",
  ["-p","coagent-cli","--test","identity_cli","never_repaired"]),
 ("M89", "ID5", "parent directory open to others is refused (mutation: check removed)", C+"identity_file.rs",
  "if dmode & 0o077 != 0 {", "if false {", ["-p","coagent-cli","--test","identity_cli","refused_parent_open"]),
 ("M90", "ID5", "a symbolic link is never followed (mutation: metadata follows the link)", C+"identity_file.rs",
  "match fs::symlink_metadata(path) {", "match fs::metadata(path) {", ["-p","coagent-cli","--test","identity_cli","refused_symbolic_link"]),
 ("M91", "ID5", "a file open to group or others is refused (mutation: check removed)", C+"identity_file.rs",
  "if mode & 0o077 != 0 {", "if false {", ["-p","coagent-cli","--test","identity_cli","refused_file_open_to"]),
 ("M92", "ID5", "a file owned by another user id is refused (mutation: check removed)", C+"identity_file.rs",
  "if md.uid() != uid {", "if false {", ["-p","coagent-cli","--test","identity_file","owned_by_another"]),
 ("M93", "ID5", "the size is checked before reading (mutation: pre-read check removed; only the post-read bound remains)", C+"identity_file.rs",
  "if md.len() > IDENTITY_FILE_MAX {", "if false {", ["-p","coagent-cli","--test","identity_file","over_the_cap_is_refused_before_reading"]),
 ("M94", "ID6", "the first line is checked (mutation: the header's bytes are skipped unread)", R+"tls.rs",
  "let rest = blob_header(blob)?;", "let rest = blob.get(IDENTITY_BLOB_HEADER.len()..).unwrap_or_default();",
  ["-p","coagent-relay","--test","identity_blob","wrong_first_line"]),
 ("M95", "ID6", "trailing bytes are refused (mutation: accepted)", R+"tls.rs",
  "if !rest.is_empty() {", "if false {", ["-p","coagent-relay","--test","identity_blob","trailing_bytes"]),
 ("M96", "ID6", "the key must belong to the certificate, before anything listens (mutation: check removed)", R+"tls.rs",
  "key_belongs_to_certificate(cert, key)?;", "", ["-p","coagent-relay","--test","identity_blob","a_key_that_does_not_belong"]),
 ("M97", "ID8", "standard input has a deadline (mutation: one day)", C+"identity_stdin.rs",
  "tokio::time::timeout(deadline, rx)", "tokio::time::timeout(Duration::from_secs(86_400), rx)",
  ["-p","coagent-cli","--test","identity_file","--test","identity_cli","stdin_with_nothing_written"]),
 ("M98", "ID8", "standard input is read to at most the cap plus one (mutation: uncapped)", C+"identity_stdin.rs",
  "let mut limited = counted.take(IDENTITY_BLOB_MAX as u64 + 1);", "let mut limited = counted.take(u64::MAX);",
  ["-p","coagent-cli","--test","identity_file","--test","identity_cli","stdin_flood"]),
 ("M99", "ID9", "the two identity options are exclusive (mutation: both accepted, the last wins)", C+"args.rs",
  "if *slot != IdentitySource::Fresh {", "if false {", ["-p","coagent-cli","--test","identity_cli","both_identity_options"]),
 ("M100", "ID10", "no key in any output (mutation: the refused blob is printed in the error)", C+"relay_cmd.rs",
  '.map_err(|e| format!("the identity on standard input was refused: {e}"))?;', '.map_err(|e| format!("the identity on standard input was refused: {e} {blob:?}"))?;',
  ["-p","coagent-cli","--test","identity_cli","a_mismatched_key_is_refused_before"]),
 ("M101", "ID5", "the opened file is the inode that was checked (mutation: comparison removed)", C+"identity_file.rs",
  "if (fmd.dev(), fmd.ino()) != (md.dev(), md.ino()) {", "if false {", ["-p","coagent-cli","--test","identity_file","replaced_after_its_check"]),
 ("M102", "ID6", "an empty part is refused as empty (mutation: zero length allowed)", R+"tls.rs",
  "if len == 0 {", "if false {", ["-p","coagent-relay","--test","identity_blob","an_empty_certificate_or_key"]),
 ("M103", "ID6", "a length is checked against the remaining bytes before slicing (mutation: check removed)", R+"tls.rs",
  "if len > rest.len() {", "if false {", ["-p","coagent-relay","--test","identity_blob","--","truncated_at_every","runs_past_the_end"]),
 ("M104", "ID6", "the import cap comes first (mutation: removed)", R+"tls.rs",
  "if blob.len() > IDENTITY_BLOB_MAX {", "if false {", ["-p","coagent-relay","--test","identity_blob","over_the_cap"]),
 ("M105", "ID5", "a parent directory owned by another user id is refused (mutation: check removed)", C+"identity_file.rs",
  "if dmd.uid() != uid {", "if false {", ["-p","coagent-cli","--test","identity_file","owned_by_another"]),
 ("M106", "ID5", "a symbolic link is named as such (mutation: the link test removed, so it falls to 'not a regular file')", C+"identity_file.rs",
  "if ft.is_symlink() {", "if false {", ["-p","coagent-cli","--test","identity_cli","refused_symbolic_link"]),
 # ---- RELAY-IDENTITY addendum 1 (gate return) ----
 ("M107", "A1-F2", "a damaged certificate never loads as a different identity (mutation: certificate hash not checked)", R+"tls.rs",
  "if sha256(cert) != *stored_hash {", "if false {",
  ["-p","coagent-relay","--test","identity_blob","--","every_single_byte_change","a_certificate_that_does_not_match"]),
 ("M108", "A1-F3", "leftover temporary files of a killed start are removed (mutation: cleanup skipped)", C+"identity_file.rs",
  "let removed = remove_leftovers(path, uid)?;", "let removed = 0;",
  ["-p","coagent-cli","--test","identity_cli","--","leftover_temporary_files","a_killed_create"]),
 ("M109", "A1-F3", "a suspicious leftover is left alone and refuses the start (mutation: removed like the others)", C+"identity_file.rs",
  "if let Some(why) = why {", "if let Some(why) = why.filter(|_| false) {",
  ["-p","coagent-cli","--test","identity_cli","a_suspicious_leftover"]),
 ("M110", "A1-F4", "standard input is consumed at most to cap+1 at the descriptor (mutation: std's buffered Stdin again)", C+"relay_cmd.rs",
  "                stdin,\n", "                std::io::stdin(),\n",
  ["-p","coagent-cli","--test","identity_cli","stdin_is_consumed_at_most"]),
 ("M111", "A1-F5", "the loopback rule comes before identity work (mutation: early check removed)", C+"relay_cmd.rs",
  "if !bind_allowed(opts.listen, opts.allow_non_loopback) {", "if false {",
  ["-p","coagent-cli","--test","identity_cli","a_refused_non_loopback_start"]),
 ("M112", "A1-G08", "a FIFO at the path is refused without blocking (mutation: regular-file check removed)", C+"identity_file.rs",
  "if !ft.is_file() {", "if false {", ["-p","coagent-cli","--test","identity_cli","refused_fifo"]),
 ("M113", "A1-G13", "the opened descriptor is checked again (mutation: re-check removed)", C+"identity_file.rs",
  "check_file(path, &fmd, uid)?;", "", ["-p","coagent-cli","--test","identity_file","the_opened_file_is_checked_again"]),
 ("M114", "A1-G14", "the temporary file is exclusive (mutation: create+truncate, follows a planted link)", C+"identity_file.rs",
  ".create_new(true)", ".create(true).truncate(true)", ["-p","coagent-cli","--test","identity_file","the_temporary_file_is_exclusive"]),
 ("M115", "A1-G37", "the import cap is exactly 16 KiB (mutation: > becomes >=)", R+"tls.rs",
  "if blob.len() > IDENTITY_BLOB_MAX {", "if blob.len() >= IDENTITY_BLOB_MAX {",
  ["-p","coagent-relay","--test","identity_blob","the_import_cap_is_exactly"]),
 # ---- RELAY-IDENTITY addendum 2 (notes before merge) ----
 ("M116", "A2-R2-1", "a removed leftover is reported even when the start is then refused (mutation: no report)", C+"identity_file.rs",
  "if removed > 0 {", "if false {", ["-p","coagent-cli","--test","identity_cli","reported_even_when_the_start_is_refused"]),
 ("M117", "A2-N20", "a leftover owned by another user id is kept (mutation: leftover owner check removed)", C+"identity_file.rs",
  "} else if left.uid() != uid {", "} else if false {", ["-p","coagent-cli","--test","identity_file","a_leftover_owned_by_another"]),
 ("M118", "A2-N21", "a leftover with an other-bit is kept (mutation: only group bits checked)", C+"identity_file.rs",
  "} else if left.mode() & 0o077 != 0 {", "} else if left.mode() & 0o070 != 0 {", ["-p","coagent-cli","--test","identity_cli","a_leftover_open_to_others"]),
 ("M119", "A2-N24", "the cleanup runs only after the folder check (mutation: cleanup first)", C+"identity_file.rs",
  "    check_parent(dir, &dmd, uid)?;\n    let removed = remove_leftovers(path, uid)?;", "    let removed = remove_leftovers(path, uid)?;\n    check_parent(dir, &dmd, uid)?;",
  ["-p","coagent-cli","--test","identity_cli","a_start_aimed_at_an_open_folder"]),
 ("M120", "A2-N36", "the early address refusal honours --allow-non-loopback (mutation: flag ignored)", C+"relay_cmd.rs",
  "if !bind_allowed(opts.listen, opts.allow_non_loopback) {", "if !bind_allowed(opts.listen, false) {",
  ["-p","coagent-cli","--test","identity_cli","the_early_address_refusal_honours"]),
 ("M121", "PC", "lane PAIR-CODE: the learning connect returns the certificate the relay presented (mutation: the learning verifier records a constant fingerprint)", R+"tls.rs",
  "*slot = Some(presented);", "*slot = Some(Fingerprint([7; 32]));",
  ["-p","coagent-relay","--test","learn_pin"]),
 # lane RELAY-NOTES
 ("M122", "RN-A1", "a receiver that stops reading is cut by the write timeout (mutation: the write timeout is an hour; opposite: control_a_receiver_that_reads_and_acknowledges_is_not_cut stays green)", R+"server.rs",
  "match tokio::time::timeout(self.sh.limits.write_timeout, self.ws.send(m)).await {", "match tokio::time::timeout(Duration::from_secs(3600), self.ws.send(m)).await {",
  ["-p","coagent-relay","--test","rn_slow_reader","a_receiver_that_stops_reading"]),
 ("M123", "RN-A2-N07", "a CR LF version-3 first line is refused as an unknown version (mutation: the CR LF v3 line accepted; opposite: the exported blob still loads)", R+"tls.rs",
  "if line == IDENTITY_BLOB_HEADER {", "if line == IDENTITY_BLOB_HEADER || line == b\"coagent-relay-identity v3\\r\\n\" {",
  ["-p","coagent-relay","--test","rn_identity_blob"]),
 ("M124", "RN-A2-N26", "a leftover that cannot be removed refuses the start (mutation: the removal error ignored; opposite: a removable leftover is removed, leftover_temporary_files_*)", C+"identity_file.rs",
  'failed = Some(io_err("remove the leftover temporary file", p)(e));', "{}",
  ["-p","coagent-cli","--test","rn_identity_notes","a_leftover_that_cannot_be_removed"]),
 ("M125", "RN-A2-N33", "the standard-input deadline reports how many bytes arrived (mutation: it reports 0; opposite: stdin_with_nothing_written_* still reports 0)", C+"identity_stdin.rs",
  "bytes_read: counter.load(Ordering::SeqCst),", "bytes_read: 0,",
  ["-p","coagent-cli","--test","rn_identity_notes","the_stdin_deadline_reports"]),
 ("M126", "RN-A4a", "a leftover in another letter case is removed only when the file system confirms one file (mutation: the inode confirmation removed; opposite: the confirmed case of a_start_in_another_letter_case_* stays green)", C+"identity_file.rs",
  "if !confirmed {", "if false {",
  ["-p","coagent-cli","--test","rn_identity_notes","an_unconfirmed_leftover"]),
 ("M127", "RN-X3", "a leftover of another file in another letter case is kept, needs TMPDIR on a case-sensitive file system (mutation: the device-and-inode comparison removed; opposite: the hard-link phase at the start of the same test, one file under both spellings, still removes its leftover)", C+"identity_file.rs",
  "&& (a.dev(), a.ino()) == (b.dev(), b.ino())", "&& true",
  ["-p","coagent-cli","--test","rn_identity_notes","a_leftover_of_another_file"]),
 ("M128", "RN-X2", "a start through a link keeps the leftover of the real file, needs TMPDIR on a case-sensitive file system (mutation: the given spelling's metadata follows links; opposite: a_leftover_whose_spelling_is_a_symbolic_link_is_kept stays green)", C+"identity_file.rs",
  "fs::symlink_metadata(path),", "fs::metadata(path),",
  ["-p","coagent-cli","--test","rn_identity_notes","a_start_through_a_link"]),
 ("M129", "RN-X6", "the public matcher does not accept another letter case (mutation: it accepts any letter case; opposite: the exact name is still accepted, the first assert of the same test)", C+"identity_file.rs",
  "temp_name_base(candidate.as_bytes(), name.as_bytes()) == Some(name.as_bytes())", "temp_name_base(candidate.as_bytes(), name.as_bytes()).is_some()",
  ["-p","coagent-cli","--test","rn_identity_notes","the_public_matcher"]),
]
DEP = ("M26", 7, "relay does not depend on the CORE crates (mutation: coagent-proto added to its Cargo.toml)", "crates/coagent-relay/Cargo.toml",
  "[dependencies]\n", "[dependencies]\ncoagent-proto = { path = \"../coagent-proto\" }\n",
  ["-p","coagent-relay","--test","hygiene","the_relay_does_not_depend"])

def sh(cmd, **kw):
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, **kw)

def digest(p):
    return hashlib.sha256(open(os.path.join(ROOT, p), "rb").read()).hexdigest()

def run_one(mid, tno, prop, rel, old, new, args, lock=False):
    path = os.path.join(ROOT, rel)
    orig = open(path, encoding="utf-8").read()
    lockp = os.path.join(ROOT, "Cargo.lock")
    lock_orig = open(lockp, encoding="utf-8").read()
    n = orig.count(old)
    if n != 1:
        return ("PROBLEM", f"anchor found {n} times (need exactly 1)", [])
    try:
        open(path, "w", encoding="utf-8").write(orig.replace(old, new, 1))
        if lock:
            sh(["cargo", "metadata", "--offline", "--format-version", "1"])
        r = sh(["cargo", "test", "--locked"] + args, timeout=900)
        out = r.stdout + r.stderr
        failed = re.findall(r"^test (\S+) \.\.\. FAILED", out, re.M)
        if r.returncode != 0 and not failed and ("error[" in out or "could not compile" in out):
            return ("PROBLEM", "mutation does not compile; not a valid red control", [])
        if r.returncode != 0:
            filters = []
            after = False
            prev = ""
            for a in args:
                if a == "--":
                    after = True
                elif after:
                    filters.append(a)
                elif not a.startswith("-") and prev not in ("-p", "--test"):
                    filters.append(a)
                prev = a
            if not failed:
                return ("PROBLEM", "non-zero exit without a failed test (crash or setup failure): not a valid red control", [])
            if filters and not any(f in name for f in filters for name in failed):
                return ("PROBLEM", "the tests that failed are not the ones named for this property: " + "; ".join(failed[:3]), failed)
            return ("RED", "", failed)
        return ("STILL GREEN", "the tests did not notice the mutation", [])
    finally:
        open(path, "w", encoding="utf-8").write(orig)
        open(lockp, "w", encoding="utf-8").write(lock_orig)

def main():
    only = None
    if "--only" in sys.argv:
        only = set(sys.argv[sys.argv.index("--only") + 1:])
    muts = list(M) + ([DEP] if "--with-dep" in sys.argv else [])
    files = sorted({m[3] for m in muts} | {"Cargo.lock"})
    before = {f: digest(f) for f in files}
    problems = 0
    for (mid, tno, prop, rel, old, new, args) in muts:
        if only and mid not in only:
            continue
        status, note, failed = run_one(mid, tno, prop, rel, old, new, args, lock=(mid == "M26"))
        print(f"[{status:11}] {mid} (test {tno}) {prop}")
        if failed:
            print("              caught by: " + "; ".join(failed[:4]) + (" ..." if len(failed) > 4 else ""))
        if note:
            print("              " + note)
        sys.stdout.flush()
        if status != "RED":
            problems += 1
    after = {f: digest(f) for f in files}
    if before != after:
        print("PROBLEM: a source file differs after the run; restore with git checkout")
        problems += 1
    else:
        print("sources restored byte-for-byte")
    print("red controls: %s" % ("ALL RED" if problems == 0 else f"{problems} PROBLEM(S)"))
    sys.exit(1 if problems else 0)

main()
