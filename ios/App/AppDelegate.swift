import UIKit

@main
final class AppDelegate: UIResponder, UIApplicationDelegate {
    func application(_ app: UIApplication, didFinishLaunchingWithOptions opts: [UIApplication.LaunchOptionsKey: Any]?) -> Bool { true }
    func application(_ app: UIApplication, configurationForConnecting session: UISceneSession, options: UIScene.ConnectionOptions) -> UISceneConfiguration {
        let c = UISceneConfiguration(name: "Main", sessionRole: session.role)
        c.delegateClass = SceneDelegate.self
        return c
    }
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
