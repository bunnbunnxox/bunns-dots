#!/usr/bin/env bash
nmcli device wifi rescan 2>/dev/null
chosen=$(nmcli -t -f SSID,SECURITY,SIGNAL device wifi list | grep -v "^:" | awk -F: '{print $1 " (" $2 " - " $3 "%)"}' | fuzzel --dmenu -p "Wi-Fi: ")
[ -z "$chosen" ] && exit 0
ssid=$(echo "$chosen" | sed 's/ ([^)]*)$//')

if nmcli connection show "$ssid" >/dev/null 2>&1; then
nmcli connection up "$ssid"
elif echo "$chosen" | grep -q "802.1X"; then
user=$(printf "" | fuzzel --dmenu -p "Username: ")
pass=$(printf "" | fuzzel --dmenu --password -p "Password: ")
nmcli connection add type wifi con-name "$ssid" ifname "*" ssid "$ssid" \
        wifi-sec.key-mgmt wpa-eap 802-1x.eap peap 802-1x.phase2-auth mschapv2 \
        802-1x.identity "$user" 802-1x.password "$pass" && nmcli connection up "$ssid"
else
pass=$(printf "" | fuzzel --dmenu --password -p "Password for $ssid: ")
nmcli device wifi connect "$ssid" password "$pass"
fi
