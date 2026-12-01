#!/bin/bash
set -eu
project=$(cd "$(dirname "$0")" && pwd)
label=hu.csurilla.website-cv
agents="$HOME/Library/LaunchAgents"
plist="$agents/$label.plist"
mkdir -p "$agents"
/bin/sh "$project/scripts/sync-cv.sh"
# Use plutil to keep paths containing spaces or XML characters intact.
tmp=$(mktemp "$agents/$label.XXXXXX")
trap 'rm -f "$tmp"' EXIT
/usr/bin/plutil -create xml1 "$tmp"
/usr/bin/plutil -insert Label -string "$label" "$tmp"
/usr/bin/plutil -insert ProgramArguments -json '["/bin/sh"]' "$tmp"
/usr/bin/plutil -insert ProgramArguments.1 -string "$project/scripts/sync-cv.sh" "$tmp"
/usr/bin/plutil -insert RunAtLoad -bool true "$tmp"
/usr/bin/plutil -insert StartInterval -integer 60 "$tmp"
mv "$tmp" "$plist"
domain="gui/$(id -u)"
launchctl bootout "$domain/$label" 2>/dev/null || true
launchctl bootstrap "$domain" "$plist"
echo 'A két CV szinkronizálása be van kapcsolva.'
