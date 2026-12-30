# final.sh : version final 1920x1080 (5 bloques x 4 partes, de 4 en 4) + sonido
cd /home/user/fabrica-shorts/videos-largos/ruleta-pvz/scripts; O=/home/user/trabajo/fase3/out
for b in 1 2 3 4 5; do for i in 0 1 2 3; do echo "bloque$b final $i 4"; done; done | xargs -P4 -L1 python3 hacer.py || exit 1
cd $O; for b in 1 2 3 4 5; do for i in 0 1 2 3; do echo "file final_bloque${b}_$i.mp4"; done; done > final.txt
ffmpeg -y -v error -f concat -i final.txt -f concat -i todoa.txt -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart ruleta_pvz_FINAL_1080p.mp4 && echo LISTO
