#!/usr/bin/python3
"""Release 11/12 packaging checks: isolated HOME, GSettings and process mocks."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

SRC = Path(os.environ.get('ACCESS_OS_WM_SOURCE', '.')).resolve()
ROOT = Path(os.environ.get('ACCESS_OS_BUILDROOT', str(SRC / 'buildroot')))
REL = SRC / 'release10'
M1 = '2026122901-ocean-gsettings-repair.sh'
M2 = '2026122902-fix-autostart-login-sound.sh'
M3 = '2026122903-fix-waytray-relaunch.sh'

class Release12(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=SRC)
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.home = self.base / 'home'
        self.home.mkdir()
        self.share = self.base / 'share'
        shutil.copytree(ROOT / 'usr/share/access-os', self.share)
        for p in self.share.glob('*/migrations/*.sh'):
            p.write_text(p.read_text().replace('/usr/share/access-os', str(self.share)))
        self.bin = self.base / 'bin'
        self.bin.mkdir()
        self.state = self.base / 'theme'
        self.state.write_text('freedesktop')
        self.mock('gsettings', 'case "$GS_FAIL:$1" in read:get|set:set) exit 1;; esac\ncase "$1" in get) cat "$GS_STATE";; set) [ "$GS_FAIL" = verify ] || printf "%s" "$4" > "$GS_STATE";; esac\n')
        self.env = dict(os.environ, HOME=str(self.home), XDG_CONFIG_HOME=str(self.home/'cfg'), XDG_STATE_HOME=str(self.home/'state'), PATH=str(self.bin)+':'+os.environ['PATH'], GS_STATE=str(self.state), GS_FAIL='')
        self.dest = self.home / 'cfg/hypr/accessos/autostart.lua'
        self.default = (ROOT / 'usr/share/access-os/wm-hyprland/defaults/hypr/accessos/autostart.lua').read_bytes()

    def mock(self, name, code):
        p = self.bin/name
        p.write_text('#!/bin/sh\n'+code)
        p.chmod(0o755)

    def run_mig(self, name, tree='wm-hyprland', rc=0):
        p = subprocess.run(['bash', str(self.share/tree/'migrations'/name)], env=self.env, capture_output=True, text=True)
        self.assertEqual(p.returncode, rc, p.stdout+p.stderr)
        return p.stdout

    def test_new_payload_exact_bytes_mode_and_syntax(self):
        pairs = [('wm-hyprland/usr/libexec/access-os-waytray-supervise', 'usr/libexec/access-os-waytray-supervise')]
        for tree, names in [('wm',[M1]),('wm-hyprland',[M1,M2,M3])]:
            pairs += [(tree+'/usr/share/access-os/'+tree+'/migrations/'+n, 'usr/share/access-os/'+tree+'/migrations/'+n) for n in names]
        for source, dest in pairs:
            p = ROOT/dest
            self.assertEqual(p.read_bytes(), (REL/source).read_bytes())
            self.assertEqual(p.stat().st_mode & 0o777, 0o755)
            subprocess.run(['bash','-n',str(p)],check=True)
        for prefix in ['usr/etc/skel/.config/hypr','usr/share/access-os/wm-hyprland/defaults/hypr']:
            text = (ROOT/prefix/'accessos/autostart.lua').read_text()
            self.assertIn('hl.exec_cmd("/usr/libexec/access-os-waytray-supervise")',text)
            self.assertNotIn('hl.exec_cmd("waytray")',text)
            self.assertIn('hl.exec_cmd("/usr/libexec/access-os-sound-play --wait-for-audio 15 login")',text)

    def test_gsettings_repair_and_failures_both_trees(self):
        for tree in ['wm','wm-hyprland']:
            for initial in ['freedesktop','ocean','custom','']:
                self.env['GS_FAIL']=''
                self.state.write_text(initial)
                self.run_mig(M1,tree)
                self.assertEqual(self.state.read_text(), initial if initial=='custom' else 'ocean')
                self.run_mig(M1,tree)
            for failure in ['read','set','verify']:
                self.state.write_text('freedesktop')
                self.env['GS_FAIL']=failure
                self.run_mig(M1,tree,rc=1)
                self.assertEqual(self.state.read_text(),'freedesktop')

    def test_waytray_migration_modified_missing_and_idempotent(self):
        self.run_mig(M3)
        self.assertFalse(self.dest.exists())
        self.dest.parent.mkdir(parents=True)
        old = b'-- user custom\n    hl.exec_cmd("waytray")\n'
        self.dest.write_bytes(old)
        self.run_mig(M3)
        self.assertEqual(self.dest.read_bytes(), old.replace(b'hl.exec_cmd("waytray")',b'hl.exec_cmd("/usr/libexec/access-os-waytray-supervise")'))
        backups=list(self.dest.parent.glob('autostart.lua.bak.*'))
        self.assertEqual(len(backups),1)
        self.assertEqual(backups[0].read_bytes(),old)
        snapshot={p.name:p.read_bytes() for p in self.dest.parent.iterdir()}
        self.run_mig(M3)
        self.assertEqual(snapshot,{p.name:p.read_bytes() for p in self.dest.parent.iterdir()})
        self.dest.write_bytes(b'-- custom without bare client\n')
        self.run_mig(M3)
        self.assertEqual(self.dest.read_bytes(),b'-- custom without bare client\n')
        self.dest.write_bytes(self.default)
        self.run_mig(M3)
        self.assertEqual(self.dest.read_bytes(),self.default)

    def test_login_and_waytray_pristine_upgrade_chain(self):
        self.dest.parent.mkdir(parents=True)
        old10 = b'-- Access OS WM edition (Hyprland) -- session autostart.\n--\n-- The MiracleWM config starts the same components from its\n-- startup_apps list; here they hang off the hyprland.start event.\n-- Order matters: seed first (it installs the user\'s config copy on\n-- first login), the AT-SPI bus bridge before Orca, then the shell\n-- components. waysounds plays the login sound once the session is\n-- up, as under MiracleWM.\n\nhl.on("hyprland.start", function()\n    -- First-login seeding of ~/.config/hypr from the shipped\n    -- defaults (never overwrites existing files) + pending config\n    -- migrations. Mirrors the MiracleWM tree\'s migration-runner\n    -- startup entry; see ../migrations/README.md.\n    hl.exec_cmd("/usr/libexec/access-os-hyprland-seed")\n\n    -- Accessibility: Orca. The AT-SPI bus itself is a systemd user\n    -- unit in the WM images (same as under MiracleWM), not started\n    -- from here.\n    hl.exec_cmd("orca")\n\n    -- Shell components (the way* family + the panel). The two\n    -- daemon/client pairs start daemon first: waytray\'s client\n    -- calls org.waytray.Daemon on the session bus and wayclip\'s\n    -- client talks to its daemon\'s IPC socket, and neither\n    -- daemon is activatable (their packages ship no D-Bus\n    -- service or systemd unit files), so a client started alone\n    -- fails. The MiracleWM config\'s startup_apps carry the\n    -- daemons the same way.\n    hl.exec_cmd("wayshell-panel")\n    hl.exec_cmd("waytray-daemon")\n    hl.exec_cmd("waytray")\n    hl.exec_cmd("waynotify")\n    hl.exec_cmd("wayclip-daemon")\n    hl.exec_cmd("wayclip")\n    hl.exec_cmd("waysounds")\n\n    -- Idle: hypridle drives the timeouts in\n    -- ~/.config/hypr/hypridle.conf (lock via access-os lock ->\n    -- waylock; dpms off/on). Hyprland implements\n    -- ext-idle-notify-v1, which MiracleWM/Mir does not -- this is\n    -- the Stage A idle gap, closed by the compositor switch.\n    hl.exec_cmd("hypridle")\nend)\n'
        old11 = b'-- Access OS WM edition (Hyprland) -- session autostart.\n--\n-- The MiracleWM config starts the same components from its\n-- startup_apps list; here they hang off the hyprland.start event.\n-- Order matters: seed first (it installs the user\'s config copy on\n-- first login), the AT-SPI bus bridge before Orca, then the shell\n-- components. The login sound is the access-os-sound-play\n-- one-shot the MiracleWM startup list also carries. waysounds\n-- is NOT started here: it speaks only MiracleWM\'s i3-IPC socket\n-- and cannot run under Hyprland (window/workspace event sounds\n-- on Hyprland remain unimplemented); it stays in the MiracleWM\n-- tree\'s startup list, where it works.\n\nhl.on("hyprland.start", function()\n    -- First-login seeding of ~/.config/hypr from the shipped\n    -- defaults (never overwrites existing files) + pending config\n    -- migrations. Mirrors the MiracleWM tree\'s migration-runner\n    -- startup entry; see ../migrations/README.md.\n    hl.exec_cmd("/usr/libexec/access-os-hyprland-seed")\n\n    -- Accessibility: Orca. The AT-SPI bus itself is a systemd user\n    -- unit in the WM images (same as under MiracleWM), not started\n    -- from here.\n    hl.exec_cmd("orca")\n\n    -- Shell components (the way* family + the panel). The two\n    -- daemon/client pairs start daemon first: waytray\'s client\n    -- calls org.waytray.Daemon on the session bus and wayclip\'s\n    -- client talks to its daemon\'s IPC socket, and neither\n    -- daemon is activatable (their packages ship no D-Bus\n    -- service or systemd unit files), so a client started alone\n    -- fails. The MiracleWM config\'s startup_apps carry the\n    -- daemons the same way.\n    hl.exec_cmd("wayshell-panel")\n    hl.exec_cmd("waytray-daemon")\n    hl.exec_cmd("waytray")\n    hl.exec_cmd("waynotify")\n    hl.exec_cmd("wayclip-daemon")\n    hl.exec_cmd("wayclip")\n\n    -- Login sound, once the session is up (the MiracleWM\n    -- config\'s startup_apps carry the same one-shot).\n    hl.exec_cmd("/usr/libexec/access-os-sound-play --wait-for-audio 15 login")\n\n    -- Idle: hypridle drives the timeouts in\n    -- ~/.config/hypr/hypridle.conf (lock via access-os lock ->\n    -- waylock; dpms off/on). Hyprland implements\n    -- ext-idle-notify-v1, which MiracleWM/Mir does not -- this is\n    -- the Stage A idle gap, closed by the compositor switch.\n    hl.exec_cmd("hypridle")\nend)\n'
        self.dest.write_bytes(old10)
        self.run_mig(M2)
        # R11 migration installs the current default, including R12 supervisor.
        self.assertEqual(self.dest.read_bytes(),self.default)
        backups=list(self.dest.parent.glob('autostart.lua.bak.*'))
        self.assertEqual(len(backups),1)
        self.assertEqual(backups[0].read_bytes(),old10)
        for p in backups: p.unlink()
        self.dest.write_bytes(old11)
        self.run_mig(M3)
        self.assertEqual(self.dest.read_bytes(),self.default)
        backups=list(self.dest.parent.glob('autostart.lua.bak.*'))
        self.assertEqual(len(backups),1)
        self.assertEqual(backups[0].read_bytes(),old11)
        self.run_mig(M3)
        self.assertEqual(backups,list(self.dest.parent.glob('autostart.lua.bak.*')))

    def test_supervisor_duplicate_and_unlock_relaunch(self):
        log=self.base/'calls'
        self.env['MOCK_LOG']=str(log)
        self.mock('date','printf "100\\n"\n')
        self.mock('waytray','printf "client\\n" >> "$MOCK_LOG"\n')
        self.mock('pgrep','printf "pgrep %s\\n" "$*" >> "$MOCK_LOG"\nexit 0\n')
        supervisor=ROOT/'usr/libexec/access-os-waytray-supervise'
        subprocess.run(['sh',str(supervisor)],env=self.env,check=True,timeout=5)
        self.assertEqual(log.read_text().count('client\n'),1)
        log.write_text('')
        self.mock('pgrep','printf "pgrep %s\\n" "$*" >> "$MOCK_LOG"\ncase "$*" in *waylock*) [ -f "$MOCK_LOG.lock" ] && exit 1; touch "$MOCK_LOG.lock"; exit 0;; *) exit 1;; esac\n')
        self.mock('sleep','printf "sleep %s\\n" "$*" >> "$MOCK_LOG"\n')
        self.mock('waytray','printf "client\\n" >> "$MOCK_LOG"\nif [ -f "$MOCK_LOG.lock" ]; then kill -TERM "$PPID"; fi\n')
        p=subprocess.run(['sh',str(supervisor)],env=self.env,timeout=5)
        self.assertEqual(p.returncode,-15)
        lines=log.read_text().splitlines()
        self.assertEqual(lines.count('client'),2)
        self.assertIn('sleep 2',lines)
        self.assertIn('sleep 1',lines)

if __name__ == '__main__': unittest.main(verbosity=2)
