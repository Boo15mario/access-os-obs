#!/usr/bin/python3
"""Execute R8/R9 behavior with rooted paths and isolated HOME; no host changes."""
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

SRC = Path(os.environ.get('ACCESS_OS_WM_SOURCE', '.')).resolve()
REL = SRC / 'release10'
ROOT = Path(os.environ.get('ACCESS_OS_BUILDROOT', str(SRC / 'buildroot')))
MIG = '2026122701-fix-panel-bindings.sh'

class Release89(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=SRC)
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.home = self.base / 'home'
        self.home.mkdir()
        self.share = self.base / 'share'
        self.lib = self.base / 'libexec'
        self.lib.mkdir()
        shutil.copytree(ROOT / 'usr/share/access-os', self.share)
        # Redirect only fixed installed paths. All actual control flow is unchanged.
        self.cli = self.rooted(ROOT / 'usr/bin/access-os', self.base / 'access-os')
        for name in ['access-os-wm-migrate', 'access-os-hyprland-seed']:
            self.rooted(ROOT / 'usr/libexec' / name, self.lib / name)
        for p in self.share.glob('*/migrations/*.sh'):
            self.rooted(p, p)
        self.env = {k:v for k,v in os.environ.items() if k not in
                    ['ACCESS_OS_WM', 'HYPRLAND_INSTANCE_SIGNATURE', 'WAYLAND_DISPLAY',
                     'XDG_CONFIG_HOME', 'XDG_STATE_HOME']}
        mockbin = self.base / 'bin'
        mockbin.mkdir()
        gs = mockbin / 'gsettings'
        gs.write_text('#!/bin/sh\n[ "$1" != get ] || printf "ocean\\n"\nexit 0\n')
        gs.chmod(0o755)
        self.env.update(HOME=str(self.home), XDG_CONFIG_HOME=str(self.home/'cfg'),
                        XDG_STATE_HOME=str(self.home/'state'),
                        PATH=str(mockbin)+':'+os.environ['PATH'])
        self.default = self.share / 'wm-hyprland/defaults/hypr'
        self.dest = self.home / 'cfg/hypr'
        self.binding = self.dest / 'accessos/bindings.lua'
        self.old = (self.default/'accessos/bindings.lua').read_bytes().replace(
            b'hl.dsp.exec_cmd("waynotify-client")', b'hl.dsp.exec_cmd("waynotify-panel")').replace(
            b'hl.dsp.exec_cmd("wayclip")', b'hl.dsp.exec_cmd("wayclip-panel")')
        self.assertEqual(hashlib.sha256(self.old).hexdigest(),
                         '663628f3cad9a6c5686445ed1dcffd3fb15524c7446f022516234c2bb7a94e80')

    def rooted(self, source, target):
        text = source.read_text().replace('/usr/share/access-os', str(self.share)).replace(
            '/usr/libexec', str(self.lib))
        target.write_text(text)
        target.chmod(0o755)
        return target

    def run_script(self, script, *args, env=None, rc=0):
        p = subprocess.run([str(script), *args], env=env or self.env,
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        self.assertEqual(p.returncode, rc, p.stdout+p.stderr)
        return p.stdout

    def migration(self):
        return self.run_script(self.share/'wm-hyprland/migrations'/MIG)

    def put(self, content):
        self.binding.parent.mkdir(parents=True, exist_ok=True)
        self.binding.write_bytes(content)

    def backups(self):
        return list(self.binding.parent.glob('bindings.lua.bak.*'))

    def test_daemon_order_and_real_bindings_both_copies(self):
        for prefix in ['usr/etc/skel/.config/hypr', 'usr/share/access-os/wm-hyprland/defaults/hypr']:
            text=(ROOT/prefix/'accessos/autostart.lua').read_text()
            for daemon,client in [('wayclip-daemon','wayclip'),('waytray-daemon','/usr/libexec/access-os-waytray-supervise')]:
                self.assertLess(text.index('hl.exec_cmd("'+daemon+'")'),
                                text.index('hl.exec_cmd("'+client+'")'))
            bindings=(ROOT/prefix/'accessos/bindings.lua').read_text()
            self.assertIn('"SUPER + CTRL + V", hl.dsp.exec_cmd("wayclip")', bindings)
            self.assertIn('"SUPER + CTRL + N", hl.dsp.exec_cmd("waynotify-client")', bindings)
            self.assertNotIn('wayclip-panel', bindings)
            self.assertNotIn('waynotify-panel', bindings)
        migration=ROOT/'usr/share/access-os/wm-hyprland/migrations'/MIG
        self.assertEqual(migration.stat().st_mode & 0o777, 0o755)
        subprocess.run(['bash','-n',str(migration)],check=True)

    def test_migration_pristine_backup_and_idempotence(self):
        self.put(self.old)
        out=self.migration()
        self.assertIn('unmodified pre-Release-9 default',out)
        self.assertEqual(self.binding.read_bytes(),(self.default/'accessos/bindings.lua').read_bytes())
        self.assertEqual(len(self.backups()),1)
        self.assertEqual(self.backups()[0].read_bytes(),self.old)
        snapshot={p.relative_to(self.dest):p.read_bytes() for p in self.dest.rglob('*') if p.is_file()}
        self.migration()
        self.assertEqual(snapshot,{p.relative_to(self.dest):p.read_bytes() for p in self.dest.rglob('*') if p.is_file()})

    def test_migration_modified_only_two_rewrites(self):
        modified=self.old+b'\n-- USER CUSTOM BINDING: keep me\n'
        self.put(modified)
        self.assertIn('user-modified; rewrote only',self.migration())
        self.assertEqual(self.binding.read_bytes(),modified.replace(b'waynotify-panel',b'waynotify-client').replace(b'wayclip-panel',b'wayclip'))
        self.assertEqual(self.backups()[0].read_bytes(),modified)
        self.migration()
        self.assertEqual(len(self.backups()),1)

    def test_migration_missing_seeds_all_and_custom_without_dead_untouched(self):
        self.migration()
        for p in self.default.rglob('*'):
            if p.is_file(): self.assertEqual(p.read_bytes(),(self.dest/p.relative_to(self.default)).read_bytes())
        custom=b'-- custom config without dead command names\n'
        self.put(custom)
        self.migration()
        self.assertEqual(self.binding.read_bytes(),custom)
        self.assertFalse(self.backups())

    def test_restore_backup_unchanged_files_and_reload_guidance(self):
        self.run_script(self.cli,'config','restore')
        self.put(b'-- custom\n')
        out=self.run_script(self.cli,'config','restore')
        self.assertIn('hyprctl reload',out)
        self.assertEqual(self.backups()[0].read_bytes(),b'-- custom\n')
        self.assertEqual(self.binding.read_bytes(),(self.default/'accessos/bindings.lua').read_bytes())
        allbackups=list(self.dest.rglob('*.bak.*'))
        self.assertEqual(len(allbackups),1)
        self.assertIn('already matches',self.run_script(self.cli,'config','restore'))
        self.assertEqual(allbackups,list(self.dest.rglob('*.bak.*')))
        help_result=subprocess.run([str(self.cli),'--help'],env=self.env,text=True,capture_output=True,check=True)
        self.assertIn('restore the shipped Hyprland default',help_result.stdout+help_result.stderr)

    def test_cli_hotkeys_tree_detection_precedence_and_gui_path(self):
        expected={tree:(self.share/tree/'hotkeys.txt').read_text() for tree in ['wm','wm-hyprland']}
        self.assertEqual(self.run_script(self.cli,'hotkeys','--text'),expected['wm-hyprland'])
        miracle=self.home/'cfg/miracle-wm/config.yaml'
        miracle.parent.mkdir(parents=True); miracle.touch()
        self.assertEqual(self.run_script(self.cli,'hotkeys','--text'),expected['wm'])
        self.assertEqual(self.run_script(self.cli,'hotkeys','--text',env=dict(self.env,HYPRLAND_INSTANCE_SIGNATURE='test')),expected['wm-hyprland'])
        (self.dest).mkdir(parents=True); (self.dest/'hyprland.lua').touch()
        self.assertEqual(self.run_script(self.cli,'hotkeys','--text'),expected['wm-hyprland'])
        for tree,ref in [('hyprland','wm-hyprland'),('miraclewm','wm')]:
            env=dict(self.env,ACCESS_OS_WM=tree,HYPRLAND_INSTANCE_SIGNATURE='test')
            self.assertEqual(self.run_script(self.cli,'hotkeys','--text',env=env),expected[ref])
            gui=self.lib/'access-os-hotkeys'
            gui.write_text('#!/bin/sh\nprintf "%s\\n" "$ACCESS_OS_HOTKEYS_FILE"\n'); gui.chmod(0o755)
            self.assertEqual(self.run_script(self.cli,'hotkeys',env=dict(env,WAYLAND_DISPLAY='test')).strip(),str(self.share/ref/'hotkeys.txt'))
        gui_source=(ROOT/'usr/libexec/access-os-hotkeys').read_text()
        self.assertIn('os.environ.get("ACCESS_OS_HOTKEYS_FILE"',gui_source)

    def test_cli_migrate_explicit_tree_wins_and_invalid_rejected(self):
        runner=self.lib/'access-os-wm-migrate'
        runner.write_text('#!/bin/sh\nprintf "%s\\n" "$@"\n'); runner.chmod(0o755)
        env=dict(self.env,ACCESS_OS_WM='hyprland')
        self.assertEqual(self.run_script(self.cli,'config','migrate',env=env),'hyprland\n')
        self.assertEqual(self.run_script(self.cli,'config','migrate','miraclewm',env=env),'miraclewm\n')
        self.assertEqual(self.run_script(self.cli,'config','migrate','hyprland',env=dict(self.env,ACCESS_OS_WM='miraclewm')),'hyprland\n')
        self.run_script(self.cli,'config','migrate','invalid',rc=2)

    def test_runner_tree_state_default_and_once_only(self):
        for tree in ['wm','wm-hyprland']:
            for p in (self.share/tree/'migrations').glob('*.sh'): p.unlink()
            p=self.share/tree/'migrations/2026122700-test.sh'
            p.write_text('#!/bin/bash\necho "$ACCESS_OS_MIGRATION_ID" >> "$HOME/'+tree+'-calls"\n')
            p.chmod(0o755)
        runner=self.lib/'access-os-wm-migrate'
        for args in [(),('miraclewm',),('hyprland',),('hyprland',),('invalid',)]:
            self.run_script(runner,*args)
        for tree in ['wm','wm-hyprland']:
            self.assertEqual((self.home/(tree+'-calls')).read_text(),'2026122700-test.sh\n')
            self.assertEqual((self.home/'state/access-os'/tree/'migrations.done').read_text(),'2026122700-test.sh\n')
        self.assertFalse((self.home/'state/access-os/invalid').exists())

    def test_seed_preserves_custom_then_executes_pending_migration(self):
        modified=self.old+b'\n-- seeded user custom\n'
        self.put(modified)
        self.run_script(self.lib/'access-os-hyprland-seed')
        self.assertEqual(self.binding.read_bytes(),modified.replace(b'waynotify-panel',b'waynotify-client').replace(b'wayclip-panel',b'wayclip'))
        self.assertEqual(self.backups()[0].read_bytes(),modified)
        done=self.home/'state/access-os/wm-hyprland/migrations.done'
        self.assertEqual(done.read_text(),MIG+'\n2026122801-ocean-sound-theme.sh\n2026122901-ocean-gsettings-repair.sh\n2026122902-fix-autostart-login-sound.sh\n2026122903-fix-waytray-relaunch.sh\n2026123001-hypr-access-autostart.sh\n')
        self.run_script(self.lib/'access-os-hyprland-seed')
        self.assertEqual(done.read_text(),MIG+'\n2026122801-ocean-sound-theme.sh\n2026122901-ocean-gsettings-repair.sh\n2026122902-fix-autostart-login-sound.sh\n2026122903-fix-waytray-relaunch.sh\n2026123001-hypr-access-autostart.sh\n')
        self.assertEqual(len(self.backups()),1)
        self.assertTrue((self.dest/'hyprland.lua').is_file())
        self.assertFalse((self.home/'state/access-os/wm').exists())

if __name__ == '__main__': unittest.main(verbosity=2)
