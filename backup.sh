#!/usr/bin/env bash
set -e

# Colors
CYAN='\033[0;36m'
GREEN='\033[0;32m'
NC='\033[0m'

backup_target="$HOME/sway-rice-backup.tar.gz"

echo -e "${CYAN}=== creating backup at $backup_target ===${NC}"

tar -czvf "$backup_target" -C "$HOME" \
    .config/sway \
    .config/waybar \
    .config/foot \
    .config/fish \
    .config/fuzzel \
    .config/swaync \
    .config/waypaper \
    .config/theme \
    .config/swaylock \
    .config/starship.toml

echo -e "${GREEN}-> backup complete!${NC}"
