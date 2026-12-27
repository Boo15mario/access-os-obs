#!/usr/bin/env python3
"""Download actual OBS binary inventory, validate current provenance and install bytes."""
import hashlib
import io
import json
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET
import rpmfile
B=Path(__file__).resolve().parent
record=json.loads((B/'SOURCE-RECORD.json').read_text())
base='/build/home:Boo15mario:AccessOS/openSUSE_Tumbleweed/x86_64/access-os-config-wm'
osc='/home/hermes/tools/osc-venv/bin/osc'
def api(path):return subprocess.check_output([osc,'api',path],stdin=subprocess.DEVNULL,timeout=90)
root=ET.fromstring(api(base))
checks=[]
for node in root:
    name=node.get('filename')
    if not name.endswith('.noarch.rpm'):continue
    data=api(base+'/'+name)
    assert len(data)==int(node.get('size'))
    rpm=rpmfile.open(fileobj=io.BytesIO(data))
    disturl=rpm.headers['disturl'].decode()
    assert disturl.endswith('/'+record['obs_srcmd5']+'-access-os-config-wm'),disturl
    members={m.name.removeprefix('./'):m for m in rpm.getmembers()}
    count=0
    for p in (B/'local-check/access-os-config-wm-0.1.0/buildroot').rglob('*'):
        if not p.is_file():continue
        dest=p.relative_to(B/'local-check/access-os-config-wm-0.1.0/buildroot').as_posix()
        brand=dest.startswith('etc/greetd/') or dest.startswith('usr/lib/systemd/system/greetd.service.d/')
        if brand != ('branding-access-os' in name):continue
        assert rpm.extractfile(members[dest]).read()==p.read_bytes(),dest
        count+=1
    (B/'built').mkdir(exist_ok=True)
    (B/'built'/name).write_bytes(data)
    checks.append({'filename':name,'sha256':hashlib.sha256(data).hexdigest(),'disturl':disturl,'installed_files_checked':count})
assert len(checks)==2
(B/'BUILT.json').write_text(json.dumps(checks,indent=2)+'\n')
print(json.dumps(checks,indent=2))
