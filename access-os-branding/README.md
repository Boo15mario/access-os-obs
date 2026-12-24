# access-os-branding — OBS packaging for Access OS

Packaging record for the `access-os-branding` RPM in the OBS project
[home:Boo15mario:AccessOS](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/access-os-branding),
built for `openSUSE_Tumbleweed` (x86_64 project; the package itself
is noarch).

- Package: **access-os-branding 1.3-1** (noarch), MIT licensed
- OBS status: 1.2 was uploaded via osc on 2026-12-23 (revision 6)
  and published as access-os-branding-1.2-1.1.noarch.rpm. The 1.3
  sources below were pushed to this repo 2026-12-23; the osc upload,
  build, publish and a fresh-install VM proof (fixed installer +
  this branding) follow the 1.2 pattern and their outcome is
  recorded here once complete.
- What it is: Access OS's identity package and its
  distribution-release replacement. It owns /usr/lib/os-release,
  provides and conflicts `distribution-release` (the Aeon/Kalpa
  pattern, so openSUSE-release is not installed), ships
  /etc/products.d/AccessOS.prod, its own zypp vendor-stickiness
  config (/etc/zypp/vendors.d/00-AccessOS.conf), the issue/issue.net
  console banners and motd welcome, and the wallpaper payload —
  including `Provides: wallpaper-branding = 84.87.20240405`, the
  exact version desktop-data-openSUSE requires.
- What 1.3 adds (2026-12-23): the corrected gdm dconf profile at
  /etc/dconf/profile/gdm — Tumbleweed's shipped vendor profile
  (/usr/share/dconf/profile/gdm, gdm 51.2) lists only user-db:user
  and gdm's compiled defaults file, with no system-db:gdm line, so
  the greeter never read the database the 1.2 keyfile compiles
  into (1.2 VM proof finding). The shipped profile is the vendor
  profile plus that line, order preserved; /etc is the path dconf
  reads in preference to the vendor profile, and no other
  package's file is replaced. With it, the login banner renders
  (login dialog password screen, screendump-verified). The
  background is honestly different on this shell: gnome-shell
  51.2's greeter draws no settings-driven background image in
  greeter mode at all (its layout manager skips background
  creation when sessionMode.isGreeter, and neither the login
  dialog nor the screen shield creates one), so the Braille Dots
  background values stay set — correct, and effective on shells
  whose greeter consumes them, e.g. Fedora's — but do not render
  on Tumbleweed's current shell.
- What 1.2 adds (directed by Alek 2026-12-23):
  - The Access OS GDM (login screen) theme as a dconf keyfile at
    /etc/dconf/db/gdm.d/00-access-os: the greeter background (light
    and dark slots) and lock-screen picture are this package's dark
    Braille Dots wallpaper, and the login banner reads "Welcome to
    Access OS — Based on openSUSE". The keyfile is GNOME's supported
    greeter theming mechanism, chosen over a replaced
    gnome-shell-theme.gresource because it survives gnome-shell
    updates and replaces no other package's files; on Tumbleweed
    it only takes effect with the corrected dconf profile 1.3
    ships (see above). No accessibility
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
(`access-os-branding-1.3.tar.gz`) live in this folder, alongside the
`artwork-source/` PNG masters the tarball's wallpapers were built
from.

| Source | sha256 |
|---|---|
| access-os-branding.spec | e4d03d13141ca4c9316cf216a7e5be0d18169e624212c8f9cfd84cb5cd01c0ab |
| access-os-branding-1.3.tar.gz | 15157b3e65bdfd366595f76dae8533fd721d9cbd20e47025287475fb0bd34d06 |

## How the OBS build is produced

The spec and tarball in this folder are uploaded to the package in
the OBS project (via `osc`), replacing the previous version's
files; OBS builds and publishes automatically. The 1.1 upload first
failed the SUSE post-build filelist check on five directories the
package installs into but did not own (/etc/zypp,
/etc/zypp/vendors.d, /usr/share/backgrounds,
/usr/share/gnome-background-properties, /usr/share/wallpapers); the
spec carries %dir ownership for those, and 1.2 extends the same
practice to the dconf, flatpak and systemd directories it installs
into.
