import sys,importlib
n=sys.argv[1];b=importlib.import_module(n);S=getattr(b,n.replace('bhaag','S'));print(len(S))
for i,(x,y) in enumerate(zip(S,S[1:])):
    if y[0]-x[0]<.75:print('chhota/ulta',i,x[0],y[0])
