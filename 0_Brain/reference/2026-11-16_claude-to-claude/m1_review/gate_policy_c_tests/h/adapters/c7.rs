//! QA-POLICY-C adapter (QC-1), tree c7 (cd7b6fd): scan B over the windows; the tree has no second reading.
pub const HEAD: bool = true;
pub const UNBRACKET: bool = false;
pub fn scan_b(windows: &[(String, bool)], _extra: Option<&(String, bool)>, a: &[String]) -> Option<(Vec<String>, u64, bool)> {
    let b = coagent_policy::shell::scan_free_text(windows, a, coagent_policy::action::MAX_FREE_PIECES, coagent_policy::action::MAX_FREE_WORK);
    Some((b.pieces, b.work, b.over))
}
