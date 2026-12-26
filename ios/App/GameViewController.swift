import UIKit
import WebKit

final class GameViewController: UIViewController, WKScriptMessageHandler, WKNavigationDelegate, WKUIDelegate {
    private var web: WKWebView!
    private let center = GameCenter()
    private var crashes: [Date] = []
    private let paper = UIColor(red: 0.937, green: 0.925, blue: 0.902, alpha: 1)

    override var prefersStatusBarHidden: Bool { true }
    override var prefersHomeIndicatorAutoHidden: Bool { true }
    override var preferredScreenEdgesDeferringSystemGestures: UIRectEdge { [.bottom, .top] }

    override func viewDidLoad() {
        super.viewDidLoad()
        view.backgroundColor = paper
        let cfg = WKWebViewConfiguration()
        cfg.setURLSchemeHandler(GameFiles(), forURLScheme: "house")
        cfg.allowsInlineMediaPlayback = true
        cfg.applicationNameForUserAgent = "TidyHouses/1.0 (com.tidyhouses.app)"   // the weather service asks apps to say who they are
        cfg.mediaTypesRequiringUserActionForPlayback = []
        cfg.userContentController.add(Weak(self), name: "app")
        // The game keeps its saves in localStorage. Bring back anything missing, and copy every change out to the app.
        let glue = """
        (()=>{const post=m=>webkit.messageHandlers.app.postMessage(m),S=Storage.prototype,set=S.setItem,del=S.removeItem;
        window.NATIVE={gc:false,open:()=>post({t:'center'}),post};
        try{const old=\(SaveFile.shared.json);for(const k in old)if(localStorage.getItem(k)===null)set.call(localStorage,k,old[k])}catch(e){post({t:'log',m:'restore '+e})}
        S.setItem=function(k,v){set.call(this,k,v);if(this===localStorage)post({t:'save',k:String(k),v:String(v)})};
        S.removeItem=function(k){del.call(this,k);if(this===localStorage)post({t:'save',k:String(k)})};
        const copy=t=>{post({t:'copy',v:String(t)});return Promise.resolve()};try{Object.defineProperty(navigator,'clipboard',{value:{writeText:copy}})}catch(e){}
        addEventListener('error',e=>post({t:'log',m:'error '+e.message+' '+e.filename+':'+e.lineno}));addEventListener('unhandledrejection',e=>post({t:'log',m:'promise '+e.reason}));
        const ce=console.error;console.error=(...a)=>{post({t:'log',m:'console '+a.join(' ').slice(0,300)});ce(...a)};
        let st='';const i=setInterval(()=>{const m=document.getElementById('lm')?.textContent||'';if(m!==st&&!/MB/.test(m)){st=m;post({t:'log',m:'STAGE '+m})}if(window.READY){clearInterval(i);post({t:'log',m:'READY '+Math.round(performance.now())})}},250)})();
        """
        cfg.userContentController.addUserScript(WKUserScript(source: glue, injectionTime: .atDocumentStart, forMainFrameOnly: true))
        web = WKWebView(frame: view.bounds, configuration: cfg)
        web.autoresizingMask = [.flexibleWidth, .flexibleHeight]
        web.navigationDelegate = self; web.uiDelegate = self
        web.isOpaque = false; web.backgroundColor = paper; web.scrollView.backgroundColor = paper
        web.scrollView.isScrollEnabled = false; web.scrollView.bounces = false
        web.scrollView.contentInsetAdjustmentBehavior = .never
        web.allowsLinkPreview = false; web.allowsBackForwardNavigationGestures = false
        #if DEBUG
        web.isInspectable = true
        #endif
        view.addSubview(web)
        center.changed = { [weak self] on in self?.web.evaluateJavaScript("window.NATIVE&&(NATIVE.gc=\(on))") }
        let args = ProcessInfo.processInfo.arguments   // the test build opens each house in turn
        let q = args.firstIndex(of: "-open").flatMap { $0 + 1 < args.count ? args[$0 + 1] : nil } ?? ""
        web.load(URLRequest(url: URL(string: "house://app/index.html" + q)!))
    }
    private var asked = false
    override func viewDidAppear(_ animated: Bool) {
        super.viewDidAppear(animated)
        if !asked && !ProcessInfo.processInfo.arguments.contains("-quiet") { asked = true; center.start(on: self) }
    }
    func userContentController(_ c: WKUserContentController, didReceive message: WKScriptMessage) {
        guard let m = message.body as? [String: Any], let t = m["t"] as? String else { return }
        switch t {
        case "save": if let k = m["k"] as? String { SaveFile.shared.set(k, m["v"] as? String) }
        case "copy": UIPasteboard.general.string = m["v"] as? String
        case "center": center.open()
        case "log": NSLog("house: %@", m["m"] as? String ?? "")
        default: break
        }
    }
    func webView(_ w: WKWebView, decidePolicyFor action: WKNavigationAction, decisionHandler: @escaping (WKNavigationActionPolicy) -> Void) {
        decisionHandler(action.request.url?.scheme == "house" || action.request.url?.scheme == "about" ? .allow : .cancel)
    }
    func webView(_ w: WKWebView, didFinish n: WKNavigation!) { w.evaluateJavaScript("window.NATIVE&&(NATIVE.gc=\(center.signedIn))") }
    func webViewWebContentProcessDidTerminate(_ w: WKWebView) {   // iOS closed the page to free memory: open it again, saves are safe
        NSLog("house: page was closed by the system")
        crashes = crashes.filter { $0.timeIntervalSinceNow > -60 } + [Date()]
        if crashes.count < 4 { w.reload() }
    }
    func webView(_ w: WKWebView, runJavaScriptAlertPanelWithMessage m: String, initiatedByFrame f: WKFrameInfo, completionHandler: @escaping () -> Void) {
        let a = UIAlertController(title: nil, message: m, preferredStyle: .alert)
        a.addAction(UIAlertAction(title: "OK", style: .default) { _ in completionHandler() }); present(a, animated: true)
    }
}

/// The web view holds on to its message handler, so give it something that does not hold on to us.
private final class Weak: NSObject, WKScriptMessageHandler {
    weak var to: WKScriptMessageHandler?
    init(_ to: WKScriptMessageHandler) { self.to = to }
    func userContentController(_ c: WKUserContentController, didReceive m: WKScriptMessage) { to?.userContentController(c, didReceive: m) }
}
