from pathlib import Path
import json, os, re, shutil, subprocess, tarfile, hashlib
base=Path('/home/hermes/plugin-release13-work')
pkg=base/'copr-git/access-os-config-wm'
prep=base/'copr-preflight'; prep.mkdir(exist_ok=True)
archive=pkg/'access-os-config-wm-0.1.0.tar.gz'
with tarfile.open(archive) as t: t.extractall(prep,filter='data')
src=prep/'access-os-config-wm-0.1.0'
root=prep/'buildroot'; root.mkdir(exist_ok=True)
spec=(pkg/'access-os-config-wm.spec').read_text()
def section(name):
    return re.split(r'^%(?:prep|build|install|check|post|postun|files|changelog)(?:\s.*)?$',spec,flags=re.M)[1:] if False else re.search(r'^%'+name+r'\s*\n(.*?)(?=^%(?:prep|build|install|check|post|postun|files|changelog)(?:\s|$)|\Z)',spec,re.M|re.S).group(1)
macros={'buildroot':str(root),'name':'access-os-config-wm','version':'0.1.0','_datadir':'/usr/share','_presetdir':'/usr/lib/systemd/system-preset'}
def expand(text):
    for k,v in macros.items():text=text.replace('%{'+k+'}',v)
    assert '%{' not in text,text
    return text
for name in ['install','post','postun']:
    text=expand(section(name))
    subprocess.run(['sh','-n'],input=text,text=True,check=True)
subprocess.run(['bash','-ec',expand(section('install'))],cwd=src,check=True)
files=[expand(line.strip()) for line in section('files').splitlines() if line.strip() and not line.startswith(('%license','%doc','#'))]
actual=sorted('/'+str(p.relative_to(root)) for p in root.rglob('*') if p.is_file())
assert sorted(files)==actual,(set(files)-set(actual),set(actual)-set(files))
checks={}
for source,dest in [('wm-hyprland/usr/libexec/access-os-hypr-access-load','usr/libexec/access-os-hypr-access-load'),('wm-hyprland/usr/share/access-os/wm-hyprland/migrations/2026123001-hypr-access-autostart.sh','usr/share/access-os/wm-hyprland/migrations/2026123001-hypr-access-autostart.sh')]:
    p=root/'usr/share/access-os-config-wm'/dest
    assert p.read_bytes()==(src/source).read_bytes()
    assert p.stat().st_mode & 0o777 == 0o755
    assert '/'+dest+' 0755' in section('post')
    assert 'rm -f /'+dest+' || :' in section('postun')
    checks[dest]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'exact_source_bytes':True,'mode':'0755','placement_and_erase':True}
for dest,source in [('etc/skel/.config/hypr/accessos/autostart.lua','wm-hyprland/etc/skel/.config/hypr/accessos/autostart.lua'),('usr/share/access-os/wm-hyprland/defaults/hypr/accessos/autostart.lua','wm-hyprland/usr/share/access-os/wm-hyprland/defaults/hypr/accessos/autostart.lua')]:
    assert (root/'usr/share/access-os-config-wm'/dest).read_bytes()==(src/source).read_bytes()
subprocess.run(['python3','tests/test-release13.py'],cwd=src,check=True)
subprocess.run(['make','-n','-f','.copr/Makefile','srpm','outdir='+str(prep/'srpm')],cwd=pkg,check=True)
out={'upstream_commit':'9e36e2719112f3400c470c497c0fee7b7729d758','source_archive_sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),'archive_prefix':'access-os-config-wm-0.1.0/','installed_and_enumerated_files':len(actual),'all_installed_files_enumerated':True,'scriptlet_syntax':True,'scriptlets_executed':False,'new_payload':checks,'srpm_built':False,'copr_submitted':False}
(pkg/'STAGING-VERIFICATION.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
