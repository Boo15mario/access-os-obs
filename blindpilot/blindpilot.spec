Name:           blindpilot
Version:        0.71.0
Release:        3
Summary:        Screen-reader-first desktop front end for AI coding agents

# BlindPilot itself is MIT (upstream LICENSE, shipped as %%license).
# The package redistributes upstream's official Linux build, a
# PyInstaller bundle whose _internal directory also carries
# third-party libraries under their own licences, notably:
#   Python 3.12            PSF-2.0
#   wxWidgets 3.3          wxWindows (LGPL-2.0-or-later with exception)
#   GTK 3 / gdk-pixbuf     LGPL-2.1-or-later
#   cryptography 41.0.7    Apache-2.0 OR BSD-3-Clause
License:        MIT AND LGPL-2.1-or-later AND (Apache-2.0 OR BSD-3-Clause)
URL:            https://github.com/serrebidev/BlindPilot

# Upstream's official Linux release asset (PyInstaller bundle:
# BlindPilot executable + _internal/). sha256 as published by
# upstream in BlindPilot-Linux-x64.tar.gz.sha256 and verified locally:
#   BlindPilot-Linux-x64.tar.gz
#     85de02448f253755fd89d2eafb0753e69c973b355b2d4f071bdd6ef6cff5757d
Source0:        BlindPilot-Linux-x64.tar.gz
Source1:        blindpilot.sh
Source2:        blindpilot.desktop
Source3:        BlindPilot-1024.png
Source4:        LICENSE

# Upstream ships an x86_64 Linux build only.
ExclusiveArch:  x86_64

# The payload is a prebuilt upstream binary bundle under a private
# directory; there is nothing to debuginfo.
%global debug_package %{nil}

# The bundle's _internal libraries are private copies loaded by the
# PyInstaller runtime itself; they must NOT be advertised as package
# Provides. In -1 they were (514 auto-generated soname Provides,
# including libselinux.so.1 and libcap.so.2), which let dnf treat
# other packages' requirements on the real system libraries as
# already satisfied -- that omission broke the Access OS Build 11
# KIWI bootstrap (scriptlets died loading libselinux.so.1). Exclude
# the whole private directory from Provides generation.
%global __provides_exclude_from ^/usr/lib/blindpilot/.*$
#
# Companion (same mechanism, required for the fix to leave an
# installable package): the bundle's binaries also auto-generate
# Requires on those same private sonames (wxWidgets 3.3, bundled
# scipy OpenBLAS, libpulsecommon, version symbols of the bundled
# libFLAC/libjpeg/...). In -1 those Requires were self-satisfied by
# the package's own bogus Provides; with Provides filtered, nothing
# provides them (Fedora 45 ships wxWidgets 3.2, not 3.3) and the
# package cannot install at all -- verified: dnf rejects -2 with 24
# unsatisfiable soname Requires, all of them bundle-private. The
# bundle is self-contained by design (PyInstaller loads _internal
# itself; -1 installed with zero additional packages), so Requires
# generation is excluded for the same directory. The only remaining
# Requires are the launcher script's /usr/bin/sh and rpmlib deps.
%global __requires_exclude_from ^/usr/lib/blindpilot/.*$

%description
BlindPilot is a screen-reader-first desktop application for driving
AI coding-agent CLIs (Claude Code, Codex, FreeBuff, opencode,
Hermes, Muse Code, Command Code and others) from real, native
windows instead of a terminal: its responses view is a navigable
list of rows, built with wxPython native widgets so Orca reads it
cleanly. It is a fork of the original Claude Code Reader.

This package installs upstream's official Linux build of BlindPilot
0.71.0 — a PyInstaller bundle carrying its own Python 3.12,
wxPython/wxWidgets 3.3 and GTK 3 — into the private directory
/usr/lib/blindpilot, with /usr/bin/blindpilot as the launcher, a
desktop entry, and the upstream icon. The bundle route is used
because upstream supports Linux only as this frozen build: PyPI
publishes no Linux wxPython wheel, and the application requires
wxPython 4.3.2 / wxWidgets 3.3, newer than the distro's
wxPython builds.

BlindPilot is only a front end: the agent CLIs it drives (and any
accounts or subscriptions they need) are separate and are not
included.

This package is built for Access OS, based on openSUSE. It is not
provided or supported by the openSUSE project.

%prep
# Source0 is a prebuilt binary bundle; nothing to unpack here.

%build
# Nothing to build.

%install
install -d %{buildroot}%{_prefix}/lib/blindpilot
tar -xzf %{SOURCE0}
cp -a BlindPilot/. %{buildroot}%{_prefix}/lib/blindpilot/
chmod 0755 %{buildroot}%{_prefix}/lib/blindpilot/BlindPilot
install -d %{buildroot}%{_bindir}
install -p -m 0755 %{SOURCE1} %{buildroot}%{_bindir}/blindpilot
install -d %{buildroot}%{_datadir}/applications
install -p -m 0644 %{SOURCE2} %{buildroot}%{_datadir}/applications/blindpilot.desktop
install -d %{buildroot}%{_datadir}/pixmaps
install -p -m 0644 %{SOURCE3} %{buildroot}%{_datadir}/pixmaps/blindpilot.png
install -d %{buildroot}%{_licensedir}/%{name}
install -p -m 0644 %{SOURCE4} %{buildroot}%{_licensedir}/%{name}/LICENSE

%files
%dir %{_licensedir}/%{name}
%license %{_licensedir}/%{name}/LICENSE
%{_bindir}/blindpilot
%{_prefix}/lib/blindpilot/
%{_datadir}/applications/blindpilot.desktop
%{_datadir}/pixmaps/blindpilot.png

%changelog
* Tue Dec 22 2026 Alek Don Balaberda <alek@boo15mario.com> - 0.71.0-3
- Own /usr/share/licenses/blindpilot (%dir entry in %files).
  Pre-emptive fix from the OBS audit of the sibling packages:
  the OBS post-build filelist check fails builds with
  "directories not owned by a package" for exactly this shape
  (it failed access-os-arcade-config and
  access-os-plymouth-theme on their first OBS builds). The
  bundle tree under /usr/lib/blindpilot was already owned via
  its trailing-slash %files entry, and /usr/share/applications
  and /usr/share/pixmaps are owned by the filesystem package.
  Payload unchanged.

* Tue Dec 22 2026 Alek Don Balaberda <alek@boo15mario.com> - 0.71.0-2
- Adapt the Fedora/COPR spec for openSUSE Tumbleweed (OBS): drop
  %{?dist} from Release; "Fedora Remix" wording replaced with
  the "Based on openSUSE" form. The private-bundle Provides/
  Requires exclusions (the Build 11 fix) carry over unchanged.
  Payload unchanged from the Fedora 0.71.0-2 package.

* Sat Dec 19 2026 Alek Don Balaberda <alek@boo15mario.com> - 0.71.0-2
- Exclude the private bundle directory (/usr/lib/blindpilot) from
  automatic Provides generation. The -1 package advertised 514
  bundled sonames (including libselinux.so.1 and libcap.so.2) as
  Provides, which masked the real system libraries in dnf solves
  and broke the Access OS Build 11 KIWI bootstrap. Also exclude
  the same directory from automatic Requires generation: those
  Requires (wxWidgets 3.3 and other bundle-private sonames) were
  only ever self-satisfied by the bogus Provides, and the bundle
  is self-contained by design. Payload files are unchanged
  from -1.

* Wed Dec 16 2026 Alek Don Balaberda <alek@boo15mario.com> - 0.71.0-1
- Initial package of BlindPilot 0.71.0 for the Access OS COPR.
  Bundled private-directory install under /usr/lib/blindpilot from
  upstream's official Linux release tarball (PyInstaller bundle;
  tarball sha256 recorded in the spec header), /usr/bin/blindpilot
  launcher, desktop entry and icon.
