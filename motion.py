"""Python 3.9+   python motion.py 01 / 02 / 03 / 04 / all"""
import json,sys
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D/'kit'))
from pack import embed,unique,check
template=(D/'kit/Keqing-Motion.html').read_text(encoding='utf8')
def read(p):
    return json.loads((D/p).read_text(encoding='utf-8-sig'),object_pairs_hook=unique)
def tracks(m):
    return {'root':m['root'],**{b+'.'+c:r for b,v in m['bones'].items() for c,r in v.items()}}
def load(n):
    t=read(f'tasks/{n}.json')
    m=read(f'results/{n}/action.json')
    html=embed(template,m)
    for key in ('duration','curve','loop','events'):
        check(m[key]==t[key],n+' 请核对 '+key)
    check(m['name'].startswith(n) and m['bones'],n+' 缺少编号或动作')
    check(any(len({tuple(r[1:]) for r in rows})>1 for rows in tracks(m).values() if rows is not m['root']),n+' 骨骼未变化')
    end=m['duration']
    for key,rows in tracks(m).items():
        check(rows[0][0]==0 and rows[-1][0]==end,key+' 请补首尾键')
        for a,b in ([] if n=='01' else [(0,4)])+[(end-(2 if n=='04' else 4),end)]:
            v=[r for r in rows if a<=r[0]<=b]
            check(v[0][0]==a and v[-1][0]==b and all(r[1:]==v[0][1:] for r in v),f'{n} {key} 请锁定 L{a}–{b}')
    (D/f'Preview-{n}.html').write_text(html,encoding='utf8')
    return m
def merge():
    parts=[load(n) for n in ('01','02','03','04')]
    m=dict(parts[0],duration=580,name='重击连段 · 待审草稿',events=[],bones={})
    report=['G\tchannel\tdX\tdY\tdZ']
    for k in sorted(set().union(*(tracks(p) for p in parts))):
        rows=[];offset=0
        for i,p in enumerate(parts):
            d=p['duration']
            tr=tracks(p).get(k,[[0,0,0,0],[d,0,0,0]])
            if i:
                v=rows[-1][1:]
                diff=[x-y for x,y in zip(tr[0][1:],v)]
                if any(diff):report.append('\t'.join(map(str,[offset,k,*diff])))
                rows.append([offset+4,*v])
                tr=[r for r in tr if r[0]>4]
            rows.extend([[offset+r[0],*r[1:]] for r in tr])
            offset+=d
        if k=='root':m[k]=rows
        else:
            b,c=k.rsplit('.',1);m['bones'].setdefault(b,{})[c]=rows
    for offset,p in zip([0,160,300,450],parts):
        for e in p['events']:
            if not offset or e['frame']:m['events'].append(dict(e,frame=offset+e['frame']))
    (D/'Draft.html').write_text(embed(template,m),encoding='utf8')
    (D/'Draft.json').write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf8')
    (D/'seams.tsv').write_text('\n'.join(report)+'\n',encoding='utf8')
    print('草稿合计 580，接点差异',len(report)-1,'项，请按 REVIEW.md 人工复核')
if __name__=='__main__':
    n=sys.argv[1]
    if n=='all':merge()
    elif n in ('01','02','03','04'):load(n);print('格式通过，需目视检查 Preview-'+n+'.html')
    else:sys.exit('请指定 01、02、03、04 或 all')
