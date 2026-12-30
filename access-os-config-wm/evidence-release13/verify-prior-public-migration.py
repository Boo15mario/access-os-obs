from pathlib import Path
import json, os, subprocess, tempfile, hashlib
from verify_rpm_support import load
base=Path('/home/hermes/plugin-release13-work')
_,old,_=load(base/'before.rpm')
_,new,_=load(base/'built.rpm')
with tempfile.TemporaryDirectory(dir=base) as temp:
    root=Path(temp);home=root/'home';home.mkdir();share=root/'share';migs=share/'wm-hyprland/migrations';migs.mkdir(parents=True)
    migration='2026123001-hypr-access-autostart.sh'
    for path,data in new.items():
        prefix='usr/share/access-os/wm-hyprland/migrations/'
        if path.startswith(prefix) and path.endswith('.sh'):
            (migs/Path(path).name).write_bytes(data)
    runner=root/'runner'
    runner.write_bytes(new['usr/libexec/access-os-wm-migrate'].replace(b'/usr/share/access-os',str(share).encode()))
    dest=home/'cfg/hypr/accessos/autostart.lua';dest.parent.mkdir(parents=True)
    previous=old['usr/etc/skel/.config/hypr/accessos/autostart.lua'];dest.write_bytes(previous)
    oldids=sorted(Path(p).name for p in old if p.startswith('usr/share/access-os/wm-hyprland/migrations/') and p.endswith('.sh'))
    done=home/'state/access-os/wm-hyprland/migrations.done';done.parent.mkdir(parents=True);done.write_text(''.join(x+'\n' for x in oldids))
    env=dict(os.environ,HOME=str(home),XDG_CONFIG_HOME=str(home/'cfg'),XDG_STATE_HOME=str(home/'state'))
    subprocess.run(['bash',str(runner),'hyprland'],env=env,check=True)
    anchor=b'    hl.exec_cmd("/usr/libexec/access-os-hyprland-seed")\n'
    call=b'    hl.exec_cmd("/usr/libexec/access-os-hypr-access-load")\n'
    assert previous.count(anchor)==1
    assert dest.read_bytes()==previous.replace(anchor,anchor+call)
    backups=list(dest.parent.glob('autostart.lua.bak.*'));assert len(backups)==1 and backups[0].read_bytes()==previous
    assert done.read_text().splitlines()==oldids+[migration]
    snapshot={p.name:p.read_bytes() for p in dest.parent.iterdir()}
    subprocess.run(['bash',str(runner),'hyprland'],env=env,check=True)
    assert snapshot=={p.name:p.read_bytes() for p in dest.parent.iterdir()}
    assert done.read_text().splitlines()==oldids+[migration]
    out={'baseline':'freshly downloaded public 0.1.0-13.1 RPM','migration_source':'built 0.1.0-15.1 RPM','actual_prior_public_autostart_upgraded':True,'original_sha256':hashlib.sha256(previous).hexdigest(),'new_sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'exact_backup_bytes':True,'only_single_loader_line_added':True,'prior_done_ids':oldids,'new_done_id':migration,'runner_idempotent':True}
    (base/'prior-public-migration-proof.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
