# access-os-plymouth-theme — OBS packaging for Access OS

Packaging record for the `access-os-plymouth-theme` RPM in the OBS
project
[home:Boo15mario:AccessOS](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/access-os-plymouth-theme),
built for `openSUSE_Tumbleweed` (package is noarch).

- Package: **access-os-plymouth-theme 1.0-4** (noarch), GPL-3.0-or-later
- OBS build: **not yet submitted** — staged 2026-12-22, upload-ready.
  No authenticated OBS route was available to the staging session
  (osc has no credentials configured; the Dec 21 branding upload
  went through Alek's signed-in web UI). Upload via the signed-in
  browser or an authenticated `osc commit` of this directory.
- What it is: the Access OS Plymouth boot theme (black background,
  Access OS ring and logo, standard 30px progress bar), using the
  two-step module with neutral assets merged from the stock spinner
  theme at install time. The Tumbleweed image's config.sh selects
  this theme as soon as the package exists; its entry in
  `teams/desktop.xml` is uncommented once this builds.

## Adaptation from the Fedora/COPR spec (1.0-4)

- `Release: 4%{?dist}` → `4`.
- BuildRequires `librsvg2-tools` → `rsvg-convert` (the openSUSE
  package name; verified in Tumbleweed oss metadata, 2026-12-22).
- Requires `plymouth-plugin-two-step` and `plymouth-theme-spinner`
  verified present in Tumbleweed oss under the same names.
- Payload unchanged. The spec parses clean (`rpmspec -P`); a local
  build was not possible on the staging VM (no rsvg-convert there),
  so the first OBS build is the first full build of this exact spec.

## Sources

Complete in this folder: the spec and its Source0 tarball (theme
payload from Boo15mario/access-os-plymouth-theme: LICENSE, README.md,
access-os-boot/).

| Source | sha256 |
|---|---|
| access-os-plymouth-theme.spec | cde9dc28274c5bbdf318b40f2ac70763aadc4e7dab94e65c94079bb385796f3d |
| access-os-plymouth-theme-1.0.tar.gz | c491334057472958da67f1fb97721e1956630b2526ef07b9615296e0486befdc |
