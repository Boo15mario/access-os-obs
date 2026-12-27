#!/usr/bin/env python3
"""Verify public metadata checksums, RPM provenance, pinned payload and preservation."""
import datetime
import gzip
import hashlib
import io
import json
from pathlib import Path
import tarfile
import urllib.request
import xml.etree.ElementTree as ET
import rpmfile

B=Path('/home/hermes/parity89-work')
O=B/'home:Boo15mario:AccessOS/access-os-config-wm'
S=B/'local-check/access-os-config-wm-0.1.0'
REPO='https://download.opensuse.org/repositories/home:/Boo15mario:/AccessOS/openSUSE_Tumbleweed/'
record=json.loads((B/'SOURCE-RECORD.json').read_text())
NS={'r':'http://linux.duke.edu/metadata/repo','c':'http://linux.duke.edu/metadata/common'}
def fetch(url):
    with urllib.request.urlopen(url, timeout=90) as r: return r.read(),r.geturl()
def checked(data,node):
    assert hashlib.new(node.get('type'),data).hexdigest()==node.text
repomd,_=fetch(REPO+'repodata/repomd.xml')
root=ET.fromstring(repomd)
primary=root.find('r:data[@type="primary"]',NS)
href=primary.find('r:location',NS).get('href')
data,_=fetch(REPO+href)
checked(data,primary.find('r:checksum',NS))
assert href.endswith('.gz'),href
primary_xml=gzip.decompress(data)
assert primary.find('r:open-checksum',NS) is not None
checked(primary_xml,primary.find('r:open-checksum',NS))
packages=ET.fromstring(primary_xml).findall('c:package',NS)
(B/'public-primary.xml.gz').write_bytes(data)
results=[]
for name in ['access-os-config-wm','access-os-config-wm-branding-access-os']:
    found=[p for p in packages if p.findtext('c:name',namespaces=NS)==name and p.findtext('c:arch',namespaces=NS)=='noarch']
    assert len(found)==1,(name,len(found))
    pkg=found[0]
    location=pkg.find('c:location',NS).get('href')
    assert location.startswith('noarch/') and location.endswith('.noarch.rpm'),location
    binary,final=fetch(REPO+location)
    checked(binary,pkg.find('c:checksum',NS))
    rpm=rpmfile.open(fileobj=io.BytesIO(binary))
    headers={key:rpm.headers[key].decode() for key in ['name','version','release','arch','disturl']}
    assert headers['name']==name and headers['version']=='0.1.0' and headers['arch']=='noarch',headers
    assert headers['disturl']==f"obs://build.opensuse.org/home:Boo15mario:AccessOS/openSUSE_Tumbleweed/{record['obs_srcmd5']}-access-os-config-wm",headers
    members={m.name.removeprefix('./'):m for m in rpm.getmembers()}
    h=rpm.headers
    assert h['filedigestalgo']==8,h['filedigestalgo']
    digests={(h['dirnames'][h['dirindexes'][i]]+h['basenames'][i]).decode().lstrip('/'):h['filemd5s'][i].decode() for i in range(len(h['basenames']))}
    for path,m in members.items():
        if digests[path]:assert hashlib.sha256(rpm.extractfile(m).read()).hexdigest()==digests[path],path
    def content(path):return rpm.extractfile(members[path]).read()
    matches=[]
    for path in (S/'buildroot').rglob('*'):
        if path.is_file():
            dest=path.relative_to(S/'buildroot').as_posix()
            is_brand=dest.startswith('etc/greetd/') or dest.startswith('usr/lib/systemd/system/greetd.service.d/')
            if is_brand != (name.endswith('branding-access-os')):continue
            assert dest in members,dest
            assert content(dest)==path.read_bytes(),dest
            matches.append(dest)
    if name=='access-os-config-wm':
        assert not any(p.startswith('etc/skel/') for p in members)
        # Every new Hyprland byte must match the pinned, unpatched archive.
        with tarfile.open(O/'access-os-config-release9-9e868a0.tar.gz') as tar:
            for member in tar.getmembers():
                p=member.name
                if not member.isfile() or not p.startswith('release9/wm-hyprland/'):continue
                rel=p.removeprefix('release9/wm-hyprland/')
                if rel.startswith('etc/skel/'):dest='usr/'+rel
                elif rel.startswith('usr/'):dest=rel
                else:continue
                assert content(dest)==tar.extractfile(member).read(),dest
        assert b'hl.exec_cmd("wayclip")' in content('usr/etc/skel/.config/hypr/accessos/autostart.lua')
        assert b'hl.exec_cmd("wayclip-daemon")' in content('usr/etc/skel/.config/hypr/accessos/autostart.lua')
        # New restore defaults use patched SUSE integration, original runtime unchanged.
        assert content('usr/etc/skel/.config/miracle-wm/config.yaml')==(S/'wm/etc/skel/.config/miracle-wm/config.yaml').read_bytes()
        for sound in ['login.wav','system-boot.oga','system-shutdown.oga']:
            with tarfile.open(O/'access-os-config-wm-0.1.0.tar.gz') as tar:
                expected=tar.extractfile('access-os-config-wm-0.1.0/wm/usr/share/sounds/access-os/'+sound).read()
            assert content('usr/share/sounds/access-os/'+sound)==expected
        requires=[x.decode() if isinstance(x,bytes) else x for x in rpm.headers.get('requirename',[])]
        for req in ['hyprland','hypridle','caja','access-os-waylock','python3-gobject','typelib-1_0-Gtk-4_0']:
            assert req in requires,(req,requires)
        assert b'glib-compile-schemas /usr/share/glib-2.0/schemas' in rpm.headers['postin']
        assert b'glib-compile-schemas /usr/share/glib-2.0/schemas' in rpm.headers['postun']
    else:
        assert b'user = "greeter"' in content('etc/greetd/access-os-wm.toml')
        assert 'etc/greetd/config.toml' not in members
        requires=[x.decode() if isinstance(x,bytes) else x for x in rpm.headers.get('requirename',[])]
        assert 'greetd-branding-access-os' in requires
    # Compare every old payload byte, mode, owner and config flag to R7's public RPM.
    old_path=Path('/home/hermes/hyprland-finish-config')/(name+'-0.1.0-10.1.noarch.rpm')
    old_rpm=rpmfile.open(str(old_path))
    for tag in ['prein','postin','preun','postun']:
        assert old_rpm.headers.get(tag)==rpm.headers.get(tag),tag
    old_members={m.name.removeprefix('./'):m for m in old_rpm.getmembers()}
    permitted={
      'usr/bin/access-os', 'usr/libexec/access-os-hotkeys',
      'usr/libexec/access-os-wm-migrate', 'usr/libexec/access-os-hyprland-seed',
      'usr/share/access-os/wm/README.md',
      'usr/share/access-os/wm-hyprland/migrations/README.md',
      'usr/etc/skel/.config/hypr/accessos/autostart.lua',
      'usr/etc/skel/.config/hypr/accessos/bindings.lua',
      'usr/share/access-os/wm-hyprland/defaults/hypr/accessos/autostart.lua',
      'usr/share/access-os/wm-hyprland/defaults/hypr/accessos/bindings.lua',
    } if name=='access-os-config-wm' else set()
    added={'usr/share/access-os/wm-hyprland/migrations/2026122701-fix-panel-bindings.sh'} if permitted else set()
    assert set(members)==set(old_members)|added,(set(members)-set(old_members),set(old_members)-set(members))
    preserved=[]; changed=[]
    for path,old_member in old_members.items():
        assert members[path].mode==old_member.mode,path
        old_content=old_rpm.extractfile(old_member).read()
        if old_content!=content(path):
            assert path in permitted,path
            changed.append(path)
        else:preserved.append(path)
    assert set(changed)==permitted,(changed,permitted)
    def attrs(r):
        h=r.headers
        return { (h['dirnames'][h['dirindexes'][i]]+h['basenames'][i]).decode().lstrip('/'):
                 {k:h[k][i] for k in ['filemodes','fileusername','filegroupname','fileflags']}
                 for i in range(len(h['basenames'])) }
    old_attrs=attrs(old_rpm); new_attrs=attrs(rpm)
    for path in old_attrs:
        assert old_attrs[path]==new_attrs[path],(path,old_attrs[path],new_attrs[path])
    if added:
        for path in added:assert members[path].mode & 0o777==0o755,path
    (B/location.split('/')[-1]).write_bytes(binary)
    results.append({'public_url':REPO+location,'download_url':final,'sha256':hashlib.sha256(binary).hexdigest(),'size':len(binary),'headers':headers,'repo_checksum_verified':True,'header_file_sha256_verified':True,'rpm_scriptlets_preserved':True,'all_simulated_install_file_bytes_match':matches,'requires':requires,'all_old_file_attributes_preserved':True,'old_payload_files_byte_identical':preserved,'old_payload_files_intentionally_changed':changed,'new_payload_files':sorted(added),'payload':list(members)})
    (B/(name+'-primary.xml')).write_bytes(ET.tostring(pkg))
evidence={'verified_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'obs_revision':record['obs_revision'],'obs_srcmd5':record['obs_srcmd5'],'fedora_commit':record['fedora_commit'],'target_release':'Fedora Releases 8 and 9 only; OBS release number independently generated','primary_checksum_verified':True,'primary_href':href,'primary_checksum':{'type':primary.find('r:checksum',NS).get('type'),'value':primary.findtext('r:checksum',namespaces=NS)},'primary_open_checksum_verified':True,'repomd_revision':root.findtext('r:revision',namespaces=NS),'public_repo':REPO,'packages':results,'checks':['all Hyprland installed bytes equal pinned 9e868a0 archive','original MiracleWM runtime/skeleton and sounds preserved','all added Release 5/6 payload bytes equal prepared source','SUSE vendor skeleton, branding split and lock naming retained','Release 8 daemon-first autostart and Release 9 panel/CLI/migration changes included','dependency and schema scriptlet headers checked'],'limitations':['No image build or installed session/Orca/idle/lock/audio runtime testing','No installed-session acceptance testing performed','Existing MiracleWM runtime remains unchanged; migration runner callable but not injected into old skeleton']}
(B/'public-repomd.xml').write_bytes(repomd)
(B/'PUBLICATION.json').write_text(json.dumps(evidence,indent=2)+'\n')
print(json.dumps({'obs_revision':evidence['obs_revision'],'obs_srcmd5':evidence['obs_srcmd5'],'packages':[{k:p[k] for k in ['public_url','sha256','headers']} for p in results],'checks':evidence['checks']},indent=2))
