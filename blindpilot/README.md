# blindpilot — OBS packaging for Access OS

Packaging record for the `blindpilot` RPM in the OBS project
[home:Boo15mario:AccessOS](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/blindpilot),
built for `openSUSE_Tumbleweed` (x86_64 only — upstream ships no
other Linux build).

- Package: **blindpilot 0.71.0-2**, MIT AND LGPL-2.1-or-later AND
  (Apache-2.0 OR BSD-3-Clause) — BlindPilot itself is MIT; the
  redistributed PyInstaller bundle carries third-party libraries
  under their own licences (itemised in the spec header).
- OBS build: **not yet submitted** — staged 2026-12-22, upload-ready.
  No authenticated OBS route was available to the staging session
  (osc has no credentials configured; the Dec 21 branding upload
  went through Alek's signed-in web UI). Upload via the signed-in
  browser or an authenticated `osc commit` of this directory.
- What it is: upstream's official Linux build of BlindPilot (the
  screen-reader-first front end for AI coding agents), installed
  into the private directory /usr/lib/blindpilot with a
  /usr/bin/blindpilot launcher, desktop entry and icon.

## Adaptation from the Fedora/COPR spec (0.71.0-2)

- `Release: 2%{?dist}` → `2`; "Fedora Remix" wording replaced with
  the "Based on openSUSE" form.
- The private-bundle Provides/Requires exclusions — the fix for
  the bogus soname Provides (libselinux.so.1, libcap.so.2, …) that
  broke the Fedora Build 11 KIWI bootstrap — carry over unchanged.
  They matter just as much on OBS: without them the bundle would
  advertise 514 private sonames to the Tumbleweed solver.
- Payload unchanged from the Fedora package that shipped in
  Access OS Build 11.

## Local validation note

The spec parses clean (`rpmspec -P`). A local rpmbuild of the
adapted spec on the staging VM failed inside %install at the
bundle's tar extraction — a sandbox artifact, proven as such:
tar cannot chown entries to uid 1001 in that VM's user namespace
("Cannot change ownership to uid 1001"), and the same entries
extract cleanly with --no-same-owner. The identical %install built
fine on COPR, and OBS build roots do not have this namespace
quirk; treat a tar failure of that exact shape on a future local
machine as environmental, not a spec defect. First-build watch
items on OBS itself: the SUSE brp checks may have opinions about
the prebuilt bundle binaries (they are upstream's, unstripped by
design — see the spec's debug_package note).

## Sources

The spec, launcher, desktop entry, icon and LICENSE live in this
folder. The 164 MB upstream bundle tarball is not committed to
git (the access-copr convention: large binaries are recorded by
sha256); at upload time, copy it from
`~/workspace/blindpilot-packaging/` on the build workstation and
verify the sha256 below (it matches upstream's published
BlindPilot-Linux-x64.tar.gz.sha256) before committing the package
to OBS.

| Source | sha256 |
|---|---|
| blindpilot.spec | cf298d9847f36ed4c2e210214a8f330f0c4df458a15daf7454260e161be921ba |
| BlindPilot-Linux-x64.tar.gz (in ~/workspace/blindpilot-packaging/) | 85de02448f253755fd89d2eafb0753e69c973b355b2d4f071bdd6ef6cff5757d |
| blindpilot.sh | e581046db7f87c4711077c95578c437e1207e47db6b48247e044657acaa802ac |
| blindpilot.desktop | ff4b6563e639d3dd9833dcd98444990f1c2e833b2b5266de4598a23128ee21c8 |
| BlindPilot-1024.png | 53b957e41f7a14db1da05820857465e9d6af4744d722ff40555e2b1e6ecf53ff |
| LICENSE | 7f5dd5a74d7ae4a8b3bb92f2af1dc1870fe34fceb12d0d6f816e232be0a13284 |
