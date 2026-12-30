# Native upstream snapshot; system libraries and generated offline docs.
%define upstream_version 2026.3.1
%define private_dir %{_libdir}/linda/python
%global __provides_exclude_from ^%{_libdir}/linda/.*

Name:           lnvda
Version:        %{upstream_version}+git20261229062010.ca81ee54b4
Release:        0
Summary:        Linux screen reader based on NVDA
License:        GPL-2.0-or-later
URL:            https://github.com/getlinda/linda
# Deterministic git archive of upstream commit ca81ee54b4737e2980b9e3a72fbac009a71bd1a2.
Source0:        lnvda-ca81ee54b4.tar.gz
Source2:        user-docs.tar.zst
BuildRequires:  cldr-emoji-annotation
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  gettext-tools
BuildRequires:  liblouis-data
BuildRequires:  linda-python >= 4.3.2
BuildRequires:  mathcat-for-c = 0.7.2
BuildRequires:  meson >= 1.4
BuildRequires:  ninja
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(libevdev)
BuildRequires:  pkgconfig(gio-unix-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(nlohmann_json)
BuildRequires:  pkgconfig(atspi-2)
BuildRequires:  pkgconfig(espeak-ng)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(liblouis)
BuildRequires:  pkgconfig(libpipewire-0.3) >= 0.3.50
BuildRequires:  python3-louis
BuildRequires:  python313
BuildRequires:  python313-Markdown
BuildRequires:  python313-Pyphen
BuildRequires:  python313-cryptography
BuildRequires:  python313-gobject-Gdk
BuildRequires:  python313-nh3
BuildRequires:  python313-pyserial
BuildRequires:  python313-python-xlib
BuildRequires:  python313-regex
BuildRequires:  python313-requests
BuildRequires:  python313-schedule
BuildRequires:  python313-url-normalize
BuildRequires:  python313-xkbcommon
BuildRequires:  systemd-rpm-macros
BuildRequires:  sysuser-tools
BuildRequires:  typelib-1_0-Atspi-2_0
BuildRequires:  typelib-1_0-Gtk-3_0
BuildRequires:  zstd
Requires:       at-spi2-core
# Loaded by ctypes. Linda records the ICU ABI and eSpeak's versioned data path.
Requires:       libespeak-ng1 = %(pkg-config --modversion espeak-ng)
Requires:       libicuuc.so.%(pkg-config --modversion icu-uc | cut -d. -f1)()(%{__isa_bits}bit)
Requires:       linda-python >= 4.3.2
Requires:       mathcat-for-c = 0.7.2
Requires:       python3-louis
Requires:       python313
Requires:       python313-Markdown
Requires:       python313-Pyphen
Requires:       python313-cryptography
Requires:       python313-gobject-Gdk
Requires:       python313-nh3
Requires:       python313-pyserial
Requires:       python3.13dist(python-xlib)
Requires:       python313-regex
Requires:       python313-requests
Requires:       python313-schedule
Requires:       python313-url-normalize
Requires:       python313-xkbcommon
Requires:       typelib-1_0-Atspi-2_0
Requires:       typelib-1_0-Gtk-3_0
Recommends:     libpulse0
Recommends:     linda-keyd
Recommends:     python3-brlapi
Recommends:     python313-pywayland

%description
Linda reads the Linux desktop with speech and braille. It uses AT-SPI,
PipeWire and the distribution's Python interpreter.

%package -n linda-keyd
Summary:        Keyboard capture service for Linda on Wayland
Requires:       dbus-1
Requires:       group(input)
Requires:       polkit
%sysusers_requires
%systemd_requires

%description -n linda-keyd
System service providing keyboard access to the screen reader in the
active session. It is needed on Wayland and optional on X11.

%prep
%setup -q -n lnvda-ca81ee54b4 -a 2

%build
%sysusers_generate_pre linux/keyd/linda-keyd.sysusers linda-keyd linda-keyd.conf
%meson \
    -Dpython=%{_bindir}/python3.13 -Dprivate_modules=%{private_dir} \
    -Despeak_data=%{_datadir}/espeak-ng-data-$(pkg-config --modversion espeak-ng) \
    -Dkeyd_service=true -Drig_tests=disabled
%meson_build

%install
%meson_install
# The installed launcher invokes the interpreter explicitly.
find %{buildroot}%{_datadir}/linda -name '*.py' -exec chmod 0644 {} +
sed -i '1{/^#!/d;}' %{buildroot}%{_datadir}/linda/linda.py
%fdupes %{buildroot}%{_datadir}
# Tumbleweed's find-lang.sh deletes translations for locales missing from
# the filesystem RPM. Linda can select those languages in its own settings.
for catalog in %{buildroot}%{_datadir}/locale/*/LC_MESSAGES/linda.mo; do
    path=${catalog#%{buildroot}}
    directory=${path%/LC_MESSAGES/*}
    language=${directory##*/}
    if [ ! -d "$directory" ]; then
        echo "%%dir $directory"
        echo "%%dir $directory/LC_MESSAGES"
    fi
    echo "%%lang(${language%%_*}) $path"
done > linda.lang

%check
# The desktop/Nix test rig is intentionally not a build gate.
%{_bindir}/python3.13 -I -B %{buildroot}%{_datadir}/linda/linda.py --help
# Verify installed resources without starting accessibility/audio services.
test -s %{buildroot}%{_datadir}/linda/cldr/en.dic
test -s %{buildroot}%{_datadir}/doc/linda/en/userGuide.html

%pre -n linda-keyd -f linda-keyd.pre
%service_add_pre linda-keyd.service

%post -n linda-keyd
%service_add_post linda-keyd.service

%preun -n linda-keyd
%service_del_preun linda-keyd.service

%postun -n linda-keyd
%service_del_postun linda-keyd.service

%files -f linda.lang
%license %{_defaultlicensedir}/linda
%{_bindir}/linda
%dir %{_libdir}/linda
%{_libdir}/linda/*.so
%{_datadir}/linda
%{_datadir}/doc/linda
%{_datadir}/applications/linda.desktop
%{_datadir}/metainfo/io.github.mudb0y.linda.metainfo.xml
%{_datadir}/mime/packages/linda-mime.xml
%{_mandir}/man1/linda.1*
%{_mandir}/man1/linda-say.1*
# GDM reads the login screen without the optional keyboard service.
%{_prefix}/lib/linda-gdm
%{_userunitdir}/linda-gdm.service
%dir %{_userunitdir}/gnome-session@gnome-login.target.d
%{_userunitdir}/gnome-session@gnome-login.target.d/50-linda.conf
%dir %{_datadir}/gdm
%dir %{_datadir}/gdm/greeter
%dir %{_datadir}/gdm/greeter/autostart
%{_datadir}/gdm/greeter/autostart/linda-gdm.desktop
%{_datadir}/polkit-1/actions/io.github.mudb0y.linda.gdm.policy

%{_userunitdir}/linda-plasma.service
%{_userunitdir}/linda-plasma-orca.service
%dir %{_userunitdir}/plasma-login-wayland.target.d
%{_userunitdir}/plasma-login-wayland.target.d/50-linda.conf

%files -n linda-keyd
%license copying.txt
%{_libexecdir}/linda
%{_unitdir}/linda-keyd.service
%{_sysusersdir}/linda-keyd.conf
%dir %{_modulesloaddir}
%{_modulesloaddir}/linda-keyd.conf
%{_datadir}/polkit-1/actions/io.github.mudb0y.linda.keyd.policy
%dir %{_datadir}/selinux
%dir %{_datadir}/selinux/packages
%{_datadir}/selinux/packages/linda-keyd.cil

%changelog
