Name:           codex-cli
Version:        0.180.0
Release:        2
Summary:        OpenAI Codex CLI — a local coding agent from OpenAI

# Codex CLI is Apache-2.0 (upstream LICENSE in the npm tarballs).
License:        Apache-2.0
URL:            https://github.com/openai/codex

# Vendored upstream npm tarballs. The COPR builders have no network,
# so the packages are shipped as SRPM sources and installed offline
# in %%install. sha256 of each tarball, as downloaded from the npm
# registry and verified locally:
#   codex-0.180.0.tgz (@openai/codex, the Node launcher package)
#     e901cbeba1224d545f653b84c7e15c105f0d20e249834c0ab6e525b0cbac6524
#   codex-0.180.0-linux-x64.tgz (@openai/codex-linux-x64, native binary)
#     237ce4730665925c4d49d870daf3a26605a24fdc60987abc939c47085ab44571
Source0:        codex-0.180.0.tgz
Source1:        codex-0.180.0-linux-x64.tgz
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
0.180.0 for linux-x64 — the @openai/codex Node launcher plus the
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
