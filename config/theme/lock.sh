#!/bin/bash

# read the current wallpaper from waypaper config
WALLPAPER=$(grep -m 1 "^wallpaper =" ~/.config/waypaper/config.ini | cut -d "=" -f 2 | xargs)

# expand the tilde (~) to absolute path
WALLPAPER="${WALLPAPER/#\~/$HOME}"

# check if the file exists, then lock with it
if [ -f "$WALLPAPER" ]; then
    swaylock -f -i "$WALLPAPER"
else
    swaylock -f -c 181e2c
fi
