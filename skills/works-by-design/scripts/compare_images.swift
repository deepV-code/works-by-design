// macOS offline image comparison. Compile: swiftc compare_images.swift -o /tmp/compare-images
// Exit 0 within supplied threshold, 1 visual difference, 2 invalid inputs.
import Foundation
import CoreGraphics
import ImageIO
func fail(_ s: String) -> Never { fputs("INPUT ERROR: \(s)\n", stderr); exit(2) }
let args = CommandLine.arguments
if args.count < 3 { fail("baseline.png candidate.png [maxChangedFraction=0.001] [ignoreTopPixels=0]") }
let aURL = URL(fileURLWithPath: args[1]).resolvingSymlinksInPath()
let bURL = URL(fileURLWithPath: args[2]).resolvingSymlinksInPath()
if aURL == bURL { fail("Two independent captures are required; same path is not regression.") }
let limit = args.count > 3 ? Double(args[3]) ?? -1 : 0.001
let ignore = args.count > 4 ? Int(args[4]) ?? -1 : 0
if !limit.isFinite || limit < 0 || limit > 1 || ignore < 0 { fail("Invalid comparison threshold/mask") }
func decode(_ u: URL) -> (Int,Int,[UInt8]) {
 guard let s = CGImageSourceCreateWithURL(u as CFURL,nil), let im = CGImageSourceCreateImageAtIndex(s,0,nil) else { fail("Cannot decode \(u.path)") }
 let w=im.width,h=im.height
 var bytes=[UInt8](repeating:0,count:w*h*4)
 let ok = bytes.withUnsafeMutableBytes { b -> Bool in
  guard let c=CGContext(data:b.baseAddress,width:w,height:h,bitsPerComponent:8,bytesPerRow:w*4,space:CGColorSpace(name:CGColorSpace.sRGB)!,bitmapInfo:CGImageAlphaInfo.premultipliedLast.rawValue) else { return false }
  c.draw(im,in:CGRect(x:0,y:0,width:w,height:h));return true
 }
 if !ok { fail("Image context failure") };return (w,h,bytes)
}
let (w,h,a)=decode(aURL);let (wb,hb,b)=decode(bURL)
if w != wb || h != hb { fail("Image dimensions differ") }
if ignore >= h { fail("Mask cannot cover entire image") }
var changed=0;var sum=0.0
for y in ignore..<h { for x in 0..<w {
 let i=(y*w+x)*4
 var maxDelta=abs(Int(a[i+3])-Int(b[i+3]))
 for k in 0..<3 { let d=abs(Int(a[i+k])-Int(b[i+k]));maxDelta=max(maxDelta,d);sum+=Double(d) }
 if maxDelta > 3 { changed += 1 }
} }
let pixels=(h-ignore)*w;let fraction=Double(changed)/Double(pixels)
let result:[String:Any]=["status":fraction <= limit ? "PASS":"FAIL","width":w,"height":h,"comparedPixels":pixels,"changedPixels":changed,"changedFraction":fraction,"meanAbsoluteChannelDelta":sum/Double(pixels*3),"threshold":limit,"ignoredTopPixels":ignore,"limits":"Pixel similarity only; independent capture provenance and visual review required."]
let data=try JSONSerialization.data(withJSONObject:result,options:[.prettyPrinted,.sortedKeys]);print(String(data:data,encoding:.utf8)!);exit(fraction <= limit ? 0:1)
