import soundfile as sf,numpy as np,sys
for f in sys.argv[1:]:
    x,sr=sf.read(f); n=640; h=320; F=[]; E=[]
    X=np.lib.stride_tricks.sliding_window_view(x,1024)[::h]; e=np.sqrt((X**2).mean(1)); th=np.percentile(e,95)*.12; v=e>th*1.0
    S=np.fft.rfft(X*np.hanning(1024),2048); ac=np.fft.irfft(np.abs(S)**2)[:,:400]; ac/=ac[:,:1]+1e-9; lag=ac[:,40:230].argmax(1)+40; pk=ac[:,40:230].max(1); f0=sr/lag; ok=(pk>.55)&v; q=np.percentile(f0[ok],[10,50,90]); print(f,round(len(x)/sr,1),'s  F0',q.round(),'bolne ka hissa',v.mean().round(2),'range st',round(12*np.log2(q[2]/q[0]),1))
