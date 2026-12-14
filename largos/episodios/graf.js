definirEpisodio({titulo:"graf",planos:[
{dur:2,fondo:"mesa",dibujar(c){return G.libro(960,540,c.p,{izq:["El chico","de la","bufanda"],capitulo:"Prólogo"})}},
{dur:2,fondo:"mesa",dibujar(c){return G.libro(960,540,1,{izq:["El chico","de la","bufanda"]})+G.etiqueta(400,200,"MAMÁ",1,{flecha:30})+G.bocadillo(1500,200,["¡Qué niño","tan tranquilo!"],1)}},
{dur:2,fondo:"cuarto",dibujar(c){return G.lista(960,540,"Cosas que odias",["los lunes","el sol",{t:"los cumpleaños",tacha:1},"que te digan que sonrías","los otros lunes"],c,0,0.2)}},
{dur:2,dibujar(c){return G.mapa(c,c.p*2)}},
{dur:2,fondo:"mesa",dibujar(c){return G.contrato(c,c.p*2-0.5)}},
{dur:2,fondo:"almacen",dibujar(c){return G.marcador(960,560,"TÚ CONTRA LA BUFANDA",0,7,["Tú","Bufanda"],c)}},
{dur:2,dibujar(c){return G.factura(c,c.p,[["Escaparate","1.200 $"],["3 estanterías","900 $"],["42 peluches","4.200 $"],["Dignidad","gratis"]],"6.300 $")}},
{dur:2,fondo:"calle",dibujar(c){return G.comentarios(c,c.p,{cuenta:5}).replace(/^/,"<g transform='translate(960,540)'>")+"</g>"}},
{dur:2,fondo:"tienda",dibujar(c){return G.reloj(960,300,2,55)+G.cartel(500,600,["SE BUSCA","PERSONAL",["Ambiente alegre",40,"#c8323c","Mano"]])+G.caja(1400,800,1,{texto:"NO VENDER"})+G.lavadora(1700,1000,0.8,c.t,1)}},
{dur:2,fondo:"tienda",dibujar(c){G.alarma(c);G.rotulo(c,"STARR PARK · 2:55 AM");return G.interrogacion(960,400,1)+G.pum(400,300,"¡CRASH!",1)+G.flecha(300,800,700,700,1)+G.polaroid(1400,600,6,P.edgar({x:0,y:300,t:0,s:0.6,pose:"vuela"}),"Mi mejor amigo",0.8)}},
{dur:2,dibujar(c){return G.capitulo(c,"CAPÍTULO III","La bufanda")}},
]});
