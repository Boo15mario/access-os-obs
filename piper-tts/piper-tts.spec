Name:           piper-tts
Version:        1.9.3
Release:        1
Summary:        Fast and local neural text-to-speech engine (Piper)

# piper1-gpl is GPL-3.0-or-later (upstream COPYING / setup.py).
License:        GPL-3.0-or-later
URL:            https://github.com/OHF-Voice/piper1-gpl

# Complete upstream GitHub v1.9.3 archive (root OHF-Voice-piper1-gpl-1b1c60c).
# sha256: ad463b08f44903a009fee3a1ab8e96cdc4beabbd99720a15a8ec9684c132b9f4
Source0:        piper1-gpl-1.9.3.tar.gz
# Use the system espeak-ng instead of upstream's CMake
# ExternalProject, which clones espeak-ng from git at build time
# (OBS builders have no network). Authored for Access OS; see the
# package README in Boo15mario/access-os-obs for its status.
Patch0:         piper-tts-system-espeak-ng.patch

# This spec deliberately targets Tumbleweed's primary Python
# flavour (3.14) directly instead of the singlespec macros: the
# Access OS image wants one /usr/bin/piper, and a plain spec keeps
# the flavour bump a one-line edit, the same cadence as muse-cli.
BuildRequires:  cmake
BuildRequires:  ninja
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig
BuildRequires:  espeak-ng-devel
# libespeak-ng1 owns the espeak-ng data directory the build
# copies into the wheel (on Tumbleweed the versioned
# /usr/share/espeak-ng-data-<version>). espeak-ng-devel already
# requires it; the explicit BuildRequires documents that the
# data files, not just the headers/library, are a build input.
BuildRequires:  libespeak-ng1
BuildRequires:  python314-devel
BuildRequires:  python314-pip
BuildRequires:  python314-setuptools
BuildRequires:  python314-scikit-build
BuildRequires:  python314-wheel

Requires:       python(abi) = 3.14
# Runtime dependencies from setup.py install_requires
# (onnxruntime>=1,<2 and pathvalidate>=3,<4), as Tumbleweed
# packages; both verified present in Tumbleweed oss 2026-12-22
# (python314-onnxruntime 1.32.0, python314-pathvalidate).
Requires:       python314-onnxruntime >= 1
Requires:       python314-pathvalidate >= 3

# The wheel is a platform wheel (it contains the compiled
# espeakbridge module), so pip installs it into platlib, not
# purelib. On Tumbleweed platlib is
# /usr/lib64/python3.14/site-packages (CPython is configured
# --with-platlibdir=lib64). Do NOT ask the interpreter for the
# path: in the OBS build environment sysconfig's platlib
# resolves under /usr/local, so the 1.4.2-3 build went looking
# in /usr/local/lib64/python3.14/... and failed %files, while
# pip --prefix %{_prefix} installs into the distro platlib
# under /usr. Use rpm's own %{_libdir} (= /usr/lib64 on
# Tumbleweed x86_64) with a Python-version glob in %files, so
# a 3.14 -> 3.15 flavour bump does not break the file list.

%description
Piper is a fast and local neural text-to-speech engine (the
piper1-gpl continuation of rhasspy/piper, by the Open Home
Foundation). It phonemizes with espeak-ng and synthesizes with
ONNX Runtime, entirely offline.

This package builds upstream 1.9.3 for Python 3.14 and provides
/usr/bin/piper and /usr/bin/piper-tts. Voice models are separate: Access OS ships the
en_US Ryan (high) voice in the piper-voice-en-us package.

This package is built for Access OS, based on openSUSE. It is not
provided or supported by the openSUSE project.

%prep
%setup -q -n OHF-Voice-piper1-gpl-1b1c60c
%patch -P 0 -p1

%build
# setup.py freezes its package_data file list when it is parsed
# (it rglobs src/piper_tts/espeak-ng-data), but that directory only
# comes into existence when CMake's copy_espeak_ng_data target
# runs during the build -- too late for the list, so a wheel
# built from the bare upstream tree silently contains no
# espeak-ng data (and piper needs its bundled copy at runtime:
# piper_tts/phonemize_espeak.py points espeak-ng at it). Stage the
# system data into the source tree first, with the same lookup
# the CMake patch uses (plain directory, else the versioned
# one Tumbleweed ships); the CMake copy then just re-copies
# identical content.
if [ ! -d src/piper_tts/espeak-ng-data ]; then
    data_dir=/usr/share/espeak-ng-data
    if [ ! -d "$data_dir" ]; then
        data_dir=$(ls -d /usr/share/espeak-ng-data-* 2>/dev/null | head -n 1)
    fi
    cp -r "$data_dir" src/piper_tts/espeak-ng-data
fi
# scikit-build drives CMake, which compiles the espeakbridge
# module (limited API, cp39-abi3) against the system espeak-ng.
python3.14 -m pip wheel --no-build-isolation --no-deps \
    --wheel-dir dist .

%install
python3.14 -m pip install --no-index --no-deps \
    --root %{buildroot} --prefix %{_prefix} \
    dist/piper_tts-%{version}-*.whl

%files
%license COPYING
%{_bindir}/piper
%{_bindir}/piper-tts
%{_libdir}/python3*/site-packages/piper/
%{_libdir}/python3*/site-packages/piper_tts/
%{_libdir}/python3*/site-packages/piper_tts-*.dist-info/

%changelog
* Mon Dec 28 2026 Boo15mario <bala.alek@gmail.com> - 1.9.3-1
- Adapt the system-espeak-ng CMake patch to upstream 1.9.3;
  retain shared system linkage and offline system data staging.
- Stage data under piper_tts, install both console entry points,
  and retain the deprecated piper compatibility module.

* Tue Dec 22 2026 Alek Don Balaberda <alek@boo15mario.com> - 1.4.2-4
- Drop the interpreter-queried platlib from %files: in the OBS
  build environment sysconfig.get_path('platlib') returns a
  /usr/local-prefixed path (/usr/local/lib64/python3.14/...),
  so the 1.4.2-3 build still failed %files even though pip
  had installed into the distro platlib
  /usr/lib64/python3.14/site-packages all along. %files now
  uses rpm's %{_libdir} with a python3* version glob, which
  matches where pip --prefix /usr actually installs on
  Tumbleweed regardless of the interpreter's sysconfig.

* Tue Dec 22 2026 Alek Don Balaberda <alek@boo15mario.com> - 1.4.2-3
- Fix the %files paths: the wheel is a platform wheel, so pip
  installs it into platlib -- /usr/lib64/python3.14/site-packages
  on Tumbleweed (platlibdir=lib64) -- not the purelib
  /usr/lib/... path this spec inherited from the Fedora port.
  The 1.4.2-2 OBS build installed successfully and then failed
  %files with "Directory not found" for piper/ and the
  dist-info under /usr/lib; the files were in BUILDROOT under
  lib64 all along. %files now uses the platlib path queried
  from the interpreter at build time.
- Stage the system espeak-ng data into src/piper before
  building the wheel: setup.py freezes its package_data list
  at parse time from a directory the CMake copy target only
  creates mid-build, so the 1.4.2-2 wheel contained no
  espeak-ng-data at all (verified by rebuilding locally and
  inspecting the wheel: 0 data files; with the staging step
  the wheel carries the full data set piper loads at runtime).

* Tue Dec 22 2026 Alek Don Balaberda <alek@boo15mario.com> - 1.4.2-2
- Fix the espeak-ng data copy that failed the first OBS build
  (%build died in the CMake target copy_espeak_ng_data, exit
  code 1, no compiler error): the patch hard-coded the data
  source as /usr/share/espeak-ng-data, but Tumbleweed ships
  the data in a versioned directory,
  /usr/share/espeak-ng-data-<version>, owned by libespeak-ng1
  (verified against the Tumbleweed 1.52.0-2.7 RPMs), so the
  copy source did not exist in the build root. The patch now
  locates the data directory at configure time (plain name
  first, then the versioned glob) and fails with a clear
  FATAL_ERROR if neither exists. Verified locally: the
  patched CMake configures against the real Tumbleweed data
  layout and the copy target copies all 513 data files; the
  old path reproduces the exit-code-1 copy failure. Add an
  explicit BuildRequires on libespeak-ng1 (already pulled in
  by espeak-ng-devel) since its data files are a build input.
  The full wheel build remains unverified outside OBS (no
  local Python 3.14 + scikit-build-core environment).

* Tue Dec 22 2026 Alek Don Balaberda <alek@boo15mario.com> - 1.4.2-1
- Initial openSUSE Tumbleweed (OBS) packaging of Piper 1.4.2 for
  Access OS, ported from Fedora's python-piper-tts (same upstream
  version). Package name is piper-tts, the name the Access OS KIWI
  image and the piper-voice-en-us package use. All BuildRequires
  and Requires verified present in Tumbleweed oss metadata
  (2026-12-22), including python314-onnxruntime and
  python314-pathvalidate. Builds against the system espeak-ng via
  piper-tts-system-espeak-ng.patch instead of upstream's
  network-fetching CMake ExternalProject. Not yet build-tested:
  no OBS upload was possible when this was staged (see the
  package README in Boo15mario/access-os-obs).
