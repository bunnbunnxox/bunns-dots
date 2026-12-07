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

# extract a static frame if the wallpaper is a video (for Pillow & Swaylock)
video_exts = (".mp4", ".mkv", ".webm", ".mov", ".avi")
if wp_path.lower().endswith(video_exts):
    cache_dir = os.path.expanduser("~/.cache")
    os.makedirs(cache_dir, exist_ok=True)
    img_path = os.path.join(cache_dir, "current_wp_frame.png")
    subprocess.run(
        ["ffmpeg", "-y", "-i", wp_path, "-vframes", "1", "-q:v", "2", img_path],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=True,
    )
else:
    img_path = wp_path

img = Image.open(img_path).convert("RGB").resize((64, 64))
pixels = sorted(list(img.get_flattened_data() if hasattr(img, "get_flattened_data") else img.getdata()), key=lambda c: sum(c))

dark_bg = pixels[int(len(pixels) * 0.12)]
light_bg = pixels[int(len(pixels) * 0.85)]
accent = pixels[int(len(pixels) * 0.55)]

def hex_c(rgb):
    return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"

ac_hex = hex_c(accent)
ac_raw = ac_hex.lstrip("#")

theme_mode_file = os.path.expanduser("~/.config/theme/current")
try:
    with open(theme_mode_file, "r") as f:
        mode = f.read().strip()
except Exception:
    mode = "light"

current_bg = dark_bg if mode == "dark" else light_bg
current_bg_hex = hex_c(current_bg)

if mode == "dark":
    fg_hex = "#e6edf7"
    pill_rgba = f"rgba({dark_bg[0]}, {dark_bg[1]}, {dark_bg[2]}, 0.90)"
else:
    fg_hex = "#1e1e2e"
    pill_rgba = f"rgba({light_bg[0]}, {light_bg[1]}, {light_bg[2]}, 0.95)"

light_css = f"""@define-color pill_bg rgba({light_bg[0]}, {light_bg[1]}, {light_bg[2]}, 0.95);
@define-color accent {ac_hex};
@define-color fg #1e1e2e;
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

shutil.copy(f"{base}/colors-{mode}.css", f"{base}/colors.css")

# --- Sync GTK Theme setting ---
gtk_pref = "prefer-dark" if mode == "dark" else "prefer-light"
gtk_theme_name = "Adwaita-dark" if mode == "dark" else "Adwaita"
subprocess.run(["gsettings", "set", "org.gnome.desktop.interface", "color-scheme", gtk_pref], check=False)
subprocess.run(["gsettings", "set", "org.gnome.desktop.interface", "gtk-theme", gtk_theme_name], check=False)

# --- Update Waypaper config mode if present ---
waypaper_cfg_path = os.path.expanduser("~/.config/waypaper/config.ini")
if os.path.exists(waypaper_cfg_path):
    with open(waypaper_cfg_path, "r") as f:
        wp_content = f.read()
    if "dark = " in wp_content:
        import re
        wp_content = re.sub(r'dark = \w+', f'dark = {str(mode == "dark").lower()}', wp_content)
        with open(waypaper_cfg_path, "w") as f:
            f.write(wp_content)

# --- Sway Borders ---
sway_borders = f"""client.focused {ac_hex} #181e2c {fg_hex} {ac_hex} {ac_hex}
client.unfocused #3b4252 #181e2c #94a3b8 #3b4252 #3b4252
"""
sway_border_dir = os.path.expanduser("~/.config/sway")
os.makedirs(sway_border_dir, exist_ok=True)
with open(os.path.join(sway_border_dir, "border-colors.conf"), "w") as f:
    f.write(sway_borders)

# --- Swaylock (uses img_path so video wallpapers still give a valid lockscreen image!) ---
in_col = "181e2cdd" if mode == "dark" else "f4f8fccd"
txt_col = "e6edf7ff" if mode == "dark" else "0b0f19ff"

swaylock_dir = os.path.expanduser("~/.config/swaylock")
os.makedirs(swaylock_dir, exist_ok=True)
lock_cfg = f"""image={img_path}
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

# --- Fuzzel ---
fuzzel_dir = os.path.expanduser("~/.config/fuzzel")
os.makedirs(fuzzel_dir, exist_ok=True)

fuzz_bg = hex_c(dark_bg).lstrip("#") if mode == "dark" else hex_c(light_bg).lstrip("#")
fuzz_fg = "e6edf7" if mode == "dark" else "1e1e2e"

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
selection-text=0b0f19ff
selection-match=0b0f19ff
border={ac_raw}ff
"""
with open(os.path.join(fuzzel_dir, "fuzzel.ini"), "w") as f:
    f.write(fuzzel_cfg)

# --- Dynamic Starship Config ---
starship_toml_path = os.path.expanduser("~/.config/starship.toml")
subprocess.run(["starship", "preset", "pastel-powerline", "-o", starship_toml_path, "--force"], check=False)

if os.path.exists(starship_toml_path):
    with open(starship_toml_path, "r") as f:
        toml_content = f.read()

    color_map = {
        "#9A348E": ac_hex,
        "#DA627D": current_bg_hex,
        "#FCA17D": ac_hex,
        "#86BBD8": current_bg_hex,
        "#06969A": ac_hex,
        "#33658A": current_bg_hex,
    }
    for old_c, new_c in color_map.items():
        toml_content = toml_content.replace(old_c, new_c)

    with open(starship_toml_path, "w") as f:
        f.write(toml_content)

# --- Generate SwayNC Theme ---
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

# sync terminal OSC palette
import colorsys

r, g, b = [c / 255.0 for c in accent]
h, l, s = colorsys.rgb_to_hls(r, g, b)
base_sat = max(0.35, min(0.75, s))
base_lit = 0.68 if mode == "dark" else 0.42

def shifted_hex(hue_offset, sat_mult=1.0, lit_offset=0.0):
    nh = (h + hue_offset) % 1.0
    ns = max(0.08, min(0.90, base_sat * sat_mult))
    nl = max(0.15, min(0.88, base_lit + lit_offset))
    nr, ng, nb = colorsys.hls_to_rgb(nh, nl, ns)
    return f"#{int(nr*255):02x}{int(ng*255):02x}{int(nb*255):02x}"

ansi_16 = [
    current_bg_hex,                          # 0: black (bg)
    shifted_hex(-0.08, 1.1, 0.0),            # 1: red / warm shift
    shifted_hex(0.28, 0.9, 0.02),            # 2: green / foliage shift
    shifted_hex(0.12, 0.95, 0.04),           # 3: yellow / warm highlight
    ac_hex,                                  # 4: blue / primary wallpaper accent
    shifted_hex(-0.15, 1.0, 0.02),           # 5: magenta / secondary accent
    shifted_hex(0.08, 0.95, 0.03),           # 6: cyan / analogous accent
    fg_hex,                                  # 7: white (fg)
    shifted_hex(0.0, 0.25, 0.14 if mode == "dark" else -0.14), # 8: bright black (comments)
    shifted_hex(-0.08, 1.15, 0.07),          # 9: bright red
    shifted_hex(0.28, 0.95, 0.07),           # 10: bright green
    shifted_hex(0.12, 1.0, 0.08),            # 11: bright yellow
    shifted_hex(0.0, 1.05, 0.08),            # 12: bright blue (bright accent)
    shifted_hex(-0.15, 1.05, 0.08),          # 13: bright magenta
    shifted_hex(0.08, 1.0, 0.08),            # 14: bright cyan
    "#ffffff" if mode == "dark" else "#0b0f19", # 15: bright white
]
# ^had to ask AI to gen this because I was LAZZYYYYYYY^

osc_palette = "".join(f"\033]4;{i};{col}\a" for i, col in enumerate(ansi_16))
osc_full = f"{osc_palette}\033]10;{fg_hex}\a\033]11;{current_bg_hex}\a\033]12;{ac_hex}\a"

seq_path = os.path.expanduser("~/.config/theme/sequences.txt")
os.makedirs(os.path.dirname(seq_path), exist_ok=True)
with open(seq_path, "w") as f:
    f.write(osc_full)

# Apply immediately to all currently open terminal windows
import glob
for pts in glob.glob("/dev/pts/[0-9]*"):
    try:
        with open(pts, "w") as tty:
            tty.write(osc_full)
    except Exception:
        pass


subprocess.run(["swaync-client", "-rs"], check=False)
subprocess.run(["swaync-client", "-R"], check=False)
subprocess.run(["swaymsg", "reload"], check=False)
print("Updated Waybar, Sway, Swaylock, Fuzzel, SwayNC, Starship, and reloaded Sway successfully!")
