Name:           firmware-manager
Version:        0.1.5
Release:        6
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
Requires:       libfirmware-manager0 = %{version}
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

%package -n libfirmware-manager0
Summary:        Firmware Manager FFI library

%description -n libfirmware-manager0
The libfirmware_manager C-ABI library the Firmware Manager GTK
frontend links against.

%package -n libfirmware-manager-devel
Summary:        Development files for the Firmware Manager FFI library
Requires:       libfirmware-manager0 = %{version}

%description -n libfirmware-manager-devel
The header and pkg-config file for the libfirmware_manager
C-ABI library, for building software that links against it.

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
# Upstream's Makefile defaults libdir to $(prefix)/lib, but
# Tumbleweed puts libraries in %{_libdir} (/usr/lib64). The
# Makefile's libdir is a plain assignment, so the command-line
# value wins; it must be passed here, not just in %install,
# because the .pc file is generated from $(libdir) at build
# time (and CARGO_C_LIBDIR is exported from it).
make all VENDOR=1 prefix=%{_prefix} libdir=%{_libdir} %{?_smp_mflags}

%install
%make_install VENDOR=1 prefix=%{_prefix} libdir=%{_libdir}
# Side effect of the libdir override: install-notify puts the
# systemd user units under $(libdir)/systemd/user, but the
# user-unit dir is /usr/lib/systemd/user regardless of libdir.
# Move them back where the notify subpackage (and systemd)
# expects them.
mkdir -p %{buildroot}%{_prefix}/lib/systemd/user
mv %{buildroot}%{_libdir}/systemd/user/com.system76.FirmwareManager.Notify.service \
   %{buildroot}%{_libdir}/systemd/user/com.system76.FirmwareManager.Notify.timer \
   %{buildroot}%{_prefix}/lib/systemd/user/
rmdir %{buildroot}%{_libdir}/systemd/user %{buildroot}%{_libdir}/systemd
# Upstream installs the shared library with mode 0644; openSUSE
# policy requires the executable bit on shared libraries.
chmod 0755 %{buildroot}%{_libdir}/libfirmware_manager.so

%post -n libfirmware-manager0 -p /sbin/ldconfig
%postun -n libfirmware-manager0 -p /sbin/ldconfig

%files
%license LICENSE
%{_bindir}/com.system76.FirmwareManager
%{_datadir}/applications/com.system76.FirmwareManager.desktop
%{_datadir}/metainfo/com.system76.FirmwareManager.appdata.xml
%dir %{_datadir}/icons/hicolor/16x16@2x
%dir %{_datadir}/icons/hicolor/16x16@2x/apps
%dir %{_datadir}/icons/hicolor/24x24@2x
%dir %{_datadir}/icons/hicolor/24x24@2x/apps
%dir %{_datadir}/icons/hicolor/32x32@2x
%dir %{_datadir}/icons/hicolor/32x32@2x/apps
%dir %{_datadir}/icons/hicolor/48x48@2x
%dir %{_datadir}/icons/hicolor/48x48@2x/apps
%dir %{_datadir}/icons/hicolor/64x64@2x
%dir %{_datadir}/icons/hicolor/64x64@2x/apps
%dir %{_datadir}/icons/hicolor/128x128@2x
%dir %{_datadir}/icons/hicolor/128x128@2x/apps
%dir %{_datadir}/icons/hicolor/256x256@2x
%dir %{_datadir}/icons/hicolor/256x256@2x/apps
%{_datadir}/icons/hicolor/*/apps/firmware-manager.png
%{_datadir}/icons/hicolor/scalable/apps/firmware-manager-symbolic.svg

%files notify
%license LICENSE
%{_bindir}/com.system76.FirmwareManager.Notify
%config %{_sysconfdir}/xdg/autostart/com.system76.FirmwareManager.Notify.desktop
%{_prefix}/lib/systemd/user/com.system76.FirmwareManager.Notify.service
%{_prefix}/lib/systemd/user/com.system76.FirmwareManager.Notify.timer

%files -n libfirmware-manager0
%license LICENSE
%{_libdir}/libfirmware_manager.so

%files -n libfirmware-manager-devel
%license LICENSE
%{_includedir}/firmware_manager.h
%{_libdir}/pkgconfig/firmware_manager.pc

%changelog
* Tue Dec 22 2026 Boo15mario - 0.1.5-6
- Fix rpmlint shared-library policy errors: rename the FFI
  library subpackage to libfirmware-manager0 after its SONAME
  (libfirmware_manager.so.0), move the header and pkg-config
  file into a new libfirmware-manager-devel subpackage, and
  set the executable bit on the installed shared library.
* Tue Dec 22 2026 Boo15mario - 0.1.5-5
- Own the hicolor @2x icon directories the package installs
  into (50-check-filelist).
* Tue Dec 22 2026 Boo15mario - 0.1.5-4
- Pass libdir=%{_libdir} to the build and install: upstream's
  Makefile defaults libdir to $(prefix)/lib, so the FFI library
  and its pkg-config file landed in /usr/lib while %files
  expected /usr/lib64. The generated .pc now records the right
  libdir too. Move the notify user units back to
  /usr/lib/systemd/user, where install-notify's $(libdir)-based
  path would otherwise misplace them.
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
