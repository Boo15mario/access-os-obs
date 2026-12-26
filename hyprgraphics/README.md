# hyprgraphics — Access OS OBS source record

Version: 0.8.0
Target: home:Boo15mario:AccessOS / openSUSE_Tumbleweed / x86_64.
Source-of-record repository: Boo15mario/access-os-obs.

Seeded from openSUSE:Factory/hyprgraphics, revision 9,
immutable source identity 4b38aaab6c4b9c023c2d82ba88315cbe. This is an independent
copy, not a source link; rebuilding does not require the X11:Wayland repo.
All source file bytes were fetched at that identity and checked against
OBS file MD5 plus SHA256. Existing downstream licenses, history, patches,
and narrowly scoped inherited rpmlint configuration are preserved.

Access OS source revision: 3
Access OS source identity: cf2a035f4f3a4373c275c07131848d83
Source URL: https://api.opensuse.org/source/home:Boo15mario:AccessOS/hyprgraphics?rev=cf2a035f4f3a4373c275c07131848d83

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

3144c66c58f39986d055d64178b55fafe72c5b596d542a642a01c37595c2833f  _service
0dab4df11d419d8afd45306793c1b04c03d92e40fcc65f8b165203bbfd57328d  hyprgraphics-0.8.0.tar.xz
5e2e66f70980807b2c8334b5793d119c95382e03d1f944b0c3e6941fb8677470  hyprgraphics.changes
4b3d305831996ea48d2f9d75e01640217657f61919627308cf0e187a0be3b413  hyprgraphics.spec
