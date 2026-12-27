# Native openSUSE packaging; reference: access-copr dec1694777c9b3ea9727a8bc6abaa85278f74b88
Name:           miracle-wm
Version:        0.13.1
Release:        0
Summary:        A tiling Wayland compositor based on Mir
License:        GPL-3.0-or-later AND MIT
Group:          System/GUI/Other
URL:            https://github.com/miracle-wm-org/miracle-wm
# v0.13.1 -> d9af3ef2f0697c74f5ad3a3d03947645c54ee7c2
# SHA256: ad6006a95b13cb29929d247a1c4104557af442279a74cc949cf67ba05cb96a95
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
# Release archive contains no shaders directory; shaders are embedded in C++.
Patch0:         miracle-wm-no-missing-shaders.patch
# Use module linker policy for the dlopen helper importing executable symbols.
Patch1:         miracle-wm-plugin-module.patch
# Portable executable probes in the session helper.
Patch2:         miracle-wm-session-command-lookup.patch
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(miral) >= 6.2
BuildRequires:  pkgconfig(mirplatform) >= 2.32
BuildRequires:  pkgconfig(mircommon) >= 2.32
BuildRequires:  pkgconfig(mirwayland) >= 2.32
BuildRequires:  pkgconfig(mirserver-internal) >= 2.32
BuildRequires:  pkgconfig(mirtest)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  pkgconfig(gtk4-layer-shell-0)
BuildRequires:  pkgconfig(yaml-cpp)
BuildRequires:  pkgconfig(libevdev)
BuildRequires:  cmake(nlohmann_json) >= 3.2.0
BuildRequires:  pkgconfig(json-c)
BuildRequires:  pkgconfig(gmock)
BuildRequires:  cmake(GTest)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  desktop-file-utils
BuildRequires:  pcre2-devel
BuildRequires:  jpcre2-devel
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  Mesa-libGLESv3-devel
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  glm-devel
BuildRequires:  boost-devel
BuildRequires:  libboost_filesystem-devel
BuildRequires:  systemd-rpm-macros
BuildRequires:  wasmedge-devel
Requires:       libmiracle-wm-c0 = %{version}-%{release}
Requires:       xwayland
Requires:       python3-dbus_next
Requires:       python3-tenacity
Requires:       dbus-1
Requires:       systemd

%description
MiracleWM is a Wayland compositor based on Mir with an i3-style tiling
window manager, animations and a WasmEdge-backed plugin system.

%package -n libmiracle-wm-c0
Summary:        MiracleWM configuration library
Group:          System/Libraries

%description -n libmiracle-wm-c0
Library for manipulating MiracleWM configuration.

%package config-devel
Summary:        Development files for the MiracleWM configuration library
Group:          Development/Libraries/C and C++
Requires:       libmiracle-wm-c0 = %{version}-%{release}

%description config-devel
Headers and pkg-config metadata for the MiracleWM configuration library.

%package debug-tools
Summary:        Graphical debugging tools for MiracleWM
Group:          System/GUI/Other

%description debug-tools
Basic error reporter and debug overlay for MiracleWM.

%prep
%autosetup -p1

%build
%cmake -DSYSTEMD_INTEGRATION:BOOL=ON \
       -DFEATURE_PLUGIN_SYSTEM:BOOL=ON \
       -DENABLE_TESTS:BOOL=ON \
       -DENABLE_NATIVE_ARCH:BOOL=OFF
%cmake_build

%install
%cmake_install
# This is a display-manager session entry, not an application launcher.
# desktop-file-validate rejects its session-specific DesktopNames key.

%check
%{__builddir}/tests/miracle-wm-tests
%{__builddir}/miracle-wm-c/test_miracle_wm_c_api

%post -n libmiracle-wm-c0 -p /sbin/ldconfig
%postun -n libmiracle-wm-c0 -p /sbin/ldconfig

%files
%license LICENSE miraclemsg/LICENSE.sway session/LICENSE.sway-systemd
%{_bindir}/miracle-wm
%{_bindir}/miracle-wm-sensible-terminal
%{_bindir}/miracle-wm-session
%{_bindir}/miraclemsg
%{_libexecdir}/miracle-wm-*
%dir %{_libdir}/miracle-wm
%{_libdir}/miracle-wm/libmiracle-wm-plugins.so
%dir %{_datadir}/wayland-sessions
%{_datadir}/wayland-sessions/miracle-wm.desktop
%{_userunitdir}/miracle-wm*

%files -n libmiracle-wm-c0
%license LICENSE
%{_libdir}/libmiracle-wm-c.so.0*

%files config-devel
%{_includedir}/miracle/
%{_libdir}/libmiracle-wm-c.so
%{_libdir}/pkgconfig/miracle-wm-c.pc

%files debug-tools
%{_bindir}/miracle-wm-basic-error-reporter
%{_bindir}/miracle-wm-debug-overlay

%changelog
