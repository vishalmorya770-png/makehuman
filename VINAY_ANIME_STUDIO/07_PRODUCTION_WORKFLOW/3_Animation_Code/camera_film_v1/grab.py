"""browser se aaye tukdon ko .ogg (opus) banana: python3 grab.py <naam> <kul bytes>"""
import json,re,base64,glob,os,sys,struct,subprocess
D='/root/.claude/projects/-home-user/a2691752-119b-53a2-a494-81f579cba70a/tool-results/'
def crc(b):
    r=0
    for x in b: r=((r<<8)&0xffffffff)^T[((r>>24)&255)^x]
    return r
T=[]
for i in range(256):
    r=i<<24
    for _ in range(8): r=((r<<1)^0x04c11db7)&0xffffffff if r&0x80000000 else (r<<1)&0xffffffff
    T.append(r)
nm,tot=sys.argv[1],int(sys.argv[2]); P={}
for f in sorted(glob.glob(D+'*browser_batch*.txt')+glob.glob(D+'*javascript_tool*.txt'),key=os.path.getmtime):
    if os.path.getmtime(f)<float(sys.argv[3] if len(sys.argv)>3 else 0): continue
    for m in re.finditer(r'#(\d+)#([A-Za-z0-9+/=]*)#',open(f).read()): P[int(m[1])]=base64.b64decode(m[2])
b=bytearray(tot); got=0
for o,d in P.items():
    if o+len(d)<=tot: b[o:o+len(d)]=d; got+=len(d)
print('mile',got,'kul',tot); assert got>=tot
pk=[]; k=0
while k<tot: n=b[k]|b[k+1]<<8; pk.append(bytes(b[k+2:k+2+n])); k+=2+n
out=bytearray(); seq=0
def page(pks,gran,flag):
    global seq
    seg=b''; 
    for p in pks: n=len(p); seg+=b'\xff'*(n//255)+bytes([n%255])
    h=b'OggS\0'+bytes([flag])+struct.pack('<qIII',gran,77,seq,0)+bytes([len(seg)])+seg; body=b''.join(pks); c=crc(h+body); out.extend(h[:22]+struct.pack('<I',c)+h[26:]+body); seq+=1
page([b'OpusHead'+struct.pack('<BBHIhB',1,1,312,24000,0,0)],0,2); page([b'OpusTags'+struct.pack('<I',4)+b'zeno'+struct.pack('<I',0)],0,0)
g=0; cur=[]; sz=0
for i,p in enumerate(pk):
    n=len(p)//255+1
    if sz+n>250: page(cur,g,0); cur=[]; sz=0
    cur.append(p); sz+=n; g+=960
page(cur,g,4); os.makedirs('vo',exist_ok=True); open(f'vo/{nm}.ogg','wb').write(out)
subprocess.run(['ffmpeg','-y','-v','error','-i',f'vo/{nm}.ogg','-ar','48000','-ac','1',f'vo/{nm}.wav'],check=True); print(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'vo/{nm}.wav'],capture_output=True,text=True).stdout)
