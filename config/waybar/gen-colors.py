import sys, shutil, os, subprocess
from PIL import Image

if len(sys.argv) > 1:
    wp_path = sys.argv[1]
else:
    wp_path = "~/Pictures/wallpaper.jpg"
    try:
        waypaper_cfg = os.path.expanduser("~/.config/waypaper/config.ini")
        if os.path.exists(waypaper_cfg):
            with open(waypaper_cfg, "r") as f:
                for line in f:
                    if line.startswith("wallpaper ="):
                        wp_path = line.split("=")[1].strip()
                        break
    except Exception:
        pass
    wp_path = os.path.expanduser(wp_path)

if not os.path.exists(wp_path):
    print(f"Error: Wallpaper not found at {wp_path}")
    sys.exit(1)

img = Image.open(wp_path).convert("RGB").resize((64, 64))
pixels = sorted(list(img.getdata()), key=lambda c: sum(c))

dark_bg = pixels[int(len(pixels) * 0.12)]
light_bg = pixels[int(len(pixels) * 0.85)]
accent = pixels[int(len(pixels) * 0.55)]

def hex_c(rgb):
    return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"

ac_hex = hex_c(accent)
ac_raw = ac_hex.lstrip("#")

light_css = f"""@define-color pill_bg rgba({light_bg[0]}, {light_bg[1]}, {light_bg[2]}, 0.92);
@define-color accent {ac_hex};
@define-color fg #0f131a;
"""

dark_css = f"""@define-color pill_bg rgba({dark_bg[0]}, {dark_bg[1]}, {dark_bg[2]}, 0.90);
@define-color accent {ac_hex};
@define-color fg #e6edf7;
"""

base = os.path.expanduser("~/.config/waybar")
os.makedirs(base, exist_ok=True)

with open(f"{base}/colors-light.css", "w") as f:
    f.write(light_css)
with open(f"{base}/colors-dark.css", "w") as f:
    f.write(dark_css)

theme_mode_file = os.path.expanduser("~/.config/theme/current")
try:
    with open(theme_mode_file, "r") as f:
        mode = f.read().strip()
except Exception:
    mode = "light"

shutil.copy(f"{base}/colors-{mode}.css", f"{base}/colors.css")

sway_borders = f"""client.focused {ac_hex} #181e2c #e6edf7 {ac_hex} {ac_hex}
client.unfocused #3b4252 #181e2c #94a3b8 #3b4252 #3b4252
"""
sway_border_dir = os.path.expanduser("~/.config/sway")
os.makedirs(sway_border_dir, exist_ok=True)
with open(os.path.join(sway_border_dir, "border-colors.conf"), "w") as f:
    f.write(sway_borders)

in_col = "181e2cdd" if mode == "dark" else "ecf4fddd"
txt_col = "e6edf7ff" if mode == "dark" else "0f131aff"

swaylock_dir = os.path.expanduser("~/.config/swaylock")
os.makedirs(swaylock_dir, exist_ok=True)
lock_cfg = f"""image={wp_path}
scaling=fill
indicator-radius=90
indicator-thickness=8
ring-color={ac_raw}ff
key-hl-color=ffffffcc
inside-color={in_col}
text-color={txt_col}
line-color=00000000
separator-color=00000000
inside-ver-color={ac_raw}cc
ring-ver-color={ac_raw}ff
inside-wrong-color=f38ba8dd
ring-wrong-color=f38ba8ff
"""
with open(os.path.join(swaylock_dir, "config"), "w") as f:
    f.write(lock_cfg)

fuzzel_dir = os.path.expanduser("~/.config/fuzzel")
os.makedirs(fuzzel_dir, exist_ok=True)

fuzz_bg = hex_c(dark_bg).lstrip("#") if mode == "dark" else hex_c(light_bg).lstrip("#")
fuzz_fg = "e6edf7" if mode == "dark" else "0f131a"

fuzzel_cfg = f"""[main]
font=JetBrainsMono Nerd Font:size=12:weight=medium
prompt="  "
icon-theme=Papirus
lines=8
width=38
horizontal-pad=24
vertical-pad=18
inner-pad=10
line-height=24

[border]
width=2
radius=14

[colors]
background={fuzz_bg}e6
text={fuzz_fg}ff
prompt={ac_raw}ff
input={fuzz_fg}ff
match={ac_raw}ff
selection={ac_raw}dd
selection-text=111622ff
selection-match=111622ff
border={ac_raw}ff
"""
with open(os.path.join(fuzzel_dir, "fuzzel.ini"), "w") as f:
    f.write(fuzzel_cfg)

swaync_dir = os.path.expanduser("~/.config/swaync")
os.makedirs(swaync_dir, exist_ok=True)

swaync_cfg = """{
  "positionX": "right",
  "positionY": "top",
  "layer": "overlay",
  "control-center-margin-top": 12,
  "control-center-margin-bottom": 12,
  "control-center-margin-right": 12,
  "notification-icon-size": 48,
  "notification-body-image-height": 100,
  "notification-body-image-width": 200,
  "timeout": 5,
  "timeout-low": 3,
  "timeout-critical": 0,
  "fit-to-screen": false,
  "control-center-width": 380,
  "notification-window-width": 360,
  "keyboard-shortcuts": true,
  "image-visibility": "when-available",
  "transition-time": 200,
  "hide-on-clear": false,
  "hide-on-action": true,
  "widgets": ["title", "dnd", "notifications"]
}
"""

swaync_css = f"""@keyframes shrink-bar {{
  from {{ background-size: 100% 3px; }}
  to {{ background-size: 0% 3px; }}
}}

* {{
  font-family: "JetBrainsMono Nerd Font", monospace;
}}

.notification-row {{
  outline: none;
  margin: 6px 12px;
  background: transparent;
}}

.notification-row:hover,
.notification-row:focus {{
  background: transparent;
}}

.notification-background {{
  background: transparent;
  padding: 0;
}}

.notification {{
  background-color: #{fuzz_bg}cc;
  color: #{fuzz_fg};
  border: 2px solid #{ac_raw};
  border-radius: 14px;
  padding: 10px 14px;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.22);
  background-image: linear-gradient(#{ac_raw}, #{ac_raw});
  background-repeat: no-repeat;
  background-position: bottom left;
  animation: shrink-bar 5s linear forwards;
  transition: background-color 0.15s ease-in-out;
}}

.notification:hover,
.notification-row:hover .notification,
.notification-row:focus .notification {{
  background-color: #{fuzz_bg}ff;
  color: #{fuzz_fg};
}}

.notification-default-action,
.notification-default-action:hover,
.notification-content,
.notification-content:hover,
.inline-reply,
.notification-action,
.notification-action:hover {{
  background: transparent;
  background-color: transparent;
  background-image: none;
  box-shadow: none;
  border: none;
}}

.summary {{
  font-size: 13px;
  font-weight: 700;
  color: #{fuzz_fg};
}}

.body {{
  font-size: 12px;
  color: #{fuzz_fg};
  opacity: 0.9;
}}

.close-button {{
  background-color: #{ac_raw}55;
  color: #{fuzz_fg};
  border-radius: 50%;
  border: none;
  box-shadow: none;
  text-shadow: none;
}}

.close-button:hover {{
  background-color: #{ac_raw};
  color: #111622;
}}

.control-center {{
  background-color: #{fuzz_bg}f2;
  color: #{fuzz_fg};
  border: 2px solid #{ac_raw};
  border-radius: 16px;
  padding: 12px;
}}

.widget-title > button {{
  background-color: #{ac_raw};
  color: #111622;
  border-radius: 8px;
  padding: 4px 10px;
  font-weight: 600;
  border: none;
}}
"""

with open(os.path.join(swaync_dir, "config.json"), "w") as f:
    f.write(swaync_cfg)
with open(os.path.join(swaync_dir, "style.css"), "w") as f:
    f.write(swaync_css)

starship_toml_path = os.path.expanduser("~/.config/starship.toml")
pill_bg_hex = hex_c(dark_bg) if mode == "dark" else hex_c(light_bg)
txt_hex = "#e6edf7" if mode == "dark" else "#0f131a"

subprocess.run(["starship", "preset", "pastel-powerline", "-o", starship_toml_path], check=False)
if os.path.exists(starship_toml_path):
    with open(starship_toml_path, "r") as f:
        toml_content = f.read()

    color_map = {
        "#9A348E": ac_hex,
        "#DA627D": pill_bg_hex,
        "#FCA17D": ac_hex,
        "#86BBD8": pill_bg_hex,
        "#06969A": ac_hex,
        "#33658A": pill_bg_hex,
        "fg:#FFFFFF": f"fg:{txt_hex}",
    }
    for old_c, new_c in color_map.items():
        toml_content = toml_content.replace(old_c, new_c)

    with open(starship_toml_path, "w") as f:
        f.write(toml_content)

swaync_dir = os.path.expanduser("~/.config/swaync")
os.makedirs(swaync_dir, exist_ok=True)

swaync_css = f"""* {{
  font-family: "JetBrainsMono Nerd Font", monospace;
}}

.control-center {{
  background-color: {pill_rgba};
  border: 1px solid {ac_hex};
  border-radius: 12px;
  color: {fg_hex};
}}

.notification {{
  background-color: {pill_rgba};
  border: 1px solid {ac_hex};
  border-radius: 8px;
  color: {fg_hex};
  margin: 6px;
}}

.notification-group {{
  background-color: transparent;
  border: none;
  box-shadow: none;
}}

.notification-group-header {{
  background-color: transparent;
  color: {fg_hex};
}}
"""

with open(os.path.join(swaync_dir, "style.css"), "w") as f:
    f.write(swaync_css)

subprocess.run(["swaync-client", "-rs"], check=False)
subprocess.run(["swaync-client", "-R"], check=False)
print("Updated Waybar, Sway, Swaylock, Fuzzel, SwayNC, and Starship!")
