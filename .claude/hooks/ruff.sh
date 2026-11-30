#!/bin/sh
# PostToolUse hook: format and lint the Python file Claude just edited.
# Exit 2 with the remaining errors on stderr so Claude fixes them.
f=$(jq -r '.tool_input.file_path // .tool_response.filePath // empty')
case "$f" in
    *.py) ;;
    *) exit 0 ;;
esac
[ -f "$f" ] || exit 0
command -v ruff >/dev/null 2>&1 || { echo "ruff not found, skipping lint of $f" >&2; exit 0; }

ruff format --quiet "$f"
if ! out=$(ruff check --fix --quiet --output-format concise "$f" 2>&1); then
    echo "$out" >&2
    exit 2
fi
