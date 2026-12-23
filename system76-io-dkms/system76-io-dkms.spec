Name:           system76-io-dkms
Version:        1.0.4
Release:        1
Summary:        System76 I/O board kernel modules (DKMS)
License:        GPL-2.0-or-later
URL:            https://github.com/pop-os/system76-io-dkms
# Upstream's GitHub release archive for 1.0.4. sha256:
#   6e1de407d9c4ab8f5ad1eb7a23012ea7f2e6231624947425909ca661d3fc84c3
Source0:        %{name}-%{version}.tar.gz

%define modname system76-io

BuildArch:      noarch
Requires:       dkms
Recommends:     kernel-default-devel

%description
DKMS source for the system76-io and system76-thelio-io kernel
modules, which control the System76 I/O board used in Thelio
desktops: hwmon interfaces for fan control, and suspend
notification to the board. Fan-speed decisions are made by
system76-power.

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
# Upstream's usr/share/initramfs-tools payload is Debian-specific
# (dracut does not consume it) and is deliberately not installed.

%post
dkms add -m %{modname} -v %{version} --rpm_safe_upgrade >/dev/null 2>&1 || :
dkms build -m %{modname} -v %{version} >/dev/null 2>&1 || :
dkms install -m %{modname} -v %{version} --force >/dev/null 2>&1 || :

%preun
dkms remove -m %{modname} -v %{version} --all --rpm_safe_upgrade >/dev/null 2>&1 || :

%files
%license LICENSE.md
%{_prefix}/src/%{modname}-%{version}/

%changelog
* Tue Dec 22 2026 Boo15mario - 1.0.4-1
- Initial OBS packaging for Access OS (System76 set), following
  upstream's DKMS packaging.
