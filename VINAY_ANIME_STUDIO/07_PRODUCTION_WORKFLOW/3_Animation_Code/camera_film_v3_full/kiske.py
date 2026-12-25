"""kis shot ki line mein ye shabd hai: python3 kiske.py boodha oldb"""
import sys,re,json
R=[]
for m in('bhaag1','bhaag2'):
    src=open(m+'.py').read().replace("def A(t,f,tr=''):","def A(t,f,tr=''):\n    import sys as _s;_LN.append((_s._getframe(1).f_lineno-1,round(t,3)));",1)
    ln=[];g={'_LN':ln,'__name__':m,'__file__':m+'.py'};exec(compile(src,m,'exec'),g);L=open(m+'.py').read().split('\n')
    for a,t in ln:
        if re.search('|'.join(sys.argv[1:]),L[a-1]):R.append((t,m,a))
S=json.load(open('shotlist.json'));T=[q[0] for q in S]+[769.875]
P=[]
for t,m,a in R:
    i=min(range(len(S)),key=lambda j:abs(T[j]-t));assert abs(T[i]-t)<.02,(t,T[i],m,a);P.append((T[i],T[i+1]));print(m,a,T[i],T[i+1])
P.sort();Q=[]
for a,b in P:
    if Q and a-Q[-1][1]<.5:Q[-1][1]=max(b,Q[-1][1])
    else:Q.append([a,b])
print(len(P),'shots',sum(b-a for a,b in Q),'sec');json.dump(Q,open('/tmp/q.json','w'));print(Q)
