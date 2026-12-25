#!/bin/bash
# sab hisse jodkar poori film: HD, phone aur halki copy
cd /home/user/kc; : > seg/list.txt
for i in $(seq -f %02g 0 15); do [ -s seg/j$i.mp4 ] && echo "file 'j$i.mp4'" >> seg/list.txt || echo "file 's$i.mp4'" >> seg/list.txt; done
B="-colorspace bt709 -color_primaries bt709 -color_trc bt709 -pix_fmt yuv420p -movflags +faststart"
case $1 in
hd) ffmpeg -v error -y -f concat -safe 0 -i seg/list.txt -i snd/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -tune animation -crf 19 -maxrate 16M -bufsize 32M -g 48 $B -c:a aac -b:a 320k out/full.mp4;;
phone) ffmpeg -v error -y -i out/full.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -preset slow -tune animation -crf 24 -maxrate 2500k -bufsize 5M $B -c:a aac -b:a 128k out/phone.mp4;;
halki) A="-i out/full.mp4 -vf scale=854:480:flags=lanczos -c:v libx264 -preset slower -tune animation -b:v 245k -maxrate 600k -bufsize 1800k $B"
 ffmpeg -v error -y $A -pass 1 -passlogfile /tmp/p2 -an -f mp4 /dev/null && ffmpeg -v error -y $A -pass 2 -passlogfile /tmp/p2 -c:a aac -b:a 64k out/halki.mp4;;
esac
