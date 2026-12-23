# system76-firmware — OBS packaging for Access OS

Packaging record for the `system76-firmware` RPM in the OBS project
[home:Boo15mario:AccessOS](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/system76-firmware),
built for `openSUSE_Tumbleweed` (x86_64).

- Package: **system76-firmware 1.0.79-1**, GPL-3.0-or-later.
  Subpackages: system76-firmware (CLI), system76-firmware-daemon
  — upstream's debian split, kept.
- OBS build: **not yet submitted** — staged 2026-12-22, upload-ready.
- What it is: the firmware update CLI and the D-Bus daemon that
  firmware-manager talks to. One of the six System76 packages
  named in teams/desktop.xml. Not in Tumbleweed (verified
  2026-12-22 against openSUSE:Factory and the oss metadata).

## Build shape (Rust, vendored)

Same two-route vendoring as system76-power (see that README):
the `_service` cargo_vendor file is the preferred route; the
locally generated `vendor.tar.xz` + `cargo_config` in this
directory (upstream's `make vendor`, which syncs the daemon/
workspace member as well as the CLI crate) are the recorded
fallback. One wrinkle the spec handles: upstream's Makefile
extracts vendor.tar.xz itself when VENDORED=1, so %prep must
NOT pre-extract it — it only places the archive and the cargo
config (.cargo/config.toml — note the .toml, this project's
vendor target writes config.toml where system76-power's writes
config). Upstream pins Rust 1.91 (rust-version in Cargo.toml);
Tumbleweed's rust is newer, which satisfies it.

%install is upstream's Makefile install, with one move: the
daemon unit lands in %{_unitdir} instead of the Makefile's
/etc/systemd/system. The daemon's D-Bus conf stays in
/etc/dbus-1/system.d, matching upstream's debian .install list.

## Local validation note

The spec parses clean (`rpmspec -P`) and a local `rpmbuild -bp`
verified the %prep flow end to end (source extraction, vendor
archive placement, .cargo/config.toml). The full compile was
not run locally — the staging VM lacks the dbus-1/lzma/openssl
development files; OBS provides them from the BuildRequires
(pkgconfig(dbus-1), pkgconfig(liblzma), pkgconfig(openssl) —
all verified present in Tumbleweed). First-build watch item:
whether the OBS cargo_vendor service covers the daemon/
workspace member the way upstream's --sync does; if it does
not, use the fallback tarball.

## Sources

| Source | sha256 |
|---|---|
| system76-firmware.spec | c903293a6c305da60dc01809d7ec66ab752b777d84f5a4aa385a236399e0c097 |
| system76-firmware-1.0.79.tar.gz | 371fea062e977dd3da8a51f09b594058e25c7730f495562d0b1ce582bf26b0fa |
| _service | 5f392f3a89420a86a03761fcee48b3cab07ffb39309fc9c3cbdf3c121435348d |
| vendor.tar.xz (local only, 24,931,828 bytes) | 716fb0509d20842c7b1c47eb4d0e3561350d1ee682730822ff86a071a096a599 |
| cargo_config (local copy) | d137297182a0aa6252ca221c09ff88ea3500918c79414cde6ca21972c1cc8f89 |
