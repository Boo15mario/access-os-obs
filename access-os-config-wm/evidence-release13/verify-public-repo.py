import urllib.request,hashlib,gzip,json,xml.etree.ElementTree as ET
from pathlib import Path
base=Path('/home/hermes/plugin-release13-work')
repo='https://download.opensuse.org/repositories/home:/Boo15mario:/AccessOS/openSUSE_Tumbleweed/'
ns={'r':'http://linux.duke.edu/metadata/repo','p':'http://linux.duke.edu/metadata/common'}
def fetch(href):
    with urllib.request.urlopen(repo+href,timeout=90) as r:return r.read()
repomd=fetch('repodata/repomd.xml')
(base/'public-repomd.xml').write_bytes(repomd)
node=ET.fromstring(repomd).find("r:data[@type='primary']",ns)
href=node.find('r:location',ns).attrib['href']; compressed=fetch(href)
ch=node.find('r:checksum',ns)
assert hashlib.new(ch.attrib['type'],compressed).hexdigest()==ch.text
primary=gzip.decompress(compressed)
ch=node.find('r:open-checksum',ns)
assert hashlib.new(ch.attrib['type'],primary).hexdigest()==ch.text
(base/'public-primary.xml.gz').write_bytes(compressed)
packages=[]
for pkg in ET.fromstring(primary):
    name=pkg.find('p:name',ns).text
    if name not in ['access-os-config-wm','access-os-config-wm-branding-access-os']:continue
    if pkg.find('p:arch',ns).text != 'noarch':continue
    version=pkg.find('p:version',ns).attrib
    assert version['ver']=='0.1.0' and version['rel']=='15.1',version
    href=pkg.find('p:location',ns).attrib['href']
    path=base/Path(href).name
    if not path.exists():path.write_bytes(fetch(href))
    ch=pkg.find('p:checksum',ns)
    assert hashlib.new(ch.attrib['type'],path.read_bytes()).hexdigest()==ch.text
    packages.append({'name':name,'filename':path.name,'public_url':repo+href,'repodata_checksum_verified':True,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
assert len(packages)==2,packages
out={'obs_revision':15,'srcmd5':'91a2bcd53fbe0d56372af969c206a456','upstream_commit':'9e36e2719112f3400c470c497c0fee7b7729d758','parity_release':13,'rpm_version':'0.1.0','obs_generated_rpm_release':'15.1','public_repo':repo,'primary_href':node.find('r:location',ns).attrib['href'],'primary_compressed_and_open_checksum_verified':True,'packages':packages}
(base/'public-repodata-verification.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
