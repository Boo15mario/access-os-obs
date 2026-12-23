# system76-acpi-dkms — OBS packaging for Access OS

Packaging record for the `system76-acpi-dkms` RPM in the OBS project
[home:Boo15mario:AccessOS](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/system76-acpi-dkms),
built for `openSUSE_Tumbleweed` (noarch DKMS source package).

- Package: **system76-acpi-dkms 1.0.2-1**, GPL-2.0-or-later
  (the module sources declare MODULE_LICENSE("GPL"); upstream's
  LICENSE file is the GPLv2 text).
- OBS build: **not yet submitted** — staged 2026-12-22, upload-ready.
- What it is: DKMS source for the system76_acpi module (hotkeys
  and fans on System76 Open Firmware systems). One of the six
  System76 packages named in teams/desktop.xml. Not in
  Tumbleweed (verified 2026-12-22); `dkms` itself is.

## DKMS vs KMP — the recorded decision

BUILD-NOTES.md flagged that openSUSE would more likely carry
this as a KMP than a DKMS package. This package keeps the DKMS
form, for three reasons: upstream's own packaging is DKMS (the
repo ships the dkms.conf template this package installs, and
dh_dkms is its native build); the Fedora package in the
szydell/system76 COPR — the Access OS Fedora image's source for
the whole set — is the same DKMS form, so the two editions stay
parallel; and a KMP would have to be rebuilt and re-signed for
every Tumbleweed kernel update, while DKMS rebuilds on the
user's machine. The cost is the usual DKMS one: the module is
unsigned, so Secure Boot systems need a MOK or disabled Secure
Boot — the same caveat the Fedora edition already lives with.

## Adaptation notes

- Install mirrors upstream's debian/rules: Makefile + *.c into
  /usr/src/system76_acpi-1.0.2/ (note the underscore — upstream's
  dkms PACKAGE_NAME is system76_acpi), dkms.conf generated from
  upstream's debian/*.dkms template with the version substituted
  the way dh_dkms -V does.
- The udev hwdb (lib/udev/hwdb.d/99-system76-acpi-dkms.hwdb) is
  installed; %post refreshes the hwdb.
- Upstream's usr/share/initramfs-tools payload is Debian-only
  (dracut does not consume it) and is deliberately not installed.
- Note: the system76_acpi driver has been in the upstream kernel
  since 5.16, so on current Tumbleweed kernels this module is a
  fallback for machines where the in-tree driver is missing or
  older — that is upstream's stated purpose for the package.

## Local validation note

The spec parses clean (`rpmspec -P`) and a full local `rpmbuild`
succeeded on the staging VM; the RPM's contents were inspected
(Makefile, source, generated dkms.conf with the version
substituted, hwdb). The module itself only compiles on the
target machine under dkms, as designed.

## Sources

| Source | sha256 |
|---|---|
| system76-acpi-dkms.spec | 57d9ede7e94f728dc5bbdc8181ac9ae6143c874ab2baf4966bd6dceaea77960f |
| system76-acpi-dkms-1.0.2.tar.gz | b6154e77aec8b171dfe2f1248a96f60370ba803c762833e644f41049ec3f5d33 |
