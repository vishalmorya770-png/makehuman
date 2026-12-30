# after "python3 farm.py" (all pieces in out/p) and "python3 mix2.py" (sound): joins picture and sound
cd "$(dirname "$0")"; rm -f out/all.txt
for i in 1 2 3 4 5 6 7 8 9 10 11 12; do for f in out/p/s${i}_?????.mp4; do echo "file '$PWD/$f'" >> out/all.txt; done; done
bash norm.sh out/film2.wav out/film2_norm.wav -14.5
ffmpeg -v error -y -f concat -safe 0 -i out/all.txt -i out/film2_norm.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart out/final/film.mp4
