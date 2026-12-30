#
# spec file for package hypr-access-announcer
#
# Copyright (c) 2026 SUSE LLC and contributors
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself (unless the
# license for the pristine package is not an Open Source License, in which
# case the license is the MIT License). An "Open Source License" is a
# license that conforms to the Open Source Definition (Version 1.9)
# published by the Open Source Initiative.

# Please submit bugfixes or comments via https://bugs.opensuse.org/
#


Name:           hypr-access-announcer
Version:        0.1.0
Release:        1
Summary:        Hyprland plugin that speaks focus and workspace changes
License:        BSD-3-Clause
URL:            https://github.com/Boo15mario/hypr-access
Source0:        %{name}-%{version}.tar.gz
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(hyprland)
BuildRequires:  pkgconfig(speech-dispatcher)
Requires:       hyprland
Requires:       speech-dispatcher

%description
hypr-access-announcer is a Hyprland 0.57.2 plugin from the hypr-access
project (compositor-level accessibility for Hyprland). It speaks
window-focus changes and workspace switches through speech-dispatcher
(a persistent libspeechd connection, or the spd-say binary), covering
compositor state that a session screen reader cannot see on its own.

Hyprland plugins are ABI-tied to the exact Hyprland build they are
compiled against -- the loader verifies a hash composed from the
Hyprland headers. This package is built in the same OBS project as
the Access OS Hyprland 0.57.2 it loads into, so the hash matches by
construction.

%prep
%autosetup -p1

%build
# The openSUSE cmake preset links shared libraries with
# -Wl,--no-undefined. A Hyprland plugin must leave its compositor
# symbols undefined -- they are provided by the compositor process
# at load time -- so drop that one flag and keep the rest of the
# preset's hardening.
%cmake -DCMAKE_SHARED_LINKER_FLAGS="-Wl,--as-needed -Wl,-z,now"
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%dir %{_libdir}/hypr-access
%{_libdir}/hypr-access/hypr-access-announcer.so

%changelog
