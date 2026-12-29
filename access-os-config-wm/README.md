# access-os-config-wm — Release 12 parity

OBS: `home:Boo15mario:AccessOS/access-os-config-wm`, `openSUSE_Tumbleweed`,
x86_64 builder. Source revision **13**, MD5 `997549e0f9fc0969258643ed445ea0c0`.
Recipe Release 12 denotes Fedora parity; OBS generates RPM release **13.1**.
This is not a literal `0.1.0-12` build: OBS's generated release convention is retained.

## Sources and SUSE preservation

Upstream pin: `4ad364061e162020d4d5e12c94babbbcdeb5ccc5`.
Source2 is `git archive --format=tar.gz --prefix=release10/` at that pin;
all 304 archived regular files byte-match the pinned Git tree. The historical
`release10/` extraction prefix and `release10-suse.patch` name are retained
to reuse the existing SUSE adaptation without unrelated changes.
Source0, all four SUSE/session/runtime patches and previous tests except the
narrow R8/R9 autostart/done-ID expectation changes are unchanged.

Legacy MiracleWM skeleton, runtime helpers, services, greetd/branding, sounds,
restore defaults, permissions, config flags and RPM scriptlets are preserved.
SUSE vendor skeleton stays `/usr/etc/skel`; `/etc/skel` remains local.

## Release 11 carry-forward and Release 12

The actual previous public RPM was `0.1.0-12.1`, but its source revision 12
recipe contained Release 10 parity, not the Release 11 assumed in the brief.
It had none of the following new files. This update explicitly enumerates:

* `/usr/libexec/access-os-waytray-supervise`
* `/usr/share/access-os/wm-hyprland/migrations/2026122901-ocean-gsettings-repair.sh`
* `/usr/share/access-os/wm-hyprland/migrations/2026122902-fix-autostart-login-sound.sh`
* `/usr/share/access-os/wm-hyprland/migrations/2026122903-fix-waytray-relaunch.sh`
* `/usr/share/access-os/wm/migrations/2026122901-ocean-gsettings-repair.sh`

All five are executable, exact upstream bytes. Migration 2901 exists in both
trees; 2902 and 2903 exist only in Hyprland, following actual upstream layout.
Both Hyprland autostart copies select the supervisor and the one-shot login
sound. `procps` is required for the supervisor's `pgrep`. The old recursive
migration-tree file entries were expanded to explicit files and parent dirs.

## Verification

Real OBS build: **33 tests passed**, including strict Caja schema validation,
legacy runtime integration, isolated GSettings failure/read-back fixtures,
pristine/modified/missing/idempotent migration checks, and mocked supervisor
duplicate/lock/unlock relaunch. Install/remove/idempotence/filelist checks passed.
Inspected rpmlint: **0 errors, 0 warnings, 20 distribution-default filtered,
0 badness** across 3 packages. No new lint filters.

All committed source files were read back at the exact revision and byte-compared.
Independent built-RPM inspection proves current-source DISTURL, all five new
file bytes/modes, and a strict prior-public-payload comparison: 60 to 65 regular
files, no removals, only two existing autostart files changed. Existing file
modes, owners, flags and scriptlets match. This is not an installed-session,
Orca, accessibility, audio, or real unlock acceptance test.

Both actual public noarch RPMs were downloaded on 2026-12-29 at 22:37 UTC.
Public headers match 0.1.0-13.1 and the current-source DISTURL. All five new
files were byte-compared again against the pin, and prior-payload preservation
checks passed again on the public RPM. Repomd-to-compressed/open-primary and
primary-to-binary RPM checksums passed; source entries were excluded.
Publication was delayed by unrelated repository rebuilds; no project flags
were altered. `PUBLICATION.json` records public URLs, hashes and payload proof.
Build success alone was not treated as publication. See `evidence-release12/` for raw build/rpmlint logs,
source records, archive proof, preflight logs and verifier scripts. Older
evidence directories and records remain historical. Verifier paths refer to
`/home/hermes/release12-work`; adapt when rerunning elsewhere.

Only this package (including its inherited branding subpackage) was changed.
No other package, project flags, images, profiles, or COPR submission changed.
