import sys,json
# tekshiruv: tg/words/dNN.tsv 40 qator, 5 ustun, takror yo'q
import pathlib
seen={};bad=0
for n in range(1,31):
    p=pathlib.Path(__file__).parent/"words"/f"d{n:02d}.tsv"
    if not p.exists(): continue
    rows=[l.split("|") for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
    if len(rows)!=40 or any(len(r)!=5 for r in rows): print("BAD",p.name,len(rows),[i+1 for i,r in enumerate(rows) if len(r)!=5]);bad+=1
    for r in rows:
        if r[0] in seen: print("DUP",r[0],seen[r[0]],n);bad+=1
        seen[r[0]]=n
print("words",len(seen),"bad",bad)
