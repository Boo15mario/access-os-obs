import urllib.request, urllib.error, time, json
from pathlib import Path
from datetime import datetime, timezone
base=Path('/home/hermes/release12-work')
repo='https://download.opensuse.org/repositories/home:/Boo15mario:/AccessOS/openSUSE_Tumbleweed/'
for attempt in range(31):
    stamp=datetime.now(timezone.utc).isoformat()
    try:
        name='access-os-config-wm-0.1.0-13.1.noarch.rpm'
        with urllib.request.urlopen(repo+'noarch/'+name,timeout=45) as r:
            data=r.read(); (base/name).write_bytes(data)
            record={'at':stamp,'public_url':repo+'noarch/'+name,'resolved_url':r.url,'size':len(data)}
        name='access-os-config-wm-branding-access-os-0.1.0-13.1.noarch.rpm'
        with urllib.request.urlopen(repo+'noarch/'+name,timeout=45) as r:
            data=r.read();(base/name).write_bytes(data)
            record['branding']={'public_url':repo+'noarch/'+name,'resolved_url':r.url,'size':len(data)}
        (base/'public-download.json').write_text(json.dumps(record,indent=2)+'\n')
        print(stamp,'PUBLIC DOWNLOAD COMPLETE',flush=True)
        break
    except Exception as e:
        print(stamp,type(e).__name__,str(e),flush=True)
        if attempt==30: raise SystemExit(2)
        time.sleep(30)
