# hyprutils — Access OS OBS source record

Version: 0.14.5
Target: home:Boo15mario:AccessOS / openSUSE_Tumbleweed / x86_64.
Source-of-record repository: Boo15mario/access-os-obs.

Seeded from openSUSE:Factory/hyprutils, revision 18,
immutable source identity 7081e3d488a6cf3f376b40f10a43de0e. This is an independent
copy, not a source link; rebuilding does not require the X11:Wayland repo.
All source file bytes were fetched at that identity and checked against
OBS file MD5 plus SHA256. Existing downstream licenses, history, patches,
and narrowly scoped inherited rpmlint configuration are preserved.

Access OS source revision: 3
Access OS source identity: d074ef81042b2b339bdf588a31b3d17c
Source URL: https://api.opensuse.org/source/home:Boo15mario:AccessOS/hyprutils?rev=d074ef81042b2b339bdf588a31b3d17c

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

944278f0d0628ee40ec45644a036591ced48861f45151684d7144847adf3d1db  _service
5716fc27a459951dadc6a64e8dfa4cd64db40e97d2cc186ce7951cf43dd6fe29  hyprutils-0.14.5.tar.xz
7e78f5b7159a3d556327d5f15a15a15cfd81f32b249adc8dec23365279d75475  hyprutils.changes
0a32d98d2380e08756292c2620bfdbbca71440fec3bf25c942db28d1da22ad8d  hyprutils.obsinfo
0d22d75c54e1433ed2f7af08b53413d45dfefc6e2f6ada701bb4ce3f08d8ec0e  hyprutils.spec
