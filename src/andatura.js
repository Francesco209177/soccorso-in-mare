/* ───────── Andatura: cammino e corsa calcolati, non registrati. Il piede d'appoggio resta piantato dove tocca terra (il conto parte da li': si muove il corpo, non il piede),
   tempi e angoli sono quelli della corsa umana: contatto davanti al corpo, spinta con l'avampiede, tallone che sale verso il sedere, ginocchio avanti, busto appena inclinato, braccia opposte alle gambe.
   Si usa cosi': P.zero(); ANDA.posa(P,fase,velocita',{...}); fase 0 = tallone sinistro a terra, mezzo giro = destro ───────── */
const ANDA=(()=>{const TAU=Math.PI*2;
const lin=(x,T)=>{let i=0;while(i<T.length-2&&x>T[i+1][0])i++;const a=T[i],b=T[i+1],k=clamp((x-a[0])/(b[0]-a[0]),0,1);return lerp(a[1],b[1],k)},gra=Math.PI/180;
/* falcata (m per ciclo di due passi) e parte del ciclo col piede a terra */
const FAL=[[0,.55],[.5,.86],[1.42,1.36],[2.1,1.74],[2.7,2.02],[3.7,2.46],[4.6,2.80]],APP=[[0,.70],[1.42,.625],[1.9,.52],[2.5,.40],[3.7,.335],[4.6,.31]];
const falcata=v=>lin(v,FAL),appoggio=v=>lin(v,APP);
/* volo del piede: k 0 stacco, 1 appoggio; [k, avanti, alto, punta in giu' (gradi)]. Avanti e alto si sommano alla retta fra stacco e appoggio */
const VC=[[0,0,0,52],[.18,-.045,.050,54],[.40,-.010,.085,34],[.62,.040,.062,8],[.82,.035,.030,-12],[1,0,0,-17]],VR=[[0,0,0,62],[.16,-.135,.120,84],[.34,-.215,.300,98],[.52,-.130,.330,80],[.70,.030,.215,44],[.86,.075,.085,12],[1,0,0,-5]];
const cub=(T,k,c)=>{let i=0;while(i<T.length-2&&k>T[i+1][0])i++;const p1=T[i],p2=T[i+1],p0=T[i-1]||p1,p3=T[i+2]||p2,h=p2[0]-p1[0],t=clamp((k-p1[0])/h,0,1),m1_=i?(p2[c]-p0[c])/(p2[0]-p0[0])*h:(p2[c]-p1[c])*.6,m2_=i<T.length-2?(p3[c]-p1[c])/(p3[0]-p1[0])*h:(p2[c]-p1[c])*.6,t2_=t*t,t3_=t2_*t;return(2*t3_-3*t2_+1)*p1[c]+(t3_-2*t2_+t)*m1_+(-2*t3_+3*t2_)*p2[c]+(t3_-t2_)*m2_};
/* caviglia vista dal punto fermo della suola: avampiede (B avanti, H alto) e tallone */
const B=.128,H=.076,T_=.052,cav=(th,o)=>{const s=Math.sin(th),c=Math.cos(th);if(th>=0){o[0]=-B*c+H*s;o[1]=B*s+H*c}else{o[0]=-B+(T_*c+(H)*s)-T_+0;o[1]=-T_*s+H*c}return o};
const o1=[0,0],G_=[{},{}],tg=V3(),po=V3(),qp=new T.Quaternion(),qe=new T.Euler();
function gamba(p,v,u,D,St,g){const zc=lerp(.285,.265,u)*Math.min(1,.45+v/1.42*.55),al=lerp(17,5,u)*gra*Math.min(1,v/1.2),sp=lerp(52,62,u)*gra*Math.min(1,.35+v/1.4*.65)*Math.min(1,v/.3),ini=lerp(.52,.40,u);
 // punto dell'avampiede rispetto al bacino, all'appoggio e durante l'appoggio
 const pun=k=>zc+B-St*D*k,sta=k=>{const th=k<.16?-al*(1-sstep(0,.16,k)):sp*Math.pow(clamp((k-ini)/(1-ini),0,1),1.55);cav(th,o1);return[pun(k)+o1[0],o1[1],th]};
 if(p<D){const q=sta(p/D);g.z=q[0];g.y=q[1];g.t=q[2];g.a=1}
 else{const k=(p-D)/(1-D),a=sta(1),b=sta(0),e=k*k*(3-2*k),am=Math.min(1,v/1.42*.8+.2),f=c=>lerp(cub(VC,k,c),cub(VR,k,c)*clamp(v/3.7,.55,1.12),u);/* velocita' uguale agli estremi: il piede lascia e ritrova la terra senza strappi */const vz=-St*(1-D),h0=k*(1-k)*(1-k)*vz*.55,h1=-k*k*(1-k)*vz*.55;g.z=lerp(a[0],b[0],e)+h0*.6+h1*.6+f(1)*am;g.y=lerp(a[1],b[1],e)+f(2)*am;g.t=lerp(cub(VC,k,3),cub(VR,k,3),u)*gra*am;g.a=0}
 return g}
function posa(P,fi,v,{piega=0,acc=0,su_=0,h:st=1}={}){v/=st;const u=sstep(1.55,2.6,v),D=appoggio(v),St=falcata(v),pS=((fi%1)+1)%1,pD=(pS+.5)%1,am=Math.min(1,v/1.42),r=P.r,i=b=>P.i(b),c2=Math.cos(TAU*pS),ANCA=r[i('cosS')],L=P.R.cosS.la+P.R.cosS.lb;
 const gS=gamba(pS,v,u,D,St,G_[0]),gD=gamba(pD,v,u,D,St,G_[1]);{/* statura di chi cammina e pendenza del terreno (su_ in radianti, in salita positiva) */const ta=Math.tan(su_);for(const g of G_){g.z*=st;g.y=g.y*st+g.z*ta;g.t-=su_}}
 // bacino: su e giu' due volte per ciclo, verso il piede che regge, gira col passo e cade dal lato in volo
 const osc=st*lerp(-.017*am*Math.cos(4*Math.PI*(pS-.045)),-.036*Math.cos(4*Math.PI*(pS-.125)),u),giu=st*lerp(.030+.012*am,.048,u),lat=st*lerp(.021,.009,u)*am*Math.sin(TAU*(pS+lerp(.045,.08,u))),yaw=-lerp(5,9,u)*gra*am*c2,lis=lerp(3.4,4.6,u)*gra*am*Math.sin(TAU*(pS+.02)),
  inc=lerp(1.8,9.5,u)*gra+clamp(acc*.014,-.09,.10)+su_*.22;
 P.rad.set(r[0].x+lat,r[0].y-giu+osc,r[0].z);P.e('bacino',inc*.55,yaw,lis+piega*.6);P.fk(0,1);
 // le anche dove sono davvero: il bacino scende quanto serve perche' il piede a terra resti a terra
 const lar=lerp(.072,.040,u)*st;let sc=0;for(const[g,s,k]of[[gS,'S',1],[gD,'D',-1]]){g.x=k*lar+lat*.35;P.fk(i('cos'+s),i('cos'+s)+1);const h=P.mp[i('cos'+s)],dz=g.z+r[0].z-h.z,dx=g.x-h.x,m=(L*.9965)**2-dz*dz-dx*dx,y=g.y+Math.sqrt(Math.max(.05,m));if(g.a)sc=Math.max(sc,h.y-y)}
 if(sc>0){P.rad.y-=sc;}P.fk(0,1);
 // busto: contrario al bacino, testa ferma e sguardo avanti
 const ct=lerp(5,11,u)*gra*am*c2;P.e('vita',inc*.35,-yaw*.55+ct*.35,-lis*.55+piega*.2);P.e('torace',inc*.30+lerp(.01,.03,u),-yaw*.45+ct*.65,-lis*.45+piega*.2);P.e('collo',-inc*.55-lerp(0,.03,u),-ct*.5,-piega*.45);P.e('testa',-inc*.45,-ct*.5,-piega*.45);P.fk(0);
 for(const[g,s,k]of[[gS,'S',1],[gD,'D',-1]]){tg.set(g.x,g.y,g.z+r[0].z);po.set(k*lerp(.10,.05,u),0,1);P.arto('cos','gam','pie',s,tg,po);P.mondo(i('pie'+s),qp.setFromEuler(qe.set(g.t,k*lerp(.13,.05,u),0,'YXZ')))}
 // braccia: la mano fa un arco col gomito chiuso; avanti quando la gamba opposta e' avanti
 const TO=i('torace');for(const[s,k,f]of[['S',1,-c2],['D',-1,c2]]){const e=f*(.86+.14*Math.abs(f)),a=(e+1)/2,x=lerp(lerp(.300,.245,a),lerp(.285,.120,a),u),y=lerp(lerp(.835,.885,a),lerp(1.010,1.190,a),u),z=lerp(lerp(-.115,.215,a)*(.35+.65*am)+.02,lerp(-.135,.300,a),u);
  tg.set(k*x*st,(y-1.181)*st,z*st).applyQuaternion(P.mq[TO]).add(P.mp[TO]);po.set(k*lerp(.30,.42,u),lerp(-.1,-.15,u),-1);P.arto('bra','ava','man',s,tg,po);P.e('man'+s,0,0,0)}
 P.fk(0);return u}
return{posa,falcata,appoggio}})();
G.dev={...G.dev,ANDA};
