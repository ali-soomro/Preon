import AppKit
let folder = CommandLine.arguments[1]
for (points, scale) in [(16, 1), (16, 2), (32, 1), (32, 2), (128, 1), (128, 2), (256, 1), (256, 2), (512, 1), (512, 2)] {
  let n = points * scale, s = CGFloat(n)
  let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: n, pixelsHigh: n, bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
  NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: rep)
  NSColor(red: 0.12, green: 0.15, blue: 0.18, alpha: 1).setFill()
  NSBezierPath(roundedRect: NSRect(x: s * 0.1, y: s * 0.1, width: s * 0.8, height: s * 0.8), xRadius: s * 0.18, yRadius: s * 0.18).fill()
  let colors: [(CGFloat, CGFloat, NSColor)] = [(0.62, 0.34, NSColor(red: 0.78, green: 0.58, blue: 0.78, alpha: 1)), (0.47, 0.46, NSColor(red: 0.42, green: 0.72, blue: 0.90, alpha: 1)), (0.32, 0.24, NSColor(red: 0.60, green: 0.78, blue: 0.58, alpha: 1))]
  for (y, width, color) in colors { color.setFill(); NSBezierPath(roundedRect: NSRect(x: s * 0.24, y: s * y, width: s * width, height: s * 0.075), xRadius: s * 0.037, yRadius: s * 0.037).fill() }
  NSColor(red: 0.98, green: 0.68, blue: 0.35, alpha: 1).setFill()
  NSRect(x: s * 0.52, y: s * 0.29, width: s * 0.035, height: s * 0.135).fill()
  try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: "\(folder)/icon_\(points)x\(points)\(scale == 2 ? "@2x" : "").png"))
}
