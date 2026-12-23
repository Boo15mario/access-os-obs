Name:           system76-power
Version:        1.2.8
Release:        1
Summary:        System76 Power Management
License:        GPL-3.0-or-later
URL:            https://github.com/pop-os/system76-power
# Upstream's GitHub release archive for 1.2.8. sha256:
#   6c3f145b6c7abb7b4251dc29a77a0ce395ac0939a71d540032e2e153e2542b78
Source0:        %{name}-%{version}.tar.gz
# Vendored crates for the offline OBS build, produced by
# upstream's own `make vendor`. Preferred route: the OBS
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
BuildRequires:  pkgconfig(libusb-1.0)
BuildRequires:  systemd-rpm-macros

Requires:       dbus-1
Requires:       polkit

%description
System76 Power is a utility and daemon (com.system76.PowerDaemon)
for managing graphics and power profiles on System76 computers:
switchable graphics modes, per-device power profiles, and fan
control decisions for the System76 I/O board (via the
system76-io kernel modules).

%prep
%setup -q
%setup -q -T -D -a 1
mkdir -p .cargo
cp %{SOURCE2} .cargo/config

%build
cargo build --release --frozen --offline

%install
%make_install
# Upstream's Makefile installs the unit under
# %{_prefix}/lib/systemd/system already; nothing else to add.

%post
%systemd_post com.system76.PowerDaemon.service

%preun
%systemd_preun com.system76.PowerDaemon.service

%postun
%systemd_postun com.system76.PowerDaemon.service

%files
%license LICENSE
%{_bindir}/system76-power
%{_unitdir}/com.system76.PowerDaemon.service
%{_datadir}/dbus-1/system.d/com.system76.PowerDaemon.conf
%{_datadir}/dbus-1/interfaces/com.system76.PowerDaemon.xml
%{_datadir}/polkit-1/actions/com.system76.PowerDaemon.policy

%changelog
* Tue Dec 22 2026 Boo15mario - 1.2.8-1
- Initial OBS packaging for Access OS (System76 set), following
  upstream's Makefile and vendored-crates build.
