import json,hashlib,sys
from pathlib import Path
import rpmfile
base=Path('/home/hermes/release12-work')
up=base/'upstream'
def load(p):
    with rpmfile.open(str(p)) as r:
        h=r.headers
        members={m.name.lstrip('./'): r.extractfile(m).read() for m in r.getmembers() if not m.isdir}
        meta={}
        for i,b in enumerate(h['basenames']):
            name=(h['dirnames'][h['dirindexes'][i]]+b).decode().lstrip('/')
            meta[name]={k:(h[k][i].decode() if isinstance(h[k][i],bytes) else h[k][i]) for k in ['filemodes','fileflags','fileusername','filegroupname']}
        return h,members,meta
h,files,meta=load(base/sys.argv[1])
assert h['version']==b'0.1.0' and h['release']==b'13.1' and h['arch']==b'noarch'
assert b'997549e0f9fc0969258643ed445ea0c0' in h['disturl']
paths={'usr/libexec/access-os-waytray-supervise':'wm-hyprland/usr/libexec/access-os-waytray-supervise'}
for tree,names in [('wm',['2026122901-ocean-gsettings-repair.sh']),('wm-hyprland',['2026122901-ocean-gsettings-repair.sh','2026122902-fix-autostart-login-sound.sh','2026122903-fix-waytray-relaunch.sh'])]:
    for name in names:
        dest='usr/share/access-os/'+tree+'/migrations/'+name
        paths[dest]=tree+'/'+dest
for dest,source in paths.items():
    assert files[dest]==(up/source).read_bytes(),dest
    assert meta[dest]['filemodes'] & 0o777 == 0o755
    assert meta[dest]['fileusername']==meta[dest]['filegroupname']=='root'
oldh,old,oldmeta=load(base/'before.rpm')
changed=[k for k in old if k in files and old[k]!=files[k]]
removed=sorted(set(old)-set(files)); added=sorted(set(files)-set(old))
allowed={'usr/etc/skel/.config/hypr/accessos/autostart.lua','usr/share/access-os/wm-hyprland/defaults/hypr/accessos/autostart.lua','usr/share/doc/packages/access-os-config-wm/changelog.gz'}
assert set(changed)<=allowed,changed
assert not removed,removed
assert set(added)==set(paths),added
assert all(oldmeta[k]==meta[k] for k in oldmeta if k in meta),'metadata drift'
for key in ['prein','postin','preun','postun']: assert h[key]==oldh[key],key
checks={k:{'sha256':hashlib.sha256(files[k]).hexdigest(),'size':len(files[k]),'upstream':v,'exact_bytes':True,'mode':'0755'} for k,v in paths.items()}
out={'rpm':sys.argv[1],'rpm_sha256':hashlib.sha256((base/sys.argv[1]).read_bytes()).hexdigest(),'version':'0.1.0','release':'13.1','disturl':h['disturl'].decode(),'checks':checks,'changed_existing':changed,'removed':removed,'added':added,'old_file_modes_owners_flags_unchanged':True,'scriptlets_unchanged':True,'old_regular_files':len(old),'new_regular_files':len(files)}
print(json.dumps(out,indent=2))
(base/(sys.argv[1]+'.verification.json')).write_text(json.dumps(out,indent=2)+'\n')
