# access-os-config-wm — SUSE integration + Fedora Releases 8 and 9 parity

OBS: `home:Boo15mario:AccessOS/access-os-config-wm`, Tumbleweed x86_64 builder,
noarch main and `-branding-access-os` binary packages. Recipe Release 9 describes
the Fedora parity target; OBS generates RPM release 11.1 for revision 11,
source MD5 `01d7587788154f7783f3d3862fb63edd`.

## Pinned inputs and preservation

* Source0 remains byte-identical, pinned to access-os-config
  `0b85b0e30103d67ba32b7eb08625e5c7f11e3f12`. Its three original SUSE patches
  and integration tests are unchanged: greeter account, branding split/drop-in,
  namespaced services, valid XKB keysyms and first-login lifecycle fix.
* Source2 is exact `git archive --format=tar.gz --prefix=release9/` at
  `9e868a0de5a4bc71ef073d7d7c59ffa63af57f7e`. All 297 archive files were
  independently byte-compared with the pinned tree. The actual R8/R9 diff and
  Fedora Release 9 spec are recorded under `evidence-release9/`.
* Existing MiracleWM skeleton/runtime, sound bytes and branding/greeter files
  remain unchanged. The previously added MiracleWM restore default retains its
  SUSE lock name, valid XKB keysyms and namespaced supervision. No startup change
  is injected into the old MiracleWM runtime. SUSE vendor defaults remain under
  `/usr/etc/skel`, not administrator `/etc/skel`.
* The additive SUSE patch retains `access-os-waylock` rather than Factory's
  unrelated `waylock`. No moving source service or Fedora placement scriptlets.

## R8/R9 changes

* Both Hyprland autostart copies start waytray-daemon before waytray and
  wayclip-daemon before wayclip.
* `access-os config restore` restores the Hyprland tree with timestamped backups;
  help and reload guidance are updated. Exact upstream behavior prints
  `hyprctl reload` guidance; it does not execute a reload automatically.
* Super+Ctrl+V runs wayclip and Super+Ctrl+N runs waynotify-client.
* Migration 2026122701 seeds missing files, replaces pristine old defaults with
  backups, and rewrites only the two dead names in user-modified bindings.
* Hotkeys select the session tree (including ACCESS_OS_WM override); CLI migration
  supports explicit hyprland/miraclewm selection. Shared runner defaults to
  MiracleWM for old callers and keeps independent state. Hyprland seed invokes
  pending Hyprland migrations after missing-only seeding.

## Verification

Actual OBS `%check` passed all 23 tests: seven previous parity tests including
strict Caja schema validation, nine added R8/R9 behavioral tests, and seven
unchanged SUSE integration tests. Shell/Python/static checks and actual OBS
install/remove, idempotence and filelist checks passed. Full build/rpmlint logs:
**0 errors, 0 warnings, 20 distribution-default filtered findings across three
RPMs**; no package lint filter. The unrelated Factory polkit-default-privs
buildroot `%post` still reports exit 2 for a missing generated rules file.

`SOURCE-RECORD.json` records all eleven exact-revision source readbacks and
checksums. `evidence-release9/` contains the exact verifier scripts, logs,
source comparison and publication evidence for this upgrade. Historical R7
evidence remains under `evidence/`; it is not evidence of the current version.

Both current public RPMs are now downloaded and verified at 0.1.0-11.1.
PUBLICATION.json records the exact public URLs/checksums, current source DISTURL,
payload and preservation checks. The public main payload has 47 old files byte-
identical, ten intended changed files and one added migration; all four branding
files are byte-identical. All old header attributes and scriptlets are preserved.
Repository publication was awaited while unrelated builds completed; old R7
public RPMs were rejected rather than accepted as current proof.

Public verification requires both public RPMs, repomd-to-primary and
primary-to-RPM checksums, current DISTURL, header file digests, exact prepared
payload, every unpatched Hyprland archive byte, and comparison with old public
RPMs. All old file modes, owners and config flags must remain unchanged; only
ten named R8/R9 files may change and one migration file may be added.

This is packaging/publication proof only. No host installation, image build,
new-user inheritance, installed compositor/login/AT-SPI/Orca/audio/idle/lock
acceptance was performed. Actual GUI path propagation is tested with a fixture,
not a GTK display session.
