//! QA-POLICY-C adapter (QC-1), tree b5 (5cab5e4): there is no scan B.
pub const HEAD: bool = false;
pub const UNBRACKET: bool = false;
pub fn scan_b(_windows: &[(String, bool)], _extra: Option<&(String, bool)>, _a: &[String]) -> Option<(Vec<String>, u64, bool)> {
    None
}
