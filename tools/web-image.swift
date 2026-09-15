// 网页用小图转换器（由 tools/make-web-images.py 调用，不用单独运行）
// 每行任务：源文件 \t 目标文件 \t 长边像素上限
// 做的事：按长边缩小（不放大）→ 按 EXIF 摆正方向 → 铺白底（透明 PNG 不会变黑）→ 转 sRGB → 存 JPEG 质量 80
import Foundation
import ImageIO
import CoreGraphics
import UniformTypeIdentifiers

let input = String(decoding: FileHandle.standardInput.readDataToEndOfFile(), as: UTF8.self)
let srgb = CGColorSpace(name: CGColorSpace.sRGB)!
var ok = 0, fail = 0
for line in input.split(separator: "\n") {
    let p = line.split(separator: "\t", omittingEmptySubsequences: false).map(String.init)
    guard p.count == 3, let maxEdge = Int(p[2]) else { continue }
    let src = URL(fileURLWithPath: p[0]), dst = URL(fileURLWithPath: p[1])
    guard let isrc = CGImageSourceCreateWithURL(src as CFURL, nil),
          let props = CGImageSourceCopyPropertiesAtIndex(isrc, 0, nil) as? [CFString: Any],
          let pw = props[kCGImagePropertyPixelWidth] as? Int,
          let ph = props[kCGImagePropertyPixelHeight] as? Int else {
        print("FAIL 读不了 \(p[0])"); fail += 1; continue
    }
    let edge = min(maxEdge, max(pw, ph))
    let opts: [CFString: Any] = [
        kCGImageSourceCreateThumbnailFromImageAlways: true,
        kCGImageSourceThumbnailMaxPixelSize: edge,
        kCGImageSourceCreateThumbnailWithTransform: true,
        kCGImageSourceShouldCacheImmediately: true,
    ]
    guard let img = CGImageSourceCreateThumbnailAtIndex(isrc, 0, opts as CFDictionary) else {
        print("FAIL 缩图失败 \(p[0])"); fail += 1; continue
    }
    let w = img.width, h = img.height
    guard let ctx = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0,
                              space: srgb, bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue) else {
        print("FAIL 画布 \(p[0])"); fail += 1; continue
    }
    ctx.setFillColor(CGColor(srgbRed: 1, green: 1, blue: 1, alpha: 1))
    ctx.fill(CGRect(x: 0, y: 0, width: w, height: h))
    ctx.interpolationQuality = .high
    ctx.draw(img, in: CGRect(x: 0, y: 0, width: w, height: h))
    guard let out = ctx.makeImage() else { print("FAIL 输出 \(p[0])"); fail += 1; continue }
    try? FileManager.default.createDirectory(at: dst.deletingLastPathComponent(), withIntermediateDirectories: true)
    guard let dest = CGImageDestinationCreateWithURL(dst as CFURL, UTType.jpeg.identifier as CFString, 1, nil) else {
        print("FAIL 写入 \(p[1])"); fail += 1; continue
    }
    CGImageDestinationAddImage(dest, out, [kCGImageDestinationLossyCompressionQuality: 0.8] as CFDictionary)
    if CGImageDestinationFinalize(dest) { ok += 1 } else { print("FAIL 保存 \(p[1])"); fail += 1 }
}
print("转换完成：成功 \(ok)，失败 \(fail)")
