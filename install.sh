#!/usr/bin/env bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
set -e

# Colors
CYAN='\033[0;36m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${CYAN}=== setting up bunn's dotfiles • sway ===${NC}"

# 1. install official repository packages via pacman (Added awww)
echo -e "${CYAN}-> installing official packages...${NC}"
sudo pacman -S --needed \
    sway swayidle swaylock foot waybar fuzzel swaync \
    grim slurp wl-clipboard cliphist satty starship \
    python-pillow xorg-xwayland xdg-desktop-portal \
    xdg-desktop-portal-wlr xdg-desktop-portal-gtk fastfetch \
    ffmpeg gst-libav git base-devel

# 2. check for an AUR helper (yay or paru), install yay-bin if neither exists
if ! command -v yay &> /dev/null && ! command -v paru &> /dev/null; then
    echo -e "${YELLOW}-> no AUR helper found. installing yay-bin...${NC}"
    git clone https://aur.archlinux.org/yay-bin.git /tmp/yay-bin
    cd /tmp/yay-bin
    makepkg -si --noconfirm
    cd ~
    rm -rf /tmp/yay-bin
fi

aur_helper="yay"
if command -v paru &> /dev/null; then
    aur_helper="paru"
fi

# 3. remove conflicting waypaper if it exists, then install stable waypaper via AUR
echo -e "${CYAN}-> installing waypaper from AUR using $aur_helper...${NC}"
$aur_helper -Rns waypaper waypaper-git gslapper --noconfirm 2>/dev/null || true
$aur_helper -S --needed waypaper gslapper --noconfirm

# 4. copy configuration files to ~/.config
echo -e "${CYAN}-> copying dotfiles to ~/.config...${NC}"
mkdir -p ~/.config
cp -r "$SCRIPT_DIR/config/"* ~/.config/

# 5. make all custom scripts executable
if [ -d ~/.config/theme ]; then
    echo -e "${CYAN}-> making theme scripts executable...${NC}"
    chmod +x ~/.config/theme/*.sh
fi

echo -e "${GREEN}=== installation complete! ===${NC}"
echo -e "${GREEN}you can now log into Sway or restart your session.${NC}"

# yes i asked AI to give it COLOR. so what man
