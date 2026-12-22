# piper-tts — OBS packaging for Access OS

Packaging record for the `piper-tts` RPM in the OBS project
[home:Boo15mario:AccessOS](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/piper-tts),
built for `openSUSE_Tumbleweed` (x86_64).

- Package: **piper-tts 1.4.2-1**, GPL-3.0-or-later
- OBS build: **not yet submitted** — staged 2026-12-22, upload-ready.
  No authenticated OBS route was available to the staging session
  (osc has no credentials configured; the Dec 21 branding upload
  went through Alek's signed-in web UI). Upload via the signed-in
  browser or an authenticated `osc commit` of this directory.
- What it is: the Piper TTS engine (OHF-Voice/piper1-gpl 1.4.2),
  providing /usr/bin/piper. This is the package the Tumbleweed
  image's `piper-tts` entry and the piper-voice-en-us package's
  Requires both name. Ported from Fedora's python-piper-tts 1.4.2
  (a Fedora project spec, not a Boo15mario one).

## What was verified at staging time (2026-12-22)

- Every BuildRequires and Requires was checked against live
  Tumbleweed oss metadata: cmake, ninja, gcc-c++, espeak-ng-devel,
  python314-devel/-pip/-setuptools/-scikit-build/-wheel,
  python314-onnxruntime (1.32.0) and python314-pathvalidate all
  exist. The feared onnxruntime gap does not exist — Tumbleweed
  ships it (the Dec 20 mapping predates its arrival).
- Source0 is upstream's **GitHub** v1.4.2 archive: the PyPI sdist
  omits src/piper/espeakbridge.c and the top-level CMakeLists.txt
  and cannot build the bridge. The GitHub archive is byte-size
  identical to the source home:gladiac/python-piper-tts builds
  successfully on OBS (4,836,381 bytes).
- The spec parses clean (`rpmspec -P`), and
  `piper-tts-system-espeak-ng.patch` applies cleanly (`patch -p1`,
  dry-run + real apply) to a pristine extract.

## The one untested piece: the espeak-ng patch

Upstream's CMakeLists clones espeak-ng from git and builds a
private static copy at build time (ExternalProject) — impossible
in OBS's no-network builders. `piper-tts-system-espeak-ng.patch`
(authored for Access OS, in this folder) removes the
ExternalProject, finds the system espeak-ng via pkg-config, links
the bridge against it, and copies espeak-ng-data from the system
package. It is authored against the real file and applies
cleanly, but it has **not been build-tested** — no OBS upload was
possible when this was staged, and the staging VM lacks the
Tumbleweed toolchain. First-build watch items: the pkg-config
module name (`espeak-ng`, from espeak-ng-devel), and whether
scikit-build's wheel step picks up the cmake-copied
espeak-ng-data directory as upstream's own CI flow does.

Reference: home:gladiac/python-piper-tts on OBS builds this same
upstream version successfully with a proven 21 KB
piper1-fix-distro-install.patch. If the first build of this spec
fails in the CMake step, branching or copying that package's
patch is the fastest fallback.

## Design choices in the spec

- Package name `piper-tts` (not Fedora's python3-piper-tts): the
  name the KIWI image uses.
- Targets Tumbleweed's primary Python (3.14) directly instead of
  the singlespec macros; a Python flavour bump is a one-line edit,
  the same cadence as muse-cli's wheel retargets.
- speech-dispatcher wiring lives in the image's config.sh (as on
  Fedora), not in this package.

## Sources

Complete in this folder: spec, patch, and the upstream tarball.

| Source | sha256 |
|---|---|
| piper-tts.spec | 62117d92649ada0a514420be3ca34141597b952b2431eddd522c6f2b7de268f6 |
| piper-tts-system-espeak-ng.patch | 405c6f376dc67546f36da7a039e4e3485ef1440a46171f4b9aac20cf713403ee |
| piper1-gpl-1.4.2.tar.gz | 8a9c5a1d9e09b899ad87a8033de5909c174ff5faae93c9cf32c696d890e60d12 |
