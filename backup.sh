#!/usr/bin/env bash
set -e

backup_target="$HOME/sway-rice-backup.tar.gz"

echo "=== creating backup at $backup_target ==="

tar -czvf "$backup_target" -C / \
    home/$(whoami)/.config/sway \
    home/$(whoami)/.config/waybar \
    home/$(whoami)/.config/foot \
    home/$(whoami)/.config/fish \
    home/$(whoami)/.config/fuzzel \
    home/$(whoami)/.config/swaync \
    home/$(whoami)/.config/waypaper \
    home/$(whoami)/.config/theme \
    home/$(whoami)/.config/starship.toml 2>/dev/null

echo "-> backup complete!"
