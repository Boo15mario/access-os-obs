# firmware-manager — OBS packaging for Access OS

Packaging record for the `firmware-manager` RPM in the OBS project
[home:Boo15mario:AccessOS](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/firmware-manager),
built for `openSUSE_Tumbleweed` (x86_64).

- Package: **firmware-manager 0.1.5-1**, GPL-3.0-or-later.
  Subpackages: firmware-manager (GTK app + shared files),
  firmware-manager-notify, libfirmware-manager — upstream's
  debian split, minus its arch-all -shared package (folded into
  the main package here). 0.1.5 is upstream's newest tagged
  release.
- OBS build: **not yet submitted** — staged 2026-12-22, upload-ready.
- What it is: the GTK firmware-update GUI that talks to
  system76-firmware-daemon. One of the six System76 packages
  named in teams/desktop.xml. Not in Tumbleweed (verified
  2026-12-22 against openSUSE:Factory and the oss metadata).

## Build shape (Rust, vendored)

Same two-route vendoring as system76-power (see that README),
with upstream's own quirks kept: the vendor archive is an
**uncompressed vendor.tar** (upstream's choice — 686 MB, since
the tree carries the whole GTK stack plus two git dependencies,
system76-firmware and ecflash), and the `_service` cargo_vendor
file therefore asks for compression "none" so the generated
file carries the name upstream's Makefile expects. %prep must
NOT pre-extract it — the Makefile's vendor-extract step does
that when VENDOR=1; %prep only places the archive and the
cargo config.

The locally generated fallback tarball was produced with a
current cargo, not the repo's pinned 1.65: cargo 1.65's
`cargo vendor` silently produced an empty vendor tree against
this lockfile (the run "succeeded" and tarred an empty
directory — caught by inspecting the tarball, not by any error).
The recorded tarball below was regenerated with cargo 1.100 and
its contents verified (410 crates).

Build is upstream's `make all` (GTK app, notify binary, FFI
library, pkg-config file); install is `make install`. The FFI
library is unversioned (libfirmware_manager.so, no soname) —
upstream ships it that way; rpmlint will likely have opinions
on OBS, to be handled if the first build raises them.

## Local validation note

The spec parses clean (`rpmspec -P`) and a local `rpmbuild -bp`
verified the %prep flow (archive placement, .cargo/config).
The full compile was not run locally — the staging VM lacks
the GTK 3 development stack; OBS provides it from the
BuildRequires (pkgconfig(gtk+-3.0), dbus-1, liblzma, openssl,
libudev — all verified present in Tumbleweed). This is the
least-proven of the ten new specs; expect the first OBS build
to teach something.

## Sources

| Source | sha256 |
|---|---|
| firmware-manager.spec | a5360202e8d421cda3b235680e35776553b384f1f09ad552c329255ef90dddd5 |
| firmware-manager-0.1.5.tar.gz | 997a85aa60c4cc46eb5f42b7e46cf2d60ba8b39a24d4574f604bf7d78da8fd96 |
| _service | 14e5b4e82d55379950fae119300abff5d7ad94507d21b3b45a91aa5c10544aa1 |
| vendor.tar (local only, 686,090,240 bytes) | a13fa436350f9e590b0b6b07bce047c6fac50d45f332ad575617273f417bd0bf |
| cargo_config (local copy) | 17e00f04ec3e100c5f10aa2315b8f7ada2763b387184f17b76187d53f21eedf0 |
