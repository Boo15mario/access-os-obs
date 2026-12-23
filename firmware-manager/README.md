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
- OBS build: submitted 2026-12-22; the Release-2 build failed in
  %build — see the fix-round-3 note below for the diagnosis (a
  parallel-make race against vendor extraction, not a bad tree).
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

## Fix round 3 (Dec 22 night) — vendor regeneration + diagnosis

The Release-2 OBS build failed in %build: `cargo run -p tools
--frozen --offline` reported
`vendor/windows-sys-0.42.0/Cargo.toml: no targets specified in
the manifest`, which read as a hollow vendored crate. It was
not. The tarball was regenerated from the pristine 0.1.5
source with cargo 1.100.1 via upstream's own `make vendor`
(the four `--sync` manifests route) and the new tree audited
before packaging:

- The regenerated tree is **content-identical** to the previous
  one (`diff -rq` clean; the tar bytes differ only in directory
  mtimes). The previous tree was never hollow.
- Full checksum audit: every file in all 410 crates matches its
  `.cargo-checksum.json` sha256 — 20,996 files, 0 mismatches,
  0 missing. Both hollowness scans (crates with zero `.rs`
  files; crates with no `src/lib.rs`/`src/main.rs`/explicit
  target) come back empty. `windows-sys-0.42.0` has all 331
  files including `src/lib.rs`; all three windows-sys dirs
  (bare, 0.42.0, 0.45.0) are present and complete.
- Functional verification against the vendored registry with
  cargo 1.100.1 (the version Tumbleweed ships and the OBS
  build used): `cargo metadata --offline --frozen` exit 0,
  `cargo tree --offline --frozen` exit 0, and the exact OBS
  command `cargo run -p tools --bin pkgconfig --frozen
  --offline` builds and runs. The OBS source listing confirms
  OBS received this exact tarball (md5 match with staging).

**Actual root cause of the OBS failure:** a race in upstream's
Makefile. Every build target depends on `vendor-extract`
(`tar pxf vendor.tar`) except `$(PKGCONFIG)`
(Makefile line 113: `$(PKGCONFIG): tools/src/pkgconfig.rs`),
and %build runs `make all … %{?_smp_mflags}` (-j4). The
pkgconfig `cargo run` can therefore start while the 686 MB
vendor.tar is still extracting; cargo scans a half-extracted
tree and finds `windows-sys-0.42.0/Cargo.toml` on disk before
its `src/lib.rs` lands — exactly the OBS error, at exactly the
Makefile line the log names (Makefile:114). Local serial runs
never hit it. **The refreshed tarball alone may not fix the
OBS build** — the fix is spec-level (run `make vendor-extract`
before the parallel `make all` in %build, or drop the smp
flags); the spec is deliberately unchanged in this round and
the fix is flagged for the next upload pass.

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
| vendor.tar (local only, 686,090,240 bytes) | ad1a3c767d0f272c5205bd700d1a7977ac27feb1a8a18a5066c8ca04d74bdb87 |
| vendor.tar.xz (uploaded as Source1, 45,329,332 bytes; decompresses to exactly 686,090,240) | f5a2f1cbc31e19fc1e9d68e069684dc4a192161cdf887ad06314040851ba54b8 |
| cargo_config (local copy) | 17e00f04ec3e100c5f10aa2315b8f7ada2763b387184f17b76187d53f21eedf0 |
