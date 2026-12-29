# todo.sh bloque...  : audio + 4 partes + junta, y una hoja con 1 fotograma por segundo
cd /home/user/fabrica-shorts/videos-largos/ruleta-pvz/scripts
for b in "$@"; do
 python3 hacer.py $b audio & for i in 0 1 2 3; do python3 hacer.py $b parte $i 4 & done; wait
 bash /home/user/trabajo/tools/junta.sh $b
 rm -f /home/user/trabajo/z/b/${b}_h*.jpg
 ffmpeg -v error -y -ss 0.5 -i /home/user/trabajo/fase3/out/prueba_$b.mp4 -vf "fps=1,scale=480:-1,drawtext=text='%{n}':x=4:y=4:fontsize=24:fontcolor=yellow:box=1:boxcolor=black,tile=4x7" -q:v 3 /home/user/trabajo/z/b/${b}_h%d.jpg
done; echo LISTO
