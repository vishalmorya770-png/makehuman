#!/bin/bash
# try.sh out shots...  : 3 hisson mein ek saath
out=$1; shift; a=($@); n=${#a[@]}; k=${K:-3}; ps=(); t=log/t$$; 
for ((j=0;j<k;j++)); do l=""; for ((i=j;i<n;i+=k)); do l="$l,${a[i]}"; done; l=${l#,}; [ -n "$l" ] && { NT=1 OMP_NUM_THREADS=1 python3 look2.py $l "${FR:-.12,.5,.92}" $t.$j.jpg > $t.$j.txt 2>&1 & ps+=($!); }; done
wait "${ps[@]}"; for ((j=0;j<k;j++)); do grep -v Warning $t.$j.txt | grep -E "bana|Error|File \"/home|line" | tail -${TL:-8}; done
python3 - "$out" $t <<'P'
import cv2,sys,glob,numpy as np
T=[cv2.imread(f) for f in sorted(glob.glob(sys.argv[2]+'.?.jpg'))]
if T: w=max(t.shape[1] for t in T); cv2.imwrite(sys.argv[1],np.vstack(T),[1,85])
P
