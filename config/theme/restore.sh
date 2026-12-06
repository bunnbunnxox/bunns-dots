#!/usr/bin/env bash
set -e

echo "=== installing sway dependencies & waypaper ==="

sudo pacman -S --needed \
    sway swaybg swayidle swaylock foot waybar fuzzel awww swaync \
    grim slurp wl-clipboard cliphist satty starship \
    python-pillow xorg-xwayland xdg-desktop-portal \
    xdg-desktop-portal-wlr xdg-desktop-portal-gtk fastfetch \
    git base-devel

if ! command -v yay &> /dev/null && ! command -v paru &> /dev/null; then
    git clone https://aur.archlinux.org/yay-bin.git /tmp/yay-bin
    cd /tmp/yay-bin && makepkg -si --noconfirm && cd ~ && rm -rf /tmp/yay-bin
fi

aur_helper="yay"
if command -v paru &> /dev/null; then
    aur_helper="paru"
fi

$aur_helper -S --needed waypaper --noconfirm

backup_archive="$(pwd)/sway-rice-backup.tar.gz"

if [ -f "$backup_archive" ]; then
    echo "-> restoring configs from $backup_archive..."
    tar -xzvf "$backup_archive" -C /
    echo "-> done! restart sway with super + shift + c"
else
    echo "-> error: ~/sway-rice-backup.tar.gz not found :("
    exit 1
fi
