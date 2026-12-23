Name:           system76-driver
Version:        24.04.23
Release:        3
Summary:        Universal driver for System76 computers
License:        GPL-2.0-or-later
URL:            https://github.com/pop-os/system76-driver
# Upstream's GitHub release archive for 24.04.23. sha256:
#   b3eae1a222037a27776a5a5421f51e3b8294626c04139c25e401fccc8ddb773b
Source0:        %{name}-%{version}.tar.gz

# Payload mirrors upstream's debian packaging (setup.py plus the
# debian/system76-driver.install payload), minus the Ubuntu-only
# pieces: the apt preferences and update-manager files, the apport
# hook, and the separate system76-driver-nvidia package (it pins
# Ubuntu nvidia driver package names). Dependencies are upstream's
# debian/control list mapped to Tumbleweed names, with the pieces
# that only make sense on System76 hardware (and are packaged in
# this same project) demoted to Recommends; dropped entirely, as
# they do not exist on Tumbleweed: ifupdown, pm-utils (dropped
# from Tumbleweed), linux-system76 and pop-default-settings
# (Ubuntu metapackages), system76-dkms / system76-oled /
# hidpi-daemon (not packaged — see the package README).

BuildRequires:  python314-devel
BuildRequires:  python314-setuptools
BuildRequires:  python314-wheel
BuildRequires:  python314-pip

Requires:       python(abi) = 3.14
Requires:       python314-dbus-python
Requires:       python314-distro
Requires:       python314-evdev
Requires:       python314-gobject
Requires:       typelib-1_0-Gtk-3_0
Requires:       typelib-1_0-Notify-0_7
Requires:       xbacklight
Requires:       at
Requires:       usbutils
Requires:       polkit
Recommends:     system76-power
Recommends:     system76-firmware-daemon
Recommends:     firmware-manager
Recommends:     system76-acpi-dkms
Recommends:     system76-io-dkms
Recommends:     lm_sensors

%description
System76 Driver provides drivers, restore and regression support
for System76 computers: model-specific hardware quirks, the
system76-daemon hardware actions, a user daemon, and the
System76 Driver GUI for installing drivers or restoring the
system.

%prep
%setup -q

%build
python3.14 setup.py bdist_wheel

%install
python3.14 -m pip install --root %{buildroot} --prefix %{_prefix} \
    --no-deps --no-index --no-build-isolation dist/*.whl
# Payload beyond setup.py, from debian/system76-driver.install:
install -D -m 0644 com.system76.pkexec.system76-driver.policy \
    %{buildroot}%{_datadir}/polkit-1/actions/com.system76.pkexec.system76-driver.policy
install -d %{buildroot}%{_prefix}/lib/system76-driver
install -m 0755 system76-daemon system76-user-daemon \
    %{buildroot}%{_prefix}/lib/system76-driver/
install -D -m 0644 system76-user-daemon.desktop \
    %{buildroot}%{_sysconfdir}/xdg/autostart/system76-user-daemon.desktop
install -d %{buildroot}%{_prefix}/lib/systemd/system-sleep
install -m 0755 system76-nm-restart system76-thunderbolt-reload \
    system76-virtual-hub lib/systemd/system-sleep/system76-driver_bluetooth-suspend \
    %{buildroot}%{_prefix}/lib/systemd/system-sleep/
install -d %{buildroot}%{_localstatedir}/lib/system76-driver

%files
%license LICENSE
%{_bindir}/system76-driver
%{_bindir}/system76-driver-cli
# The wheel is pure Python (py3-none-any) and is installed by
# python3.14's pip, so it lands in python3.14's purelib,
# /usr/lib/python3.14/site-packages. Name that path explicitly:
# the generic python3 sitelib macro follows the build
# environment's default python3 flavour (3.13 on current
# Tumbleweed), not the 3.14 flavour this package builds with —
# round 2's build failed in the file list with "Directory not
# found" for the python3.13 paths.
%{_prefix}/lib/python3.14/site-packages/system76driver/
%{_prefix}/lib/python3.14/site-packages/system76driver-*.dist-info/
# Preemptive directory ownership (same OBS filelist check that
# failed waydroid and system76-acpi-dkms in this round): the
# parents of the icon, autostart and system-sleep files below.
%dir %{_datadir}/icons/hicolor
%dir %{_datadir}/icons/hicolor/scalable
%dir %{_datadir}/icons/hicolor/scalable/apps
%dir %{_sysconfdir}/xdg/autostart
%dir %{_prefix}/lib/systemd/system-sleep
%{_prefix}/lib/system76-driver/
%{_prefix}/lib/systemd/system-sleep/system76-nm-restart
%{_prefix}/lib/systemd/system-sleep/system76-thunderbolt-reload
%{_prefix}/lib/systemd/system-sleep/system76-virtual-hub
%{_prefix}/lib/systemd/system-sleep/system76-driver_bluetooth-suspend
%{_datadir}/polkit-1/actions/com.system76.pkexec.system76-driver.policy
%{_datadir}/applications/system76-driver.desktop
%{_datadir}/icons/hicolor/scalable/apps/system76-driver.svg
%config %{_sysconfdir}/xdg/autostart/system76-user-daemon.desktop
%dir %{_localstatedir}/lib/system76-driver

%changelog
* Tue Dec 22 2026 Boo15mario - 24.04.23-3
- Fix %files again: name /usr/lib/python3.14/site-packages
  explicitly. Round 2 used the generic python3 sitelib macro,
  which follows the build environment's default python3
  flavour (3.13), while this package builds and installs with
  python3.14 — pip had put the package in the python3.14
  directory and the file list looked in python3.13.

* Tue Dec 22 2026 Boo15mario - 24.04.23-2
- Fix %files: the pure-Python wheel installs into
  %{python3_sitelib} (/usr/lib), not %{_libdir} (/usr/lib64); the
  first OBS build failed with "Directory not found" for the two
  site-packages entries. Also own the hicolor icon, XDG autostart
  and systemd system-sleep parent directories preemptively (OBS
  filelist check).

* Tue Dec 22 2026 Boo15mario - 24.04.23-1
- Initial OBS packaging for Access OS (System76 set), payload and
  dependencies adapted from upstream's debian packaging.
