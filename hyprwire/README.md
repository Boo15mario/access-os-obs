# hyprwire — Access OS OBS source record

Version: 0.3.1
Target: home:Boo15mario:AccessOS / openSUSE_Tumbleweed / x86_64.
Source-of-record repository: Boo15mario/access-os-obs.

Seeded from openSUSE:Factory/hyprwire, revision 3,
immutable source identity 77dbcbadaa7549653ba10056c14cfe22. This is an independent
copy, not a source link; rebuilding does not require the X11:Wayland repo.
All source file bytes were fetched at that identity and checked against
OBS file MD5 plus SHA256. Existing downstream licenses, history, patches,
and narrowly scoped inherited rpmlint configuration are preserved.

Access OS source revision: 3
Access OS source identity: db95bca5b476c87911ee7c463bb4a9f6
Source URL: https://api.opensuse.org/source/home:Boo15mario:AccessOS/hyprwire?rev=db95bca5b476c87911ee7c463bb4a9f6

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

92a673d40ae6a7d66fbcd0a34ec071e026e17eaeeb0040c3375e4b2a80dba737  hyprwire-0.3.1.tar.gz
df88f98a82a60285ed575708618bd58c872c6c5307418b2fc7465a327c011a2c  hyprwire.changes
3372d2d4c47ce0f6e1fb5e0f72913f686e6da4cafcf3a48461442c4bfcd9067c  hyprwire.spec
