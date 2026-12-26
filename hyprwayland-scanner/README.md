# hyprwayland-scanner — Access OS OBS source record

Version: 0.4.6
Target: home:Boo15mario:AccessOS / openSUSE_Tumbleweed / x86_64.
Source-of-record repository: Boo15mario/access-os-obs.

Seeded from openSUSE:Factory/hyprwayland-scanner, revision 8,
immutable source identity ce624fcf4969571a69dd6f8367323676. This is an independent
copy, not a source link; rebuilding does not require the X11:Wayland repo.
All source file bytes were fetched at that identity and checked against
OBS file MD5 plus SHA256. Existing downstream licenses, history, patches,
and narrowly scoped inherited rpmlint configuration are preserved.

Access OS source revision: 3
Access OS source identity: b10fe61bcce6ec2c430bc4da4f0badf0
Source URL: https://api.opensuse.org/source/home:Boo15mario:AccessOS/hyprwayland-scanner?rev=b10fe61bcce6ec2c430bc4da4f0badf0

The small native .obscpio source archive is included in git byte-for-byte.
Factory's buildtime tar/recompress services create Source0 (.tar.xz) from
that pinned archive; they do not fetch upstream. Retrieve the same archive
from the exact OBS revision above if needed, not by rerunning SCM. The manual
SCM service is pinned to this release tag. SOURCE-RECORD.json records both
original and current input checksums.

## Access OS changes

- Add this project-specific provenance/changelog entry.
- Pin inherited manual SCM service revisions to the packaged release.
- Hyprland only: correct the obsolete wlroots description; compositor uses Aquamarine.
- No host installation, display-manager changes, or image/config switch here.
- Build/publication is tracked in /home/hermes/sarah-hyprland-report.md on hermes-boo
  (host-local file); consult HYPRLAND-STACK.md for scope.

## Current build input SHA256

277212d6a68fda22d13a877677a9845af817e218b0393ad350b72af452ee8154  _service
a7fcf5e2a872c450fb0c6d2d8207e575b7c5c06c3fed462ed22c2dc75df7e3bc  hyprwayland-scanner-0.4.6.obscpio
7ab7c8f00e3de6a7b8e1ecd663981602f4f7a974eb8cf45a14f51038e4cf0c17  hyprwayland-scanner.changes
4bce78b729d882a49473fd068866eabb6f0f9d2b16c50090568db20645e219af  hyprwayland-scanner.obsinfo
879d781797c9421ad868a48227470bb7ce6766a737645b3cb3dd8715dda2e061  hyprwayland-scanner.rpmlintrc
1838b1623ad71d93768a302b90e16597f38d85256641c0c19f9f8367cfa286da  hyprwayland-scanner.spec
