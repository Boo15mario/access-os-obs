# Access OS Hyprland 0.57.2 — Tumbleweed stack

This project builds and publishes its own Hyprland stack. Only the existing
openSUSE:Factory/standard base path is needed; no community COPR or
X11:Wayland repository is added at build or install time.

Current upstream compositor release verified via hyprwm/Hyprland/releases/latest
on 2026-12-26: v0.57.2. Nine independent copies are maintained here, with
immutable source identities and full SHA256 records in each package directory.
Factory's already-compatible source recipes were used rather than porting the
Fedora recipes literally. This avoids their distro-specific dependency names.

## Dependency graph

hyprwayland-scanner 0.4.6 -> pugixml
hyprutils 0.14.5 -> pixman-1
hyprlang 0.6.7 -> hyprutils
hyprcursor 0.1.13 -> hyprlang, cairo, librsvg, libzip, tomlplusplus
hyprgraphics 0.8.0 -> hyprutils, DRM/pixman/cairo/pango, JPEG/WebP/magic/PNG/RSVG,
  GIF; optional JXL/HEIF are enabled by the inherited Factory recipe
hyprwire 0.3.1 -> hyprutils, libffi, pugixml (scanner)
aquamarine 0.16.0 -> hyprutils, hyprwayland-scanner, libseat>=0.8.0,
  libinput>=1.26.0, Wayland client/protocols, pixman, DRM, GBM, udev,
  libdisplay-info, hwdata, EGL/GLES3
hyprland-protocols 0.8.0 -> CMake; Factory recipe uses Wayland/uuid build deps
hyprland 0.57.2 -> aquamarine>=0.15.0 (recipe requests >=0.16.0),
  hyprutils>=0.14.3, hyprlang>=0.6.7, hyprcursor>=0.1.7 (recipe >=0.1.9),
  hyprgraphics>=0.5.1, hyprwayland-scanner>=0.3.10,
  hyprland-protocols>=0.8.0, hyprwire>=0.3.0 (IPC subcomponents).

All direct BuildRequires, including version bounds, are in hyprland.spec and
library specs; those are the executable closure definition. Base supplies
CMake>=3.30, recent C++26-capable compiler (Factory compatibility patch retained),
Git/Ninja/pkg-config/systemd macros, OpenGL/EGL/GLES3/glslang,
Cairo/Pango/pixman, xcursor/xkbcommon>=1.11.0, UUID,
Wayland server>=1.22.91 and protocols>=1.49, libinput>=1.29,
DRM/GBM/udev, libeis, GIO, re2, muparser, lcms2, libcanberra,
Lua 5.5, readline, tomlplusplus, Vulkan, sdbus-c++, and XCB/Xwayland.
The pinned Hyprland archive includes submodules (including udis86); its
52 MB source archive is hashed as shipped, never regenerated from moving refs.
No network FetchContent is needed: base glaze-devel 7.2.1 is available.

## Why not every latest Hypr ecosystem package?

The requirement is the current Hyprland compositor and its compatible closure,
not an unrelated mass upgrade. hyprlang 0.6.7 and hyprcursor 0.1.13 meet current
compositor bounds; upstream 0.6.8 / 0.1.14 exist in the local Kate-side COPR
checkout but are not needed to build 0.57.2. Pinning compatible Factory recipes
also preserves native split-library packaging and tested SUSE ownership.

Factory already has Lua 5.5.0, glaze 7.2.1, Wayland protocols 1.50,
libinput 1.33.1, xkbcommon 1.13.3; no private copies are necessary.
No Fedora glaze-v7 compatibility package is needed on this track.

xdg-desktop-portal-hyprland 1.4.1 is already provided by the base repository,
linked against the same hyprutils SONAME 13 and hyprlang SONAME 2; it is not a
compositor build prerequisite. Portal 1.5.0 / hyprtoolkit 0.8.0 are optional
follow-up upgrades, not silently claimed as delivered or runtime-tested here.
Factory's existing 1.4.1 portal uses Qt; the newer toolkit dependency is not
needed for the nine-package compositor closure. hypridle, hyprlock, hyprpaper,
GUI helpers, plugins and shared Access OS config are separate feature choices;
Kate's Fedora/config work is not duplicated here.

## Packaging behavior retained from Factory

- Hyprland disables hyprpm and UWSM session entry; regular Wayland session and
  systemd target remain. Do not assume Fedora package feature parity.
- Factory's openSUSE splash set and donation/nixGL/compiler compatibility
  patches remain; Access OS visual/config policy is separate follow-up work.
- Scanner metadata belongs with its code generator; its inherited narrow
  devel-file-in-non-devel-package exception is preserved. Hyprland's inherited
  unused macro-in-comment filter was removed after actual log review.
  No broad or newly invented filters were added.
- Packaging/build success is NOT an installed-session, portal or accessibility
  acceptance result. No Hyprland installation was performed on hermes-boo.

Per-package package-meta.xml explicitly enables debuginfo only for the
Tumbleweed x86_64 target; unrelated project flags were not changed.
The scanner retains its small pinned .obscpio archive and uses inherited
buildtime tar/recompress services to produce Source0 without network access.

Publication verification and remaining work are recorded in
/home/hermes/sarah-hyprland-report.md on hermes-boo. Binary presence must be
verified in the public download repository and RPM DISTURL must match the
recorded OBS source identity; succeeded build state alone is insufficient.
