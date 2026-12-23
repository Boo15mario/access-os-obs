Name:           access-os-plymouth-theme
Version:        1.0
Release:        5
Summary:        Access OS Plymouth boot theme (black background, Access OS ring and logo)

License:        GPL-3.0-or-later
URL:            https://github.com/Boo15mario/access-os-plymouth-theme
Source0:        %{name}-%{version}.tar.gz

BuildArch:      noarch
# Tumbleweed: rsvg-convert is its own package (Fedora's
# librsvg2-tools does not exist in openSUSE). Verified against
# Tumbleweed oss metadata 2026-12-22.
BuildRequires:  rsvg-convert
# Both Requires names verified present in Tumbleweed oss
# (plymouth-plugin-two-step, plymouth-theme-spinner) 2026-12-22.
Requires:       plymouth-plugin-two-step
Requires:       plymouth-theme-spinner

%description
The Access OS boot theme for Plymouth: black background, the Access OS
ring and logo, and the standard 30px progress bar (red track, white
fill) at the bottom of the screen with the percent-complete text under
it, applied for boot, shutdown, and reboot. It uses the two-step module; its image directory is filled
out with the stock spinner theme's neutral assets (dialog, entry, and
lock images) at install time, with the Access OS frames taking
precedence - the same merge install.sh performs.

%prep
%autosetup -n %{name}-%{version}

%build
# Rasterize the Access OS logo as the two-step watermark: on shutdown
# and reboot the logo shows centered with the progress bar below it.
rsvg-convert -w 512 -h 512 -o watermark.png access-os-boot/assets/access-os-logo.svg

%install
install -Dm0644 access-os-boot/access-os-boot.plymouth \
    %{buildroot}%{_datadir}/plymouth/themes/access-os-boot/access-os-boot.plymouth
mkdir -p %{buildroot}%{_datadir}/plymouth/themes/access-os-boot/assets
cp -a access-os-boot/assets/*.png \
    %{buildroot}%{_datadir}/plymouth/themes/access-os-boot/assets/
install -Dm0644 watermark.png \
    %{buildroot}%{_datadir}/plymouth/themes/access-os-boot/assets/watermark.png

%post
# Fill in any missing neutral assets from the stock spinner theme
# without overwriting the Access OS frames, and drop the stock
# watermark (the firmware logo is used instead) - mirrors install.sh.
if [ -d %{_datadir}/plymouth/themes/spinner ]; then
    cp -rn %{_datadir}/plymouth/themes/spinner/. \
        %{_datadir}/plymouth/themes/access-os-boot/assets/ 2>/dev/null || :
fi

%files
%license LICENSE
%doc README.md
%dir %{_datadir}/plymouth
%dir %{_datadir}/plymouth/themes
%{_datadir}/plymouth/themes/access-os-boot/

%changelog
* Tue Dec 22 2026 Alek Don Balaberda <alek@boo15mario.com> - 1.0-5
- Own /usr/share/plymouth and /usr/share/plymouth/themes
  (%dir entries in %files): the OBS post-build filelist check
  failed the 1.0-4 build with "directories not owned by a
  package" for both. Same fix class as access-os-branding 1.1.
  Payload unchanged.

* Tue Dec 22 2026 Alek Don Balaberda <alek@boo15mario.com> - 1.0-4
- Adapt the Fedora/COPR spec for openSUSE Tumbleweed (OBS): drop
  %%{?dist} from Release; BuildRequires librsvg2-tools becomes
  rsvg-convert (the openSUSE package name, verified in Tumbleweed
  oss metadata). Requires (plymouth-plugin-two-step,
  plymouth-theme-spinner) verified present under the same names.
  Payload unchanged from the Fedora 1.0-4 package.

* Sun Dec 06 2026 Alek Balaberda <bala.alek@gmail.com> - 1.0-4
- Fix the theme metadata: correct the .plymouth Description to
  describe the final layout (Access OS ring and logo, standard 30px
  progress bar at the bottom of the screen) and remove the
  duplicated mode sections, keeping the set with the shutdown and
  reboot progress bar and percent-complete text enabled.
- Refresh the spec Summary and %description wording to match the
  final layout.

* Mon Nov 30 2026 Alek Balaberda <bala.alek@gmail.com> - 1.0-3
- Progress bar moved to the bottom of the screen and the fat
  shutdown/reboot bar (48px) dropped back to the standard 30px
  bar, matching the boot screen's bar style.

* Mon Nov 30 2026 Alek Balaberda <bala.alek@gmail.com> - 1.0-2
- Shutdown layout: logo raised so the progress bar sits below it
  (watermark vertical alignment .33), verified in a VM test.

* Mon Nov 30 2026 Alek Balaberda <bala.alek@gmail.com> - 1.0-1
- Initial RPM packaging of the access-os-boot Plymouth theme.
