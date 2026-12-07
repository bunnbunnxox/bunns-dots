#!/usr/bin/env bash
THEME_DIR="$HOME/.config/theme"
STATE_FILE="$THEME_DIR/current"
SEQ_FILE="$THEME_DIR/sequences.txt"

mkdir -p "$THEME_DIR"
CURRENT=$(cat "$STATE_FILE" 2>/dev/null || echo "light")

if [ "$CURRENT" = "light" ]; then
    NEW="dark"
    gsettings set org.gnome.desktop.interface color-scheme "prefer-dark"
    gsettings set org.gnome.desktop.interface gtk-theme "Adwaita-dark"
    echo "dark" > "$STATE_FILE"
else
    NEW="light"
    gsettings set org.gnome.desktop.interface color-scheme "prefer-light"
    gsettings set org.gnome.desktop.interface gtk-theme "Adwaita"
    echo "light" > "$STATE_FILE"
fi

# 1. run master generator script
python3 "$HOME/.config/waybar/gen-colors.py"

# 2. safely apply terminal color escapes (OSC 10/11/12)
if [ "$NEW" = "dark" ]; then
    printf '\e]10;#e6edf7\a\e]11;#181e2c\a\e]12;#7dc4e4\a' > "$SEQ_FILE"
else
    printf '\e]10;#0f131a\a\e]11;#f4f8fc\a\e]12;#3b82f6\a' > "$SEQ_FILE"
fi

for pts in /dev/pts/[0-9]*; do
    [ -w "$pts" ] && cat "$SEQ_FILE" > "$pts" 2>/dev/null
done

# 3. clean reload for Waybar, Sway, and SwayNC
killall -9 waybar 2>/dev/null
sleep 0.1
waybar >/dev/null 2>&1 &
swaymsg reload
swaync-client -rs
swaync-client -R
