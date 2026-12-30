# LNVDA native openSUSE snapshot packaging

Upstream: https://github.com/getlinda/linda
Commit: ca81ee54b4737e2980b9e3a72fbac009a71bd1a2
Commit date: 2026-12-29T06:20:10Z
Version: 2026.3.1+git20261229062010.ca81ee54b4
OBS: home:Boo15mario:AccessOS / lnvda / openSUSE_Tumbleweed / x86_64

Executable remains /usr/bin/linda; keyboard service remains linda-keyd.
This follows upstream's native Meson/system-library packaging, not a Nix
runtime closure. The engine/keyd are now C++, so the old main Cargo vendor
source and Rust/clang BuildRequires are removed. The unchanged MathCATForC
companion still builds Rust offline from its own vendor archive.

linda-python remains 4.3.2 and mathcat-for-c remains 0.7.2: upstream's
uv.lock, ConfigObj pin and MathCAT sources did not change. No companion
updates, WebKit feature disabling, unrelated OBS changes or upstream posts.

Sources

- lnvda-ca81ee54b4.tar.gz: git archive with fixed prefix, gzip -n.
  SHA256 a20161d9a1fb34028b514e26adc1d6c01cdf333efa18a18fda569d972dd7cb9f
- user-docs.tar.zst: all 93 documentation outputs, upstream tools/build-artifacts,
  normalized tar ordering/ownership/mtime.
  SHA256 a0e317af427c65c288399dc6114512a0107c0f626aa4a9960972644696b86804

Reproduce using a clean checkout at the full commit above and a Python venv
containing upstream's locked documentation dependencies plus nh3:

    bash prepare-snapshot.sh /path/to/clean/upstream /path/to/docs-venv/bin/python

Keep the venv interpreter symlink intact: resolving it to the underlying
system Python bypasses its installed modules.

Build/publication evidence is recorded in BUILD-STATUS.md. A successful
native build is not a claim that the OBS scheduler built or published it.
