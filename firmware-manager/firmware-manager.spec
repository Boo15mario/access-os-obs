Name:           firmware-manager
Version:        0.1.5
Release:        3
Summary:        Firmware Manager application
License:        GPL-3.0-or-later
URL:            https://github.com/pop-os/firmware-manager
# Upstream's GitHub release archive for 0.1.5 (the newest tagged
# release). sha256:
#   997a85aa60c4cc46eb5f42b7e46cf2d60ba8b39a24d4574f604bf7d78da8fd96
Source0:        %{name}-%{version}.tar.gz
# Vendored crates for the offline OBS build, produced by
# upstream's own `make vendor` (note: upstream packs this one as
# an uncompressed vendor.tar). The cargo_vendor source service
# is not installed on the build.opensuse.org service host, so
# the locally generated vendor tarball is uploaded directly as
# Source1, xz-compressed for transport; %prep decompresses it
# back to the literal vendor.tar upstream's Makefile expects.
# The _service file is kept in manual mode for if the service
# becomes available server-side again.
Source1:        vendor.tar.xz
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
# VENDOR=1, and fails if the archive is already gone. Source1
# is the xz-compressed transport form; decompress it to the
# literal vendor.tar the Makefile expects, in the build dir.
xz -dkc %{SOURCE1} > vendor.tar
mkdir -p .cargo
cp %{SOURCE2} .cargo/config

%build
# Upstream's Makefile extracts vendor.tar itself when VENDOR=1
# and builds the gtk app, the notify binary, the FFI library and
# the pkg-config file (its `all` target). BUT: the pkg-config
# target does not depend on the vendor-extract step, so under
# parallel make its cargo run can start while the 686 MB
# vendor.tar is still extracting and fail on a half-extracted
# tree ("no targets specified in the manifest"). Run the
# extraction serially first; `all` then finds it already done.
make vendor-extract VENDOR=1 prefix=%{_prefix}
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
* Tue Dec 22 2026 Boo15mario - 0.1.5-3
- Fix a parallel-make race in upstream's Makefile: run
  vendor-extract serially before the parallel `make all`, whose
  pkg-config target otherwise races the vendor.tar extraction.
  Vendor tarball regenerated and checksum-verified complete
  (410 crates, 20996 files, zero mismatches).
* Tue Dec 22 2026 Boo15mario - 0.1.5-2
- Upload the locally generated vendor tarball directly as
  Source1 (xz-compressed; %prep restores vendor.tar): the
  cargo_vendor source service is not installed on the
  build.opensuse.org service host. _service set to manual mode.
* Tue Dec 22 2026 Boo15mario - 0.1.5-1
- Initial OBS packaging for Access OS (System76 set), following
  upstream's Makefile and debian subpackage split.
