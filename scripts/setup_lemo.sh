#!/bin/sh
# Lemo-Opuscar bundled setup inside /puppet-motion-studio:
#   sh setup_lemo.sh                    copy bundled library (~/.lemo-opuscar by default) → print LIB=<path>
#   sh setup_lemo.sh deps [voice] [music]
#                                       install core (Playwright Chromium, three.js, Python core) + optional voice/music tiers
# Packages (node_modules/, .venv/) and downloaded models survive skill updates when kept in $LIB.
# LEMO_OPUSCAR_HOME = working library folder (default ~/.lemo-opuscar).
set -e
SRC=$(cd "$(dirname "$0")/../assets/lemo-opuscar" && pwd -P)
LIB=${LEMO_OPUSCAR_HOME:-$HOME/.lemo-opuscar}
case "$LIB" in /*) ;; *) LIB=$(pwd)/$LIB ;; esac

[ -d "$SRC/core" ] || { echo "✗ bundled Lemo-Opuscar library not found at $SRC"; exit 1; }
stamp=$(cat "$SRC/.edition" 2>/dev/null || echo unknown)
if [ "$(cat "$LIB/.edition" 2>/dev/null)" != "$stamp" ]; then
  if [ -e "$LIB" ] && [ -n "$(ls -A "$LIB" 2>/dev/null)" ] && [ ! -f "$LIB/.edition" ]; then
    echo "✗ $LIB exists and is not a Lemo-Opuscar library folder. Set LEMO_OPUSCAR_HOME to another folder."; exit 1
  fi
  mkdir -p "$LIB"
  cp -R "$SRC/." "$LIB/"
  echo "✓ Lemo-Opuscar library $stamp ready in $LIB"
fi
LIB=$(cd "$LIB" && pwd -P)
exec sh "$LIB/tools/setup.sh" "$@"
