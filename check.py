"""Read-only check of existing upstream paths; never run plugin code."""
import hashlib,json,os,re,urllib.request,urllib.parse,zipfile,io
from pathlib import Path
from collections import defaultdict,Counter
rows=json.loads(Path('index.json').read_bytes())['sources']
assert 0<len(rows)<=4096 and len({x['key'].lower() for x in rows})==len(rows)
groups=defaultdict(list)
for row in rows:
    m=re.fullmatch(r'https://raw\.githubusercontent\.com/([\w.-]+/[\w.-]+)/([0-9a-f]{40})/(.+)',row['url'])
    assert m and re.fullmatch('[0-9a-f]{64}',row['sha256'])
    repo,commit,path=m.groups()
    groups[repo].append((row,urllib.parse.unquote(path)))
print(len(rows),'entries,',len(groups),'upstreams')
if __name__=='__main__' and '--check' in __import__('sys').argv:
    summary=[]
    failures=0
    for repo,entries in sorted(groups.items()):
        try:
            with urllib.request.urlopen('https://codeload.github.com/'+repo+'/zip/HEAD',timeout=90) as response:
                data=response.read(32*1024*1024+1)
            assert len(data)<=32*1024*1024
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                assert sum(i.file_size for i in z.infolist())<100*1024*1024
                base=z.namelist()[0].split('/')[0]+'/'
                names=set(z.namelist())
                for row,path in entries:
                    h=hashlib.sha256(z.read(base+path)).hexdigest() if base+path in names else ''
                    if h!=row['sha256']:
                        summary.append([repo,row['key'],'changed' if h else 'missing',z.comment.decode(),path,h])
        except Exception as e:
            failures+=1
            summary.append([repo,'','failed',type(e).__name__])
    print(Counter(r[2] for r in summary))
    for r in summary: print(json.dumps(r,ensure_ascii=True))
    if failures:raise SystemExit(1)
