from pathlib import Path
import subprocess, tarfile, difflib
B=Path('/home/hermes/parity89-work')
O=B/'home:Boo15mario:AccessOS/access-os-config-wm'
F=B/'fedora'
def upstream(path):
    return subprocess.check_output(['git','-C',str(F),'show','9e868a0:'+path],text=True)
changes=[]
p='wm/usr/bin/access-os'; old=upstream(p); new=old.replace('exec waylock','exec access-os-waylock')
changes.extend(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='a/release9/'+p,tofile='b/release9/'+p))
# Keep the existing SUSE session ownership policy in the newly added restore
# default without changing the installed, previous-edition skeleton or runtime.
p='wm/usr/share/access-os/wm/defaults/miracle-wm/config.yaml'; old=upstream(p); new=old
keys={'SPACE':'space','ENTER':'Return','VOLUMEUP':'XF86AudioRaiseVolume','VOLUMEDOWN':'XF86AudioLowerVolume','MUTE':'XF86AudioMute','BRIGHTNESSUP':'XF86MonBrightnessUp','BRIGHTNESSDOWN':'XF86MonBrightnessDown'}
import re
new=re.sub(r'key: KEY_(\w+)',lambda m:'key: '+keys.get(m[1],m[1].lower()),new)
new=new.replace('command: waylock','command: access-os-waylock')
a=new.index('  # Access OS panel (wayshell).',new.index('startup_apps:'))
z=new.index('\nborder:',a)
new=new[:a]+'  # Preserve SUSE namespaced service supervision and environment lifetime.\n  - command: /usr/libexec/access-os-wm-session\n    restart_on_death: false\n'+new[z:]
changes.extend(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='a/release9/'+p,tofile='b/release9/'+p))
(O/'access-os-config-wm-release9-suse.patch').write_text(''.join(changes))
