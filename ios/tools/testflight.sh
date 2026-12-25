#!/bin/bash
# testflight.sh <build number>: signs the app with Apple's cloud signing and sends it to TestFlight
set -eo pipefail; cd "$(dirname "$0")/.."; B=com.tidyhouses.app; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
printf '%s\n' "$KEY" > "$T/key.p8"; chmod 600 "$T/key.p8"
brew list xcodegen >/dev/null 2>&1 || brew install -q xcodegen
tools/files.sh; xcodegen -q
xcodebuild -project MyHouse.xcodeproj -scheme MyHouse -configuration Release -destination 'generic/platform=iOS' -archivePath "$T/a.xcarchive" \
  CODE_SIGNING_ALLOWED=NO DEVELOPMENT_TEAM="$TEAM" CURRENT_PROJECT_VERSION="$1" archive | grep -E "error:|ARCHIVE" 
# the archive carries what the app is allowed to do; the export then signs it properly
cat > "$T/e.plist" <<P
<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict><key>application-identifier</key><string>$TEAM.$B</string><key>com.apple.developer.team-identifier</key><string>$TEAM</string><key>com.apple.developer.game-center</key><true/></dict></plist>
P
codesign -f -s - --entitlements "$T/e.plist" "$T/a.xcarchive/Products/Applications/MyHouse.app"
cat > "$T/x.plist" <<P
<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict><key>method</key><string>app-store-connect</string><key>destination</key><string>upload</string><key>teamID</key><string>$TEAM</string><key>signingStyle</key><string>automatic</string><key>manageAppVersionAndBuildNumber</key><false/></dict></plist>
P
xcodebuild -exportArchive -archivePath "$T/a.xcarchive" -exportOptionsPlist "$T/x.plist" -exportPath "$T/out" -allowProvisioningUpdates \
  -authenticationKeyPath "$T/key.p8" -authenticationKeyID "$KEY_ID" -authenticationKeyIssuerID "$ISSUER" 2>&1 | grep -vi "authenticationKey" | tail -40
