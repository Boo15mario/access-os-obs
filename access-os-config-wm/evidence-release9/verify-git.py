#!/usr/bin/env python3
"""Verify pushed git package bytes, exact ref and binary-safe GitHub API blobs."""
import base64
import hashlib
import json
from pathlib import Path
import subprocess
B=Path(__file__).resolve().parent
G=B/'git'
def git(*args):return subprocess.check_output(['git','-C',str(G),*args],stdin=subprocess.DEVNULL,timeout=90)
commit=git('rev-parse','HEAD').decode().strip()
remote=git('ls-remote','origin','refs/heads/main').decode().split()[0]
assert remote==commit,(remote,commit)
git('fetch','origin','main')
assert git('rev-parse','origin/main').decode().strip()==commit
paths=git('ls-tree','-r','--name-only',commit,'access-os-config-wm').decode().splitlines()
records=[]
for path in paths:
    data=git('show','origin/main:'+path)
    assert data==(G/path).read_bytes(),path
    records.append({'path':path,'sha256':hashlib.sha256(data).hexdigest(),'exact_remote_bytes':True})
record=json.loads((B/'SOURCE-RECORD.json').read_text())
api=[]
for source in record['source_files']:
    path='access-os-config-wm/'+source['name']
    sha=git('rev-parse',commit+':'+path).decode().strip()
    response=json.loads(subprocess.check_output(['gh','api','repos/Boo15mario/access-os-obs/git/blobs/'+sha],stdin=subprocess.DEVNULL,timeout=90))
    assert response['encoding']=='base64'
    data=base64.b64decode(response['content'])
    assert data==(G/path).read_bytes(),path
    assert hashlib.sha256(data).hexdigest()==source['sha256'],path
    api.append({'path':path,'blob_sha':sha,'sha256':source['sha256'],'api_exact_bytes':True})
result={'repo':'Boo15mario/access-os-obs','branch':'main','commit':commit,
        'ls_remote_exact':True,'fetched_remote_files':records,'github_api_source_blobs':api}
(B/'git-readback.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'commit':commit,'remote_files_verified':len(records),'api_source_blobs_verified':len(api)},indent=2))
