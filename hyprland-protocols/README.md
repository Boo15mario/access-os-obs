# hyprland-protocols — Access OS OBS source record

Version: 0.8.0
Target: home:Boo15mario:AccessOS / openSUSE_Tumbleweed / x86_64.
Source-of-record repository: Boo15mario/access-os-obs.

Seeded from openSUSE:Factory/hyprland-protocols, revision 7,
immutable source identity 9f4cce7735e22a283340306aed8d32e2. This is an independent
copy, not a source link; rebuilding does not require the X11:Wayland repo.
All source file bytes were fetched at that identity and checked against
OBS file MD5 plus SHA256. Existing downstream licenses, history, patches,
and narrowly scoped inherited rpmlint configuration are preserved.

Access OS source revision: 3
Access OS source identity: 13894035f46b97f920a0d5af448161d7
Source URL: https://api.opensuse.org/source/home:Boo15mario:AccessOS/hyprland-protocols?rev=13894035f46b97f920a0d5af448161d7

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

e41ab206d89259fdf2059fdc523c39133e23ed9efa8b0ef0de9aeed61be96e72  hyprland-protocols-0.8.0.tar.gz
0a85307399745cec70e1a2faca2485ff1d330878ee1eb0c9930f873b76aac364  hyprland-protocols.changes
7bcc22199d94dae18f27601301b5ba0a4eb08149d029a742d34092b737117505  hyprland-protocols.spec
