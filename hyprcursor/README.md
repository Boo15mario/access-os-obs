# hyprcursor — Access OS OBS source record

Version: 0.1.13
Target: home:Boo15mario:AccessOS / openSUSE_Tumbleweed / x86_64.
Source-of-record repository: Boo15mario/access-os-obs.

Seeded from openSUSE:Factory/hyprcursor, revision 7,
immutable source identity e42646539900c5daccdffccdb96506b3. This is an independent
copy, not a source link; rebuilding does not require the X11:Wayland repo.
All source file bytes were fetched at that identity and checked against
OBS file MD5 plus SHA256. Existing downstream licenses, history, patches,
and narrowly scoped inherited rpmlint configuration are preserved.

Access OS source revision: 3
Access OS source identity: 25f2ca25acdacc19353d7fa9efbe0b31
Source URL: https://api.opensuse.org/source/home:Boo15mario:AccessOS/hyprcursor?rev=25f2ca25acdacc19353d7fa9efbe0b31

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

a283b48dda1590a5d1ff88709bba9e8854c226b58de37228347f878c88196cbc  _service
5abfbc36ee523e352f7b6bbe045f7c0ed04d2cf6409ed8b4d0d63d391e1671be  hyprcursor-0.1.13.tar.xz
fe4f60d0058715154c65cfeb3af7d240b22a4b38da12d65ae487a3d005b5c3d4  hyprcursor-fstream.patch
54c232c98cd62a2970cff61d4b370aa186ae89b40e9ed6dea4835210079a0563  hyprcursor.changes
fe433eaeba9618189b485a0206b6eb0f15e8cf08bd8c3cb625079598183b3eda  hyprcursor.spec
