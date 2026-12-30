import rpmfile
def load(p):
    with rpmfile.open(str(p)) as r:
        h=r.headers
        files={m.name.lstrip('./'):r.extractfile(m).read() for m in r.getmembers() if not m.isdir}
        meta={}
        for i,b in enumerate(h['basenames']):
            name=(h['dirnames'][h['dirindexes'][i]]+b).decode().lstrip('/')
            meta[name]={k:h[k][i].decode() if isinstance(h[k][i],bytes) else h[k][i] for k in ['filemodes','fileflags','fileusername','filegroupname']}
        return h,files,meta
