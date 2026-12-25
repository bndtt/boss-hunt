"""python3 tools/region_cost.py FrozenScenery .tmp/frozen.txt: what a region weighs, piece by piece. The second file comes from `sh tests/region.sh Frozen dump`."""
import re,collections,sys
sys.path.insert(0,'tools')
from walkmesh import load, MESHES
import walkmesh
name,dump=sys.argv[1:3]; t=collections.Counter(); k=collections.Counter()
import base64, struct
for f in MESHES.glob(name+'*.luau'):
    for m in re.finditer(r'\{ "(\w+)", "(\w)", [-\d., ]+, "([^"]+)"', f.read_text()):
        nv,nf,np_=struct.unpack_from("<3H",base64.b64decode(m[3])); t[m[1]]+=nf; k[m[1]]+=1
n=collections.Counter()
for l in open(dump):
    w=l.rstrip('\n').split('\t')
    if w[0]=='P' and w[1]=='mesh': n[w[2]]+=1
rows=sorted(((n[s]//k[s]*t[s],s,n[s]//k[s],t[s]) for s in t),reverse=True)
print(sum(r[0] for r in rows)); print(*rows[:22],sep='\n')
