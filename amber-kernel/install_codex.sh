#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -ne 1 ]; then echo "Usage: bash install_codex.sh ./Amber_Kernel_Skill_v1.0.zip"; exit 2; fi
zipfile="$1"
if [ ! -f "$zipfile" ]; then echo "ZIP not found: $zipfile"; exit 2; fi
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
unzip -q "$zipfile" -d "$tmp"
if [ ! -f "$tmp/amber-kernel/SKILL.md" ]; then echo 'Invalid ZIP: missing amber-kernel/SKILL.md'; exit 2; fi
if [ ! -f "$tmp/amber-kernel/VERSION" ]; then echo 'Invalid ZIP: missing amber-kernel/VERSION'; exit 2; fi
dest="$HOME/.codex/skills/amber-kernel"
mkdir -p "$(dirname "$dest")"
if [ -d "$dest" ]; then backup="${dest}.backup-$(date +%Y%m%d-%H%M%S)"; mv "$dest" "$backup"; echo "Backup: $backup"; fi
cp -R "$tmp/amber-kernel" "$dest"
test -f "$dest/SKILL.md"
installed_version="$(tr -d '[:space:]' < "$dest/VERSION")"
echo "Installed Amber Kernel $installed_version to $dest"
echo 'Restart Codex, then invoke $amber-kernel.'
