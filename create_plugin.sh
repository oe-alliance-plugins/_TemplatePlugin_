#!/bin/bash
# create_plugin.sh — Create a new Enigma2 plugin from this template.
# Run from within the _TemplatePlugin_ directory.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

# ── 1. Plugin name ──────────────────────────────────────────────────────────
echo ""
echo "Enigma2 Plugin Creator"
echo "======================"
echo ""
read -rp "Plugin name (CamelCase, no spaces, e.g. MyPlugin): " PLUGIN_NAME

if [ -z "$PLUGIN_NAME" ]; then
	echo "Error: Plugin name cannot be empty." >&2
	exit 1
fi

if ! echo "$PLUGIN_NAME" | grep -qE '^[A-Za-z][A-Za-z0-9_]*$'; then
	echo "Error: Plugin name must start with a letter and contain only letters, digits, or underscores." >&2
	exit 1
fi

PLUGIN_NAME_LOWER=$(echo "$PLUGIN_NAME" | tr '[:upper:]' '[:lower:]')

# ── 2. Plugin type ───────────────────────────────────────────────────────────
echo ""
echo "Plugin type:"
echo "  1) Extensions    (plugin menu / extension menu)"
echo "  2) SystemPlugins (system-level, loaded at startup)"
read -rp "Choice [1/2, default 1]: " TYPE_CHOICE

case "$TYPE_CHOICE" in
	2)
		PLUGIN_TYPE="SystemPlugins"
		PLUGIN_TYPE_LOWER="systemplugins"
		;;
	*)
		PLUGIN_TYPE="Extensions"
		PLUGIN_TYPE_LOWER="extensions"
		;;
esac

# ── 3. Destination directory ─────────────────────────────────────────────────
DEFAULT_DEST="$(dirname "$SCRIPT_DIR")/$PLUGIN_NAME"

echo ""
read -rp "Destination directory [$DEFAULT_DEST]: " DEST_INPUT
DEST_DIR="${DEST_INPUT:-$DEFAULT_DEST}"

# ── 4. Confirm ───────────────────────────────────────────────────────────────
echo ""
echo "  Name : $PLUGIN_NAME  (package suffix: $PLUGIN_NAME_LOWER)"
echo "  Type : $PLUGIN_TYPE"
echo "  Dir  : $DEST_DIR"
echo ""
read -rp "Proceed? [y/N]: " CONFIRM

if [[ ! "$CONFIRM" =~ ^[Yy]$ ]]; then
	echo "Aborted."
	exit 0
fi

if [ -d "$DEST_DIR" ]; then
	echo "Error: '$DEST_DIR' already exists." >&2
	exit 1
fi

# ── 5. Copy template ─────────────────────────────────────────────────────────
cp -r "$SCRIPT_DIR" "$DEST_DIR"
rm -rf "$DEST_DIR/.git"
rm -rf "$DEST_DIR/.ruff_cache"
rm -f  "$DEST_DIR/create_plugin.sh"

# ── 6. Rename __PLUGIN_NAME__ directory and .pot file ────────────────────────
mv "$DEST_DIR/src/__PLUGIN_NAME__" "$DEST_DIR/src/$PLUGIN_NAME"
mv "$DEST_DIR/src/$PLUGIN_NAME/locale/__PLUGIN_NAME__.pot" \
   "$DEST_DIR/src/$PLUGIN_NAME/locale/$PLUGIN_NAME.pot"

# ── 7. Replace placeholders in all text files ────────────────────────────────
# Portable in-place sed: macOS needs -i '', Linux needs -i
sedi() {
	if sed --version 2>/dev/null | grep -q "GNU"; then
		sed -i "$@"
	else
		sed -i '' "$@"
	fi
}

find "$DEST_DIR" -type f \( \
	-name "*.py"   -o -name "*.toml" -o -name "*.md"   -o \
	-name "*.pot"  -o -name "*.po"   -o -name "*.sh"   -o \
	-name "*.yml"  -o -name "*.yaml" -o -name "*.cfg"  \) | while read -r f; do
	sedi \
		-e "s|__PLUGIN_TYPE_LOWER__|$PLUGIN_TYPE_LOWER|g" \
		-e "s|__PLUGIN_TYPE__|$PLUGIN_TYPE|g" \
		-e "s|__PLUGIN_NAME_LOWER__|$PLUGIN_NAME_LOWER|g" \
		-e "s|__PLUGIN_NAME__|$PLUGIN_NAME|g" \
		"$f"
done

echo ""
echo "Plugin '$PLUGIN_NAME' created at:"
echo "  $DEST_DIR"
echo ""
echo "Next steps:"
echo "  1. cd '$DEST_DIR' && git init && git add . && git commit -m 'Initial commit from template'"
echo "  2. Create src/$PLUGIN_NAME/setup.xml with your config entries"
echo "  3. Adjust Plugins() descriptor in src/$PLUGIN_NAME/plugin.py"
echo "  4. See TODO.md for the remaining manual steps"
