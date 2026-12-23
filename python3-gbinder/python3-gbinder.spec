Name:           python3-gbinder
Version:        1.1.1
Release:        1
Summary:        Python bindings for libgbinder
License:        GPL-3.0-or-later
URL:            https://github.com/waydroid/gbinder-python
# Upstream's GitHub archive for the tag "upstream/1.1.1" (the
# project moved from erfanoabdi/gbinder-python to the waydroid
# org; the tarball's top directory is gbinder-python-upstream-1.1.1).
# sha256:
#   133399faae9245da33a2136a12ff5fa2820e56412a735b7506f15981f00ab56b
Source0:        gbinder-python-%{version}.tar.gz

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
# setup.py's --cython switch does that; it is consumed by setup.py
# itself before bdist_wheel runs.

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
%setup -q -n gbinder-python-upstream-%{version}

%build
python3.14 setup.py --cython bdist_wheel

%install
python3.14 -m pip install --root %{buildroot} --prefix %{_prefix} \
    --no-deps --no-index --no-build-isolation dist/*.whl

%files
%license LICENSE
%{_libdir}/python3*/site-packages/gbinder*.so
%{_libdir}/python3*/site-packages/gbinder_python-*.dist-info/

%changelog
* Tue Dec 22 2026 Boo15mario - 1.1.1-1
- Initial OBS packaging for Access OS (Waydroid dependency chain).
