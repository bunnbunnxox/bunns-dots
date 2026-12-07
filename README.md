<h1 align=center>🐰 bunns-dots</h1>

<div align=center>

![GitHub last commit](https://img.shields.io/github/last-commit/bunnbunnxox/bunns-dots?style=for-the-badge&labelColor=101418&color=f5c2e7)
![GitHub Repo stars](https://img.shields.io/github/stars/bunnbunnxox/bunns-dots?style=for-the-badge&labelColor=101418&color=89b4fa)
![Sway](https://img.shields.io/badge/arch%20linux-sway-1793d1?style=for-the-badge&logo=arch-linux&logoColor=ffffff&labelColor=101418)

</div>

<br>

![preview](assets/preview.png)

## ✨ components & features

- **window manager:** [`Sway`](https://swaywm.org) (Wayland)
- **bar & notifications:** `Waybar` & `SwayNC` (with smooth opacity hover effects and dynamic pill styles)
- **launcher:** [`Fuzzel`](https://codeberg.org)
- **terminal & shell:** [`Foot`](https://codeberg.org) & [`Fish`](https://fishshell.com)
- **prompt:** [`Starship`](https://starship.rs) (pastel powerline style)
- **wallpaper & dynamic theming:** [`Waypaper`](https://github.com/anufrievroman/waypaper) + [`gSlapper`](https://github.com/Nomadcxx/gSlapper) for lightweight image & `.mp4` video wallpapers, paired with a custom python script (`gen-colors.py`) using Pillow & `ffmpeg` to auto-generate matching color palettes for your window borders, Waybar, Swaylock, Fuzzel, SwayNC, and terminal OSC escape sequences.


## 📦 installation

run these commands on a fresh Arch Linux (or Arch-based) install to pull dependencies, set up the AUR helper (`yay`), and copy your configs right into place:

```bash
git clone https://github.com
cd bunns-dots
chmod +x install.sh
./install.sh
```

## ⌨️ keybindings

<table>
  <tr>
    <th>category</th>
    <th>shortcut</th>
    <th>action</th>
  </tr>
  <tr>
    <td rowspan="5"><b>apps & tools</b></td>
    <td><kbd>Super</kbd> + <kbd>Return</kbd></td>
    <td>open terminal (<code>foot</code>)</td>
  </tr>
  <tr>
    <td><kbd>Super</kbd> + <kbd>d</kbd> / <kbd>Space</kbd></td>
    <td>open app launcher (<code>fuzzel</code>)</td>
  </tr>
  <tr>
    <td><kbd>Super</kbd> + <kbd>Shift</kbd> + <kbd>w</kbd></td>
    <td>open wallpaper picker (<code>waypaper</code>)</td>
  </tr>
  <tr>
    <td><kbd>Super</kbd> + <kbd>t</kbd></td>
    <td>toggle light / dark theme mode</td>
  </tr>
  <tr>
    <td><kbd>Super</kbd> + <kbd>/</kbd></td>
    <td>search all active keybindings</td>
  </tr>
  <tr>
    <td rowspan="4"><b>utilities</b></td>
    <td><kbd>Print</kbd></td>
    <td>fullscreen screenshot + annotate</td>
  </tr>
  <tr>
    <td><kbd>Super</kbd> + <kbd>Shift</kbd> + <kbd>s</kbd></td>
    <td>region screenshot + annotate</td>
  </tr>
  <tr>
    <td><kbd>Super</kbd> + <kbd>v</kbd></td>
    <td>clipboard history (<code>cliphist</code>)</td>
  </tr>
  <tr>
    <td><kbd>Super</kbd> + <kbd>Alt</kbd> + <kbd>v</kbd></td>
    <td>delete clipboard entry</td>
  </tr>
  <tr>
    <td rowspan="6"><b>window & session</b></td>
    <td><kbd>Super</kbd> + <kbd>q</kbd></td>
    <td>close focused window</td>
  </tr>
  <tr>
    <td><kbd>Super</kbd> + <kbd>f</kbd></td>
    <td>toggle fullscreen</td>
  </tr>
  <tr>
    <td><kbd>Super</kbd> + <kbd>Shift</kbd> + <kbd>Space</kbd></td>
    <td>toggle floating mode</td>
  </tr>
  <tr>
    <td><kbd>Super</kbd> + <kbd>Escape</kbd></td>
    <td>lock screen (<code>swaylock</code>)</td>
  </tr>
  <tr>
    <td><kbd>Super</kbd> + <kbd>Shift</kbd> + <kbd>c</kbd></td>
    <td>reload sway config</td>
  </tr>
  <tr>
    <td><kbd>Super</kbd> + <kbd>Shift</kbd> + <kbd>e</kbd></td>
    <td>exit sway session</td>
  </tr>
</table>


## 🎨 theming & wallpapers

wallpapers (both static images and `.mp4` videos) are managed via Waypaper and `gSlapper`. whenever you switch your wallpaper or toggle between light and dark mode using your custom keybind (`Super + t`), everything syncs automatically and reloads your Sway borders and widgets instantly!

## 💾 backups

to create a quick local snapshot of your active config state into a tarball, just run:

```bash
./backup.sh
```

to restore that snapshot later:

```bash
~/.config/theme/restore.sh
```
