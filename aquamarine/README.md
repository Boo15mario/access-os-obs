# aquamarine — Access OS OBS source record

Version: 0.16.0
Target: home:Boo15mario:AccessOS / openSUSE_Tumbleweed / x86_64.
Source-of-record repository: Boo15mario/access-os-obs.

Seeded from openSUSE:Factory/aquamarine, revision 14,
immutable source identity 4d9f5da8f94c14660995f5e081882f17. This is an independent
copy, not a source link; rebuilding does not require the X11:Wayland repo.
All source file bytes were fetched at that identity and checked against
OBS file MD5 plus SHA256. Existing downstream licenses, history, patches,
and narrowly scoped inherited rpmlint configuration are preserved.

Access OS source revision: 3
Access OS source identity: f3b8b4fc173c2fd8d89e9239ce2c471a
Source URL: https://api.opensuse.org/source/home:Boo15mario:AccessOS/aquamarine?rev=f3b8b4fc173c2fd8d89e9239ce2c471a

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

ab43dc351dc619c60dc9c2685de77e9307a55cbad11c8c7309300c8cf11f81f4  _service
a490c9c8207e84b89f2fd76a5aee84749d837824adcd319109b5c57b228e20a7  aquamarine-0.16.0.tar.xz
45c7084fe06bc6046f986f89dbc24f3b689aa746430804777fcbf7760e1e1c5f  aquamarine.changes
2b3187bf93aacba0ea4e759bfc7d4c36ff2da087ea2f313d2390f0ff408a46ba  aquamarine.obsinfo
2136e593f502e1a842c38dc638c7cfb881930fd70582dd1d75dbf7ca0b9eb9ad  aquamarine.spec
