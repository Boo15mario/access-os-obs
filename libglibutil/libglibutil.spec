Name:           libglibutil
Version:        1.0.83
Release:        1
Summary:        Library of glib utilities
License:        BSD-3-Clause
URL:            https://github.com/sailfishos/libglibutil
# Upstream's GitHub release archive for 1.0.83. sha256:
#   c9f8fda41c7b5eacd30d261b90e2993e4e0179b473444cc647d0730d2d2fa723
Source0:        %{name}-%{version}.tar.gz

# Adapted from upstream's own rpm/libglibutil.spec (which already
# carries the openSUSE libname workaround); changes are the .tar.gz
# source name (GitHub archives), the Release and this changelog.

%define glib_version 2.32

BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(glib-2.0) >= %{glib_version}
BuildRequires:  pkgconfig(rpm)

%define so_ver %(echo %{version} | cut -d. -f1)
%define libname %{name}%{so_ver}

%description
Provides glib utility functions and macros. This is the support
library for libgbinder (Android binder client library) and is
packaged for Access OS as part of the Waydroid dependency chain;
it is not shipped by openSUSE Tumbleweed.

%package -n %{libname}
Summary:        Runtime library for %{name}
Provides:       %{name} = %{version}

%description -n %{libname}
Provides glib utility functions and macros.

%package devel
Summary:        Development library for %{name}
Requires:       %{libname} = %{version}
Requires:       pkgconfig(glib-2.0) >= %{glib_version}

%description devel
This package contains the development library for %{name}.

%prep
%setup -q

%build
%make_build LIBDIR=%{_libdir} KEEP_SYMBOLS=1 release pkgconfig

%install
make LIBDIR=%{_libdir} DESTDIR=%{buildroot} install-dev

%check
make -C test test

%post -n %{libname} -p /sbin/ldconfig
%postun -n %{libname} -p /sbin/ldconfig

%files -n %{libname}
%license LICENSE
%{_libdir}/%{name}.so.*

%files devel
%dir %{_includedir}/gutil
%{_libdir}/pkgconfig/*.pc
%{_libdir}/%{name}.so
%{_includedir}/gutil/*.h

%changelog
* Tue Dec 22 2026 Boo15mario - 1.0.83-1
- Initial OBS packaging for Access OS (Waydroid dependency chain),
  adapted from upstream's rpm spec.
