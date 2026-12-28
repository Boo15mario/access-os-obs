#!/usr/bin/python3
"""Release 5/6/7/8/9 package checks; no compositor or audio is started."""
import ast
import configparser
import ctypes
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
import yaml

SRC = Path(os.environ.get('ACCESS_OS_WM_SOURCE', '.')).resolve()
REL = SRC / 'release10'
ROOT = Path(os.environ.get('ACCESS_OS_BUILDROOT', str(SRC / 'buildroot')))

class Release9(unittest.TestCase):
    def test_payload_parity_and_modes(self):
        pairs = [
            ('wm/usr/bin/access-os', 'usr/bin/access-os'),
            ('wm/usr/libexec/access-os-hotkeys', 'usr/libexec/access-os-hotkeys'),
            ('wm/usr/libexec/access-os-wm-migrate', 'usr/libexec/access-os-wm-migrate'),
            ('wm/usr/share/applications/mimeapps.list', 'usr/share/applications/mimeapps.list'),
            ('wm/usr/share/glib-2.0/schemas/60-access-os-caja.gschema.override', 'usr/share/glib-2.0/schemas/60-access-os-caja.gschema.override'),
            ('wm/usr/lib/systemd/system-preset/99-access-os.preset', 'usr/lib/systemd/system-preset/99-access-os.preset'),
            ('wm-hyprland/usr/bin/access-os-hyprland-session', 'usr/bin/access-os-hyprland-session'),
            ('wm-hyprland/usr/libexec/access-os-hyprland-seed', 'usr/libexec/access-os-hyprland-seed'),
            ('wm-hyprland/usr/share/wayland-sessions/accessos-hyprland.desktop', 'usr/share/wayland-sessions/accessos-hyprland.desktop'),
        ]
        for source, dest in [('wm/usr/share/access-os/wm', 'usr/share/access-os/wm'), ('wm-hyprland/usr/share/access-os/wm-hyprland', 'usr/share/access-os/wm-hyprland'), ('wm-hyprland/etc/skel/.config/hypr', 'usr/etc/skel/.config/hypr')]:
            for p in (REL / source).rglob('*'):
                if p.is_file():
                    pairs.append((str(p.relative_to(REL)), str(Path(dest) / p.relative_to(REL/source))))
        for source, dest in pairs:
            self.assertEqual((REL/source).read_bytes(), (ROOT/dest).read_bytes(), dest)
        for executable in ['usr/bin/access-os', 'usr/bin/access-os-hyprland-session', 'usr/libexec/access-os-hyprland-seed', 'usr/libexec/access-os-hotkeys', 'usr/libexec/access-os-wm-migrate', 'usr/share/access-os/wm/migrations/2026122601-upgrade-legacy-default.sh']:
            self.assertEqual((ROOT/executable).stat().st_mode & 0o777, 0o755)
        self.assertFalse((ROOT/'etc/skel').exists())

    def test_syntax(self):
        for path in ['wm/usr/bin/access-os', 'wm/usr/libexec/access-os-wm-migrate', 'wm/usr/share/access-os/wm/migrations/2026122601-upgrade-legacy-default.sh']:
            subprocess.run(['bash', '-n', str(REL/path)], check=True)
        for path in ['wm-hyprland/usr/libexec/access-os-hyprland-seed', 'wm-hyprland/usr/bin/access-os-hyprland-session']:
            subprocess.run(['sh', '-n', str(REL/path)], check=True)
        ast.parse((REL/'wm/usr/libexec/access-os-hotkeys').read_text())
        cli=(REL/'wm/usr/bin/access-os').read_text()
        self.assertIn('exec access-os-waylock', cli)
        self.assertNotIn('restore-hyprland', cli)

    def test_session_and_release10_autostart(self):
        cfg=configparser.ConfigParser()
        cfg.read(REL/'wm-hyprland/usr/share/wayland-sessions/accessos-hyprland.desktop')
        self.assertEqual(cfg['Desktop Entry']['Exec'], '/usr/bin/access-os-hyprland-session')
        text=(REL/'wm-hyprland/etc/skel/.config/hypr/accessos/autostart.lua').read_text()
        self.assertIn('hl.exec_cmd("wayclip")', text)
        self.assertIn('hl.exec_cmd("wayclip-daemon")', text)
        for p in (REL/'wm-hyprland/etc/skel/.config/hypr').rglob('*'):
            if p.is_file():
                self.assertEqual(p.read_bytes(), (REL/'wm-hyprland/usr/share/access-os/wm-hyprland/defaults/hypr'/p.relative_to(REL/'wm-hyprland/etc/skel/.config/hypr')).read_bytes())

    def test_seed_missing_only(self):
        with tempfile.TemporaryDirectory(dir=SRC) as tmp:
            home=Path(tmp)
            source=REL/'wm-hyprland/usr/share/access-os/wm-hyprland/defaults/hypr'
            code=(REL/'wm-hyprland/usr/libexec/access-os-hyprland-seed').read_text().replace('/usr/libexec/access-os-wm-migrate hyprland', 'true hyprland').replace('SRC=/usr/share/access-os/wm-hyprland/defaults/hypr', 'SRC="'+str(source)+'"')
            env=dict(os.environ, HOME=str(home))
            subprocess.run(['sh','-c',code],env=env,check=True)
            dest=home/'.config/hypr'
            for p in source.rglob('*'):
                if p.is_file(): self.assertEqual(p.read_bytes(),(dest/p.relative_to(source)).read_bytes())
            (dest/'hyprland.lua').write_text('-- user modified\n')
            (dest/'accessos/input.lua').unlink()
            subprocess.run(['sh','-c',code],env=env,check=True)
            self.assertEqual((dest/'hyprland.lua').read_text(),'-- user modified\n')
            self.assertEqual((dest/'accessos/input.lua').read_bytes(),(source/'accessos/input.lua').read_bytes())

    def test_migration_missing_modified_idempotent(self):
        with tempfile.TemporaryDirectory(dir=SRC) as tmp:
            home=Path(tmp)
            default=REL/'wm/usr/share/access-os/wm/defaults/miracle-wm/config.yaml'
            code=(REL/'wm/usr/share/access-os/wm/migrations/2026122601-upgrade-legacy-default.sh').read_text().replace('NEW_DEFAULT=/usr/share/access-os/wm/defaults/miracle-wm/config.yaml','NEW_DEFAULT="'+str(default)+'"')
            env=dict(os.environ, HOME=str(home), XDG_CONFIG_HOME=str(home/'.config'))
            run=lambda: subprocess.run(['bash','-c',code],env=env,check=True,stdout=subprocess.PIPE)
            run(); dest=home/'.config/miracle-wm/config.yaml'
            self.assertEqual(dest.read_bytes(),default.read_bytes())
            run(); self.assertFalse(list(dest.parent.glob('*.bak.*')))
            dest.write_text('user modified\n'); run()
            self.assertEqual(dest.read_text(),'user modified\n')

    def test_restore_default_suse_integration(self):
        config=yaml.safe_load((REL/'wm/usr/share/access-os/wm/defaults/miracle-wm/config.yaml').read_text())
        self.assertEqual(config['startup_apps'], [
            {'command':'/usr/libexec/access-os-wm-migrate','restart_on_death':False},
            {'command':'/usr/libexec/access-os-wm-session','restart_on_death':False}])
        lib=ctypes.CDLL('libxkbcommon.so.0')
        lib.xkb_keysym_from_name.argtypes=[ctypes.c_char_p,ctypes.c_int]
        lib.xkb_keysym_from_name.restype=ctypes.c_uint32
        for binding in config['custom_actions']+config['default_action_overrides']:
            self.assertNotEqual(lib.xkb_keysym_from_name(binding['key'].encode(),0),0,binding)
            self.assertNotEqual(binding['command'] if 'command' in binding else '', 'waylock')

    def test_caja_schema_override_strict(self):
        mime=(REL/'wm/usr/share/applications/mimeapps.list').read_text()
        self.assertIn('inode/directory=caja-folder-handler.desktop',mime)
        with tempfile.TemporaryDirectory(dir=SRC) as tmp:
            target=Path(tmp)
            for p in Path('/usr/share/glib-2.0/schemas').glob('*.gschema.xml'):
                shutil.copyfile(p,target/p.name)
            override=REL/'wm/usr/share/glib-2.0/schemas/60-access-os-caja.gschema.override'
            shutil.copyfile(override,target/override.name)
            subprocess.run(['glib-compile-schemas','--strict','--dry-run',tmp],check=True)

if __name__ == '__main__': unittest.main(verbosity=2)