from pathlib import Path
import subprocess, xml.etree.ElementTree as ET, hashlib, json
base=Path('/home/hermes/plugin-release13-work')
pkg=base/'home:Boo15mario:AccessOS/access-os-config-wm'
osc='/home/hermes/tools/osc-venv/bin/osc'
source='/source/home:Boo15mario:AccessOS/access-os-config-wm'
def api(path):
    return subprocess.run([osc,'api',path],stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=60,check=True).stdout
raw=api(source)
(base/'source-rev14.xml').write_bytes(raw)
d=ET.fromstring(raw)
assert d.attrib['rev']=='14',d.attrib
checks={}
for e in d.findall('entry'):
    n=e.attrib['name']; data=api(source+'/'+n+'?rev=14')
    assert data==(pkg/n).read_bytes(), n
    checks[n]={'sha256':hashlib.sha256(data).hexdigest(),'exact_bytes':True}
(base/'source-readback.json').write_text(json.dumps({'revision':d.attrib,'files':checks},indent=2)+'\n')
for path,name in [('/build/home:Boo15mario:AccessOS/_result?package=access-os-config-wm','build-result.xml'),('/build/home:Boo15mario:AccessOS/openSUSE_Tumbleweed/x86_64/access-os-config-wm/_log?nostream=1','obs-build.log'),('/build/home:Boo15mario:AccessOS/openSUSE_Tumbleweed/x86_64/access-os-config-wm','built-inventory.xml')]:
    (base/name).write_bytes(api(path))
print(json.dumps({'revision':d.attrib,'verified_files':len(checks)}))
