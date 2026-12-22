#!/usr/bin/env python3
"""Create a new Enigma2 plugin from this template.

Usage:  python create_plugin.py
        python3 create_plugin.py
"""

import re
import shutil
import sys
from pathlib import Path

TEMPLATE_DIR = Path(__file__).resolve().parent
TEXT_SUFFIXES = {".py", ".toml", ".md", ".pot", ".po", ".sh", ".yml", ".yaml", ".cfg", ".xml"}
IGNORE_DIRS = {".git", ".ruff_cache"}

# ── helpers ──────────────────────────────────────────────────────────────────

def ask(prompt, default=None):
    hint = f" [{default}]" if default is not None else ""
    try:
        answer = input(f"{prompt}{hint}: ").strip()
    except (KeyboardInterrupt, EOFError):
        print("\nAborted.")
        sys.exit(0)
    return answer if answer else default


def confirm(prompt):
    answer = ask(f"{prompt} [y/N]", default="N")
    return answer.lower() in ("y", "yes", "j", "ja")


# ── main ─────────────────────────────────────────────────────────────────────

def main():
    print()
    print("Enigma2 Plugin Creator")
    print("======================")
    print()

    # 1. Plugin name
    plugin_name = ask("Plugin name (CamelCase, e.g. MyPlugin)")
    if not plugin_name:
        sys.exit("Error: Plugin name cannot be empty.")
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", plugin_name):
        sys.exit("Error: Plugin name must start with a letter and contain only letters, digits, or underscores.")
    plugin_name_lower = plugin_name.lower()

    # 2. Plugin type
    print()
    print("Plugin type:")
    print("  1) Extensions    (plugin menu / extension menu)")
    print("  2) SystemPlugins (system-level, loaded at startup)")
    type_choice = ask("Choice [1/2, default 1]", default="1")
    if type_choice == "2":
        plugin_type = "SystemPlugins"
        plugin_type_lower = "systemplugins"
    else:
        plugin_type = "Extensions"
        plugin_type_lower = "extensions"

    # 3. Description, also used inside of "..." in the sources
    print()
    plugin_description = ask("Description (one sentence in English, what the plugin does)", default=f"{plugin_name} plugin for Enigma2")
    plugin_description = plugin_description.replace("\\", "/").replace('"', "'")

    # 4. Author
    print()
    plugin_author = ask("Author (for the credits in README.md)", default="OE-Alliance")

    # 5. Destination directory
    default_dest = TEMPLATE_DIR.parent / plugin_name
    print()
    raw_dest = ask("Destination directory", default=str(default_dest))
    dest_dir = Path(raw_dest).expanduser().resolve()

    # 6. Confirm
    print()
    print(f"  Name : {plugin_name}  (package suffix: {plugin_name_lower})")
    print(f"  Type : {plugin_type}")
    print(f"  Text : {plugin_description}")
    print(f"  By   : {plugin_author}")
    print(f"  Dir  : {dest_dir}")
    print()
    if not confirm("Proceed?"):
        print("Aborted.")
        return

    if dest_dir.exists():
        sys.exit(f"Error: '{dest_dir}' already exists.")

    # 7. Copy template (skip .git, .ruff_cache, this script)
    def ignore(src, names):
        ignored = set()
        for name in names:
            if name in IGNORE_DIRS or name == Path(__file__).name:
                ignored.add(name)
        return ignored

    shutil.copytree(TEMPLATE_DIR, dest_dir, ignore=ignore)

    # 8. Rename src/__PLUGIN_NAME__ directory
    old_src = dest_dir / "src" / "__PLUGIN_NAME__"
    new_src = dest_dir / "src" / plugin_name
    old_src.rename(new_src)

    # 9. Rename .pot file
    old_pot = new_src / "locale" / "__PLUGIN_NAME__.pot"
    new_pot = new_src / "locale" / f"{plugin_name}.pot"
    old_pot.rename(new_pot)

    # 10. Replace placeholders in all text files
    replacements = [
        ("__PLUGIN_TYPE_LOWER__", plugin_type_lower),
        ("__PLUGIN_TYPE__",       plugin_type),
        ("__PLUGIN_NAME_LOWER__", plugin_name_lower),
        ("__PLUGIN_NAME__",       plugin_name),
        ("__PLUGIN_AUTHOR__",     plugin_author),
        ("__PLUGIN_DESCRIPTION__", plugin_description),
    ]

    for path in dest_dir.rglob("*"):
        if path.is_file() and path.suffix in TEXT_SUFFIXES:
            try:
                text = path.read_text(encoding="utf-8")
                for placeholder, value in replacements:
                    text = text.replace(placeholder, value)
                path.write_bytes(text.encode("utf-8"))  # LF, also on Windows
            except (UnicodeDecodeError, PermissionError):
                pass

    print()
    print(f"Plugin '{plugin_name}' created at:")
    print(f"  {dest_dir}")
    print()
    print("Next steps:")
    print("  1. cd into the directory and run: git init && git add . && git commit -m 'Initial commit from template'")
    print(f"  2. Adjust src/{plugin_name}/setup.xml to your config entries")
    print(f"  3. Adjust Plugins() descriptor in src/{plugin_name}/plugin.py")
    print("  4. See TODO.md for the remaining manual steps")


if __name__ == "__main__":
    main()
