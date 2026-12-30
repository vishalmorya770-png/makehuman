G=$(ffmpeg -hide_banner -i "$1" -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk -v t=$3 '{print t-$2+0.25}')
ffmpeg -v error -y -i "$1" -af "volume=${G}dB,aresample=192000,alimiter=limit=0.84:attack=3:release=80:level=false,aresample=48000" "$2"
echo gain $G; ffmpeg -hide_banner -i "$2" -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I:|Peak:|LRA:"
