#!/usr/bin/env bash
set -e

# Colors
CYAN='\033[0;36m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${CYAN}=== installing sway dependencies & waypaper ===${NC}"

sudo pacman -S --needed \
    sway swaybg swayidle swaylock foot waybar fuzzel swaync \
    grim slurp wl-clipboard cliphist satty starship \
    python-pillow xorg-xwayland xdg-desktop-portal \
    xdg-desktop-portal-wlr xdg-desktop-portal-gtk fastfetch \
    gst-libav git base-devel


if ! command -v yay &> /dev/null && ! command -v paru &> /dev/null; then
    echo -e "${YELLOW}-> no AUR helper found. installing yay-bin...${NC}"
    (
        git clone https://aur.archlinux.org/yay-bin.git /tmp/yay-bin
        cd /tmp/yay-bin && makepkg -si --noconfirm
    )
    rm -rf /tmp/yay-bin
fi

aur_helper="yay"
if command -v paru &> /dev/null; then
    aur_helper="paru"
fi

echo -e "${CYAN}-> installing waypaper and gslapper via AUR using $aur_helper...${NC}"
$aur_helper -Rns waypaper waypaper-git gslapper --noconfirm 2>/dev/null || true
$aur_helper -S --needed waypaper gslapper --noconfirm


backup_archive="$HOME/sway-rice-backup.tar.gz"

if [ -f "$backup_archive" ]; then
    echo -e "${CYAN}-> restoring configs from $backup_archive...${NC}"
    tar -xzvf "$backup_archive" -C "$HOME"
    echo -e "${GREEN}-> done! restart sway with super + shift + c${NC}"
else
    echo -e "${RED}-> error: $backup_archive not found :(${NC}"
    exit 1
fi
