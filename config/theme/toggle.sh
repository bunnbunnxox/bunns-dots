#!/usr/bin/env bash
STATE_FILE="$HOME/.config/theme/current"
CURRENT=$(cat "$STATE_FILE" 2>/dev/null || echo "light")

if [ "$CURRENT" = "light" ]; then
    NEW="dark"
    gsettings set org.gnome.desktop.interface color-scheme "prefer-dark"
    gsettings set org.gnome.desktop.interface gtk-theme "Adwaita-dark"
    echo "dark" > "$HOME/.config/theme/current"
else
    NEW="light"
    gsettings set org.gnome.desktop.interface color-scheme "prefer-light"
    gsettings set org.gnome.desktop.interface gtk-theme "Adwaita"
    echo "light" > "$HOME/.config/theme/current"
fi

# 1. run master generator script
python3 "$HOME/.config/waybar/gen-colors.py"

# 2. safely apply terminal color escapes
if [ "$NEW" = "dark" ]; then
    printf "]10;#e6edf7]11;#181e2c]12;#7dc4e4" > "$HOME/.local/state/caelestia/sequences.txt"
else
    printf "]10;#0f131a]11;#f4f8fc]12;#3b82f6" > "$HOME/.local/state/caelestia/sequences.txt"
fi

for pts in /dev/pts/[0-9]*; do
    [ -w "$pts" ] && cat "$HOME/.local/state/caelestia/sequences.txt" > "$pts" 2>/dev/null
done

# 3. clean reload for Waybar and Sway
killall -9 waybar 2>/dev/null
sleep 0.1
waybar >/dev/null 2>&1 &
swaymsg reload
swaync-client -rs
swaync-client -R
