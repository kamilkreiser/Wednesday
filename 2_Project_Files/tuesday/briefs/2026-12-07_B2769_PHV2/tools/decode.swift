import CoreImage
import Foundation

for path in CommandLine.arguments.dropFirst() {
    guard let img = CIImage(contentsOf: URL(fileURLWithPath: path)) else { print("\(path): cannot open"); continue }
    let det = CIDetector(ofType: CIDetectorTypeQRCode, context: nil, options: [CIDetectorAccuracy: CIDetectorAccuracyHigh])!
    let feats = det.features(in: img).compactMap { ($0 as? CIQRCodeFeature)?.messageString }
    print("\(path): \(feats.isEmpty ? "NO DECODE" : feats.joined(separator: " | "))")
}
