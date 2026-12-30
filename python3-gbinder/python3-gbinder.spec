Name:           python3-gbinder
Version:        1.3.1
Release:        0
Summary:        Python bindings for libgbinder
License:        GPL-3.0-or-later
URL:            https://github.com/waydroid/gbinder-python
# Pinned upstream 1.3.1 tag commit:
%global upstream_commit 86b8feba4cacd0952b010d1c3af6a29a0c146ced
# https://codeload.github.com/waydroid/gbinder-python/tar.gz/86b8feba4cacd0952b010d1c3af6a29a0c146ced
# sha256: 9fb823fc7fd1af728cd4553c6a0c9fa91c347a7b6cdd42c6cf0a4f3bf04a107b
Source0:        gbinder-python-%{version}.tar.gz
# The nine Cython callbacks already declare noexcept upstream in 1.3.1.

# Top of the Waydroid dependency chain packaged for Access OS:
# libglibutil -> libgbinder -> python3-gbinder -> waydroid.
# None of the chain is shipped by openSUSE Tumbleweed.
#
# Like piper-tts, this spec targets Tumbleweed's primary Python
# flavour (3.14) directly instead of the singlespec macros: the
# Access OS image wants the module importable by the system
# python3, and a plain spec keeps the flavour bump a one-line
# edit. The package keeps upstream's Debian name, python3-gbinder,
# which is also the name waydroid's own dependency list uses.
#
# The archive ships only gbinder.pyx (no pregenerated C), so the
# extension is cythonised at build time with the system Cython —
# setup.py 1.3.1 cythonises unconditionally (no --cython option).

BuildRequires:  python314-devel
BuildRequires:  python314-setuptools
BuildRequires:  python314-wheel
BuildRequires:  python314-pip
BuildRequires:  python314-Cython
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(libgbinder)
BuildRequires:  pkgconfig(libglibutil)
BuildRequires:  pkgconfig(glib-2.0)

Requires:       python(abi) = 3.14
Requires:       libgbinder1 >= 1.1.29

%description
Cython extension module allowing Python code to call libgbinder,
the Android binder client library. Required by Waydroid to talk
to the Android container's binder devices.

%prep
%setup -q -n gbinder-python-%{upstream_commit}

%build
python3.14 setup.py bdist_wheel

%install
python3.14 -m pip install --root %{buildroot} --prefix %{_prefix} \
    --no-deps --no-index --no-build-isolation dist/*.whl

%check
PYTHONPATH=%{buildroot}%{_libdir}/python3.14/site-packages python3.14 -c 'import gbinder; assert hasattr(gbinder, "ServiceManager")'

%files
%license LICENSE
%{_libdir}/python3*/site-packages/gbinder*.so
%{_libdir}/python3*/site-packages/gbinder_python-*.dist-info/

%changelog
