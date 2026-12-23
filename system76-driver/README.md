# system76-driver — OBS packaging for Access OS

Packaging record for the `system76-driver` RPM in the OBS project
[home:Boo15mario:AccessOS](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/system76-driver),
built for `openSUSE_Tumbleweed` (noarch payload, x86_64 target).

- Package: **system76-driver 24.04.23-1**, GPL-2.0-or-later.
  (Upstream tags its releases after Ubuntu series; 24.04.23 is
  the newest tag. The szydell/system76 COPR ships the older
  20.04.x line.)
- OBS build: **not yet submitted** — staged 2026-12-22, upload-ready.
- What it is: the System76 Driver application — model quirks,
  the system76-daemon hardware actions, a user daemon, and the
  driver/restore GUI. One of the six System76 packages named in
  the Access OS image's teams/desktop.xml. Not in Tumbleweed
  (verified 2026-12-22 against openSUSE:Factory and the oss
  metadata).

## Adaptation notes

- Payload mirrors upstream's debian packaging: setup.py (the
  system76driver module, the two /usr/bin scripts, desktop entry
  and icon) plus the debian/system76-driver.install payload
  (polkit action, system76-daemon + system76-user-daemon in
  /usr/lib/system76-driver/, the autostart entry, the four
  systemd system-sleep hooks, /var/lib/system76-driver).
- Deliberately dropped from the Ubuntu packaging: the apt
  preferences and update-manager files, the apport hook, and the
  system76-driver-nvidia subpackage (it pins Ubuntu nvidia
  driver package names; Tumbleweed's nvidia story is separate).
- Dependencies are upstream's debian/control list mapped to
  Tumbleweed names (python314-dbus-python, python314-distro,
  python314-evdev, python314-gobject, typelibs). Dropped as
  nonexistent on Tumbleweed: ifupdown, pm-utils (removed from
  Tumbleweed), linux-system76 / pop-default-settings (Ubuntu
  metapackages). The rest of the System76 set (system76-power,
  system76-firmware-daemon, firmware-manager, the two dkms
  packages) is Recommends, not Requires — the driver is useful
  for its quirks alone, and the image installs the set together.
- Not packaged at all: system76-dkms (the third DKMS module —
  it is **not** in the desktop.xml System76 list, only
  system76-acpi-dkms and system76-io-dkms are), system76-oled,
  hidpi-daemon. If the image ever wants them they are separate
  OBS packages.

## Local validation note

The spec parses clean (`rpmspec -P`). A full local build was
**not** possible on the staging VM (Python 3.12 only; the spec
targets Tumbleweed's primary flavour 3.14, the house pattern
from piper-tts). The wheel build is plain setuptools
(bdist_wheel + pip install), the same route python3-gbinder
uses. First-build watch item on OBS: setup.py imports
system76driver.tests.run at parse time — harmless on Debian's
pybuild, expected harmless here.

## Sources

| Source | sha256 |
|---|---|
| system76-driver.spec | 19b5564093d54c6069661176d3ebe5bc16a8e2995c81825f51f6cfdb36d9d4c1 |
| system76-driver-24.04.23.tar.gz | b3eae1a222037a27776a5a5421f51e3b8294626c04139c25e401fccc8ddb773b |
