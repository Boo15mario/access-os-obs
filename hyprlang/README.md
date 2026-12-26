# hyprlang — Access OS OBS source record

Version: 0.6.7
Target: home:Boo15mario:AccessOS / openSUSE_Tumbleweed / x86_64.
Source-of-record repository: Boo15mario/access-os-obs.

Seeded from openSUSE:Factory/hyprlang, revision 8,
immutable source identity a0c0ee9f05bf67f91c761d1232428ba0. This is an independent
copy, not a source link; rebuilding does not require the X11:Wayland repo.
All source file bytes were fetched at that identity and checked against
OBS file MD5 plus SHA256. Existing downstream licenses, history, patches,
and narrowly scoped inherited rpmlint configuration are preserved.

Access OS source revision: 3
Access OS source identity: 7a414e313cf7ddc302ebe1a0f2d7bff8
Source URL: https://api.opensuse.org/source/home:Boo15mario:AccessOS/hyprlang?rev=7a414e313cf7ddc302ebe1a0f2d7bff8

Archives are deliberately not committed to git, following codex-cli's
large-source convention. Retrieve exact archive bytes from the revision
above, not by rerunning a source service. Manual SCM service revisions
are pinned to this release tag. SOURCE-RECORD.json records both original
and current input checksums. Every nonarchive build input is in this directory.

## Access OS changes

- Add this project-specific provenance/changelog entry.
- Pin inherited manual SCM service revisions to the packaged release.
- Hyprland only: correct the obsolete wlroots description; compositor uses Aquamarine.
- No host installation, display-manager changes, or image/config switch here.
- Build/publication is tracked in /home/hermes/sarah-hyprland-report.md on hermes-boo
  (host-local file); consult HYPRLAND-STACK.md for scope.

## Current build input SHA256

e8d54af895ec04fe99553c68d1255dceddb43723ada4a134acdd46bfe1dbf924  hyprlang-0.6.7.tar.gz
b9a95818aad27696e327d2c1616714a78cb9f37a190a3092a3bbe343d110113d  hyprlang.changes
50cb9cff4cd40618b64c25cfee4d3fdbe1b41d5d9ca85d6f100e65de06c55bc3  hyprlang.spec
