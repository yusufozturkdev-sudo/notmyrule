#!/bin/sh
# Starts notmyrule.py with the Python of this computer.
# On Windows "python3" is often only a link to the store, so the launcher "py" comes first there.
script="$(dirname "$0")/../notmyrule.py"
if [ "$OS" = "Windows_NT" ]; then
  if command -v py >/dev/null 2>&1; then
    py -3 -I "$script" "$@"
    code=$?
    [ "$code" -lt 100 ] && exit "$code"  # above that the launcher found no Python 3
  fi
  command -v python >/dev/null 2>&1 && exec python -I "$script" "$@"
fi
command -v python3 >/dev/null 2>&1 && exec python3 -I "$script" "$@"
command -v python >/dev/null 2>&1 && exec python -I "$script" "$@"
case "$1 $(cat)" in
  hook*SessionStart*) echo '{"systemMessage": "notmyrule is NOT working: it needs Python 3.9 or newer, and none was found."}' ;;
esac
