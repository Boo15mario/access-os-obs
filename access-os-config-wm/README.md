# access-os-config-wm — Release 13 parity

OBS source revision 14 / `dedfa964e503cf11aa77f0181b176365`, upstream `d95a758f7773ba35601779eef4a289cdf322500e`. Recipe parity Release13 uses retained OBS-generated RPM **0.1.0-14.1**, not literal Fedora Release digits.

Both Hyprland Lua session-start callbacks invoke `/usr/libexec/access-os-hypr-access-load`. It serializes calls per compositor instance, reads `hyprctl -j plugin list`, loads the packaged `/usr/lib64/hypr-access/hypr-access-announcer.so` only if absent, and verifies plugin-list read-back. No keyword request or mode override. JSON format verified against Hyprland 0.57.2 IPC source. Repeated/concurrent starts are harmless; IPC/load/read-back errors return nonzero without stopping other session components.

Migration `2026123001-hypr-access-autostart.sh` adds only the loader call after the exact seed line in existing autostart.lua, preserving custom bytes and mode with a unique exact-byte backup. Missing config is seeded; custom no-anchor configs are logged and left alone. Failed backup/write/read-back/symlink validation stays pending in the existing recorded-done runner. Applies next session, not a forced live reload. New helper and migration are explicitly installed/enumerated. Plain wm contains only MiracleWM config; GNOME/root etc and usr trees and wm tree object IDs are unchanged.

Source0 and all four SUSE/session/runtime patches are retained byte-for-byte. Additive archive remains under historical `release10/` prefix, matching the inherited adaptation. SUSE vendor skeleton remains `/usr/etc/skel`; inherited MiracleWM runtime, greetd/branding, sounds, file metadata and scriptlets are unchanged.

42 real OBS tests passed including strict Caja schema validation, legacy/seed/runner checks and nine new Release13 tests for duplicate/concurrent loading, compositor restarts, failures and migration idempotence/backups/pending semantics. rpmlint: 3 packages, 0 errors, 0 warnings, 22 distribution-default filtered, 0 badness; no new lint filters. Harmless build warning: changelog source epoch was minutes ahead of builder time.

All 14 source files read back at exact revision and compared. Built RPM current-source DISTURL and four changed/new files match upstream; comparison against freshly downloaded prior-public 13.1 has only two autostart files changed, two additions, no removals, all old file modes/owners/config flags and scriptlets unchanged. **Public 14.1 download remains pending** while unrelated project builds finish; previous 13.1 remains public. Build success is not claimed as publication. See `PUBLICATION.json` and `evidence-release13/`; older evidence is historical. No real installed-session/Orca/audio test is claimed.

Only this OBS package and its inherited branding subpackage were touched; no project flags or unrelated packages changed. COPR recipe staging is separately on access-copr config-wm-release13-stage, with no submission.
