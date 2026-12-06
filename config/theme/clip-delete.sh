#!/usr/bin/env bash
choice=$( (printf "delete all\n"; cliphist list) | fuzzel --dmenu -p "delete clip: " )
[ -z "$choice" ] && exit 0

if [[ "${choice,,}" == "delete all" ]]; then
    cliphist wipe
else
    printf "%s\n" "$choice" | cliphist delete
fi
