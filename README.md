<!-- markdownlint-disable -->
<div align="center">
  <img src="./data/icons/hicolor/scalable/apps/tech.digiroad.Convertidor.svg" alt="Icon" width="128" height="128"/>
</div>
<h1 align="center">Convertidor</h1>
<p align="center">A handy, high-precision unit converter.</p>
<p align="center">
  <img src="data/screenshots/preview.png" alt="Convertidor"/>
</p>
<!-- markdownlint-enable -->


## Features

- Conversion of 300+ units of measurement.
- Real-time, bidirectional unit conversion as you type.
- Quick unit search.
- Customizable decimal precision.
- Intuitive and user-friendly interface.
- Built-in notes for units, standards, and constants.


## Installation

The built packages are available on the [releases](https://github.com/GS90/Convertidor/releases) page.

### AppImage

The AppImage is a lightweight build based on your system's GTK4 and `libadwaita` (>= 1.4) libraries, running on the system `python3-gi` runtime.

On systems without a full GNOME desktop, you may need to install the
GObject introspection packages manually — for example, on Ubuntu/Debian:

```bash
sudo apt install gir1.2-gtk-4.0 gir1.2-adw-1
```

On GNOME-based systems these packages are usually preinstalled.

### Flatpak

The latest official release can be downloaded from Flathub.

<a href='https://flathub.org/apps/details/tech.digiroad.Convertidor'><img width='240' alt='Download on Flathub' src='https://flathub.org/api/badge?svg&locale=en'/></a>

### GNOME Builder

GNOME Builder offers the easiest method to build and test Convertidor. Clone the repository and press the «Run Project» button to compile.

### Build from source

```
git clone https://github.com/GS90/Convertidor
cd Convertidor

meson setup build
ninja -C build install
```

By default, meson should install Convertidor to `/usr/local`.


## License

Convertidor is a [free software](https://www.gnu.org/philosophy/free-sw.html) and will always be free. It is released under the terms of the [GNU General Public License](./COPYING).


## Copyright

2025-2026, [Golodnikov Sergey](https://github.com/GS90)
