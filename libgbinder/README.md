# libgbinder — OBS packaging for Access OS

Packaging record for the `libgbinder` RPM in the OBS project
[home:Boo15mario:AccessOS](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/libgbinder),
built for `openSUSE_Tumbleweed` (x86_64).

- Package: **libgbinder 1.1.57-1**, BSD-3-Clause. Subpackages:
  libgbinder1, libgbinder-devel, libgbinder-tools.
- OBS build: **not yet submitted** — staged 2026-12-22, upload-ready.
- What it is: the Android binder client library, the middle of
  the Waydroid binder chain (libglibutil -> libgbinder ->
  python3-gbinder -> waydroid). Not in Tumbleweed (verified
  2026-12-22 against openSUSE:Factory and the oss metadata).

## Adaptation notes

The spec is upstream's own `rpm/libgbinder.spec` — which already
carries the openSUSE libname workaround (libgbinder1) — with
three changes: the GitHub .tar.gz source name, Release 1, and
the changelog. Its BuildRequires on pkgconfig(libglibutil) is
satisfied by the libglibutil package in this same project, so
libglibutil must be built (or at least submitted) before this
one can build on OBS.

## Local validation note

The spec parses clean (`rpmspec -P`). A full local build was
**not** possible on the staging VM: it has no bison/flex (both
are in the spec's BuildRequires and are standard on OBS) and no
installed libglibutil-devel to link against. The build logic is
upstream's own SUSE-aware spec, so the OBS build is the first
full test.

## Sources

| Source | sha256 |
|---|---|
| libgbinder.spec | 7f7c4b180d71dbb0e4d27ceed7d738572560bdba09a1a629802e41ec52b97159 |
| libgbinder-1.1.57.tar.gz | 930c03e6959bc9cfa7ddfa7351f5447a58410f9f1b2c4204b0575116b571f536 |
