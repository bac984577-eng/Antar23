#!/usr/bin/env python3
"""python3 najma_tool.py unpack  -> src/ (code.html قابل للتعديل)
python3 najma_tool.py pack    -> يعيد بناء part1 و part2"""
import sys,re,json,gzip,os
P=['najma-app.html.gz.part1','najma-app.html.gz.part2']
V=re.compile(r'(<script[^>]*id="v-ar"[^>]*>)(.*?)(</script>)',re.S)
B=re.compile(r'[A-Za-z0-9+/=]{2000,}')
def rd(f): return open(f,encoding='utf-8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf-8',newline='').write(t)
if sys.argv[1:]==['unpack']:
    s=gzip.decompress(b''.join(open(p,'rb').read() for p in P)).decode()
    m=V.search(s);h=json.loads(m.group(2));A=[]
    def keep(x): A.append(x.group());return '__B64_%d__'%(len(A)-1)
    os.makedirs('src',exist_ok=True)
    wr('src/code.html',B.sub(keep,h))
    wr('src/shell.html',B.sub(keep,s[:m.start(2)]+'__APP__'+s[m.end(2):]))
    wr('src/assets.json',json.dumps(A))
elif sys.argv[1:]==['pack']:
    A=json.loads(rd('src/assets.json'))
    put=lambda t:re.sub(r'__B64_(\d+)__',lambda x:A[int(x[1])],t)
    h=json.dumps(put(rd('src/code.html')),ensure_ascii=False).replace('<','\\u003c')
    z=gzip.compress(put(rd('src/shell.html')).replace('__APP__',h).encode(),9,mtime=0)
    n=(len(z)+1)//2
    open(P[0],'wb').write(z[:n]);open(P[1],'wb').write(z[n:])
    print([len(z[:n]),len(z[n:])])
else: print(__doc__)
