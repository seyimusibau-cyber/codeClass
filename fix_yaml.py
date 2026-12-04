import re,glob,yaml,sys
def fix(path):
    raw=open(path).read(); m=re.match(r'^---\n(.*?)\n---\n',raw,re.S); head=m.group(1)
    try: yaml.safe_load(head); return False
    except Exception: pass
    out=[]
    for ln in head.split('\n'):
        mm=re.match(r'^(\s*(?:- )?(?:q|why|summary|title):\s)(.*)$',ln)
        if mm and mm.group(2) and mm.group(2)[0] not in '"\'':
            ln=mm.group(1)+"'"+mm.group(2).replace("'","''")+"'"
        out.append(ln)
    new='\n'.join(out); yaml.safe_load(new)
    open(path,'w').write(raw.replace(head,new,1)); return True
for f in sorted(glob.glob('content/*/*.md')):
    if fix(f): print('fixed',f)
