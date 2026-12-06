<h1 align=center>🐰 bunns-dots</h1>

<div align=center>

![GitHub last commit](https://img.shields.io/github/last-commit/bunnbunnxox/bunns-dots?style=for-the-badge&labelColor=101418&color=f5c2e7)
![GitHub Repo stars](https://img.shields.io/github/stars/bunnbunnxox/bunns-dots?style=for-the-badge&labelColor=101418&color=89b4fa)
![Arch Linux](https://img.shields.io/badge/arch%20linux-cachyos-1793d1?style=for-the-badge&logo=arch-linux&logoColor=ffffff&labelColor=101418)

</div>

<br>

![preview](assets/preview.png)

## ✨ components & features

- **window manager:** [`Sway`](https://swaywm.org) (Wayland)
- **bar & notifications:** `Waybar` & `SwayNC` (with smooth opacity hover effects and dynamic pill styles)
- **launcher:** [`Fuzzel`](https://codeberg.org/dnkl/fuzzel)
- **terminal & shell:** [`Foot`](https://codeberg.org/dnkl/foot) & [`Fish`](https://fishshell.com)
- **prompt:** [`Starship`](https://starship.rs) (pastel powerline style)
- **dynamic theming:** a custom python script (`gen-colors.py`) that reads your current [`Waypaper`](https://github.com/anufrievroman/waypaper) wallpaper using Pillow to auto-generate matching color palettes for your window borders, Waybar, Swaylock, Fuzzel, SwayNC, and terminal OSC escape sequences.

## 📦 installation

run these commands on a fresh Arch or CachyOS install to pull dependencies, set up the AUR helper (`yay`), and copy your configs right into place:

```bash
git clone https://github.com/bunnbunnxox/bunns-dots.git
cd bunns-dots
chmod +x install.sh
./install.sh
```

## 🎨 theming & wallpapers

wallpapers are managed via Waypaper. whenever you switch your wallpaper or toggle between light and dark mode using your custom keybind (`Super + t`), everything syncs automatically and reloads your Sway borders and widgets instantly!

## 💾 backups

to create a quick local snapshot of your active config state into a tarball, just run:

```bash
./backup.sh
```
