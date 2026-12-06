#!/usr/bin/env bash
set -e

echo "=== setting up bunn's dotfiles • sway ==="

# 1. install official repository packages via pacman
echo "-> installing official packages..."
sudo pacman -S --needed \
    sway swaybg swayidle swaylock foot waybar fuzzel swaync \
    grim slurp wl-clipboard cliphist satty starship \
    python-pillow xorg-xwayland xdg-desktop-portal \
    xdg-desktop-portal-wlr xdg-desktop-portal-gtk fastfetch \
    git base-devel

# 2. check for an AUR helper (yay or paru), install yay-bin if neither exists
if ! command -v yay &> /dev/null && ! command -v paru &> /dev/null; then
    echo "-> no AUR helper found. installing yay-bin..."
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

# 3. install waypaper from the AUR
echo "-> installing waypaper from AUR using $aur_helper..."
$aur_helper -S --needed waypaper-git --noconfirm

# 4. copy configuration files to ~/.config
echo "-> copying dotfiles to ~/.config..."
mkdir -p ~/.config
cp -r config/* ~/.config/

# 5. make all custom scripts executable
if [ -d ~/.config/theme ]; then
    chmod +x ~/.config/theme/*.sh
fi

echo "=== installation complete! ==="
echo "you can now log into Sway or restart your session."
