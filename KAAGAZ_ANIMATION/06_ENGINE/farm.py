# renders the film in small pieces, two at a time; finished pieces are kept
import json,subprocess,os,sys,threading,queue,time
E='/home/claude/ba/e4';O='/home/claude/ba/out/p';os.makedirs(O,exist_ok=True)
F=24;S1=29.07
def end(s):return S1 if s=='s1' else json.load(open(f'{E}/{s}.json'))['end']
def pieces(ss):
    r=[]
    for s in ss:
        n=round(end(s)*F);a=0
        while a<n:
            z=min(n,a+240);z=n if n-z<72 else z;r.append((s,a,z));a=z
    return r
if __name__=='__main__':
    q=queue.Queue();ss=sys.argv[1:] or [f's{i}' for i in range(1,13)]
    for p in pieces(ss):q.put(p)
    tot=q.qsize();t0=time.time()
    def work():
        while True:
            try:s,a,z=q.get_nowait()
            except queue.Empty:return
            o=f'{O}/{s}_{a:05d}.mp4'
            if os.path.exists(o):continue
            for k in range(3):
                r=subprocess.run(['node','render.js',s,'1600x900',str(a),str(z),o],cwd=E,capture_output=True,text=True)
                if os.path.exists(o):break
                print('RETRY',o,r.stderr[-300:],flush=True)
            print('ok' if os.path.exists(o) else 'FAILED',s,a,z,'left',q.qsize(),round(time.time()-t0),flush=True)
    th=[threading.Thread(target=work) for _ in range(2)];[t.start() for t in th];[t.join() for t in th];print('ALL DONE',flush=True)
