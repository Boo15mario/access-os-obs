from pathlib import Path
import json, hashlib, sys
import rpmfile
base=Path('/home/hermes/plugin-release13-work')
up=base/'upstream'
def load(p):
    with rpmfile.open(str(p)) as r:
        h=r.headers
        files={m.name.lstrip('./'):r.extractfile(m).read() for m in r.getmembers() if not m.isdir}
        meta={}
        for i,b in enumerate(h['basenames']):
            name=(h['dirnames'][h['dirindexes'][i]]+b).decode().lstrip('/')
            meta[name]={k:h[k][i].decode() if isinstance(h[k][i],bytes) else h[k][i] for k in ['filemodes','fileflags','fileusername','filegroupname']}
        return h,files,meta
path=base/sys.argv[1]
h,files,meta=load(path)
assert h['version']==b'0.1.0' and h['release']==b'15.1' and h['arch']==b'noarch'
assert b'91a2bcd53fbe0d56372af969c206a456' in h['disturl']
paths={'usr/libexec/access-os-hypr-access-load':'wm-hyprland/usr/libexec/access-os-hypr-access-load','usr/share/access-os/wm-hyprland/migrations/2026123001-hypr-access-autostart.sh':'wm-hyprland/usr/share/access-os/wm-hyprland/migrations/2026123001-hypr-access-autostart.sh','usr/etc/skel/.config/hypr/accessos/autostart.lua':'wm-hyprland/etc/skel/.config/hypr/accessos/autostart.lua','usr/share/access-os/wm-hyprland/defaults/hypr/accessos/autostart.lua':'wm-hyprland/usr/share/access-os/wm-hyprland/defaults/hypr/accessos/autostart.lua'}
checks={}
for dest,source in paths.items():
    assert files[dest]==(up/source).read_bytes(),dest
    mode=0o755 if dest.endswith('.sh') or dest.endswith('-load') else 0o644
    assert meta[dest]['filemodes'] & 0o777 == mode
    assert meta[dest]['fileusername']==meta[dest]['filegroupname']=='root'
    checks[dest]={'sha256':hashlib.sha256(files[dest]).hexdigest(),'size':len(files[dest]),'upstream':source,'exact_bytes':True,'mode':oct(mode)}
oldh,old,oldmeta=load(base/'before.rpm')
changed=sorted(k for k in old if k in files and old[k]!=files[k]); removed=sorted(set(old)-set(files));added=sorted(set(files)-set(old))
allowed={'usr/etc/skel/.config/hypr/accessos/autostart.lua','usr/share/access-os/wm-hyprland/defaults/hypr/accessos/autostart.lua','usr/share/doc/packages/access-os-config-wm/changelog.gz'}
assert set(changed)<=allowed,changed
assert not removed,removed
assert set(added)=={'usr/libexec/access-os-hypr-access-load','usr/share/access-os/wm-hyprland/migrations/2026123001-hypr-access-autostart.sh'},added
assert all(oldmeta[k]==meta[k] for k in oldmeta if k in meta),'old file metadata drift'
for k in ['prein','postin','preun','postun']:assert h[k]==oldh[k],k
assert any('hypr-access-announcer' in str(x) for x in h['requirename'])
out={'rpm':path.name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'version':h['version'].decode(),'release':h['release'].decode(),'disturl':h['disturl'].decode(),'checks':checks,'changed_existing':changed,'added':added,'removed':removed,'old_file_metadata_unchanged':True,'scriptlets_unchanged':True,'old_regular_files':len(old),'new_regular_files':len(files)}
(base/(path.name+'.verification.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
