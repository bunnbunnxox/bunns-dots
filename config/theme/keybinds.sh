#!/usr/bin/env bash
grep -E "^\s*bindsym" ~/.config/sway/config | sed "s/bindsym[[:space:]]*//" | sed "s/\$mod+/Super + /g" | fuzzel --dmenu -p "keybindings ✦ "
