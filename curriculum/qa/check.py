# Usage: python3 qa/check.py .   (run from curriculum/) -- checks relative links and frontmatter keys.
import os,re,sys
root=sys.argv[1]; bad=[]; nofm=[]; files=[]
for d,_,fs in os.walk(root):
    for f in fs:
        if f.endswith('.md'): files.append(os.path.join(d,f))
for p in files:
    t=open(p).read()
    rel=os.path.relpath(p,root)
    if not rel.startswith('qa') and rel!='README.md' and not t.startswith('---\n'): nofm.append(rel)
    elif t.startswith('---\n'):
        fm=t.split('---\n')[1]
        for k in ['repo:','activity:','concepts:','gap_types:','status:']:
            if k not in fm: nofm.append(rel+' missing '+k)
    for m in re.finditer(r'\]\(([^)#\s]+)(#[^)]*)?\)',t):
        u=m.group(1)
        if u.startswith('http') or u.startswith('mailto'): continue
        if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(p),u))): bad.append(f'{rel} -> {u}')
print('files',len(files)); print('broken links',len(bad)); print('\n'.join(bad[:40])); print('frontmatter issues',len(nofm)); print('\n'.join(nofm[:40]))
