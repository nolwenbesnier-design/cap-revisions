"""Transforme contenu/*.txt en programme.json et vérifie chaque fiche."""
import json,glob,os,hashlib,sys
ici=os.path.dirname(os.path.abspath(__file__));sortie=[];err=[];c=m=None
for f in sorted(glob.glob(ici+'/contenu/*.txt')):
    for n,l in enumerate(open(f,encoding='utf-8'),1):
        l=l.strip()
        if not l: continue
        if l.startswith('## '): m={'classe':c,'matiere':l[3:],'fiches':[]};sortie.append(m)
        elif l.startswith('# '): c=l[2:]
        else:
            p=[x.strip() for x in l.split(' | ')]
            if len(p)!=5 or not all(p) or len(set(p[1:]))!=4: err.append((f[-15:],n,l));continue
            m['fiches'].append([hashlib.sha1((c+m['matiere']+p[0]).encode()).hexdigest()[:10]]+p)
for m in sortie:
    ids=[x[0] for x in m['fiches']]
    if len(set(ids))!=len(ids) or len(ids)<5: err.append((m['classe'],m['matiere'],'doublon ou trop peu',len(ids)))
if err: print(*err,sep='\n');sys.exit(1)
open(ici+'/programme.json','w',encoding='utf-8').write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False,separators=(',',':')) for x in sortie)+'\n]\n')
print(len(sortie),'matières',sum(len(x['fiches']) for x in sortie),'fiches',os.path.getsize(ici+'/programme.json'),'octets')
