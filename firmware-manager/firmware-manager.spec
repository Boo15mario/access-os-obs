Name:           firmware-manager
Version:        0.1.5
Release:        1
Summary:        Firmware Manager application
License:        GPL-3.0-or-later
URL:            https://github.com/pop-os/firmware-manager
# Upstream's GitHub release archive for 0.1.5 (the newest tagged
# release). sha256:
#   997a85aa60c4cc46eb5f42b7e46cf2d60ba8b39a24d4574f604bf7d78da8fd96
Source0:        %{name}-%{version}.tar.gz
# Vendored crates for the offline OBS build, produced by
# upstream's own `make vendor` (note: upstream packs this one as
# an uncompressed vendor.tar). Preferred route: the OBS
# cargo_vendor source service (see the _service file in this
# package's directory) generates the vendor tarball and
# cargo_config on the OBS server; the service output must be
# named vendor.tar here, matching upstream's Makefile. Fallback:
# the locally generated vendor.tar recorded in the package
# README (sha256 there) can be uploaded as Source1 instead.
Source1:        vendor.tar
Source2:        cargo_config

BuildRequires:  cargo
BuildRequires:  rust
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(gtk+-3.0)
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(liblzma)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(libudev)

Requires:       %{name}-notify = %{version}
Requires:       libfirmware-manager = %{version}
Requires:       system76-firmware-daemon

%description
GTK application for managing system and device firmware on
System76 computers. It talks to the system76-firmware daemon
to check for, schedule and install firmware updates.

%package notify
Summary:        Firmware Manager update checker
Requires:       dbus-1

%description notify
The firmware-manager-notify user service and timer: checks for
firmware updates and shows a notification when one is available.
Ships the autostart entry and the user units.

%package -n libfirmware-manager
Summary:        Firmware Manager FFI library

%description -n libfirmware-manager
The libfirmware_manager C-ABI library the Firmware Manager GTK
frontend links against, with its header and pkg-config file.

%prep
%setup -q
# Do NOT extract the vendor tarball here: upstream's Makefile
# extracts vendor.tar itself (its vendor-extract step) when
# VENDOR=1, and fails if the archive is already gone. Just
# place it in the build dir.
cp %{SOURCE1} .
mkdir -p .cargo
cp %{SOURCE2} .cargo/config

%build
# Upstream's Makefile extracts vendor.tar itself when VENDOR=1
# and builds the gtk app, the notify binary, the FFI library and
# the pkg-config file (its `all` target).
make all VENDOR=1 prefix=%{_prefix} %{?_smp_mflags}

%install
%make_install VENDOR=1 prefix=%{_prefix}

%post -n libfirmware-manager -p /sbin/ldconfig
%postun -n libfirmware-manager -p /sbin/ldconfig

%files
%license LICENSE
%{_bindir}/com.system76.FirmwareManager
%{_datadir}/applications/com.system76.FirmwareManager.desktop
%{_datadir}/metainfo/com.system76.FirmwareManager.appdata.xml
%{_datadir}/icons/hicolor/*/apps/firmware-manager.png
%{_datadir}/icons/hicolor/scalable/apps/firmware-manager-symbolic.svg

%files notify
%license LICENSE
%{_bindir}/com.system76.FirmwareManager.Notify
%config %{_sysconfdir}/xdg/autostart/com.system76.FirmwareManager.Notify.desktop
%{_prefix}/lib/systemd/user/com.system76.FirmwareManager.Notify.service
%{_prefix}/lib/systemd/user/com.system76.FirmwareManager.Notify.timer

%files -n libfirmware-manager
%license LICENSE
%{_libdir}/libfirmware_manager.so
%{_includedir}/firmware_manager.h
%{_libdir}/pkgconfig/firmware_manager.pc

%changelog
* Tue Dec 22 2026 Boo15mario - 0.1.5-1
- Initial OBS packaging for Access OS (System76 set), following
  upstream's Makefile and debian subpackage split.
