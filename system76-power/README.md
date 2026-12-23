# system76-power — OBS packaging for Access OS

Packaging record for the `system76-power` RPM in the OBS project
[home:Boo15mario:AccessOS](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/system76-power),
built for `openSUSE_Tumbleweed` (x86_64).

- Package: **system76-power 1.2.8-1**, GPL-3.0-or-later.
- OBS build: **not yet submitted** — staged 2026-12-22, upload-ready.
- What it is: the System76 power daemon (com.system76.PowerDaemon)
  and CLI — graphics switching and power profiles, and the fan
  decisions for the System76 I/O board. One of the six System76
  packages named in teams/desktop.xml. Not in Tumbleweed
  (verified 2026-12-22 against openSUSE:Factory and the oss
  metadata).

## Build shape (Rust, vendored)

OBS builders have no network, so the crates are vendored. Two
routes, in preference order:

1. **OBS cargo_vendor service** — the `_service` file in this
   directory makes OBS generate `vendor.tar.xz` and
   `cargo_config` from the uploaded sources. If the service
   output lands under those exact names, the spec builds as-is.
2. **Locally generated tarball** — `vendor.tar.xz` and
   `cargo_config` in this directory were produced by upstream's
   own `make vendor` (cargo 1.75, the toolchain upstream pins)
   and are recorded by sha256 below; upload them as Source1 /
   Source2 and delete the `_service` file. (They are not
   committed to git — the access-os-obs convention records large
   generated binaries by hash, like the BlindPilot tarball.)

The spec's %prep extracts the vendor tarball and installs
cargo_config as .cargo/config; %build is
`cargo build --release --frozen --offline`; %install is
upstream's Makefile install (binary, D-Bus conf + interface,
polkit action, systemd unit). Build deps are upstream's
debian/control list as pkgconfig() requires (dbus-1, libusb-1.0)
plus cargo/rust.

## Local validation note

The spec parses clean (`rpmspec -P`), its %prep was verified
in a local rpmbuild (sources + vendor extraction + cargo_config
placement), and the full compile was attempted locally with the
vendored tree (cargo 1.75, --frozen --offline): it compiled deep
into the crate set and stopped only at the hidapi crate's
pkg-config probe for libusb-1.0 — a system library this staging
VM does not have, and which the spec's BuildRequires
(pkgconfig(libusb-1.0), from upstream's debian/control) gives
it on OBS. So the local run validates everything except the
system-library probes. First-build watch item on OBS:
Tumbleweed's cargo/rust (1.100) is much newer than upstream's
pinned 1.75; the crate set is old enough that a rust-version or
lint-cap surprise is possible.

## Sources

| Source | sha256 |
|---|---|
| system76-power.spec | 3ab7292e948afbf0e3f8d6c8ea8f0a3868d928736568caafaf4372d337b66536 |
| system76-power-1.2.8.tar.gz | 6c3f145b6c7abb7b4251dc29a77a0ce395ac0939a71d540032e2e153e2542b78 |
| _service | 92e8015a03c8200d12f70e6abcd1100579d0b9df0ca6532576bbb77143543778 |
| vendor.tar.xz (local only, 26,602,456 bytes) | 2ef2032fcf2ef4484cf4cd4be72e363b0684445c86fdf7f4a5bad28705448931 |
| cargo_config (local copy) | 068610fcc5b0f85ccf1f192813fc19761506d81d319948ad641e3ef3676c592f |
