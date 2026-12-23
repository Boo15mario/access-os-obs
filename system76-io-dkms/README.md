# system76-io-dkms — OBS packaging for Access OS

Packaging record for the `system76-io-dkms` RPM in the OBS project
[home:Boo15mario:AccessOS](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/system76-io-dkms),
built for `openSUSE_Tumbleweed` (noarch DKMS source package).

- Package: **system76-io-dkms 1.0.4-1**, GPL-2.0-or-later
  (the module sources declare MODULE_LICENSE("GPL"); upstream's
  LICENSE.md is the GPLv3 text — the spec follows the modules'
  own declaration, as the acpi package does).
- OBS build: **not yet submitted** — staged 2026-12-22, upload-ready.
- What it is: DKMS source for the system76-io and
  system76-thelio-io modules (Thelio I/O board: hwmon fan
  interfaces, suspend notification; fan decisions are made by
  system76-power). One of the six System76 packages named in
  teams/desktop.xml. Not in Tumbleweed (verified 2026-12-22);
  `dkms` itself is.

## DKMS vs KMP — the recorded decision

Same decision as system76-acpi-dkms, recorded in that package's
README: upstream's packaging is DKMS (this package installs
upstream's own dkms.conf template), the Fedora COPR package for
the same set is DKMS, and a KMP would need rebuilding per
Tumbleweed kernel. The Secure Boot / unsigned-module caveat
applies the same way.

## Adaptation notes

- Install mirrors upstream's debian/rules: Makefile + *.c into
  /usr/src/system76-io-1.0.4/, dkms.conf generated from
  upstream's debian/*.dkms template with the version
  substituted the way dh_dkms -V does. The template registers
  both modules (system76-io and system76-thelio-io).
- Upstream's usr/share/initramfs-tools payload is Debian-only
  and is deliberately not installed.

## Local validation note

The spec parses clean (`rpmspec -P`) and a full local `rpmbuild`
succeeded on the staging VM; the RPM's contents were inspected
(Makefile, all four sources, generated dkms.conf). The modules
themselves only compile on the target machine under dkms, as
designed.

## Sources

| Source | sha256 |
|---|---|
| system76-io-dkms.spec | 8a8b9192c52305a4e4eeeb89b6487ff8448c29e82c76713bca88195105e3c4dc |
| system76-io-dkms-1.0.4.tar.gz | 6e1de407d9c4ab8f5ad1eb7a23012ea7f2e6231624947425909ca661d3fc84c3 |
