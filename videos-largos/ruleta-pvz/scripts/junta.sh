cd /home/user/trabajo/fase3/out; b=$1; for i in 0 1 2 3; do echo "file ${b}_$i.mp4"; done > $b.txt
ffmpeg -y -v error -f concat -i $b.txt -i $b.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart prueba_$b.mp4
