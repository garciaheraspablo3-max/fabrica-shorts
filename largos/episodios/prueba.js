definirEpisodio({ titulo: "prueba", planos: [
 { dur: 3, fondo: "#cfc6b8", cam: {de:[960,540,1], a:[960,540,1]}, dibujar(c) {
   return P.edgar({x:260,y:900,t:c.t,cola:{modo:"ola"}}) + P.edgar({x:560,y:900,t:c.t,pose:"cruzados",cola:{modo:"cuelga"}})
    + P.colette({x:860,y:900,t:c.t,pose:"abrazaAlbum",album:true}) + P.griff({x:1160,y:900,t:c.t,lleva:"calculadora"})
    + P.madre({x:1430,y:900,t:c.t,lleva:"taza"}) + P.persona({x:1700,y:900,t:c.t,peinado:"pasamontanas",camisa:"#222",rayas:"#eee",lleva:"saco"});
 }},
 { dur: 3, fondo: "#cfc6b8", cam: {de:[960,540,1], a:[960,540,1]}, dibujar(c) {
   return P.bebeEdgar({x:200,y:900,t:c.t}) + P.edgar({x:420,y:900,t:c.t,edad:"nino"}) + P.edgar({x:650,y:900,t:c.t,edad:"doce",cascos:true,pose:"bolsillos"})
    + P.edgar({x:960,y:900,t:c.t,pose:"vuela",cola:{modo:"alerta"}}) + P.edgar({x:1300,y:900,t:c.t,andar:{correr:true},cola:{modo:"golpe"}, cara:{boca:"grito",ceja:20}})
    + P.edgar({x:1650,y:900,t:c.t,pose:"sentado",cara:{boca:"sonrisaLeve",parpado:0.2},cola:{modo:"saluda"}});
 }},
]});
