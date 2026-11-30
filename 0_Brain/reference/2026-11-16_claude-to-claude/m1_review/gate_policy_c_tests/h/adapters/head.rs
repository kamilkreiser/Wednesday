//! QA-POLICY-C adapter (QC-1), tree head (827cc93) and every plant/mutant copy of it: as the head's classify wires it.
pub const HEAD: bool = true;
pub const UNBRACKET: bool = true;
pub fn scan_b(windows: &[(String, bool)], extra: Option<&(String, bool)>, a: &[String]) -> Option<(Vec<String>, u64, bool)> {
    let b = coagent_policy::shell::scan_free_text_unbracketed(windows, extra, a, coagent_policy::action::MAX_FREE_PIECES, coagent_policy::action::MAX_FREE_WORK);
    Some((b.pieces, b.work, b.over))
}
