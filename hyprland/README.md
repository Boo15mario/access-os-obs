# hyprland — Access OS OBS source record

Version: 0.57.2
Target: home:Boo15mario:AccessOS / openSUSE_Tumbleweed / x86_64.
Source-of-record repository: Boo15mario/access-os-obs.

Seeded from openSUSE:Factory/hyprland, revision 57,
immutable source identity 478e27d02eb5375f4c914847435f15b5. This is an independent
copy, not a source link; rebuilding does not require the X11:Wayland repo.
All source file bytes were fetched at that identity and checked against
OBS file MD5 plus SHA256. Existing downstream licenses, history, patches,
and narrowly scoped inherited rpmlint configuration are preserved.

Access OS source revision: 3
Access OS source identity: af29f4399d4825b8c77e9416a4746b42
Source URL: https://api.opensuse.org/source/home:Boo15mario:AccessOS/hyprland?rev=af29f4399d4825b8c77e9416a4746b42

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

a9892371b42a56f836c516dfff053c82119d2643c623fd9e9c3e6a061a5e2e64  Splashes.hpp.opensuse
2a97f765e3fbfcc176e51f673aba37d9f5e6e018aefc36fa316c4de890e05ad6  _service
de1e7acdac4adaa16c59d8f92932d7f73051ddb221fdaa62c6376eaf179634d8  disable-donation-nag-popup.patch
afba9a7d6c3d48a92ebc573f5973769ab42498bb5122aa365d3a98838b11d1b9  hyprland-0.57.2.tar.xz
e28ac5b60485e79b03cb3a3262aa99819c5b41c23baab944f2ae85bb139bdbff  hyprland.changes
16912073f4f07d39b1797eab5a336efdd7463ff56da4f81099f030a922972a0e  hyprland.rpmlintrc
b0854a8f19d6e3c349c23dec687ba90c81195e5f29ee26704986568412a85104  hyprland.spec
d603a1ba6a89f3070df85ccc5f4dcb421a9c8bf2c73855728e897eaeec2ba3bb  revert-modernize-truthy.patch
dbac1ab35af3a02dd8c7cc71e30581ea91ca24b17f47b77607934ec41242a08a  start_hyprland_no_nixgl.patch
