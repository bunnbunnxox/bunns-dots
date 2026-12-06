#!/usr/bin/env bash
set -e

# Colors
CYAN='\033[0;36m'
GREEN='\033[0;32m'
NC='\033[0m'

backup_target="$HOME/sway-rice-backup.tar.gz"

echo -e "${CYAN}=== creating backup at $backup_target ===${NC}"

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

echo -e "${GREEN}-> backup complete!${NC}"
