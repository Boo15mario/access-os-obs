"""Exercise spec install commands without host RPM or installation."""
from pathlib import Path
import subprocess
B=Path('/home/hermes/parity89-work')
O=B/'home:Boo15mario:AccessOS/access-os-config-wm'
S=B/'local-check/access-os-config-wm-0.1.0'
text=(O/'access-os-config-wm.spec').read_text().split('%install\n',1)[1].split('\n%check',1)[0]
macros={'buildroot':str(S/'buildroot'),'_sysconfdir':'/etc','_prefix':'/usr','_libexecdir':'/usr/libexec','_unitdir':'/usr/lib/systemd/system','_userunitdir':'/usr/lib/systemd/user','_datadir':'/usr/share','_bindir':'/usr/bin','_presetdir':'/usr/lib/systemd/system-preset'}
for key,value in macros.items():text=text.replace('%{'+key+'}',value)
assert '%{' not in text
subprocess.run(['bash','-ex','-c',text],cwd=S,check=True)
