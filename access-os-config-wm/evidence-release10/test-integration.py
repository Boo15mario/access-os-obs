#!/usr/bin/python3
"""Local integration regression checks without starting desktop processes."""
from pathlib import Path
from unittest.mock import patch
import importlib.machinery
import importlib.util
import os
import tempfile
import unittest

ROOT = Path(__file__).parent
SRC = Path(os.environ.get('ACCESS_OS_WM_SOURCE', str(ROOT / 'access-os-config-wm-0.1.0')))
loader = importlib.machinery.SourceFileLoader('session', str(SRC / 'wm/usr/libexec/access-os-wm-session'))
spec = importlib.util.spec_from_loader(loader.name, loader)
session = importlib.util.module_from_spec(spec)
loader.exec_module(session)

class Integration(unittest.TestCase):
    def test_identity_detects_current_process(self):
        stat = Path(f'/proc/{os.getpid()}/stat').read_text()
        started = stat[stat.rfind(')') + 2:].split()[19]
        self.assertTrue(session.alive((os.getpid(), started)))
        self.assertFalse(session.alive((os.getpid(), 'invalid-starttime')))
        self.assertFalse(session.alive((999999999, '0')))

    def test_refuses_non_compositor_parent(self):
        with self.assertRaises(RuntimeError):
            session.compositor_identity()

    def test_lifecycle_stops_stale_target_then_imports_and_starts(self):
        calls = []
        with tempfile.TemporaryDirectory(dir=SRC) as runtime:
            with patch.dict(os.environ, {'XDG_RUNTIME_DIR': runtime, 'WAYLAND_DISPLAY': 'wayland-test', 'MIRACLESOCK': '/run/test/ipc'}, clear=True), \
                 patch.object(session, 'compositor_identity', return_value=(12, '34')), \
                 patch.object(session, 'alive', return_value=False), \
                 patch.object(session, 'run', side_effect=lambda *a: calls.append((a, dict(os.environ)))), \
                 patch.object(session.subprocess, 'check_output', return_value=''), \
                 patch.object(session.subprocess, 'Popen'):
                session.main()
        self.assertEqual(calls[0][0], ('systemctl', '--user', 'stop', session.TARGET))
        imports = [c for c in calls if 'import-environment' in c[0]]
        self.assertEqual(len(imports), 1)
        self.assertEqual(imports[0][1]['DISPLAY'], '')
        self.assertEqual(imports[0][1]['MIRACLESOCK'], '/run/test/ipc')
        self.assertEqual(imports[0][1]['XDG_SESSION_TYPE'], 'wayland')
        self.assertLess(next(i for i,c in enumerate(calls) if 'import-environment' in c[0]), next(i for i,c in enumerate(calls) if 'start' in c[0]))
        self.assertEqual(sum(c[0] == ('systemctl', '--user', 'stop', session.TARGET) for c in calls), 2)
        self.assertEqual(calls[-1][0], ('systemctl', '--user', 'unset-environment', *session.VARIABLES))

    def test_first_login_does_not_reset_unloaded_units(self):
        with patch.object(session.subprocess, 'check_output', return_value='') as query, \
             patch.object(session, 'run') as run:
            session.reset_failed_components()
        run.assert_not_called()
        self.assertIn('access-os-wm-*.service', query.call_args[0][0])
        self.assertIn('--failed', query.call_args[0][0])

    def test_only_loaded_failed_components_are_reset(self):
        with patch.object(session.subprocess, 'check_output', return_value='access-os-wm-waynotify.service loaded failed failed Notification\n'), \
             patch.object(session, 'run') as run:
            session.reset_failed_components()
        run.assert_called_once_with('systemctl', '--user', 'reset-failed', 'access-os-wm-waynotify.service')

    def test_binding_names_are_valid_xkb_keysyms(self):
        import ctypes
        import yaml
        library = ctypes.CDLL('libxkbcommon.so.0')
        library.xkb_keysym_from_name.argtypes = [ctypes.c_char_p, ctypes.c_int]
        library.xkb_keysym_from_name.restype = ctypes.c_uint32
        config = yaml.safe_load((SRC / 'wm/etc/skel/.config/miracle-wm/config.yaml').read_text())
        for binding in config['custom_actions'] + config['default_action_overrides']:
            key = binding['key']
            self.assertFalse(key.startswith('KEY_'))
            self.assertNotEqual(library.xkb_keysym_from_name(key.encode(), 0), 0, key)

    def test_target_and_units(self):
        units = SRC / 'wm/usr/lib/systemd/user'
        names = {'wayshell-panel', 'waytray-daemon', 'waynotify', 'waysounds', 'orca', 'wayclip-daemon', 'wayvol', 'procwatch', 'xdg-chooser'}
        self.assertEqual({p.stem for p in units.glob('*.service')}, {'access-os-wm-' + n for n in names})
        target = (units / 'access-os-wm-session.target').read_text()
        self.assertIn('PartOf=miracle-wm-session.target', target)
        for name in names:
            self.assertIn('access-os-wm-' + name + '.service', target)
            text = (units / ('access-os-wm-' + name + '.service')).read_text()
            self.assertIn('ExecStart=/usr/bin/' + name, text)
            self.assertIn('PartOf=access-os-wm-session.target', text)
        self.assertIn('LD_PRELOAD=/usr/lib64/libgtk4-layer-shell.so.0', (units / 'access-os-wm-wayshell-panel.service').read_text())

if __name__ == '__main__':
    unittest.main(verbosity=2)