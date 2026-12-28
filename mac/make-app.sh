#!/bin/sh
# Builds the editor and installs it as a normal app in your own Applications folder.
set -e
cd "$(dirname "$0")/.."
WORK="$(mktemp -d)"; trap 'rm -rf "$WORK"' EXIT
"$HOME/.cargo/bin/cargo" build --release -p editor --message-format=json-render-diagnostics > "$WORK/build"
# Cargo can be set to build in another folder, so it's asked where the editor is.
BUILT="$(python3 -c 'import json, sys
for line in open(sys.argv[1]):
    if path := json.loads(line).get("executable"): print(path)' "$WORK/build")"
APP="$WORK/Preon.app"
mkdir -p "$APP/Contents/MacOS" "$APP/Contents/Resources" "$WORK/icon.iconset"
cp "$BUILT" "$APP/Contents/MacOS/preon"
swift mac/icon.swift "$WORK/icon.iconset"
iconutil -c icns "$WORK/icon.iconset" -o "$APP/Contents/Resources/icon.icns"
cat > "$APP/Contents/Info.plist" <<'P'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>CFBundleName</key><string>Preon</string>
  <key>CFBundleDisplayName</key><string>Preon</string>
  <key>CFBundleIdentifier</key><string>local.preon</string>
  <key>CFBundleExecutable</key><string>preon</string>
  <key>CFBundleIconFile</key><string>icon</string>
  <key>CFBundlePackageType</key><string>APPL</string>
  <key>CFBundleShortVersionString</key><string>0.1.0</string>
  <key>CFBundleVersion</key><string>1</string>
  <key>NSHighResolutionCapable</key><true/>
  <key>NSPrincipalClass</key><string>NSApplication</string>
</dict></plist>
P
codesign --force --sign - "$APP"
mkdir -p "$HOME/Applications"
rm -rf "$HOME/Applications/Preon.app"
mv "$APP" "$HOME/Applications/Preon.app"
echo "Installed in $HOME/Applications"
