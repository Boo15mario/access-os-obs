# Existing SUSE session base: 0b85b0e30103d67ba32b7eb08625e5c7f11e3f12.
# Additive Fedora Release 5/6/7/8/9/10/11/12/13 parity: 9e36e2719112f3400c470c497c0fee7b7729d758.
# Fedora R8/R9 port; preserve previous-edition MiracleWM runtime.
Name:           access-os-config-wm
Version:        0.1.0
Release:        13
Summary:        Access OS WM session defaults and integration
# MIT: code/config and login.wav (Boo15mario's own recording).
# GPL-2.0-only: system-boot.oga and system-shutdown.oga, credited to
# The Pidgin developers under GPLv2 in upstream freedesktop 0.8 CREDITS.
# Owner accepted that evidence on 2026-12-23; see sounds README for waiver.
License:        MIT AND GPL-2.0-only
URL:            https://github.com/Boo15mario/access-os-config
Source0:        %{name}-%{version}.tar.gz
Source1:        test-integration.py
Source2:        access-os-config-release13-9e36e27.tar.gz
Source3:        test-release9.py
Source4:        test-release89.py
Source5:        test-release10.py
Source6:        test-release12.py
Source7:        test-release13.py
Patch0:         access-os-config-wm-suse.patch
Patch1:         access-os-config-wm-session.patch
Patch2:         access-os-config-wm-runtime.patch
Patch3:         access-os-config-wm-release10-suse.patch
BuildArch:      noarch
BuildRequires:  python3-base
BuildRequires:  python3-PyYAML
BuildRequires:  systemd-rpm-macros
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  glib2-tools
BuildRequires:  caja-gschemas
BuildRequires:  mate-desktop-gschemas
Requires:       bash
Requires:       python3-gobject
Requires:       typelib-1_0-Gtk-4_0
Requires:       caja
Requires:       caja-gschemas
Requires:       mate-desktop-gschemas
Requires:       glib2-tools
Requires:       hypr-access-announcer
Requires:       hyprland
Requires:       procps
Requires:       hypridle
Requires(pre):  user(greeter)
Requires(pre):  group(greeter)
# The actual branding integration lives in a correctly named branding flavor
# subpackage; this is the generic branding interface required by SUSE policy.
Requires:       access-os-config-wm-branding = 1.0
Requires:       python3-base
Requires:       greetd
Requires:       cage
Requires:       waygreet
Requires:       miracle-wm >= 0.13.0
Requires:       wayshell
Requires:       waynotify
Requires:       wayosd
Requires:       waysounds
Requires:       access-os-waylock
Requires:       waytray
Requires:       wayclip
Requires:       wayvol
Requires:       procwatch
Requires:       xdg-chooser
Requires:       foot
Requires:       orca
Requires:       speech-dispatcher
Requires:       dbus-1-daemon
Requires:       dbus-1-tools
Requires:       at-spi2-core
Requires:       pipewire
Requires:       pipewire-tools
Requires:       pipewire-pulseaudio
Requires:       wireplumber
Requires:       pulseaudio-utils
Requires:       sox
Requires:       alsa-utils
Requires:       brightnessctl
Requires:       systemd
Requires:       coreutils
Requires:       util-linux
Requires:       gawk
Requires:       libgtk4-layer-shell.so.0()(64bit)

%description
Owned configuration and helpers for the Access OS WM edition, acting as
a co-installable addition to greetd-branding-access-os. The daemon remains
Factory greetd; its drop-in selects our separately owned configuration.
No file-copy/backup scriptlets, raw enablement symlinks or autologin.
Admin configuration uses RPM noreplace semantics; new users receive the
vendor skeleton config from /usr/etc/skel. Administrators can override it
in /etc/skel; existing home directories are never rewritten.
Nine packaged user services are started from the compositor configuration
through a session-lifetime helper, with display/IPC environment import.

Includes Fedora Releases 5/6/7/8/9/10/11/12/13 CLI, restore/migration sources, Caja defaults
and Hyprland configuration, seed helper and named Wayland session. Hyprland
vendor skeleton files use /usr/etc/skel on SUSE; /etc/skel stays local.
The previous MiracleWM skeleton and runtime remain unchanged. The added
MiracleWM restore default keeps SUSE lock naming, valid XKB keysyms and
namespaced service supervision. Release 8 daemon-first autostart and Hyprland restore, and Release 9
client bindings, tree-aware CLI, migrations and seed integration are included.
Release 10 adds Ocean GTK/GSettings sound-theme migrations for both WM trees.
User-selected themes and existing session sound files are preserved.
Release 11 repairs GSettings and login sound; Release 12 supervises the tray. Release 13 loads the packaged announcer.

%package branding-access-os
Summary:        Access OS greetd integration for the WM session
License:        MIT
Provides:       access-os-config-wm-branding = 1.0
Conflicts:      access-os-config-wm-branding
Supplements:    (access-os-config-wm and branding-access-os)
Requires:       %{name} = %{version}-%{release}
Requires:       greetd-branding-access-os

%description branding-access-os
Access OS branding integration for the WM edition. Co-installs the exact
Access OS greetd branding package without replacing its configuration.
A greetd daemon drop-in selects our separately owned WM greeter config.


%prep
%autosetup -p1 -a2

%build

%install
install -Dm0644 wm/etc/greetd/config.toml %{buildroot}%{_sysconfdir}/greetd/access-os-wm.toml
install -Dm0644 wm/etc/greetd/waygreet.toml %{buildroot}%{_sysconfdir}/greetd/waygreet.toml
install -Dm0644 wm/etc/skel/.config/miracle-wm/config.yaml %{buildroot}%{_prefix}%{_sysconfdir}/skel/.config/miracle-wm/config.yaml
for helper in access-os-sound-play access-os-greeter-session access-os-logoff access-os-wm-session; do
  install -Dm0755 wm/usr/libexec/$helper %{buildroot}%{_libexecdir}/$helper
done
install -Dm0644 wm/usr/lib/systemd/system/access-os-shutdown-sound.service %{buildroot}%{_unitdir}/access-os-shutdown-sound.service
install -d %{buildroot}%{_userunitdir}
install -m0644 wm/usr/lib/systemd/user/* %{buildroot}%{_userunitdir}/
install -Dm0644 wm/usr/lib/systemd/system/greetd.service.d/50-access-os-wm.conf %{buildroot}%{_unitdir}/greetd.service.d/50-access-os-wm.conf
install -d %{buildroot}%{_datadir}/sounds/access-os
install -m0644 wm/usr/share/sounds/access-os/*.oga wm/usr/share/sounds/access-os/login.wav wm/usr/share/sounds/access-os/README.md %{buildroot}%{_datadir}/sounds/access-os/

# Additive, pinned Release 5/6/7/8/9/10/11/12/13 payload; do not replace MiracleWM runtime.
install -Dm0755 release10/wm/usr/bin/access-os %{buildroot}%{_bindir}/access-os
for helper in access-os-hotkeys access-os-wm-migrate; do
  install -Dm0755 release10/wm/usr/libexec/$helper %{buildroot}%{_libexecdir}/$helper
done
install -d %{buildroot}%{_datadir}/access-os
cp -a release10/wm/usr/share/access-os/wm %{buildroot}%{_datadir}/access-os/
cp -a release10/wm-hyprland/usr/share/access-os/wm-hyprland %{buildroot}%{_datadir}/access-os/
install -Dm0644 release10/wm/usr/share/applications/mimeapps.list %{buildroot}%{_datadir}/applications/mimeapps.list
install -Dm0644 release10/wm/usr/share/glib-2.0/schemas/60-access-os-caja.gschema.override %{buildroot}%{_datadir}/glib-2.0/schemas/60-access-os-caja.gschema.override
install -Dm0644 release10/wm/usr/lib/systemd/system-preset/99-access-os.preset %{buildroot}%{_presetdir}/99-access-os.preset
install -d %{buildroot}%{_prefix}%{_sysconfdir}/skel/.config
cp -a release10/wm-hyprland/etc/skel/.config/hypr %{buildroot}%{_prefix}%{_sysconfdir}/skel/.config/
install -Dm0755 release10/wm-hyprland/usr/bin/access-os-hyprland-session %{buildroot}%{_bindir}/access-os-hyprland-session
install -Dm0755 release10/wm-hyprland/usr/libexec/access-os-hypr-access-load %{buildroot}%{_libexecdir}/access-os-hypr-access-load
install -Dm0755 release10/wm-hyprland/usr/libexec/access-os-waytray-supervise %{buildroot}%{_libexecdir}/access-os-waytray-supervise
install -Dm0755 release10/wm-hyprland/usr/libexec/access-os-hyprland-seed %{buildroot}%{_libexecdir}/access-os-hyprland-seed
install -Dm0644 release10/wm-hyprland/usr/share/wayland-sessions/accessos-hyprland.desktop %{buildroot}%{_datadir}/wayland-sessions/accessos-hyprland.desktop

%check
ACCESS_OS_WM_SOURCE="$PWD" ACCESS_OS_BUILDROOT="%{buildroot}" python3 %{SOURCE3}
ACCESS_OS_WM_SOURCE="$PWD" ACCESS_OS_BUILDROOT="%{buildroot}" python3 %{SOURCE4}
ACCESS_OS_WM_SOURCE="$PWD" ACCESS_OS_BUILDROOT="%{buildroot}" python3 %{SOURCE5}
ACCESS_OS_WM_SOURCE="$PWD" ACCESS_OS_BUILDROOT="%{buildroot}" python3 %{SOURCE6}
ACCESS_OS_WM_SOURCE="$PWD" ACCESS_OS_BUILDROOT="%{buildroot}" python3 %{SOURCE7}
ACCESS_OS_WM_SOURCE="$PWD" python3 %{SOURCE1}
for helper in access-os-sound-play access-os-greeter-session access-os-logoff; do sh -n "wm/usr/libexec/$helper"; done
python3 -m py_compile wm/usr/libexec/access-os-wm-session
python3 - <<'PY'
import tomllib, yaml
from pathlib import Path
cfg = tomllib.loads(Path('wm/etc/greetd/config.toml').read_text())
assert cfg['default_session']['user'] == 'greeter'
assert 'initial_session' not in cfg
tomllib.loads(Path('wm/etc/greetd/waygreet.toml').read_text())
wm = yaml.safe_load(Path('wm/etc/skel/.config/miracle-wm/config.yaml').read_text())
assert any(x['command'] == 'access-os-waylock' for x in wm['custom_actions'])
assert all(x['command'] != 'waylock' for x in wm['custom_actions'])
assert wm['startup_apps'] == [{'command': '/usr/libexec/access-os-wm-session', 'restart_on_death': False}]
units = Path('wm/usr/lib/systemd/user')
expected = {'wayshell-panel', 'waytray-daemon', 'waynotify', 'waysounds', 'orca', 'wayclip-daemon', 'wayvol', 'procwatch', 'xdg-chooser'}
assert {p.stem for p in units.glob('*.service')} == {'access-os-wm-' + name for name in expected}
for name in expected:
    text = (units / ('access-os-wm-' + name + '.service')).read_text()
    assert 'ExecStart=/usr/bin/' + name in text
    assert 'PartOf=access-os-wm-session.target' in text
    assert 'access-os-wm-' + name + '.service' in (units / 'access-os-wm-session.target').read_text()
assert 'LD_PRELOAD=/usr/lib64/libgtk4-layer-shell.so.0' in (units / 'access-os-wm-wayshell-panel.service').read_text()
assert not list(Path('wm').rglob('*.wants'))
assert 'ExecStart=/usr/bin/greetd --config /etc/greetd/access-os-wm.toml' in Path('wm/usr/lib/systemd/system/greetd.service.d/50-access-os-wm.conf').read_text()
PY

%pre
%service_add_pre access-os-shutdown-sound.service
%systemd_user_pre access-os-wm-session.target access-os-wm-wayshell-panel.service access-os-wm-waytray-daemon.service access-os-wm-waynotify.service access-os-wm-waysounds.service access-os-wm-orca.service access-os-wm-wayclip-daemon.service access-os-wm-wayvol.service access-os-wm-procwatch.service access-os-wm-xdg-chooser.service
%post
%service_add_post access-os-shutdown-sound.service
glib-compile-schemas %{_datadir}/glib-2.0/schemas || :
%systemd_user_post access-os-wm-session.target access-os-wm-wayshell-panel.service access-os-wm-waytray-daemon.service access-os-wm-waynotify.service access-os-wm-waysounds.service access-os-wm-orca.service access-os-wm-wayclip-daemon.service access-os-wm-wayvol.service access-os-wm-procwatch.service access-os-wm-xdg-chooser.service
%preun
%service_del_preun access-os-shutdown-sound.service
%systemd_user_preun access-os-wm-session.target access-os-wm-wayshell-panel.service access-os-wm-waytray-daemon.service access-os-wm-waynotify.service access-os-wm-waysounds.service access-os-wm-orca.service access-os-wm-wayclip-daemon.service access-os-wm-wayvol.service access-os-wm-procwatch.service access-os-wm-xdg-chooser.service
%postun
%service_del_postun_without_restart access-os-shutdown-sound.service
glib-compile-schemas %{_datadir}/glib-2.0/schemas || :
%systemd_user_postun access-os-wm-session.target access-os-wm-wayshell-panel.service access-os-wm-waytray-daemon.service access-os-wm-waynotify.service access-os-wm-waysounds.service access-os-wm-orca.service access-os-wm-wayclip-daemon.service access-os-wm-wayvol.service access-os-wm-procwatch.service access-os-wm-xdg-chooser.service

%files
%license wm/usr/share/sounds/access-os/licenses/login.wav-MIT.txt
%license wm/usr/share/sounds/access-os/licenses/GPL-2.0-only.txt
%doc wm/usr/share/sounds/access-os/licenses/freedesktop-0.8-CREDITS
%doc README.md WM-INTEGRATION.md
%dir %{_prefix}%{_sysconfdir}/skel/.config/miracle-wm
%{_prefix}%{_sysconfdir}/skel/.config/miracle-wm/config.yaml
%{_libexecdir}/access-os-sound-play
%{_libexecdir}/access-os-greeter-session
%{_libexecdir}/access-os-logoff
%{_libexecdir}/access-os-wm-session
%{_userunitdir}/*.service
%{_userunitdir}/access-os-wm-session.target
%{_unitdir}/access-os-shutdown-sound.service
%{_datadir}/sounds/access-os/
%{_bindir}/access-os
%{_bindir}/access-os-hyprland-session
%{_libexecdir}/access-os-hotkeys
%{_libexecdir}/access-os-wm-migrate
%{_libexecdir}/access-os-hyprland-seed
%{_libexecdir}/access-os-waytray-supervise
%{_libexecdir}/access-os-hypr-access-load
%dir %{_datadir}/access-os
%dir %{_datadir}/access-os/wm
%{_datadir}/access-os/wm/README.md
%dir %{_datadir}/access-os/wm/defaults
%dir %{_datadir}/access-os/wm/defaults/miracle-wm
%{_datadir}/access-os/wm/defaults/miracle-wm/config.yaml
%{_datadir}/access-os/wm/hotkeys.txt
%dir %{_datadir}/access-os/wm/migrations
%{_datadir}/access-os/wm/migrations/2026122601-upgrade-legacy-default.sh
%{_datadir}/access-os/wm/migrations/2026122801-ocean-sound-theme.sh
%{_datadir}/access-os/wm/migrations/2026122901-ocean-gsettings-repair.sh
%{_datadir}/access-os/wm/migrations/README.md
%dir %{_datadir}/access-os/wm-hyprland
%dir %{_datadir}/access-os/wm-hyprland/defaults
%dir %{_datadir}/access-os/wm-hyprland/defaults/hypr
%dir %{_datadir}/access-os/wm-hyprland/defaults/hypr/accessos
%{_datadir}/access-os/wm-hyprland/defaults/hypr/accessos/autostart.lua
%{_datadir}/access-os/wm-hyprland/defaults/hypr/accessos/bindings.lua
%{_datadir}/access-os/wm-hyprland/defaults/hypr/accessos/clipboard.lua
%{_datadir}/access-os/wm-hyprland/defaults/hypr/accessos/input.lua
%{_datadir}/access-os/wm-hyprland/defaults/hypr/accessos/looknfeel.lua
%{_datadir}/access-os/wm-hyprland/defaults/hypr/accessos/monitors.lua
%{_datadir}/access-os/wm-hyprland/defaults/hypr/hypridle.conf
%{_datadir}/access-os/wm-hyprland/defaults/hypr/hyprland.lua
%{_datadir}/access-os/wm-hyprland/hotkeys.txt
%dir %{_datadir}/access-os/wm-hyprland/migrations
%{_datadir}/access-os/wm-hyprland/migrations/2026122701-fix-panel-bindings.sh
%{_datadir}/access-os/wm-hyprland/migrations/2026122801-ocean-sound-theme.sh
%{_datadir}/access-os/wm-hyprland/migrations/2026122901-ocean-gsettings-repair.sh
%{_datadir}/access-os/wm-hyprland/migrations/2026122902-fix-autostart-login-sound.sh
%{_datadir}/access-os/wm-hyprland/migrations/2026122903-fix-waytray-relaunch.sh
%{_datadir}/access-os/wm-hyprland/migrations/2026123001-hypr-access-autostart.sh
%{_datadir}/access-os/wm-hyprland/migrations/README.md
%dir %{_prefix}%{_sysconfdir}/skel/.config/hypr
%{_prefix}%{_sysconfdir}/skel/.config/hypr/*
%{_datadir}/applications/mimeapps.list
%{_datadir}/glib-2.0/schemas/60-access-os-caja.gschema.override
%{_presetdir}/99-access-os.preset
%dir %{_datadir}/wayland-sessions
%{_datadir}/wayland-sessions/accessos-hyprland.desktop

%files branding-access-os
%license wm/usr/share/sounds/access-os/licenses/login.wav-MIT.txt
%dir %{_sysconfdir}/greetd
%attr(0644,greeter,greeter) %config(noreplace) %{_sysconfdir}/greetd/access-os-wm.toml
%attr(0644,greeter,greeter) %config(noreplace) %{_sysconfdir}/greetd/waygreet.toml
%dir %{_unitdir}/greetd.service.d
%{_unitdir}/greetd.service.d/50-access-os-wm.conf

%changelog
