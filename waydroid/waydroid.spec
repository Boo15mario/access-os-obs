Name:           waydroid
Version:        1.6.3
Release:        4
Summary:        Android application support in an LXC container
License:        GPL-3.0-or-later
URL:            https://github.com/waydroid/waydroid
# Upstream's GitHub release archive for 1.6.3. sha256:
#   f138a287eb8b0be7be7f7060971446490138bc2c8315665c8aa9c2c85576d8a5
Source0:        %{name}-%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  systemd-rpm-macros
BuildRequires:  make

# Runtime dependencies, from upstream's debian/control, mapped to
# Tumbleweed names (verified against the Tumbleweed oss metadata
# 2026-12-22): python3-gi is python314-gobject, python3-dbus is
# python314-dbus-python. The gbinder chain (libglibutil, libgbinder,
# python3-gbinder) is packaged in this same OBS project — none of
# it is in Tumbleweed.
Requires:       python(abi) = 3.14
Requires:       lxc
Requires:       python3-gbinder
Requires:       python314-gobject
Requires:       typelib-1_0-Gtk-3_0
Requires:       python314-dbus-python
Requires:       dbus-1
Requires:       polkit
Requires:       iptables
Recommends:     pipewire-pulseaudio
# The Android system/vendor images are NOT part of this package
# (they are multi-GB); `waydroid init` downloads them on first
# run, which is the standing first-run step for the Access OS
# image (see BUILD-NOTES.md). Running the container also needs a
# kernel with the Android binder driver (CONFIG_ANDROID_BINDER_IPC);
# Tumbleweed's kernel-default does not build it — see the package
# README in Boo15mario/access-os-obs.

%description
Waydroid allows running a separate Android environment confined
to an LXC container, with Android apps integrated into the host
desktop. This package contains the Waydroid tooling, container
service, D-Bus/polkit integration and AppArmor profiles.

The Android images are downloaded by `waydroid init` on first
run; they are not part of this package.

%prep
%setup -q

%build
# Nothing to build (pure Python); upstream's Makefile only installs.

%install
%make_install PREFIX=%{_prefix} SYSCONFDIR=%{_sysconfdir} \
    USE_SYSTEMD=1 USE_DBUS_ACTIVATION=1
make install_apparmor DESTDIR=%{buildroot} SYSCONFDIR=%{_sysconfdir}
install -d %{buildroot}%{_localstatedir}/lib/waydroid
# The Makefile's /usr/bin/waydroid symlink is created with a
# buildroot-relative realpath; rewrite it as the final path.
ln -sf ../lib/waydroid/waydroid.py %{buildroot}%{_bindir}/waydroid
# Pin the interpreter this package's stack is built for. Every
# Python requirement above is 3.14 (python(abi) = 3.14,
# python3-gbinder, python314-gobject, python314-dbus-python), but
# upstream's waydroid.py shebang is "#!/usr/bin/env python3", and
# /usr/bin/python3 on current Tumbleweed is 3.13 - so the launcher
# ran under 3.13, "import gbinder" failed, and
# waydroid-container.service died at startup. Proven in the
# route (d) VM proof, 2026-12-23; with this shebang (and the
# /usr/bin/waydroid symlink above, which puts
# /usr/lib/waydroid on sys.path) the service starts, waydroid
# init completes, and the container reaches sys.boot_completed.
sed -i '1s|.*|#!/usr/bin/python3.14|' %{buildroot}%{_prefix}/lib/waydroid/waydroid.py
chmod 755 %{buildroot}%{_prefix}/lib/waydroid/waydroid.py

%post
%systemd_post waydroid-container.service

%preun
%systemd_preun waydroid-container.service

%postun
%systemd_postun waydroid-container.service

%files
%license LICENSE
# Directory ownership for the parents of the files below: OBS's
# post-build filelist check rejects packages whose directories are
# owned by no package, and the packages that normally own these
# (apparmor, dbus-1, hicolor-icon-theme, ...) are not in this
# package's install set when the check runs.
%dir %{_sysconfdir}/apparmor.d
%dir %{_sysconfdir}/xdg/menus
%dir %{_sysconfdir}/xdg/menus/applications-merged
%dir %{_datadir}/dbus-1
%dir %{_datadir}/dbus-1/system-services
%dir %{_datadir}/dbus-1/system.d
%dir %{_datadir}/desktop-directories
%dir %{_datadir}/icons/hicolor
%dir %{_datadir}/icons/hicolor/512x512
%dir %{_datadir}/icons/hicolor/512x512/apps
%{_bindir}/waydroid
%{_prefix}/lib/waydroid/
%{_datadir}/applications/*.desktop
%{_datadir}/desktop-directories/waydroid.directory
%{_sysconfdir}/xdg/menus/applications-merged/waydroid.menu
%{_datadir}/metainfo/id.waydro.waydroid.metainfo.xml
%{_datadir}/icons/hicolor/512x512/apps/waydroid.png
%{_datadir}/dbus-1/system.d/id.waydro.Container.conf
%{_datadir}/dbus-1/system-services/id.waydro.Container.service
%{_datadir}/polkit-1/actions/id.waydro.Container.policy
%{_unitdir}/waydroid-container.service
%dir %{_sysconfdir}/apparmor.d/lxc
%dir %{_sysconfdir}/apparmor.d/local
%config(noreplace) %{_sysconfdir}/apparmor.d/local/adbd
%config(noreplace) %{_sysconfdir}/apparmor.d/local/android_app
%config(noreplace) %{_sysconfdir}/apparmor.d/local/lxc-waydroid
%config %{_sysconfdir}/apparmor.d/adbd
%config %{_sysconfdir}/apparmor.d/android_app
%config %{_sysconfdir}/apparmor.d/lxc/lxc-waydroid
%dir %{_localstatedir}/lib/waydroid

%changelog
* Wed Dec 23 2026 Boo15mario - 1.6.3-4
- Pin waydroid.py's shebang to python3.14: the package's Python
  stack is 3.14-only, but the upstream "#!/usr/bin/env python3"
  shebang resolves to Python 3.13 on current Tumbleweed, so
  gbinder failed to import and waydroid-container.service died
  at startup (route (d) VM proof, 2026-12-23). Release 3 exists
  only on OBS (Dec 22 upload pass); this release brings git
  ahead of it.

* Tue Dec 22 2026 Boo15mario - 1.6.3-2
- Own the parent directories of the shipped files (%dir entries for
  the AppArmor, XDG menu, D-Bus, desktop-directories and hicolor
  icon directories); the OBS filelist check failed the first build
  with "directories not owned by a package" for exactly these.

* Tue Dec 22 2026 Boo15mario - 1.6.3-1
- Initial OBS packaging for Access OS, from upstream's Makefile
  and debian/control dependency list.
