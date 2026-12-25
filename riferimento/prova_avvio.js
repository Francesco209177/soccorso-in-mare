/* Versione di prova: salvataggio suo, gia' pieno la prima volta. La partita vera (tempesta_gioco) non si legge e non si scrive */
window.__cfg={...window.__cfg,salva:'tempesta_prova',prova:1};
try{if(!localStorage.tempesta_prova){const e={};for(const i of['moz','cuo','ved','mot','gui','nos','car','fio'])e[i]={xp:28,fer:0,patto:'f',dal:0};
const t=['lucerna','moneta','boccale','anfora','campana','cannocchiale','dobloni','calice','pugnale','cronometro','smeraldi','astrolabio','maschera','corona','nettuno','perla','rubino'];
localStorage.tempesta_prova=JSON.stringify({eur:1e6,tot:1e6,hull:100,n:10,mot:3,sca:3,sti:3,rad:3,far:3,arma:4,canna:3,bomb:3,muta:3,pinne:3,torcia:3,zona:0,mod:0,barche:[0,1,2,3],eq:e,bordo:['nos','fio','gui','ved'],tes:[...t,...t],
reli:['conchiglia','guanti','polmone','ancora','bussola','polena','mappa','lanterna','obolo','arpione','occhio'],mi:{cap:0,pre:3,fama:70}})}}catch(e){}
