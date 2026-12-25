#!/bin/bash
# tukde-tukde mein render: jo ban chuka use chhod deta hai
cd /home/user/kc; S=1155; N=18477
for ((i=0;i<16;i++)); do a=$((i*S)); b=$((a+S)); f=$(printf seg/s%02d.mp4 $i); [ -s $f ] && continue
 python3 kc.py seg seg/tmp.mp4 $a $b >> seg/log.txt 2>&1 && mv seg/tmp.mp4 $f; echo "$(date -u +%H:%M:%S) $f" >> seg/log.txt; done; echo KHATAM >> seg/log.txt
