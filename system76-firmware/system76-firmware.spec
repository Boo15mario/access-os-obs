Name:           system76-firmware
Version:        1.0.79
Release:        2
Summary:        System76 Firmware update tool and daemon
License:        GPL-3.0-or-later
URL:            https://github.com/pop-os/system76-firmware
# Upstream's GitHub release archive for 1.0.79. sha256:
#   371fea062e977dd3da8a51f09b594058e25c7730f495562d0b1ce582bf26b0fa
Source0:        %{name}-%{version}.tar.gz
# Vendored crates for the offline OBS build, produced by
# upstream's own `make vendor` (which syncs both the CLI crate
# and the daemon/ workspace member). Preferred route: the OBS
# cargo_vendor source service (see the _service file in this
# package's directory) generates vendor.tar.xz and cargo_config
# on the OBS server. Fallback: the locally generated
# vendor.tar.xz recorded in the package README (sha256 there)
# can be uploaded as Source1 instead.
Source1:        vendor.tar.xz
Source2:        cargo_config

BuildRequires:  cargo
BuildRequires:  rust
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(liblzma)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  systemd-rpm-macros

%description
System76 Firmware is the CLI tool (system76-firmware-cli) for
scheduling and installing firmware updates on System76 computers,
plus the system76-firmware-daemon D-Bus service it talks to.

%package daemon
Summary:        System76 Firmware Daemon
Requires:       dbus-1
Requires:       dfu-programmer

%description daemon
The system76-firmware-daemon exposes a D-Bus API for handling
firmware updates on System76 computers. The firmware-manager
GUI and the system76-firmware CLI both talk to it.

%prep
%setup -q
# Do NOT extract the vendor tarball here: upstream's Makefile
# extracts vendor.tar.xz itself when VENDORED=1, and fails if
# the archive is already gone. Just place it in the build dir.
cp %{SOURCE1} .
mkdir -p .cargo
cp %{SOURCE2} .cargo/config.toml

%build
export CARGO_BIN=cargo
make VENDORED=1 CARGO_BIN=cargo %{?_smp_mflags}

%install
%make_install CARGO_BIN=cargo
# The upstream Makefile installs the daemon unit under
# /etc/systemd/system; RPM packages ship units in %{_unitdir}.
install -d %{buildroot}%{_unitdir}
mv %{buildroot}%{_sysconfdir}/systemd/system/system76-firmware-daemon.service \
   %{buildroot}%{_unitdir}/system76-firmware-daemon.service

%post daemon
%systemd_post system76-firmware-daemon.service

%preun daemon
%systemd_preun system76-firmware-daemon.service

%postun daemon
%systemd_postun system76-firmware-daemon.service

%files
%license LICENSE
%{_bindir}/system76-firmware-cli

%files daemon
%license LICENSE
%dir %{_prefix}/lib/system76-firmware
%{_prefix}/lib/system76-firmware/system76-firmware-daemon
%config %{_sysconfdir}/dbus-1/system.d/system76-firmware-daemon.conf
%{_unitdir}/system76-firmware-daemon.service

%changelog
* Tue Dec 22 2026 Boo15mario - 1.0.79-2
- Own %{_prefix}/lib/system76-firmware in the daemon subpackage so
  the OBS filelist check passes (no other package owns the dir).

* Tue Dec 22 2026 Boo15mario - 1.0.79-1
- Initial OBS packaging for Access OS (System76 set), following
  upstream's Makefile and debian subpackage split.
