Name:           muse-cli
Version:        0.3.46
Release:        1
Summary:        Command-line client for your personal muse.ai AI agent

# muse-cli itself is MIT (upstream LICENSE). This package bundles its
# full Python dependency closure as upstream wheels under a private
# directory, so the bundled projects' licences apply too:
#   muse-cli 0.3.46        MIT
#   curl_cffi 0.18.0       MIT
#   noiseprotocol 0.3.1    MIT
#   cffi 2.1.1             MIT-0
#   protobuf 7.37.0        BSD-3-Clause
#   pycparser 3.13         BSD-3-Clause
#   cryptography 51.0.1    Apache-2.0 OR BSD-3-Clause
#   certifi 2026.11.20     MPL-2.0
License:        MIT AND MIT-0 AND BSD-3-Clause AND MPL-2.0 AND (Apache-2.0 OR BSD-3-Clause)
URL:            https://github.com/nikships/muse-cli

# Vendored upstream wheels (PyPI). The COPR builders have no network,
# so the full dependency closure is shipped as SRPM sources and
# installed offline in %%install. sha256 of each wheel, as published
# by PyPI and verified locally:
#   muse_cli-0.3.46-py3-none-any.whl
#     1afdbb890d5b35b6eb7d91314b8d1f13b4ada8a17a6adf396a7fd89049b7fcd0
#   curl_cffi-0.18.0-cp310-abi3-manylinux2014_x86_64.manylinux_2_17_x86_64.whl
#     bda5a6b4c6f78a877ae9642556f506f8d88cbf073c58eb8b471891a35406f236
#   noiseprotocol-0.3.1-py3-none-any.whl
#     2e1a603a38439636cf0ffd8b3e8b12cee27d368a28b41be7dbe568b2abb23111
#   protobuf-7.37.0-cp310-abi3-manylinux2014_x86_64.whl
#     b711b8fea9ed92527a2239b1fc22b6f70a05ef1d58ff602d4698e35f10b271c7
#   cryptography-51.0.1-cp311-abi3-manylinux2014_x86_64.manylinux_2_17_x86_64.whl
#     aed7bd2c5880af4e8dca50e56433c2f796a024fd6320f6eec904e228fccecae9
#   cffi-2.1.1-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl
#     b0431303acaea1089ad4b3e9ce4e6518193def1118d4073ca848635ee4ea2e96
#   pycparser-3.13-py3-none-any.whl
#     45f3f62c019d9db141bffdf06f487b8c9407ba655e03e2718ef4e7f9b53b71d0
#   certifi-2026.11.20-py3-none-any.whl
#     7422df25243767b9877031a2248cb14d09ddac9beee846f4cef3d5c9191d488f
Source0:        muse_cli-0.3.46-py3-none-any.whl
Source1:        curl_cffi-0.18.0-cp310-abi3-manylinux2014_x86_64.manylinux_2_17_x86_64.whl
Source2:        noiseprotocol-0.3.1-py3-none-any.whl
Source3:        protobuf-7.37.0-cp310-abi3-manylinux2014_x86_64.whl
Source4:        cryptography-51.0.1-cp311-abi3-manylinux2014_x86_64.manylinux_2_17_x86_64.whl
Source5:        cffi-2.1.1-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl
Source6:        pycparser-3.13-py3-none-any.whl
Source7:        certifi-2026.11.20-py3-none-any.whl
Source8:        muse-cli.sh

# The bundled wheels target Tumbleweed's primary Python (3.14):
# the cffi wheel is a cp314 wheel and the rest are abi3 or pure
# wheels. (The Fedora package targeted 3.15 with a cp315 cffi
# wheel; the cp314 wheel was already staged in the Fedora tree.)
BuildRequires:  python314-pip
Requires:       python(abi) = 3.14

# The payload is prebuilt upstream binaries plus Python sources under
# a private directory; there is nothing to debuginfo.
%global debug_package %{nil}

%description
muse-cli is a community-built command-line client for a personal
muse.ai AI agent: chat from the terminal, automate it with scripts,
and manage side chats, feed, goals, ideas, and sessions without
opening a browser. It is an unofficial client (by Nik, on GitHub as
nikships/muse-cli) and is not a Meta product.

This package bundles muse-cli 0.3.46 and its Python dependency
closure (curl-cffi, noiseprotocol, protobuf, cryptography, cffi,
pycparser, certifi) from the upstream PyPI wheels into the private
directory /usr/lib/muse-cli, with /usr/bin/muse-cli as the launcher.
The optional voice-call extra is not included. Without Bun installed,
muse-cli opens its plain line-by-line chat, which is the mode Access
OS targets (it works well with screen readers).

Log in once before use, e.g. with a Firefox profile that is signed in
at muse.ai:

  muse-cli auth export
  muse-cli status

This package is built for Access OS, based on openSUSE. It is not
provided or supported by the openSUSE project.

%prep
# Sources are prebuilt wheels; nothing to unpack.

%build
# Nothing to build.

%install
install -d %{buildroot}%{_prefix}/lib/muse-cli
python3.14 -m pip install --no-index --no-cache-dir --no-deps \
    --target %{buildroot}%{_prefix}/lib/muse-cli \
    %{SOURCE0} %{SOURCE1} %{SOURCE2} %{SOURCE3} \
    %{SOURCE4} %{SOURCE5} %{SOURCE6} %{SOURCE7}
# pip drops console-script shims for the wheels into <target>/bin;
# the package ships its own launcher instead.
rm -rf %{buildroot}%{_prefix}/lib/muse-cli/bin
install -d %{buildroot}%{_bindir}
install -p -m 0755 %{SOURCE8} %{buildroot}%{_bindir}/muse-cli

%files
%{_bindir}/muse-cli
%{_prefix}/lib/muse-cli/

%changelog
* Sat Jan 02 2027 Boo15mario <boo15mario@users.noreply.github.com> - 0.3.46-1
- Update muse-cli from 0.3.44 to 0.3.46; refresh wheel SHA256.
- Dependency requirements and build mechanics unchanged.

* Fri Jan 01 2027 Boo15mario <boo15mario@users.noreply.github.com> - 0.3.44-1
- Update muse-cli from 0.3.43 to 0.3.44.
- Update bundled pycparser from 3.12 to 3.13; refresh wheel SHA256.
- Dependency requirements and build mechanics unchanged.

* Fri Jan 01 2027 Boo15mario <boo15mario@users.noreply.github.com> - 0.3.43-1
- Update muse-cli from 0.3.41 to 0.3.43.
- Refresh upstream wheel SHA256; dependency requirements unchanged.

* Wed Dec 30 2026 Boo15mario <boo15mario@users.noreply.github.com> - 0.3.41-1
- Update muse-cli from 0.3.39 to 0.3.41.
- Refresh upstream wheel SHA256; dependency requirements unchanged.

* Tue Dec 29 2026 Boo15mario <boo15mario@users.noreply.github.com> - 0.3.39-2
- Update bundled curl-cffi from 0.17.1 to 0.18.0.
- Refresh wheel SHA256; dependency requirements are unchanged.

* Thu Dec 24 2026 Alek Don Balaberda <alek@boo15mario.com> - 0.3.39-1
- Update muse-cli to 0.3.39 from the upstream PyPI wheel.
- Refresh the wheel SHA256; dependency requirements are unchanged.

* Tue Dec 22 2026 Alek Don Balaberda <alek@boo15mario.com> - 0.3.33-1
- Adapt the Fedora/COPR spec for openSUSE Tumbleweed (OBS): drop
  %{?dist} from Release; retarget from Fedora's Python 3.15 to
  Tumbleweed's primary Python 3.14 (cffi wheel swapped from the
  cp315 build to the cp314 build already staged in the Fedora
  packaging tree; all other wheels are abi3 or pure and carry
  over); BuildRequires python314-pip; "Fedora Remix" wording
  replaced with the "Based on openSUSE" form.

* Mon Dec 14 2026 Alek Don Balaberda <alek@boo15mario.com> - 0.3.33-1
- Initial package of muse-cli 0.3.33 for the Access OS COPR.
  Bundled private-directory install under /usr/lib/muse-cli from the
  upstream PyPI wheels (dependency closure: curl-cffi 0.17.1,
  noiseprotocol 0.3.1, protobuf 7.37.0, cryptography 51.0.1,
  cffi 2.1.1 (cp314), pycparser 3.12, certifi 2026.11.20); wheel
  sha256 sums are recorded in the spec header. Voice extra excluded.
