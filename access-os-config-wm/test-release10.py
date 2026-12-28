#!/usr/bin/python3
"""Exercise exact Ocean migrations in isolated HOME with mocked GSettings."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

SRC = Path(os.environ.get('ACCESS_OS_WM_SOURCE', '.')).resolve()
ROOT = Path(os.environ.get('ACCESS_OS_BUILDROOT', str(SRC / 'buildroot')))
MIG = '2026122801-ocean-sound-theme.sh'

class Ocean(unittest.TestCase):
    def exercise(self, tree, initial=None, gtheme='freedesktop'):
        with tempfile.TemporaryDirectory(dir=SRC) as tmp:
            base = Path(tmp)
            cfg = base / 'config'
            mock = base / 'bin'
            mock.mkdir()
            state = base / 'gtheme'
            state.write_text(gtheme)
            gs = mock / 'gsettings'
            gs.write_text('#!/bin/sh\ncase "$1" in\nget) cat "$GSETTINGS_STATE";;\nset) printf "%s" "$4" > "$GSETTINGS_STATE";;\nesac\n')
            gs.chmod(0o755)
            env = dict(os.environ, HOME=str(base), XDG_CONFIG_HOME=str(cfg),
                       GSETTINGS_STATE=str(state), PATH=str(mock)+':'+os.environ['PATH'])
            paths = [cfg / v / 'settings.ini' for v in ['gtk-3.0', 'gtk-4.0']]
            if initial is not None:
                for p in paths:
                    p.parent.mkdir(parents=True)
                    p.write_text(initial)
            script = ROOT / 'usr/share/access-os' / tree / 'migrations' / MIG
            source = SRC / 'release10' / tree / 'usr/share/access-os' / tree / 'migrations' / MIG
            self.assertEqual(script.read_bytes(), source.read_bytes())
            self.assertEqual(script.stat().st_mode & 0o777, 0o755)
            subprocess.run(['bash', '-n', str(script)], check=True)
            run = lambda: subprocess.run(['bash', str(script)], env=env, check=True, capture_output=True)
            run()
            self.assertEqual(state.read_text(), 'ocean' if gtheme in ['freedesktop', 'ocean'] else gtheme)
            has_theme = initial is not None and 'gtk-sound-theme-name=' in initial
            for p in paths:
                if has_theme:
                    self.assertEqual(p.read_text(), initial)
                    self.assertEqual(list(p.parent.glob('settings.ini.bak.*')), [])
                else:
                    self.assertIn('gtk-sound-theme-name=ocean', p.read_text())
                    backups = list(p.parent.glob('settings.ini.bak.*'))
                    self.assertEqual(len(backups), int(initial is not None))
                    if backups:
                        self.assertEqual(backups[0].read_text(), initial)
            snapshot = {str(p.relative_to(cfg)): p.read_bytes() for p in cfg.rglob('*') if p.is_file()}
            run()
            self.assertEqual(snapshot, {str(p.relative_to(cfg)): p.read_bytes() for p in cfg.rglob('*') if p.is_file()})

    def test_missing(self):
        for tree in ['wm', 'wm-hyprland']:
            with self.subTest(tree=tree): self.exercise(tree)

    def test_merge_existing(self):
        for tree in ['wm', 'wm-hyprland']:
            for text in ['[Settings]\ngtk-theme-name=Custom\n', '[Other]\nkey=value\n']:
                with self.subTest(tree=tree, text=text): self.exercise(tree, text)

    def test_user_theme_preserved(self):
        for tree in ['wm', 'wm-hyprland']:
            with self.subTest(tree=tree): self.exercise(tree, '[Settings]\ngtk-sound-theme-name=custom\n', 'custom')

    def test_existing_explicit_freedesktop_ini_preserved(self):
        for tree in ['wm', 'wm-hyprland']:
            with self.subTest(tree=tree): self.exercise(tree, '[Settings]\ngtk-sound-theme-name=freedesktop\n')

    def test_already_ocean(self):
        for tree in ['wm', 'wm-hyprland']:
            with self.subTest(tree=tree): self.exercise(tree, '[Settings]\ngtk-sound-theme-name=ocean\n', 'ocean')

if __name__ == '__main__': unittest.main(verbosity=2)
