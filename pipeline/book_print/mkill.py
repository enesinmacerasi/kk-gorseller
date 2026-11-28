import json, glob, sys
from illus import *
from specs import K, B
R=[]
for f in sorted(glob.glob('out/r*.json')): R+=json.load(open(f))
R.sort(key=lambda r:r['n'])
BN=json.load(open('out/bonus.json'))
themes=[("bordo",(150,40,48),CORAL),("komur",(46,44,40),LIME)]
discs_b=[(150,40,48),(186,70,60),(140,34,44)]
discs_k=[(52,50,46),(64,74,40),(70,46,40)]
def mk(items, which):
    for r in items:
        n=r['n']; spec=(K if which=='K' else B)[n]
        th = "bordo" if n%2 else "komur"
        disc = (discs_b if th=="bordo" else discs_k)[n%3]
        num = CORAL if th=="bordo" else LIME
        lab = f"{n:02d}" if which=='K' else f"B{n:02d}"
        img = page(lab, r['name'], spec[0], spec[1], spec[2], spec[3], th, disc, num, n)
        img.save(f"ill/{which}{n:03d}.jpg", quality=90, dpi=(300,300))
sel = sys.argv[1:] 
if sel: 
    ids=set(int(x) for x in sel); mk([r for r in R if r['n'] in ids],'K')
else:
    mk(R,'K'); mk(BN,'B')
print("ok")
