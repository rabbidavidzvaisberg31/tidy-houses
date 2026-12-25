import Foundation

/// A second copy of everything the player saves, in the app's own folder, so iPhone backups carry it
/// and it survives if the web view's storage is ever cleared.
final class SaveFile {
    static let shared = SaveFile()
    private let url: URL
    private var data: [String: String]
    private var pending: DispatchWorkItem?

    private init() {
        let fm = FileManager.default
        let dir = fm.urls(for: .applicationSupportDirectory, in: .userDomainMask)[0]
        try? fm.createDirectory(at: dir, withIntermediateDirectories: true)
        url = dir.appendingPathComponent("houses.json")
        data = (try? Data(contentsOf: url)).flatMap { try? JSONDecoder().decode([String: String].self, from: $0) } ?? [:]
    }
    func set(_ key: String, _ value: String?) {
        data[key] = value
        pending?.cancel()
        let work = DispatchWorkItem { [weak self] in self?.flush() }
        pending = work
        DispatchQueue.main.asyncAfter(deadline: .now() + 1, execute: work)
    }
    func flush() {
        pending?.cancel(); pending = nil
        if let d = try? JSONEncoder().encode(data) { try? d.write(to: url, options: .atomic) }
    }
    var json: String {
        guard let d = try? JSONEncoder().encode(data), let s = String(data: d, encoding: .utf8) else { return "{}" }
        return s.replacingOccurrences(of: "\u{2028}", with: "\\u2028").replacingOccurrences(of: "\u{2029}", with: "\\u2029")
    }
}
