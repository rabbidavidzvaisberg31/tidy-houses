import UIKit

@main
final class AppDelegate: UIResponder, UIApplicationDelegate {
    func application(_ app: UIApplication, didFinishLaunchingWithOptions opts: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
        UserDefaults.standard.set(false, forKey: "ApplePressAndHoldEnabled")   // holding W walks; it does not offer accents
        return true
    }
    func application(_ app: UIApplication, configurationForConnecting session: UISceneSession, options: UIScene.ConnectionOptions) -> UISceneConfiguration {
        let c = UISceneConfiguration(name: "Main", sessionRole: session.role)
        c.delegateClass = SceneDelegate.self
        return c
    }
    /// The usual Mac shortcuts. The page decides what each one does, since the player may have given the key another job.
    override func buildMenu(with b: UIMenuBuilder) {
        super.buildMenu(with: b)
        guard b.system == .main else { return }
        func key(_ title: String, _ input: String, _ flags: UIKeyModifierFlags, _ code: String) -> UIKeyCommand {
            UIKeyCommand(title: title, action: #selector(gameKey(_:)), input: input, modifierFlags: flags, propertyList: code)
        }
        func row(_ id: String, _ c: [UIMenuElement]) -> UIMenu { UIMenu(title: "", identifier: UIMenu.Identifier("game." + id), options: .displayInline, children: c) }
        b.remove(menu: .find); b.remove(menu: .format)
        b.replaceChildren(ofMenu: .undoRedo) { _ in [key("Undo", "z", .command, "Mod+KeyZ"), key("Redo", "z", [.command, .shift], "Mod+Shift+KeyZ")] }
        b.replaceChildren(ofMenu: .standardEdit) { _ in [key("Cut", "x", .command, "Mod+KeyX"), key("Copy", "c", .command, "Mod+KeyC"), key("Paste", "v", .command, "Mod+KeyV"),
                                                         key("Make Another", "d", .command, "Mod+KeyD"), key("Select All", "a", .command, "Mod+KeyA")] }
        b.insertChild(row("find", [key("Search the Things", "f", .command, "Mod+KeyF")]), atEndOfMenu: .edit)
        b.insertSibling(row("settings", [key("Settings…", ",", .command, "Mod+Comma")]), afterMenu: .about)
        b.insertSibling(UIMenu(title: "Game", identifier: UIMenu.Identifier("game.view"), children: [key("Zoom In", "=", .command, "Mod+Equal"), key("Zoom Out", "-", .command, "Mod+Minus")]), afterMenu: .edit)
        b.replaceChildren(ofMenu: .help) { _ in [key("Help", "?", .command, "Mod+Shift+Slash")] }
    }
    @objc func gameKey(_ c: UIKeyCommand) { if let k = c.propertyList as? String { GameViewController.now?.press(k) } }
    func applicationWillTerminate(_ app: UIApplication) { SaveFile.shared.flush() }
}

final class SceneDelegate: UIResponder, UIWindowSceneDelegate {
    var window: UIWindow?
    func scene(_ scene: UIScene, willConnectTo session: UISceneSession, options: UIScene.ConnectionOptions) {
        guard let s = scene as? UIWindowScene else { return }
        #if targetEnvironment(macCatalyst)
        s.title = "!HOME!"
        s.sizeRestrictions?.minimumSize = CGSize(width: 900, height: 600)
        #endif
        let w = UIWindow(windowScene: s)
        w.rootViewController = GameViewController()
        w.makeKeyAndVisible()
        window = w
    }
    func sceneDidEnterBackground(_ scene: UIScene) { SaveFile.shared.flush() }
}
