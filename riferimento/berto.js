/* ───────── Berto in barca: nella prima uscita sta seduto a prua sul ponte, di fronte a chi timona. Parla muovendo le mani, indica i gabbiani, si tiene quando la barca batte ───────── */
const BERTO=(()=>{const s={P:null,on:0,t:0,gi:0,ru:0,rv:0,bu:0,bv:0,ge:0,in_:0,tie:0,ri:0,H:null},v1=V3(),v2=V3(),v3=V3(),v4=V3(),q1=new T.Quaternion(),n_=(x,y,z)=>V3(x,y,z).normalize();
/* POS: i suoi piedi sul pagliolo; SED: altezza del bordo del ponte sopra i piedi */
const POS=V3(.36,.05,1.36),SED=.60,GIN=V3(0,.55,1).normalize();
const PO_={riposo:{S:[[.17,SED+.155,.31],n_(-.25,-.10,1),n_(.10,1,.05),V3(1,-.25,-.7),.16],D:[[-.17,SED+.155,.31],n_(.25,-.10,1),n_(-.10,1,.05),V3(-1,-.25,-.7),.18]},
 dice:{S:[[.27,SED+.36,.36],n_(-.30,.30,1),n_(.80,-.10,-.35),V3(1,-.8,-.4),.30],D:[[-.26,SED+.33,.36],n_(.35,.25,1),n_(-.80,-.05,-.35),V3(-1,-.8,-.4),.34]},
 tiene:{S:[[.36,SED+.03,.02],n_(.45,-.75,.35),n_(.75,.55,.05),V3(1,-.1,-1),.55],D:[[-.36,SED+.03,.02],n_(-.45,-.75,.35),n_(-.75,.55,.05),V3(-1,-.1,-1),.55]}};
async function sale(){if(mobile||s.on)return;s.on=1;try{if(!s.P){const P=await creaUmano('bottegaio');s.P=P;P.passo_=.2;P.g.position.copy(POS);P.g.rotation.y=Math.PI;P.g.visible=false;PIC.g.add(P.g);if(R.compileAsync)await R.compileAsync(P.g,camera,scene).catch(()=>{})}}catch(e){s.on=0;console.warn('berto',e)}}
function scende(){s.on=0;if(s.P)s.P.g.visible=false}
/* indica un punto del mondo per qualche secondo; si guarda in giro da solo quando tace */
const indica=(p,t=4)=>{s.in_=t;s.pt=p},gioia=(t=3)=>{s.ri=t};
const testa=o=>{const P=s.P;if(!P||!P.g.visible)return null;const b=P.b[P.i('testa')];return b.getWorldPosition(o)};
function passo(dt){const P=s.P;if(!P)return;const v=s.on&&PICC.on&&modo==='uscita'&&!!PIC.D();P.g.visible=!!v;if(!v||dt<=0)return;const k=q=>1-Math.exp(-dt*q);s.t+=dt;s.in_=Math.max(0,s.in_-dt);s.ri=Math.max(0,s.ri-dt);
 /* il busto resta dritto mentre la barca rolla e batte */
 v1.set(0,1,0).applyQuaternion(q1.copy(B.q).invert());const tr=clamp(Math.atan2(-v1.x,v1.y)*.75,-.38,.38),tb=clamp(Math.atan2(-v1.z,v1.y)*.65,-.28,.28);s.rv+=((tr-s.ru)*40-s.rv*8.5)*dt;s.ru+=s.rv*dt;s.bv+=((tb-s.bu)*40-s.bv*8.5)*dt;s.bu+=s.bv*dt;s.tie+=((B.hit>.16||cur>.5?1:0)-s.tie)*(B.hit>.16?k(9):k(.7));
 const voce=VOX.forza('berto'),parla_=VOX.ora.berto?1:0;s.pa=(s.pa||0)+(parla_-(s.pa||0))*k(4);const re=Math.sin(s.t*1.5)*.012;
 /* dove guarda: chi timona, oppure il punto che indica */
 let gx=0,gy=0;if(s.in_>0&&s.pt){v2.copy(s.pt).sub(B.p).applyQuaternion(q1).sub(POS);v2.set(-v2.x,v2.y,-v2.z);gx=clamp(Math.atan2(v2.x,v2.z),-1.75,1.75);gy=0}else{v2.copy(camera.position).sub(B.p).applyQuaternion(q1).sub(POS);v2.set(-v2.x,v2.y-1.35,-v2.z);const a=Math.atan2(v2.x,v2.z),lon=v2.length();gx=Math.abs(a)<1.15&&lon<9?a*.8:.10*Math.sin(s.t*.31)-.12;gy=clamp(-Math.atan2(v2.y,Math.max(1,lon)),-.35,.30)*.6;if(!parla_&&Math.sin(s.t*.23)>.55){gx=1.1*Math.sin(s.t*.11);gy=0}}
 const vg=gx-s.gi;s.gi+=vg*k(3.2);s.gv=(s.gv||0)+(gy-(s.gv||0))*k(3);
 P.zero();P.rad.y=SED+.105;P.rad.z=-.02;P.e('bacino',-.13+s.bu*.25,s.gi*.05,s.ru*.25).e('vita',.16+s.bu*.35,s.gi*.10,s.ru*.35).e('torace',.10+s.bu*.3+re+.05*s.pa,s.gi*.17,s.ru*.3).e('collo',-.05-s.bu*.4+s.gv*.45,s.gi*.30,-s.ru*.4).e('testa',-.04-s.bu*.4+s.gv*.55+.05*voce*Math.sin(s.t*3.1),s.gi*.36,-s.ru*.4+.03*Math.sin(s.t*.7));P.fk(0,5);P.fk(5);
 for(const q of['S','D']){const z=q==='S'?1:-1;v1.set(z*.155,P.gi.pieS.y,.39+(z>0?.05:0));P.piede(q,v1,GIN,z*.20)}
 const H=s.H??={S:{t:V3(...PO_.riposo.S[0]),f:PO_.riposo.S[1].clone(),k:PO_.riposo.S[2].clone(),p:PO_.riposo.S[3].clone(),d:.2},D:{t:V3(...PO_.riposo.D[0]),f:PO_.riposo.D[1].clone(),k:PO_.riposo.D[2].clone(),p:PO_.riposo.D[3].clone(),d:.2}};
 /* i gesti cambiano ogni paio di secondi: una mano, l'altra, tutte e due */
 if(parla_&&(s.ge-=dt)<0){s.ge=rnd(2.2,1.0);s.gm=1+(Math.random()*3|0)}const mano=q=>q==='S'?s.gm&1:s.gm&2;
 for(const q of['S','D']){const h=H[q],z=q==='S'?1:-1,lato=s.in_>0&&s.pt&&(s.gi>0?q==='S':q==='D');let o=PO_.riposo[q],tt=v3.set(...o[0]);if(lato){const a=clamp(s.gi*1.15,-1.8,1.8);o=[0,v4.set(Math.sin(a),.12,Math.cos(a)).normalize().clone(),n_(Math.cos(a)*z*.6,.8,-Math.sin(a)*z*.6),V3(z,-1,-.4),.04];tt.set(z*.20+Math.sin(a)*.58,SED+.54,.02+Math.cos(a)*.58)}else if(s.tie>.45){o=PO_.tiene[q];tt.set(...o[0])}else if(parla_&&mano(q)){o=PO_.dice[q];tt.set(...o[0]);tt.y+=.035*Math.sin(s.t*4.7+z)+.05*voce;tt.z+=.03*Math.sin(s.t*3.3+z*2);tt.x+=z*.03*Math.sin(s.t*2.6)}
  const e=k(s.tie>.45?9:4.6);h.t.lerp(tt,e);h.f.lerp(o[1],e).normalize();h.k.lerp(o[2],e).normalize();h.p.lerp(o[3],e);h.d+=(o[4]-h.d)*e;P.mano(q,h.t,h.f,h.k,h.p);P.dita(q,h.d+.05*Math.sin(s.t*1.1+z),h.d*1.25,h.d*.7+.05)}
 if(P.faccia){const v=P.viso;v.bocca=VOX.bocca('berto',dt);v.ride+=((s.ri>0?1:parla_?.45:.32)-v.ride)*k(4);v.ciglia+=((s.ri>0?.55:parla_?.25+.3*Math.sin(s.t*2.1):.05)-v.ciglia)*k(5);P.faccia(dt);if(P.sgu){P.sgu.x+=(clamp(gx-s.gi,-.4,.4)-P.sgu.x)*k(9);P.sgu.y+=(.02-P.sgu.y)*k(9)}}P.fine()}
G.ogni.push(passo);G.su('porto',scende);G.su('libero',scende);
return{s,sale,scende,indica,gioia,testa,passo,POS}})();
G.dev={...G.dev,BERTO};
