# access-os-branding — OBS packaging for Access OS

Packaging record for the `access-os-branding` RPM in the OBS project
[home:Boo15mario:AccessOS](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/access-os-branding),
built for `openSUSE_Tumbleweed` (x86_64 project; the package itself
is noarch).

- Package: **access-os-branding 1.1-1** (noarch), MIT licensed
- OBS build: **succeeded** (2026-12-21); published as
  access-os-branding-1.1-4.1.noarch.rpm at
  https://download.opensuse.org/repositories/home:/Boo15mario:/AccessOS/openSUSE_Tumbleweed/
- What it is: Access OS's identity package and its
  distribution-release replacement. It owns /usr/lib/os-release,
  provides and conflicts `distribution-release` (the Aeon/Kalpa
  pattern, so openSUSE-release is not installed), ships
  /etc/products.d/AccessOS.prod, its own zypp vendor-stickiness
  config (/etc/zypp/vendors.d/00-AccessOS.conf), the issue/issue.net
  console banners and motd welcome, and the wallpaper payload —
  including `Provides: wallpaper-branding = 84.87.20240405`, the
  exact version desktop-data-openSUSE requires.
- Artwork: the dark wallpaper comes from
  https://github.com/Boo15mario/access-os-artwork (MIT); the light
  twin, Sound Rings, Braille Dots (its dots spell "Access OS" in
  real Braille) and Waveform wallpapers were generated for Access OS
  on 2026-12-21. The PNG masters live in `artwork-source/` here.

## Sources

The spec (`access-os-branding.spec`) and its Source0 tarball
(`access-os-branding-1.1.tar.gz`) live in this folder, alongside the
`artwork-source/` PNG masters the tarball's wallpapers were built
from.

| Source | sha256 |
|---|---|
| access-os-branding.spec | 5ff17987e55d09c8f137aea6b0f70c4eec77321fe9189b4e5c4dbcf5e59ba953 |
| access-os-branding-1.1.tar.gz | 272e06b5031288fad45f622f1cf77b7c411b1c85fdbef0fd955e0d53f1f32604 |

## How the OBS build is produced

The spec and tarball in this folder are uploaded to the package in
the OBS project (web UI or `osc`), replacing the previous version's
files; OBS builds and publishes automatically. The 1.1 upload first
failed the SUSE post-build filelist check on five directories the
package installs into but did not own (/etc/zypp,
/etc/zypp/vendors.d, /usr/share/backgrounds,
/usr/share/gnome-background-properties, /usr/share/wallpapers); the
spec committed here carries the %dir ownership fix, and the rebuild
with it succeeded and published.
