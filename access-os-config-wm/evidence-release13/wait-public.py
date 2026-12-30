from pathlib import Path
import urllib.request, urllib.error, time, json, hashlib
base=Path('/home/hermes/plugin-release13-work')
root='https://download.opensuse.org/repositories/home:/Boo15mario:/AccessOS/openSUSE_Tumbleweed/'
for attempt in range(121):
    try:
        records=[]
        for stem,local in [('access-os-config-wm','public.rpm'),('access-os-config-wm-branding-access-os','public-branding.rpm')]:
            url=root+'noarch/'+stem+'-0.1.0-15.1.noarch.rpm'
            with urllib.request.urlopen(url,timeout=60) as r:
                data=r.read(); resolved=r.url
            (base/local).write_bytes(data)
            records.append({'url':url,'resolved_url':resolved,'local':local,'sha256':hashlib.sha256(data).hexdigest(),'size':len(data)})
        (base/'public-download.json').write_text(json.dumps({'downloaded_utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'packages':records},indent=2)+'\n')
        print('PUBLIC RPMs downloaded',json.dumps(records),flush=True)
        break
    except (OSError,urllib.error.URLError) as e:
        print(time.strftime('%H:%M:%S',time.gmtime()),'attempt',attempt,str(e),flush=True)
        if attempt==120:raise SystemExit(1)
        time.sleep(15)
