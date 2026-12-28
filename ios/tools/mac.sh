#!/bin/bash
# mac.sh check <out folder>        : builds the Mac version, opens it and takes a picture
# mac.sh send <build number>       : signs it and sends it to TestFlight
set -eo pipefail; cd "$(dirname "$0")/.."; B=com.tidyhouses.app
brew list xcodegen >/dev/null 2>&1 || brew install -q xcodegen
[ -d room ] || tools/files.sh; xcodegen -q
D='generic/platform=macOS,variant=Mac Catalyst'
if [ "$1" = check ]; then
  mkdir -p "$2"; O=$(cd "$2" && pwd)
  xcodebuild -project MyHouse.xcodeproj -scheme MyHouse -configuration Debug -destination "$D" -derivedDataPath /tmp/ddm CODE_SIGNING_ALLOWED=NO ENABLE_DEBUG_DYLIB=NO build > "$O/build.txt" 2>&1 || { grep -A3 "error:" "$O/build.txt" | tee "$O/errors.txt"; exit 1; }
  A=$(ls -d /tmp/ddm/Build/Products/Debug-maccatalyst/*.app); codesign -f -s - "$A"
  "$A/Contents/MacOS/MyHouse" -quiet -open "?house=craft" > "$O/say.txt" 2>&1 & P=$!
  for i in $(seq 1 60); do grep -q "READY" "$O/say.txt" && break; kill -0 $P 2>/dev/null || break; sleep 2; done
  sleep 8; screencapture -x -t jpg "$O/mac.jpg" || true; kill $P 2>/dev/null || true
  grep "house:" "$O/say.txt" | cut -c1-300 | tail -20 | tee "$O/log.txt"; rm -f "$O/build.txt"
  grep -q "READY\|STAGE Bringing" "$O/say.txt"; exit
fi
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT; printf '%s\n' "$KEY" > "$T/key.p8"; chmod 600 "$T/key.p8"
xcodebuild -project MyHouse.xcodeproj -scheme MyHouse -configuration Release -destination "$D" -archivePath "$T/a.xcarchive" \
  CODE_SIGNING_ALLOWED=NO DEVELOPMENT_TEAM="$TEAM" CURRENT_PROJECT_VERSION="$2" archive | grep -E "error:|ARCHIVE"
cat > "$T/e.plist" <<P
<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict><key>com.apple.application-identifier</key><string>$TEAM.$B</string><key>com.apple.developer.team-identifier</key><string>$TEAM</string><key>com.apple.security.app-sandbox</key><true/><key>com.apple.security.network.client</key><true/><key>com.apple.developer.game-center</key><true/></dict></plist>
P
codesign -f -s - --entitlements "$T/e.plist" "$T/a.xcarchive/Products/Applications/MyHouse.app"
cat > "$T/x.plist" <<P
<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict><key>method</key><string>app-store-connect</string><key>destination</key><string>upload</string><key>teamID</key><string>$TEAM</string><key>signingStyle</key><string>automatic</string><key>manageAppVersionAndBuildNumber</key><false/></dict></plist>
P
xcodebuild -exportArchive -archivePath "$T/a.xcarchive" -exportOptionsPlist "$T/x.plist" -exportPath "$T/out" -allowProvisioningUpdates \
  -authenticationKeyPath "$T/key.p8" -authenticationKeyID "$KEY_ID" -authenticationKeyIssuerID "$ISSUER" 2>&1 | grep -vi "authenticationKey" | tail -40
