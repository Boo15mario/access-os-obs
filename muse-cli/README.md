# muse-cli — OBS packaging for Access OS

Packaging record for the `muse-cli` RPM in the OBS project
[home:Boo15mario:AccessOS](https://build.opensuse.org/package/show/home:Boo15mario:AccessOS/muse-cli),
built for `openSUSE_Tumbleweed` (x86_64 — the vendored wheels are
x86_64 builds).

- Package: **muse-cli 0.3.33-1**, MIT AND MIT-0 AND BSD-3-Clause
  AND MPL-2.0 AND (Apache-2.0 OR BSD-3-Clause) — muse-cli itself is
  MIT; the bundled dependency closure carries its own licences
  (itemised in the spec header).
- OBS build: **not yet submitted** — staged 2026-12-22, upload-ready.
  No authenticated OBS route was available to the staging session
  (osc has no credentials configured; the Dec 21 branding upload
  went through Alek's signed-in web UI). Upload via the signed-in
  browser or an authenticated `osc commit` of this directory.
- What it is: the community muse-cli client (nikships/muse-cli)
  with its full Python dependency closure vendored as upstream
  PyPI wheels into the private directory /usr/lib/muse-cli, with
  /usr/bin/muse-cli as the launcher. OBS builders have no network,
  so the wheels ship as package sources, exactly as on COPR.

## Adaptation from the Fedora/COPR spec (0.3.33-1)

- `Release: 1%{?dist}` → `1`; "Fedora Remix" wording replaced with
  the "Based on openSUSE" form.
- **Python retarget 3.15 → 3.14** (Tumbleweed's primary Python):
  the cffi wheel is swapped from the cp315 build to the cp314
  build (b0431303… below) that the Fedora packaging tree already
  had staged; every other wheel is abi3 or pure Python and carries
  over unchanged. `Requires: python(abi) = 3.14`,
  BuildRequires python314-pip, and %install calls python3.14
  explicitly. When Tumbleweed's primary Python moves, swap the
  cffi wheel for the matching cp3XX build and bump these three
  places — that is this package's standing cadence.
- The spec parses clean (`rpmspec -P`). A local build was not
  possible on the staging VM (it has no Python 3.14), so the first
  OBS build is the first full build of this exact spec; the
  identical %install ran on COPR for the Fedora build.

## Sources

The spec and the launcher script live in this folder. The eight
wheels are not committed to git (the access-copr convention: large
binaries are recorded by sha256); at upload time, copy them from
`~/workspace/muse-cli-packaging/vendor/` on the build workstation
— except the cffi wheel, which comes from
`~/workspace/muse-cli-packaging/vendor-unused-cp314/` — and verify
the sha256 values below (they match PyPI's published digests)
before committing the package to OBS.

| Source | sha256 |
|---|---|
| muse-cli.spec | b81d349cc738bca77dc76c9478631e13eb40f61f87012474fc2d0c93f980eaa1 |
| muse-cli.sh | 63413e5462fc4d68ff5a27e52607ff5be9752c9ca75c11a7c4bd2f92bc005ee8 |
| muse_cli-0.3.33-py3-none-any.whl | 15496dfad190a4f799f221f0a0a42f674c8f83de34d40e9576e58290f83cc50f |
| curl_cffi-0.17.1-cp310-abi3-manylinux2014_x86_64.manylinux_2_17_x86_64.whl | 1772943383feef3e9d3234c0f7955a7a03de8ccf4b9d765a61d03fa3918bd232 |
| noiseprotocol-0.3.1-py3-none-any.whl | 2e1a603a38439636cf0ffd8b3e8b12cee27d368a28b41be7dbe568b2abb23111 |
| protobuf-7.37.0-cp310-abi3-manylinux2014_x86_64.whl | b711b8fea9ed92527a2239b1fc22b6f70a05ef1d58ff602d4698e35f10b271c7 |
| cryptography-51.0.1-cp311-abi3-manylinux2014_x86_64.manylinux_2_17_x86_64.whl | aed7bd2c5880af4e8dca50e56433c2f796a024fd6320f6eec904e228fccecae9 |
| cffi-2.1.1-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl | b0431303acaea1089ad4b3e9ce4e6518193def1118d4073ca848635ee4ea2e96 |
| pycparser-3.12-py3-none-any.whl | a076f3f489b39b43ed13563a1dafe42447445bec2e294154ec5c57fcdda4c85e |
| certifi-2026.11.20-py3-none-any.whl | 7422df25243767b9877031a2248cb14d09ddac9beee846f4cef3d5c9191d488f |
