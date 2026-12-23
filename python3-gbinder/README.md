# python3-gbinder — OBS packaging for Access OS

Packaging record for the `python3-gbinder` RPM in the OBS project
[home:Boo15mario:AccessOS](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/python3-gbinder),
built for `openSUSE_Tumbleweed` (x86_64).

- Package: **python3-gbinder 1.1.1-1**, GPL-3.0-or-later.
- OBS build: **not yet submitted** — staged 2026-12-22, upload-ready.
- What it is: the Cython extension module that lets Python call
  libgbinder — the top of the Waydroid binder chain
  (libglibutil -> libgbinder -> python3-gbinder -> waydroid).
  Not in Tumbleweed (verified 2026-12-22 against
  openSUSE:Factory and the oss metadata).

## Adaptation notes

- Upstream moved from erfanoabdi/gbinder-python to the waydroid
  org (waydroid/gbinder-python); its tags are named
  `upstream/<version>`, so the GitHub archive's top directory is
  gbinder-python-upstream-1.1.1 — the spec's %setup -n accounts
  for it, and the staged tarball is the archive renamed to
  gbinder-python-1.1.1.tar.gz.
- The archive ships only gbinder.pyx (no pregenerated C), so the
  extension is cythonised at build time: the spec runs
  `setup.py --cython bdist_wheel` (the --cython switch is
  upstream's own) and pip-installs the wheel, the same shape as
  piper-tts. BuildRequires python314-Cython accordingly.
- Like piper-tts and muse-cli, the spec targets Tumbleweed's
  primary Python flavour (3.14) directly; the package keeps
  upstream's Debian name python3-gbinder, which is also the name
  waydroid's dependency list uses.
- Build order on OBS: libglibutil, then libgbinder, then this.

## Local validation note

The spec parses clean (`rpmspec -P`). A full local build was
**not** possible on the staging VM: it has Python 3.12 only (the
spec targets 3.14) and no libgbinder-devel. First-build watch
item on OBS: whether gbinder.pyx (written for older Cython)
cythonises cleanly under Tumbleweed's Cython 3.x — if it does
not, the fix is a small patch to the .pyx, not a redesign.

## Sources

| Source | sha256 |
|---|---|
| python3-gbinder.spec | 734ee698cb88affaaf35a37fbd38ebb4ccf186ae676cbbc390ac75aa2a405ffb |
| gbinder-python-1.1.1.tar.gz | 133399faae9245da33a2136a12ff5fa2820e56412a735b7506f15981f00ab56b |
