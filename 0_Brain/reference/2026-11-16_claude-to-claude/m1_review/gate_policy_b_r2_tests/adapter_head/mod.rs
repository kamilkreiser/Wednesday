//! QA-POLICY-B-R2 adapter, tree head: scan B's own figures through the tree's public `shell::scan_free_text`.
//! UNBRACKET: the tree's classify adds commit 2's extra window (true at 8051c84 only).
pub const HEAD: bool = true;
pub const UNBRACKET: bool = true;
pub fn scan_b(windows: &[(String, bool)], a: &[String]) -> Option<(Vec<String>, u64, bool)> {
    let b = coagent_policy::shell::scan_free_text(
        windows,
        a,
        coagent_policy::action::MAX_FREE_PIECES,
        coagent_policy::action::MAX_FREE_WORK,
    );
    Some((b.pieces, b.work, b.over))
}
