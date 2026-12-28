#!/usr/bin/env python3
"""Read OBS exact-revision bytes back and compare every source file."""
import hashlib
import json
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET
B=Path('/home/hermes/ocean-wm-work')
O=B/'obs'
OSC='/home/hermes/tools/osc-venv/bin/osc'
def api(path):
    return subprocess.check_output([OSC,'api',path],stdin=subprocess.DEVNULL,timeout=90)
data=api('/source/home:Boo15mario:AccessOS/access-os-config-wm')
root=ET.fromstring(data)
rev=root.get('rev')
records=[]
for e in root.findall('entry'):
    name=e.get('name')
    remote=api('/source/home:Boo15mario:AccessOS/access-os-config-wm/'+name+'?rev='+rev)
    local=(O/name).read_bytes()
    assert remote==local,name
    assert hashlib.md5(remote).hexdigest()==e.get('md5'),name
    records.append({'name':name,'size':len(remote),'md5':e.get('md5'),'sha256':hashlib.sha256(remote).hexdigest(),'remote_bytes_equal':True})
result={'obs_project':'home:Boo15mario:AccessOS','obs_package':'access-os-config-wm','obs_revision':rev,'obs_srcmd5':root.get('srcmd5'),'fedora_commit':'732567e79b4cd4802ced030aa16f2c913bd763c1','fedora_release':'10 (including Releases 5 through 9)' ,'source_files':records}
(B/'remote-source-directory.xml').write_bytes(data)
(B/'SOURCE-RECORD.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))