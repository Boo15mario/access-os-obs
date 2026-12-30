from pathlib import Path
import tarfile, subprocess, os, shutil
base=Path('/home/hermes/plugin-release13-work')
pkg=base/'home:Boo15mario:AccessOS/access-os-config-wm'
prep=base/'local-preflight'
if prep.exists(): shutil.rmtree(prep)
prep.mkdir(exist_ok=True)
with tarfile.open(pkg/'access-os-config-wm-0.1.0.tar.gz') as t: t.extractall(prep,filter='data')
src=next(prep.glob('access-os-config-wm-*'))
with tarfile.open(pkg/'access-os-config-release13-d95a758.tar.gz') as t: t.extractall(src,filter='data')
for name in ['suse','session','runtime','release10-suse']:
    subprocess.run(['patch','-p1','--batch','-i',str(pkg/('access-os-config-wm-'+name+'.patch'))],cwd=src,check=True)
root=src/'buildroot'
root.mkdir(exist_ok=True)
spec=(pkg/'access-os-config-wm.spec').read_text().split('%install\n')[1].split('%check\n')[0]
macros={'buildroot':str(root),'_sysconfdir':'/etc','_prefix':'/usr','_libexecdir':'/usr/libexec','_unitdir':'/usr/lib/systemd/system','_userunitdir':'/usr/lib/systemd/user','_datadir':'/usr/share','_bindir':'/usr/bin','_presetdir':'/usr/lib/systemd/system-preset'}
for k,v in macros.items():spec=spec.replace('%{'+k+'}',v)
subprocess.run(['bash','-ec',spec],cwd=src,check=True)
env=dict(os.environ,ACCESS_OS_WM_SOURCE=str(src),ACCESS_OS_BUILDROOT=str(root))
for name in ['test-release9.py','test-release89.py','test-release10.py','test-release12.py','test-release13.py','test-integration.py']:
    args=['/home/hermes/hyprland-finish-config/venv/bin/python',str(pkg/name)]
    if name=='test-release9.py':
        args += ['Release9.test_payload_parity_and_modes','Release9.test_syntax','Release9.test_session_and_release10_autostart','Release9.test_seed_missing_only','Release9.test_migration_missing_modified_idempotent','Release9.test_restore_default_suse_integration']
    p=subprocess.run(args,cwd=src,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    (base/(name+'.preflight.log')).write_bytes(p.stdout)
    print(name,p.returncode,p.stdout.decode(errors='replace'))
    if p.returncode:raise SystemExit(p.returncode)
