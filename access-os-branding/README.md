# access-os-branding — OBS packaging for Access OS

Packaging record for the `access-os-branding` RPM in the OBS project
[home:Boo15mario:AccessOS](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/access-os-branding),
built for `openSUSE_Tumbleweed` (x86_64 project; the package itself
is noarch).

- Package: **access-os-branding 1.2-1** (noarch), MIT licensed
- OBS build: **succeeded** (2026-12-23, source revision 6, uploaded
  with osc); published as access-os-branding-1.2-1.1.noarch.rpm at
  https://download.opensuse.org/repositories/home:/Boo15mario:/AccessOS/openSUSE_Tumbleweed/
- VM proof (2026-12-23, on a Tumbleweed system the current CLI
  installer built using this 1.2 package from OBS): the Extension
  Manager half is fully proven — the Flathub remote is present
  system-wide from the shipped remotes.d file, and the first-boot
  unit installed com.mattjakeman.ExtensionManager 0.7.0 as a system
  flatpak and wrote its done-file. The GDM theme half does NOT take
  effect on this snapshot (gdm 51.2 / gnome-shell 51.2): the
  keyfile compiles into the gdm dconf database, but Tumbleweed's
  gdm dconf profile ships without a system-db:gdm line, and even
  with a corrected profile the shell 51 greeter still renders its
  default backdrop in screendumps. Root-cause evidence is recorded
  in the Access OS Tumbleweed working notes (GNOME additions).
- What it is: Access OS's identity package and its
  distribution-release replacement. It owns /usr/lib/os-release,
  provides and conflicts `distribution-release` (the Aeon/Kalpa
  pattern, so openSUSE-release is not installed), ships
  /etc/products.d/AccessOS.prod, its own zypp vendor-stickiness
  config (/etc/zypp/vendors.d/00-AccessOS.conf), the issue/issue.net
  console banners and motd welcome, and the wallpaper payload —
  including `Provides: wallpaper-branding = 84.87.20240405`, the
  exact version desktop-data-openSUSE requires.
- What 1.2 adds (directed by Alek 2026-12-23):
  - The Access OS GDM (login screen) theme as a dconf keyfile at
    /etc/dconf/db/gdm.d/00-access-os: the greeter background (light
    and dark slots) and lock-screen picture are this package's dark
    Braille Dots wallpaper, and the login banner reads "Welcome to
    Access OS — Based on openSUSE". The keyfile rides the gdm
    package's own dconf profile (system-db:gdm) — GNOME's supported
    greeter theming mechanism, chosen over a replaced
    gnome-shell-theme.gresource because it survives gnome-shell
    updates and replaces no other package's files. No accessibility
    key is touched; a guarded %posttrans recompiles the dconf
    databases (Requires(posttrans): dconf).
  - Flathub enabled system-wide by default: Flathub's own repo
    definition ships at /usr/share/flatpak/remotes.d/flathub.flatpakrepo,
    which flatpak picks up automatically. A statically enabled
    first-boot oneshot, access-os-extension-manager.service,
    installs com.mattjakeman.ExtensionManager (by Matthew Jakeman;
    app ID and author verified against the Flathub API on
    2026-12-23) as a system flatpak once the network is up,
    retrying on later boots until it succeeds. The spec therefore
    carries `Requires: flatpak`.
- Artwork: the dark wallpaper comes from
  https://github.com/Boo15mario/access-os-artwork (MIT); the light
  twin, Sound Rings, Braille Dots (its dots spell "Access OS" in
  real Braille) and Waveform wallpapers were generated for Access OS
  on 2026-12-21. The PNG masters live in `artwork-source/` here.

## Sources

The spec (`access-os-branding.spec`) and its Source0 tarball
(`access-os-branding-1.2.tar.gz`) live in this folder, alongside the
`artwork-source/` PNG masters the tarball's wallpapers were built
from.

| Source | sha256 |
|---|---|
| access-os-branding.spec | 2a7d0dc2765671aa44d57e3617c963eabfdc6e2eaf3c5d3d6822e5bd352247a6 |
| access-os-branding-1.2.tar.gz | 06edb04524ced5b02c3870e7cc2fb5159992452f2ce748fea88b0cf68aabf5d2 |

## How the OBS build is produced

The spec and tarball in this folder are uploaded to the package in
the OBS project (web UI or `osc`), replacing the previous version's
files; OBS builds and publishes automatically. The 1.1 upload first
failed the SUSE post-build filelist check on five directories the
package installs into but did not own (/etc/zypp,
/etc/zypp/vendors.d, /usr/share/backgrounds,
/usr/share/gnome-background-properties, /usr/share/wallpapers); the
spec carries %dir ownership for those, and 1.2 extends the same
practice to the dconf, flatpak and systemd directories it installs
into.
