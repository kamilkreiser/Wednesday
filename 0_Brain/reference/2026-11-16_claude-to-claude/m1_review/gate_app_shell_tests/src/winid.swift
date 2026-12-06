// Print on-screen windows of one process id: "<window number>\t<layer>\t<name>\t<w>x<h>"
import CoreGraphics
import Foundation
let pid = Int32(CommandLine.arguments[1])!
let list = CGWindowListCopyWindowInfo([.optionAll], kCGNullWindowID) as! [[String: Any]]
for w in list where (w[kCGWindowOwnerPID as String] as? Int32) == pid {
  let num = w[kCGWindowNumber as String] as? Int ?? -1
  let layer = w[kCGWindowLayer as String] as? Int ?? -1
  let name = w[kCGWindowName as String] as? String ?? ""
  let onscreen = w[kCGWindowIsOnscreen as String] as? Bool ?? false
  let b = w[kCGWindowBounds as String] as? [String: Any] ?? [:]
  print("\(num)\t\(layer)\t\(onscreen)\t\(name)\t\(b["Width"] ?? 0)x\(b["Height"] ?? 0)")
}
