# access-os-config-wm — SUSE integration + Fedora Release 7 parity

OBS: `home:Boo15mario:AccessOS/access-os-config-wm`, Tumbleweed x86_64 builder,
noarch main and `-branding-access-os` binary packages. The recipe Release field
is 7 to describe the Fedora target; OBS independently generates RPM release
10.1 for the verified revision 10.

## Pinned inputs and SUSE differences

* Existing Source0 is retained byte-for-byte, pinned to access-os-config
  `0b85b0e30103d67ba32b7eb08625e5c7f11e3f12`. Its three original SUSE
  patches and tests are unchanged: greeter account, branding split/drop-in,
  namespaced services, valid XKB keysyms, first-login lifecycle fix.
* Source2 is an exact `git archive --format=tar.gz --prefix=release7/`
  of `8bad01794a40152a317c4e3443a064106f99d24c`: Fedora Release 7
  (`83983f6`) plus the systemd-rpm-macros BuildRequires fix. Every archive
  file was compared with that git tree (`archive-proof.json`). Release 8
  is deliberately excluded. No moving source service is used.
* Release 5 adds CLI, hotkey reference, restore defaults and migration
  machinery. The additive restore default preserves the new keybinding
  planes while applying existing SUSE executable/keysyms/session rules.
  Existing MiracleWM skeleton/runtime are unchanged; no new migration
  startup is injected into the previous edition. The runner is callable
  through the CLI or added restore default.
* Release 6 adds Caja MIME defaults and GSettings override; build checks
  validate the override strictly against the Factory schema closure.
* Release 7 adds the complete Hyprland defaults, seed helper, launcher,
  named desktop entry and vendor skeleton. All these installed bytes match
  Source2 exactly. SUSE uses `/usr/etc/skel/.config/hypr` (`USRSKEL`),
  reserving `/etc/skel` for administrator overrides. No Fedora placement,
  backup, ownership-conflicting greetd or enabling-symlink scriptlets are
  copied. Systemd RPM macros and GSettings regeneration are retained.
* `access-os lock` calls `access-os-waylock`, not Factory's unrelated
  `waylock`. Python GTK introspection and the explicit GTK4 typelib are
  required for the added hotkey viewer.
* Original authorized sound recordings, license evidence and all previous
  MiracleWM runtime content are unchanged. No music was fetched externally.

## Verification

`SOURCE-RECORD.json` records exact OBS revision/source identity and all
source checksums; all remote files were read back at that revision and
compared byte-for-byte. Both archives are included here for reproducibility.

Revision 9 passed all fourteen tests but failed the minimal install/filelist
check because `/usr/share/wayland-sessions` had no owner. Revision 10 adds
that directory ownership and passed build, all fourteen tests (seven prior
integration + seven release-parity tests), install/remove checks and rpmlint:
**0 errors, 0 warnings, 16 distribution-default filtered findings** across
three RPMs. No package rpmlint suppression is added. The unrelated Factory
polkit-default-privs buildroot scriptlet reports exit 2; see full build log.

`PUBLICATION.json` proves public repodata checksums and downloaded main AND
branding binary checksums, version/header/DISTURL against current srcmd5,
payload parity and dependency/scriptlet checks. It does not rely on OBS
build success or `getbinaries`. Exact log, rpmlint and result evidence are
under `evidence/`.

The upstream Release 7 autostart still invokes wayclip/waytray clients, and
CLI help/Hyprland restore and idle-warning gaps remain. They are not silently
fixed by importing Release 8. The generic session desktop includes the
session-specific DesktopNames key; application desktop-file validation is
not applied. No image build, real user skeleton inheritance, session login,
AT-SPI/Orca/audio, idle/lock, or compositor runtime acceptance was attempted.
