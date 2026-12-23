Name:           piper-tts
Version:        1.4.2
Release:        2
Summary:        Fast and local neural text-to-speech engine (Piper)

# piper1-gpl is GPL-3.0-or-later (upstream COPYING / setup.py).
License:        GPL-3.0-or-later
URL:            https://github.com/OHF-Voice/piper1-gpl

# Upstream's GitHub source archive for v1.4.2. The PyPI sdist of
# the same version omits src/piper/espeakbridge.c and the top-level
# CMakeLists.txt, so it cannot build the espeak bridge; the GitHub
# archive is the complete source. sha256:
#   8a9c5a1d9e09b899ad87a8033de5909c174ff5faae93c9cf32c696d890e60d12
Source0:        piper1-gpl-1.4.2.tar.gz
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

%define python314_sitelib %{_prefix}/lib/python3.14/site-packages

%description
Piper is a fast and local neural text-to-speech engine (the
piper1-gpl continuation of rhasspy/piper, by the Open Home
Foundation). It phonemizes with espeak-ng and synthesizes with
ONNX Runtime, entirely offline.

This package builds upstream 1.4.2 for Python 3.14 and provides
/usr/bin/piper. Voice models are separate: Access OS ships the
en_US Ryan (high) voice in the piper-voice-en-us package.

This package is built for Access OS, based on openSUSE. It is not
provided or supported by the openSUSE project.

%prep
%setup -q -n piper1-gpl-1.4.2
%patch -P 0 -p1

%build
# scikit-build drives CMake, which compiles the espeakbridge
# module (limited API, cp39-abi3) against the system espeak-ng.
python3.14 -m pip wheel --no-build-isolation --no-deps \
    --wheel-dir dist .

%install
python3.14 -m pip install --no-index --no-deps \
    --root %{buildroot} --prefix %{_prefix} \
    dist/piper_tts-1.4.2-*.whl

%files
%license COPYING
%{_bindir}/piper
%{python314_sitelib}/piper/
%{python314_sitelib}/piper_tts-1.4.2.dist-info/

%changelog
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
