"""python3 tools/region_cost.py FrozenScenery .tmp/frozen.txt: what a region weighs, piece by piece. The second file comes from `sh tests/region.sh Frozen dump`."""
import collections,sys
sys.path.insert(0,'tools')
import meshpack
name,dump=sys.argv[1:3]; t=collections.Counter(); k=collections.Counter()
for f in meshpack.MESHES.glob(name+'*.luau'):
    for r in meshpack.rows(f.read_text()): t[r.seg]+=len(meshpack.geometry(r.blob)[2]); k[r.seg]+=1
n=collections.Counter()
for l in open(dump):
    w=l.rstrip('\n').split('\t')
    if w[0]=='P' and w[1]=='mesh': n[w[2]]+=1
rows=sorted(((n[s]//k[s]*t[s],s,n[s]//k[s],t[s]) for s in t),reverse=True)
print(sum(r[0] for r in rows)); print(*rows[:22],sep='\n')
