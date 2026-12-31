#
# spec file for package minder-kmp
#
# Copyright (c) 2026 James "Jim" Ed Randson <jimedrand@disroot.org>
#
# This file is licensed under GPL-2.0-only.
#

%if 0%{?suse_version} >= 1699
%ifarch x86_64 aarch64
%define kmp_longterm 1
%endif
%endif

Name:           minder-kmp
Version:        0
Release:        2
Summary:        Minder portable C++17 IPC kernel module (openSUSE KMP)
License:        GPL-2.0-only
Group:          System/Kernel
URL:            https://github.com/jimedranddotorg/minder
Source0:        minder-%{version}.tar.gz
Source1:        minder-kmp-preamble
Source2:        minder-kmp.rpmlintrc
Source3:        home-Boo15mario-AccessOS.crt
Source4:        70-minder.rules
Patch0:         minder-kmp-kernel-7.4-rename-const-idmap.patch
ExclusiveArch:  x86_64 aarch64
BuildRequires:  %{kernel_module_package_buildreqs}
BuildRequires:  gcc-c++
BuildRequires:  kmod
BuildRequires:  pesign-obs-integration
BuildRequires:  systemd-rpm-macros
BuildRequires:  udev
Requires:       udev
%if 0%{?kmp_longterm}
BuildRequires:  kernel-syms-longterm
%endif

%define _kmp_cert %(test -f %{_sourcedir}/_projectcert.crt && echo "-c %{_sourcedir}/_projectcert.crt" || echo "")
%kernel_module_package -n minder -p %{SOURCE1} -x debug -x trace %{_kmp_cert}

%description
Minder is an independent C++17 IPC kernel driver for Linux. It provides native
/dev/minder* devices and the minder filesystem alongside /dev/binder* symlinks,
a binder filesystem alias, and MODULE_ALIAS("binder_linux") for seamless
compatibility with Waydroid and Android tools.

This package builds openSUSE Kernel Module Packages (KMP) for installed kernel
flavours (such as kernel-default and kernel-longterm) with boot autoload and
udev rules granting the active local desktop user access. Inactive and
remote-only users do not receive device access. The rules retain the legacy
Binder symlinks used by Waydroid.

The base package also ships the home:Boo15mario OBS project Secure Boot
certificate (/etc/uefi/certs/home-Boo15mario-AccessOS.crt): the kernel
modules are signed with that project's key, and Secure Boot users enroll
the certificate once with mokutil so the modules are allowed to load.

%prep
%autosetup -p1 -n minder-%{version}
set -- *
mkdir -p source
mv "$@" source/ || true
mkdir -p obj

%build
for flavor in %{flavors_to_build}; do
    rm -rf "obj/$flavor"
    mkdir -p "obj/$flavor"
    cp -a source/VERSION source/Kbuild source/Makefile source/include source/core source/config "obj/$flavor/"
    mkdir -p "obj/$flavor/pal"
    cp -a source/pal/linux "obj/$flavor/pal/"
    %make_build V=1 -C %{kernel_source $flavor} %{?linux_make_arch} modules M="$PWD/obj/$flavor"
done

%install
export INSTALL_MOD_PATH=%{buildroot}
export INSTALL_MOD_DIR='%{?kernel_module_package_moddir}%{!?kernel_module_package_moddir:updates}'

for flavor in %{flavors_to_build}; do
    make V=1 -C %{kernel_source $flavor} modules_install M="$PWD/obj/$flavor"
done

export BRP_PESIGN_FILES='*.ko'

install -D -m 0644 source/config/minder.conf "%{buildroot}%{_modulesloaddir}/minder.conf"
install -D -m 0644 %{SOURCE4} "%{buildroot}%{_udevrulesdir}/70-minder.rules"
install -D -m 0644 %{SOURCE3} "%{buildroot}/etc/uefi/certs/home-Boo15mario-AccessOS.crt"

%check
# Factory udevadm currently fails at startup (sym_kmod_unref / SD_SHARED).
# Check this fixed ruleset and its installation without executing udevadm.
# This is not a general udev parser or a device-event/uaccess runtime test.
rules="%{buildroot}%{_udevrulesdir}/70-minder.rules"
test -f "$rules"
test ! -L "$rules"
test "$(stat -c '%%a' "$rules")" = 644
test ! -e "%{buildroot}%{_udevrulesdir}/99-minder.rules"
test ! -L "%{buildroot}%{_udevrulesdir}/99-minder.rules"
cmp %{SOURCE4} "$rules"
# Exact whitelist: only the approved misc-node matches and assignments pass.
# A malformed/extra rule, changed operator, mode, tag or alias fails this diff.
diff -u - "$rules" <<'MINDER_RULES_EOF'
# Minder static misc nodes: grant the active local desktop user access.
# Run before 73-seat-late.rules so its uaccess builtin applies the ACL.
# Keep Waydroid's legacy Binder paths; never grant access to arbitrary names.
SUBSYSTEM=="misc", KERNEL=="minder", OWNER="root", GROUP="root", MODE="0660", TAG+="uaccess", SYMLINK+="binder"
SUBSYSTEM=="misc", KERNEL=="hwminder", OWNER="root", GROUP="root", MODE="0660", TAG+="uaccess", SYMLINK+="hwbinder"
SUBSYSTEM=="misc", KERNEL=="vndminder", OWNER="root", GROUP="root", MODE="0660", TAG+="uaccess", SYMLINK+="vndbinder"

# Explicitly supported legacy names from the devices= module parameter.
SUBSYSTEM=="misc", KERNEL=="binder|hwbinder|vndbinder", OWNER="root", GROUP="root", MODE="0660", TAG+="uaccess"
MINDER_RULES_EOF

%post
%udev_rules_update

%postun
%udev_rules_update

%files
%license source/LICENSE
%doc source/README.md source/docs/AIDL.md
%dir %{_modulesloaddir}
%{_modulesloaddir}/minder.conf
%{_udevrulesdir}/70-minder.rules
%dir /etc/uefi
%dir /etc/uefi/certs
/etc/uefi/certs/home-Boo15mario-AccessOS.crt

%changelog
