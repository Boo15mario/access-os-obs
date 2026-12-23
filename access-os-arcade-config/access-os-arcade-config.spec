Name:           access-os-arcade-config
Version:        1.0
Release:        3
Summary:        Inert ES-DE arcade templates for Access OS, based on openSUSE

License:        CC0-1.0
URL:            https://boo15mario.com
Source0:        es-de-autostart.desktop
Source1:        es_settings.xml
Source2:        es_systems.xml

BuildArch:      noarch

# Deliberately no Requires on emulationstation-de (or on mame/retroarch):
# these files are inert templates. Nothing reads them where they are
# installed; the anaconda Access OS profile task copies them into place
# only when the Arcade profile is chosen on a system that already has
# ES-DE (it checks for /usr/bin/es-de itself). A hard Requires would pull
# the whole arcade stack onto plain Desktop installs, which must stay
# clean.

%description
Access OS is based on openSUSE and focused on accessibility. This package ships
the EmulationStation-DE (ES-DE) configuration templates for the Access OS
Arcade profile, installed inert under %{_datadir}/access-os/arcade/:

- es-de-autostart.desktop - XDG autostart entry launching ES-DE
- es_settings.xml         - seeded ES-DE settings (ROM directory ~/ROMs)
- es_systems.xml          - custom_systems definitions for the systems
                            the image can launch (MAME and RetroArch)

The files do nothing in this location. During installation, the Access
OS profile selector in the installer copies them to the XDG autostart
directory and the skeleton directory only when the user chooses the
Arcade profile; Desktop installs are left exactly as delivered.

This package is built for Access OS, based on openSUSE. It is not
provided or supported by the openSUSE project.

%prep
# No source archive: the three templates are the sources themselves.

%build
# Nothing to build - static configuration templates.

%install
install -Dm0644 %{SOURCE0} %{buildroot}%{_datadir}/access-os/arcade/es-de-autostart.desktop
install -Dm0644 %{SOURCE1} %{buildroot}%{_datadir}/access-os/arcade/es_settings.xml
install -Dm0644 %{SOURCE2} %{buildroot}%{_datadir}/access-os/arcade/es_systems.xml

%files
%dir %{_datadir}/access-os
%dir %{_datadir}/access-os/arcade
%{_datadir}/access-os/arcade/es-de-autostart.desktop
%{_datadir}/access-os/arcade/es_settings.xml
%{_datadir}/access-os/arcade/es_systems.xml

%changelog
* Tue Dec 22 2026 Alek Don Balaberda <alek@boo15mario.com> - 1.0-3
- Own /usr/share/access-os and /usr/share/access-os/arcade
  (%dir entries in %files): the OBS post-build filelist check
  failed the 1.0-2 build with "directories not owned by a
  package" for both. Same fix class as access-os-branding 1.1.
  Payload unchanged.

* Tue Dec 22 2026 Alek Don Balaberda <alek@boo15mario.com> - 1.0-2
- Adapt the Fedora/COPR spec for openSUSE Tumbleweed (OBS): drop
  %{?dist} from Release; "Fedora Remix" wording replaced with
  the "Based on openSUSE" form. Payload and the deliberate
  no-Requires design unchanged.

* Sat Dec 12 2026 Alek Don Balaberda <alek@boo15mario.com> - 1.0-2
- Comment in es_systems.xml corrected to the ~/ES-DE layout the
  installer now seeds (Build 9 retarget).

* Sat Dec 12 2026 Alek Don Balaberda <alek@boo15mario.com> - 1.0-1
- Initial package: inert ES-DE arcade templates (autostart entry,
  seeded settings, custom systems) for the Access OS Arcade profile,
  consumed by the anaconda fork's ApplyAccessOSProfileTask.
