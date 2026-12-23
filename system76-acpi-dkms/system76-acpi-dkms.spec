Name:           system76-acpi-dkms
Version:        1.0.2
Release:        2
Summary:        System76 ACPI kernel module (DKMS)
License:        GPL-2.0-or-later
URL:            https://github.com/pop-os/system76-acpi-dkms
# Upstream's GitHub release archive for 1.0.2. sha256:
#   b6154e77aec8b171dfe2f1248a96f60370ba803c762833e644f41049ec3f5d33
Source0:        %{name}-%{version}.tar.gz

%define modname system76_acpi

BuildArch:      noarch
Requires:       dkms
Recommends:     kernel-default-devel

%description
DKMS source for the system76_acpi kernel driver, which provides
hotkey and fan support on System76 Open Firmware systems whose
in-kernel driver is missing or older. The module has been in the
upstream kernel since 5.16; this package is for systems where the
running kernel does not provide it.

Packaged for Access OS as part of the System76 set. On openSUSE
the alternative packaging form would be a KMP; the DKMS form is
kept here to stay faithful to upstream's own packaging (upstream
ships the dkms.conf template this package installs) — see the
package README in Boo15mario/access-os-obs.

%prep
%setup -q

%build
# DKMS source package; nothing to build.

%install
install -d %{buildroot}%{_prefix}/src/%{modname}-%{version}
install -m 0644 Makefile *.c \
    %{buildroot}%{_prefix}/src/%{modname}-%{version}/
# dkms.conf from upstream's template (debian/*.dkms), with the
# module version substituted the way dh_dkms -V does upstream.
sed 's/#MODULE_VERSION#/%{version}/' debian/%{name}.dkms \
    > %{buildroot}%{_prefix}/src/%{modname}-%{version}/dkms.conf
chmod 0644 %{buildroot}%{_prefix}/src/%{modname}-%{version}/dkms.conf
# hwdb for the ACPI device (upstream ships it under lib/udev).
install -D -m 0644 lib/udev/hwdb.d/99-system76-acpi-dkms.hwdb \
    %{buildroot}%{_prefix}/lib/udev/hwdb.d/99-system76-acpi-dkms.hwdb
# Upstream's usr/share/initramfs-tools payload is Debian-specific
# (dracut does not consume it) and is deliberately not installed.

%post
dkms add -m %{modname} -v %{version} --rpm_safe_upgrade >/dev/null 2>&1 || :
dkms build -m %{modname} -v %{version} >/dev/null 2>&1 || :
dkms install -m %{modname} -v %{version} --force >/dev/null 2>&1 || :
systemd-hwdb update >/dev/null 2>&1 || :

%preun
dkms remove -m %{modname} -v %{version} --all --rpm_safe_upgrade >/dev/null 2>&1 || :

%files
%license LICENSE
%{_prefix}/src/%{modname}-%{version}/
%dir %{_prefix}/lib/udev/hwdb.d
%{_prefix}/lib/udev/hwdb.d/99-system76-acpi-dkms.hwdb

%changelog
* Tue Dec 22 2026 Boo15mario - 1.0.2-2
- Own /usr/lib/udev/hwdb.d (%dir); the OBS filelist check failed
  the first build with "directories not owned by a package" for
  exactly that directory (the RPM itself built fine).

* Tue Dec 22 2026 Boo15mario - 1.0.2-1
- Initial OBS packaging for Access OS (System76 set), following
  upstream's DKMS packaging.
