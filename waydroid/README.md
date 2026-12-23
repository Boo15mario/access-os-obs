# waydroid — OBS packaging for Access OS

Packaging record for the `waydroid` RPM in the OBS project
[home:Boo15mario:AccessOS](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/waydroid),
built for `openSUSE_Tumbleweed` (noarch).

- Package: **waydroid 1.6.3-1**, GPL-3.0-or-later.
- OBS build: **not yet submitted** — staged 2026-12-22, upload-ready.
  Upload via the signed-in browser or an authenticated `osc commit`
  of this directory (same route as the seven own packages).
- What it is: Waydroid, the LXC-container Android environment.
  Not in Tumbleweed at all (verified 2026-12-22: no `waydroid`
  source package in openSUSE:Factory, no binary in the Tumbleweed
  oss metadata).

## The dependency chain

Waydroid needs the Android binder client stack, none of which
Tumbleweed ships (all verified absent from Factory and from the
oss binary metadata 2026-12-22). All three are packaged in this
same OBS project, in build order:

1. `libglibutil` 1.0.83 (sailfishos/libglibutil)
2. `libgbinder` 1.1.57 (mer-hybris/libgbinder)
3. `python3-gbinder` 1.1.1 (waydroid/gbinder-python)

Everything else Waydroid needs is in Tumbleweed: lxc,
python314-gobject (python3-gi), python314-dbus-python
(python3-dbus), typelib-1_0-Gtk-3_0, polkit, iptables, dbus-1.

## What the package does NOT contain

- **The Android system/vendor images.** They are multi-GB and are
  downloaded by `waydroid init` on first run. That first run is
  the standing first-run step for the Access OS image; see
  BUILD-NOTES.md in Boo15mario/access-os.
- **A binder-capable kernel.** Waydroid needs the Android binder
  driver (CONFIG_ANDROID_BINDER_IPC). Tumbleweed's kernel-default
  does not build it: the x86_64 default config in
  openSUSE/kernel-source has CONFIG_ANDROID unset and no
  CONFIG_ANDROID_BINDER_IPC line at all (checked 2026-12-22).
  The package installs and the tools run, but the container
  cannot start until the user runs a kernel that provides
  /dev/binder (a kernel built with CONFIG_ANDROID_BINDER_IPC=m/y,
  or an out-of-tree binder_linux module). Solving that is
  deliberately out of scope for this packaging pass.

## Adaptation notes

- Install is upstream's own Makefile (`make install` +
  `make install_apparmor`), with the /usr/bin/waydroid symlink
  rewritten to its final path after the Makefile creates it with
  a buildroot-relative realpath.
- Dependencies are upstream's debian/control list mapped to
  Tumbleweed names (see the spec header).
- The systemd unit (waydroid-container.service) is shipped but
  not force-enabled by the package; the Access OS image's
  config.sh already carries the enable block.

## Local validation note

The spec parses clean (`rpmspec -P`) and a full local `rpmbuild`
succeeded on the staging VM (with the SUSE-only `%{_unitdir}`
macro and BuildRequires supplied by hand — Ubuntu's rpm has
neither); the resulting RPM's payload was inspected and is
complete (tools, data/configs, scripts, D-Bus/polkit files,
AppArmor profiles, unit). First-build watch items on OBS: SUSE
brp checks on the Python payload, and whether the
applications/*.desktop glob draws any rpmlint complaints.

## Sources

The spec and the source tarball live in this folder and are
committed to git (small). Verify the tarball against the sha256
below before uploading.

| Source | sha256 |
|---|---|
| waydroid.spec | 098e455ea1f6a5e325de757149efdacb60682afd0b79aa58c29e30646da01f6f |
| waydroid-1.6.3.tar.gz | f138a287eb8b0be7be7f7060971446490138bc2c8315665c8aa9c2c85576d8a5 |
