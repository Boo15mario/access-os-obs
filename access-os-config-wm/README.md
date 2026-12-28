# access-os-config-wm — Release 10 Ocean migration parity

OBS: home:Boo15mario:AccessOS/access-os-config-wm, openSUSE_Tumbleweed,
x86_64 builder. Revision 12, source MD5 36b86ecb107185c4d395c72c631dc737.
Recipe Release 10 denotes upstream parity; OBS generates RPM release 12.1.

## Pinned sources and SUSE preservation

Source0 remains byte-identical at the original SUSE integration baseline,
0b85b0e30103d67ba32b7eb08625e5c7f11e3f12. The original SUSE/session/runtime
patches and test-integration.py are unchanged.

Source2 is git archive --format=tar.gz --prefix=release10/ at
732567e79b4cd4802ced030aa16f2c913bd763c1. All 299 archived files were
independently compared with the pinned Git tree. The release10 SUSE patch
is regenerated with the Release 9 algorithm: access-os-waylock, valid XKB
keysyms and namespaced service supervision in the restore default.

All prior Release 5–9 parity remains. Existing MiracleWM runtime/skeleton,
Hyprland defaults, startup, user services, branding, greeter and session
sounds are unchanged. Vendor skeleton remains /usr/etc/skel. No Fedora
copy/removal scriptlets were imported: owned migration trees are installed
and listed recursively, exactly as in Release 9.

## Release 10

Only two new payload files, identical to pinned upstream, are added:

* /usr/share/access-os/wm/migrations/2026122801-ocean-sound-theme.sh
* /usr/share/access-os/wm-hyprland/migrations/2026122801-ocean-sound-theme.sh

They are executable data for the existing migration runner. They select
Ocean for the old/default GSettings theme and merge a missing GTK 3/4 sound
theme key, backing up existing INI files. Any explicit INI theme, including
freedesktop, is preserved; a custom GSettings theme is also preserved.
Ocean sound assets are supplied separately by the distro ocean-sound-theme
package; this config-only port does not add assets or rebuild images.
The old MiracleWM startup is deliberately not changed to inject a runner.

## Build and publication evidence

The real OBS build passed 28 tests: seven previous parity/schema tests,
nine R8/R9 behavioral tests, five new Ocean tests and seven unchanged SUSE
integration tests. New tests exercise both migration trees with isolated
HOME/XDG paths and mock GSettings. Existing seed integration now checks both
migration IDs and uses a mock to avoid modifying host GSettings.

OBS shell/Python/static checks and install/remove, idempotence and filelist
checks passed. rpmlint: 0 errors, 0 warnings, 20 distribution-default filtered
findings across three RPMs; no package-specific lint filter. The pre-existing
Factory polkit-default-privs buildroot postinstall warning (exit 2 for a
missing generated rules file) is still present and did not fail the build.

Both public RPMs were discovered in the download.opensuse.org noarch listing
and independently downloaded at 0.1.0-12.1. Repomd-to-primary, open-primary,
primary-to-RPM and header file checksums passed, and DISTURL matches revision
12's source MD5. Both migrations match the pinned archive and are mode 0755.
All 58 prior main-package files and all four branding payload files remain
byte-identical; every old mode/owner/config flag and all scriptlets match
Release 9. Exactly two main payload files are added, with none removed.

SOURCE-RECORD.json records twelve exact-revision source readbacks.
PUBLICATION.json records public URLs, hashes, headers and migration paths.
evidence-release10/ contains logs, metadata, source diff and verifier scripts.
Historical evidence/ and evidence-release9/ remain historical, not current proof.
Verifier scripts retain their original local work-directory paths; run them
from /home/hermes/ocean-wm-work or adapt those paths.

No Fedora/COPR changes, image builds, host install, or installed compositor,
login, Orca, accessibility or audio runtime acceptance testing was performed.
