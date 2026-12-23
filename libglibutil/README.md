# libglibutil — OBS packaging for Access OS

Packaging record for the `libglibutil` RPM in the OBS project
[home:Boo15mario:AccessOS](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/libglibutil),
built for `openSUSE_Tumbleweed` (x86_64).

- Package: **libglibutil 1.0.83-1**, BSD-3-Clause. Subpackages:
  libglibutil1, libglibutil-devel.
- OBS build: **not yet submitted** — staged 2026-12-22, upload-ready.
- What it is: Sailfish OS's glib utility library, the bottom of
  the Waydroid binder chain (libglibutil -> libgbinder ->
  python3-gbinder -> waydroid). Not in Tumbleweed (verified
  2026-12-22 against openSUSE:Factory and the oss metadata).

## Adaptation notes

The spec is upstream's own `rpm/libglibutil.spec` — which already
carries the openSUSE libname workaround (libglibutil1) — with
three changes: the GitHub .tar.gz source name, Release 1, and
the changelog. Nothing else was touched.

## Local validation note

The spec parses clean (`rpmspec -P`) and a full local `rpmbuild`
succeeded on the staging VM (real compile against glib 2.80;
BuildRequires supplied by hand because Ubuntu's rpm has no
pkgconfig package database). The upstream `%check` (make -C test
test) is kept in the spec.

## Sources

| Source | sha256 |
|---|---|
| libglibutil.spec | 75c5246b5d3b32de09700d1cb60272bb94bd7743e0e723c7328a9793797118ac |
| libglibutil-1.0.83.tar.gz | c9f8fda41c7b5eacd30d261b90e2993e4e0179b473444cc647d0730d2d2fa723 |
