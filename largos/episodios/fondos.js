const _F=["hospital","cuarto","clase","cumple","cocina","parque","fachada","tienda","almacen","calle","mesa","papel","oscuro","liso"];
definirEpisodio({titulo:"fondos",planos:_F.map(f=>({dur:1,fondo:f,fv:{},cam:{de:[960,540,1],a:[960,540,1]},dibujar(c){return S.texto(960,100,f,60,"#fff",{borde:"#000"})}}))});
