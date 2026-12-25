import Foundation
import WebKit

/// Hands the game its own files, all of which are inside the app. Nothing comes from the internet.
final class GameFiles: NSObject, WKURLSchemeHandler {
    private let root = Bundle.main.resourceURL!.appendingPathComponent("room", isDirectory: true).standardizedFileURL
    private let queue = DispatchQueue(label: "files", qos: .userInitiated, attributes: .concurrent)
    private var live = Set<ObjectIdentifier>()   // touched on the main thread only
    private static let types = ["html": "text/html; charset=utf-8", "js": "text/javascript; charset=utf-8", "json": "application/json", "wasm": "application/wasm",
                                "jpg": "image/jpeg", "png": "image/png", "txt": "text/plain; charset=utf-8", "woff2": "font/woff2"]

    func webView(_ webView: WKWebView, start task: WKURLSchemeTask) {
        let id = ObjectIdentifier(task); live.insert(id)
        let url = task.request.url!
        var path = url.path; if path.isEmpty || path.hasSuffix("/") { path += "index.html" }
        let file = root.appendingPathComponent(path).standardizedFileURL
        queue.async { [self] in
            let body = file.path.hasPrefix(root.path + "/") ? try? Data(contentsOf: file, options: .mappedIfSafe) : nil
            DispatchQueue.main.async { [self] in
                guard live.remove(id) != nil else { return }
                let type = GameFiles.types[file.pathExtension.lowercased()] ?? "application/octet-stream"
                let head = ["Content-Type": type, "Content-Length": String(body?.count ?? 0), "Cache-Control": "no-cache"]
                task.didReceive(HTTPURLResponse(url: url, statusCode: body == nil ? 404 : 200, httpVersion: "HTTP/1.1", headerFields: head)!)
                task.didReceive(body ?? Data())
                task.didFinish()
            }
        }
    }
    func webView(_ webView: WKWebView, stop task: WKURLSchemeTask) { live.remove(ObjectIdentifier(task)) }
}
