import GameKit
import UIKit

/// Signing in to Game Center, and opening it from the game's More menu.
final class GameCenter: NSObject {
    var changed: ((Bool) -> Void)?
    private weak var host: UIViewController?

    func start(on vc: UIViewController) {
        host = vc
        GKLocalPlayer.local.authenticateHandler = { [weak self] screen, error in
            if let screen { self?.host?.present(screen, animated: true) }
            if let error { NSLog("gamecenter: %@", error.localizedDescription) }
            self?.changed?(GKLocalPlayer.local.isAuthenticated)
        }
    }
    var signedIn: Bool { GKLocalPlayer.local.isAuthenticated }

    func open() {
        guard signedIn else {
            let a = UIAlertController(title: "Game Center", message: "To sign in, open Settings on this device and tap Game Center.", preferredStyle: .alert)
            a.addAction(UIAlertAction(title: "OK", style: .default))
            host?.present(a, animated: true); return
        }
        GKAccessPoint.shared.trigger(state: .localPlayerProfile) {}
    }
}
