Name:           codex-cli
Version:        0.179.0
Release:        2
Summary:        OpenAI Codex CLI — a local coding agent from OpenAI

# Codex CLI is Apache-2.0 (upstream LICENSE in the npm tarballs).
License:        Apache-2.0
URL:            https://github.com/openai/codex

# Vendored upstream npm tarballs. The COPR builders have no network,
# so the packages are shipped as SRPM sources and installed offline
# in %%install. sha256 of each tarball, as downloaded from the npm
# registry and verified locally:
#   codex-0.179.0.tgz (@openai/codex, the Node launcher package)
#     5d4c949982396e7cdab06646913bd7b45349021d533658bc35adb5c0ab638363
#   codex-0.179.0-linux-x64.tgz (@openai/codex-linux-x64, native binary)
#     d30846a4ec4cf6176887936b204af7cf2125c06869958194856a4cc5d08e4810
Source0:        codex-0.179.0.tgz
Source1:        codex-0.179.0-linux-x64.tgz
Source2:        codex.sh
# OBS auto-detects <name>.rpmlintrc among the package sources
# and applies it to the post-build rpmlint run. It carries
# path-scoped filters for the error classes the unmodified
# upstream bundle triggers (missing-hash-section and friends);
# see the file itself for the per-class justification.
Source3:        codex-cli.rpmlintrc

ExclusiveArch:  x86_64
Requires:       nodejs

# The payload is a prebuilt upstream native binary plus the Node
# launcher under a private directory; there is nothing to debuginfo,
# and stripping upstream's binary is neither needed nor wanted.
%global debug_package %{nil}
%global __strip /bin/true

# The bundled voice-host libraries under the private directory must
# not leak into the package's auto-generated Provides/Requires (they
# are loaded privately by the bundled voice host, never linked by
# other packages). The only real requirements are the explicit ones
# above (nodejs for the launcher) plus the wrapper's shell.
%global __provides_exclude_from ^/usr/lib/codex-cli/.*$
%global __requires_exclude_from ^/usr/lib/codex-cli/.*$

%description
Codex CLI is a coding agent from OpenAI that runs locally on your
computer: it can read, change, and run code in a directory you choose,
working with your existing tools and sign-in.

This package bundles the upstream npm distribution of Codex CLI
0.179.0 for linux-x64 — the @openai/codex Node launcher plus the
@openai/codex-linux-x64 native binary package — into the private
directory /usr/lib/codex-cli, with /usr/bin/codex as the launcher.
No network is used at install time.

Sign in before use:

  codex login

This package is built for Access OS, based on openSUSE. It is not
provided or supported by the openSUSE project.

%prep
# Sources are prebuilt npm tarballs; nothing to unpack here.

%build
# Nothing to build.

%install
install -d %{buildroot}%{_prefix}/lib/codex-cli/node_modules/@openai/codex
install -d %{buildroot}%{_prefix}/lib/codex-cli/node_modules/@openai/codex-linux-x64
tar -xzf %{SOURCE0} -C %{buildroot}%{_prefix}/lib/codex-cli/node_modules/@openai/codex --strip-components=1
tar -xzf %{SOURCE1} -C %{buildroot}%{_prefix}/lib/codex-cli/node_modules/@openai/codex-linux-x64 --strip-components=1
# The Node entry point must stay executable.
chmod 0755 %{buildroot}%{_prefix}/lib/codex-cli/node_modules/@openai/codex/bin/codex.js
install -d %{buildroot}%{_bindir}
install -p -m 0755 %{SOURCE2} %{buildroot}%{_bindir}/codex

%files
%{_bindir}/codex
%{_prefix}/lib/codex-cli/

%changelog
* Tue Dec 22 2026 Alek Don Balaberda <alek@boo15mario.com> - 0.179.0-2
- Add codex-cli.rpmlintrc (Source3): the 0.179.0-1 OBS build
  produced the RPM and then aborted in the post-build rpmlint
  run -- badness 190052 against a threshold of 999, from 63
  errors that all concern the unmodified upstream bundle in
  the private /usr/lib/codex-cli tree: 19x missing-hash-section
  (badness 10000 each) on the voice host's bundled libraries,
  19x library-without-ldconfig-postin and 19x -postun for the
  same private libraries, 4x statically-linked-binary for
  upstream's musl binaries, 1x script-without-shebang for a
  JSON data file with an executable bit, and 1x
  env-script-interpreter for codex.js (never executed through
  its shebang; /usr/bin/codex invokes it via /usr/bin/node).
  The rpmlintrc filters exactly those classes, each scoped to
  the /usr/lib/codex-cli path; nothing else is filtered.

* Tue Dec 22 2026 Alek Don Balaberda <alek@boo15mario.com> - 0.179.0-1
- Adapt the Fedora/COPR spec for openSUSE Tumbleweed (OBS): drop
  %{?dist} from Release; "Fedora Remix" wording replaced with
  the "Based on openSUSE" form. Requires: nodejs carries over:
  verified 2026-12-22 that Tumbleweed's nodejs-default and
  nodejs26 packages Provide the bare nodejs name. Payload
  unchanged from the Fedora 0.179.0-1 package.

* Thu Dec 18 2026 Alek Don Balaberda <alek@boo15mario.com> - 0.179.0-1
- Initial package of Codex CLI 0.179.0 for the Access OS COPR.
  Bundled private-directory install under /usr/lib/codex-cli from
  the upstream npm tarballs (@openai/codex launcher +
  @openai/codex-linux-x64 native binary); tarball sha256 sums are
  recorded in the spec header.
