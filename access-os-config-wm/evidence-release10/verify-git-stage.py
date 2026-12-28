"""Check Git package source bytes and preservation against exact OBS record."""
from pathlib import Path
import hashlib, json, subprocess
B=Path(__file__).resolve().parent
G=B/'git'
P=G/'access-os-config-wm'
record=json.loads((P/'SOURCE-RECORD.json').read_text())
checked=[]
for row in record['source_files']:
    path='access-os-config-wm/'+row['name']
    data=subprocess.check_output(['git','-C',str(G),'show',':'+path])
    assert hashlib.sha256(data).hexdigest()==row['sha256'],path
    assert data==(B/'obs'/row['name']).read_bytes(),path
    checked.append(path)
for name in ['access-os-config-wm-suse.patch','access-os-config-wm-session.patch','access-os-config-wm-runtime.patch','access-os-config-wm-0.1.0.tar.gz','test-integration.py']:
    path='access-os-config-wm/'+name
    assert subprocess.check_output(['git','-C',str(G),'show','HEAD:'+path])==(P/name).read_bytes(),path
patch=(P/'access-os-config-wm-release10-suse.patch').read_bytes()
old=subprocess.check_output(['git','-C',str(G),'show','HEAD:access-os-config-wm/access-os-config-wm-release9-suse.patch'])
assert patch==old.replace(b'release9/',b'release10/')
paths=subprocess.check_output(['git','-C',str(G),'diff','--cached','--name-only'],text=True).splitlines()
assert all(p.startswith('access-os-config-wm/') for p in paths)
pub=json.loads((P/'PUBLICATION.json').read_text())
assert pub['obs_srcmd5']==record['obs_srcmd5']
assert len(pub['migration_files_verified'])==2
print(json.dumps({'source_files_checked':len(checked),'all_staged_source_bytes_match_obs':True,'original_sources_and_patches_preserved':True,'regenerated_patch_equals_r9_except_prefix':True,'all_changes_limited_to_package_dir':True,'obs_revision':record['obs_revision'],'obs_srcmd5':record['obs_srcmd5']},indent=2))
