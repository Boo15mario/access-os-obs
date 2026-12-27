#!/usr/bin/env python3
"""Prepare pinned archives, apply exact spec patches, install into local root, test."""
import json
from pathlib import Path
import subprocess
import sys
import tarfile
B=Path(__file__).resolve().parent
O=B/'home:Boo15mario:AccessOS/access-os-config-wm'
S=B/'local-check/access-os-config-wm-0.1.0'
(B/'local-check').mkdir(exist_ok=True)
with tarfile.open(O/'access-os-config-wm-0.1.0.tar.gz') as t:t.extractall(B/'local-check',filter='data')
with tarfile.open(O/'access-os-config-release9-9e868a0.tar.gz') as t:t.extractall(S,filter='data')
for name in ['suse','session','runtime','release9-suse']:
    subprocess.run(['patch','-p1','-i',str(O/('access-os-config-wm-'+name+'.patch'))],cwd=S,check=True)
subprocess.run([sys.executable,str(B/'local-install.py')],check=True)
import os
env=dict(os.environ,ACCESS_OS_WM_SOURCE=str(S),ACCESS_OS_BUILDROOT=str(S/'buildroot'))
# Strict Caja schema validation is intentionally left to the real Factory buildroot.
for name in ['test-integration.py','test-release89.py']:
    subprocess.run([sys.executable,str(O/name)],cwd=S,env=env,check=True)
import importlib.util, unittest
spec=importlib.util.spec_from_file_location('release9',O/'test-release9.py')
mod=importlib.util.module_from_spec(spec)
os.environ.update(env); spec.loader.exec_module(mod)
suite=unittest.TestSuite(mod.Release9(n) for n in unittest.defaultTestLoader.getTestCaseNames(mod.Release9) if n!='test_caja_schema_override_strict')
assert unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful()
# Independently compare every archive member with the pinned git tree.
files=0
with tarfile.open(O/'access-os-config-release9-9e868a0.tar.gz') as t:
    for m in t.getmembers():
        if m.isfile():
            p=m.name.removeprefix('release9/')
            expected=subprocess.check_output(['git','-C',str(B/'fedora'),'show','9e868a0:'+p])
            assert expected==t.extractfile(m).read(),p
            files+=1
(B/'archive-proof.json').write_text(json.dumps({'commit':'9e868a0de5a4bc71ef073d7d7c59ffa63af57f7e','all_files_match_git':True,'files':files},indent=2)+'\n')
print('Archive proof:',files,'files match pinned git')
