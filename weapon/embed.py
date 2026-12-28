"""Optional offline adapter for the V14 B workbench. Leaves motion and input untouched."""
from pathlib import Path
import sys,json,math,struct,base64,gzip
def sub(a,b):return [x-y for x,y in zip(a,b)]
def cross(a,b):
    return [a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3)]
def patch(html):
    def read(k):
        a=html.index('<script id="'+k+'" type="application/json">')
        a=html.index('>',a)+1
        b=html.index('</script>',a)
        return a,b,json.loads(html[a:b])
    if 'Chainbound-v1' in html or 'ThreeBlock-v1' in html:raise ValueError('已包含三方块宽剑')
    orig=read('motion')[2]
    owner=read('rig-names')[2].index('BladeLocator')
    a,b,d=read('geometry')
    pivot=d['bones'][owner][1:4]
    mesh=json.loads(Path(__file__).with_name('sword.json').read_text(encoding='utf-8'))
    points=[[pivot[0]+x,pivot[1]-y,pivot[2]+z] for x,y,z in mesh['vertices']]
    data=bytearray(gzip.decompress(base64.b64decode(d['faces'])))
    for i,j,k,material in mesh['triangles']:
        p=points[i];u=sub(points[k],p);v=sub(points[j],p)
        n=cross(u,v);length=math.sqrt(sum(e*e for e in n));n=[x/length for x in n]
        color=mesh['palette'][material]
        red,green,blue=[int(color[t:t+2],16)/255 for t in (0,2,4)]
        # Weapon triangles use the UV channels for RG and the soft attribute for B + 2.
        data.extend(struct.pack('<18f',*p,*u,*v,*n,red,green,0,0,owner,2+blue))
    d['faces']=base64.b64encode(gzip.compress(data,9,mtime=0)).decode()
    d['weapon']='ThreeBlock-v1'
    html=html[:a]+json.dumps(d,separators=(',',':'))+html[b:]
    def replace(old,new):
        nonlocal html
        if html.count(old)!=1:raise ValueError('模板不匹配，检查 '+old[:42])
        html=html.replace(old,new)
    replace('tex=uv;mask=f.rgb;', 'tex=uv;mask=soft>=2.?vec3(uv,soft-2.):f.rgb;')
    replace(',.98,soft);',',.98,soft>=2.?0.:soft);')
    replace('vec4 t=texture(atlas,tex);','vec4 t=mask.r>0.?vec4(mask,1.):texture(atlas,tex);')
    replace('of [[0,0],[1,0],[1,1],[0,0],[1,1],[0,1]]){','of (buf[j+17]>=2?[[0,0],[1,0],[0,1]]:[[0,0],[1,0],[1,1],[0,0],[1,1],[0,1]])){')
    replace('gl.drawArrays(gl.TRIANGLES,0,vertex.length/10)','gl.drawArrays(gl.TRIANGLES,0,k/10)')
    replace('faces[j+17]?.98:', 'faces[j+17]===1?.98:')
    replace('const tx=Math.floor(tw*','''if(faces[j+17]>=2){
      if(u+v>1)continue;
      depth[k]=d;k*=4;out[k]=255*faces[j+12]*light;out[k+1]=255*faces[j+13]*light;out[k+2]=255*(faces[j+17]-2)*light;out[k+3]=255;continue
     }
     const tx=Math.floor(tw*''')
    replace("RightHand:'右手腕',RightLeg", "RightHand:'右手腕',BladeLocator:'三方块宽剑',RightLeg")
    replace("d=n.endsWith('Foot')?", "d=n==='BladeLocator'?[0,0,-31.55]:n.endsWith('Foot')?")
    replace('Math.min(96,clip.duration)',"Math.min(n==='BladeLocator'?580:96,clip.duration)")
    replace('无游戏物理、音效、武器或自动运镜。','选择「三方块宽剑」可调剑身，开启轨迹可查看剑头路径。无游戏物理、音效或自动运镜。')
    replace('本次改动　将原第三人称','新增道具　三方块宽剑，按用户宽剑参考自制，固定在右手 BladeLocator。\n\n本次改动　将原第三人称')
    if read('motion')[2]!=orig:raise ValueError('动作数据异常')
    return html
if __name__=='__main__':
    if len(sys.argv)!=3:sys.exit('python embed.py input.html output.html')
    source,dest=map(Path,sys.argv[1:])
    if dest.suffix.lower()!='.html' or dest.exists():sys.exit('请选择尚不存在的 HTML 输出文件名')
    result=patch(source.read_text(encoding='utf-8'))
    with dest.open('x',encoding='utf-8') as f:f.write(result)
    print('已嵌入宽剑。动作数据未改，需自行设置 BladeLocator.r 角度并检查挥动轨迹。')
