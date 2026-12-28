from pathlib import Path
import json, hashlib, rpmfile
B=Path(__file__).resolve().parent
p=json.loads((B/'PUBLICATION.json').read_text())
r=rpmfile.open(str(B/'access-os-config-wm-0.1.0-12.1.noarch.rpm'))
m={x.name.removeprefix('./'):x for x in r.getmembers()}
p['public_listing_url']=p['public_repo']+'noarch/?jsontable'
p['migration_files_verified']=[]
for tree in ['wm','wm-hyprland']:
    path='usr/share/access-os/'+tree+'/migrations/2026122801-ocean-sound-theme.sh'
    data=r.extractfile(m[path]).read()
    p['migration_files_verified'].append({'path':'/'+path,'sha256':hashlib.sha256(data).hexdigest(),'size':len(data),'mode':oct(m[path].mode & 0o777),'matches_pinned_source':data==(B/'local-check/access-os-config-wm-0.1.0/release10'/tree/path).read_bytes()})
assert all(x['matches_pinned_source'] for x in p['migration_files_verified'])
(B/'PUBLICATION.json').write_text(json.dumps(p,indent=2)+'\n')
print('Public payload counts:',[(x['headers']['name'],len(x['old_payload_files_byte_identical']),len(x['new_payload_files'])) for x in p['packages']])
print(json.dumps(p['migration_files_verified'],indent=2))
