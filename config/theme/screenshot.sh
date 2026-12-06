#!/usr/bin/env bash
TMP_IMG="/tmp/last_screenshot.png"

if [ "$1" = "region" ]; then
    grim -g "$(slurp)" "$TMP_IMG" || exit 0
else
    grim "$TMP_IMG" || exit 0
fi

wl-copy < "$TMP_IMG"

(
    action=$(notify-send -i "$TMP_IMG" -A "default=annotate" "screenshot copied to clipboard" "click to edit with Satty")
    if [ "$action" = "default" ]; then
        satty --filename "$TMP_IMG" --copy-command wl-copy --early-exit
    fi
) &
