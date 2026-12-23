Name:           libgbinder
Version:        1.1.57
Release:        1
Summary:        Binder client library
License:        BSD-3-Clause
URL:            https://github.com/mer-hybris/libgbinder
# Upstream's GitHub release archive for 1.1.57. sha256:
#   930c03e6959bc9cfa7ddfa7351f5447a58410f9f1b2c4204b0575116b571f536
Source0:        %{name}-%{version}.tar.gz

# Adapted from upstream's own rpm/libgbinder.spec (which already
# carries the openSUSE libname workaround); changes are the .tar.gz
# source name (GitHub archives), the Release and this changelog.

%define glib_version 2.32
%define libglibutil_version 1.0.83

BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(glib-2.0) >= %{glib_version}
BuildRequires:  pkgconfig(libglibutil) >= %{libglibutil_version}
BuildRequires:  pkgconfig(rpm)
BuildRequires:  bison
BuildRequires:  flex

%define so_ver %(echo %{version} | cut -d. -f1)
%define libname %{name}%{so_ver}

%description
C interfaces for Android binder. libgbinder is the middle layer of
the Waydroid dependency chain (libglibutil -> libgbinder ->
python3-gbinder -> waydroid); it is not shipped by openSUSE
Tumbleweed.

%package -n %{libname}
Summary:        Runtime library for %{name}
Provides:       %{name} = %{version}
Requires:       libglibutil >= %{libglibutil_version}

%description -n %{libname}
C interfaces for Android binder.

%package devel
Summary:        Development library for %{name}
Requires:       %{libname} = %{version}
Requires:       pkgconfig(glib-2.0) >= %{glib_version}
Requires:       pkgconfig(libglibutil) >= %{libglibutil_version}

%description devel
This package contains the development library for %{name}.

%package tools
Summary:        Binder tools
Requires:       %{libname} >= %{version}

%description tools
Binder command line utilities (binder-bridge, binder-list,
binder-ping, binder-call).

%prep
%setup -q

%build
%make_build LIBDIR=%{_libdir} KEEP_SYMBOLS=1 release pkgconfig
%make_build -C tools KEEP_SYMBOLS=1 release

%install
make LIBDIR=%{_libdir} DESTDIR=%{buildroot} install-dev
make -C tools DESTDIR=%{buildroot} install

%check
make -C unit test

%post -n %{libname} -p /sbin/ldconfig
%postun -n %{libname} -p /sbin/ldconfig

%files -n %{libname}
%license LICENSE
%{_libdir}/%{name}.so.*

%files devel
%dir %{_includedir}/gbinder
%{_libdir}/pkgconfig/*.pc
%{_libdir}/%{name}.so
%{_includedir}/gbinder/*.h

%files tools
%{_bindir}/binder-bridge
%{_bindir}/binder-list
%{_bindir}/binder-ping
%{_bindir}/binder-call

%changelog
* Tue Dec 22 2026 Boo15mario - 1.1.57-1
- Initial OBS packaging for Access OS (Waydroid dependency chain),
  adapted from upstream's rpm spec.
