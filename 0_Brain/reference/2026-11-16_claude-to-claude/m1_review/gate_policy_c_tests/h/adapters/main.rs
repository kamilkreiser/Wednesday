//! QA-POLICY-C adapter (QC-1), tree main (4aa9104): the second reading appended to the windows, as main's classify does.
pub const HEAD: bool = true;
pub const UNBRACKET: bool = true;
pub fn scan_b(windows: &[(String, bool)], extra: Option<&(String, bool)>, a: &[String]) -> Option<(Vec<String>, u64, bool)> {
    let mut w = windows.to_vec();
    w.extend(extra.cloned());
    let b = coagent_policy::shell::scan_free_text(&w, a, coagent_policy::action::MAX_FREE_PIECES, coagent_policy::action::MAX_FREE_WORK);
    Some((b.pieces, b.work, b.over))
}
