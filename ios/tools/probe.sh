#!/bin/bash
# probe.sh <out>: is it the simulator's graphics or the game? A plain page and the game itself, in Safari on the Mac and on a simulated iPhone
mkdir -p $1; O=$(cd $1 && pwd); cd "$(dirname "$0")/../.."; cp ios/tools/probe.html room/probe.html
python3 -c "
import http.server,functools
class H(http.server.SimpleHTTPRequestHandler):
    def do_GET(s):
        if s.path.startswith('/log'):s.send_response(204);s.end_headers();return
        super().do_GET()
http.server.ThreadingHTTPServer(('',8080),functools.partial(H,directory='room')).serve_forever()" > $O/web.txt 2>&1 &
D=$(xcrun simctl list devices available | grep -E 'iPhone [0-9]+ Pro \(' | tail -1 | grep -oE '[0-9A-F-]{36}')
xcrun simctl boot $D; xcrun simctl bootstatus $D -b > /dev/null
U=http://localhost:8080; echo "--- mac" >> $O/web.txt; open -a Safari "$U/probe.html?mac"; sleep 20; open -a Safari "$U/?house=craft&mac"; sleep 45; screencapture -x $O/mac.png; sips -Z 1400 -s format jpeg $O/mac.png --out $O/mac.jpg >/dev/null; rm -f $O/mac.png; osascript -e 'quit app "Safari"'; pkill Safari
echo "--- phone" >> $O/web.txt; xcrun simctl openurl $D "$U/probe.html?phone"; sleep 40; xcrun simctl io $D screenshot --type=jpeg $O/probe.jpg; xcrun simctl openurl $D "$U/?house=craft&phone"; sleep 80; xcrun simctl io $D screenshot --type=jpeg $O/phone.jpg
xcrun simctl openurl $D "$U/?house=street&phone"; sleep 60; xcrun simctl io $D screenshot --type=jpeg $O/street.jpg
grep -v "items/\|thumbs/\|mats/\|fin/" $O/web.txt | cut -c1-400 | tail -200 > $O/web2.txt; mv $O/web2.txt $O/web.txt
for f in $(ls -t ~/Library/Logs/DiagnosticReports/*.ips ~/Library/Logs/DiagnosticReports/**/*.ips 2>/dev/null | head -8); do echo "=== $f"; python3 - "$f" <<'P'
import json,sys
t=open(sys.argv[1]).read().split('\n',1)
try:
    h=json.loads(t[0]);b=json.loads(t[1]);print(h.get('app_name'),h.get('timestamp'),b.get('exception'),b.get('termination'),b.get('asi'))
    th=b['threads'][b.get('faultingThread',0)];im=b['usedImages'];print(th.get('name'),th.get('queue'))
    for f in th['frames'][:22]:print('  ',im[f['imageIndex']].get('name'),f.get('symbol'))
except Exception as e:print('?',e,t[0][:300])
P
done > $O/crashes.txt
xcrun simctl shutdown $D; exit 0
