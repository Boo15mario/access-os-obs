from pathlib import Path
import hashlib, json, sys
from verify_rpm_support import load
base=Path('/home/hermes/plugin-release13-work')
path=base/sys.argv[1]
h,files,meta=load(path)
oldh,old,oldmeta=load(Path('/home/hermes/release12-work/access-os-config-wm-branding-access-os-0.1.0-13.1.noarch.rpm'))
assert h['name']==b'access-os-config-wm-branding-access-os'
assert h['version']==b'0.1.0' and h['release']==b'15.1' and h['arch']==b'noarch'
assert b'91a2bcd53fbe0d56372af969c206a456' in h['disturl']
assert files==old and meta==oldmeta
out={'rpm':path.name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'version':'0.1.0','release':'15.1','disturl':h['disturl'].decode(),'regular_files_unchanged':len(files),'file_modes_owners_flags_unchanged':True}
(base/(path.name+'.verification.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
