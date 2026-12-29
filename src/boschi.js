/* ───────── I boschi: le piante arrivano dal porto (posto, specie, grandezza); qui si mescolano a chiazze, si aprono i campi e si seminano quelle che mancano ─────────
   Specie: Costa del Corvo 0 pino a ombrello, 1 cipresso, 2 palma, 3 ulivo, 4 leccio, 5 albero, 6-7 macchia, 8 cespo, 9 oleandro. Skarvøy 0-2 e 8 abeti, 3-4 betulle, 5 salice, 6 erica, 7 ciuffo, 9 betulla nana.
   Baia Coralina 0-1 cocco, 2 banano, 3 albero del pane, 4 ceiba, 5 e 7 giungla, 6 mangrovia, 8 fiamma, 9 uva di mare */
const chiazza=(x,z)=>.55*Math.sin(x*.0171+z*.0093+1.3)*Math.cos(z*.0213-x*.0061)+.45*Math.sin(x*.0389-z*.0311+.4)*Math.cos(x*.0127+z*.0447);
function bosco(v,st,g){
 const n=v.length/6|0,A=[],B=[],C=9,M=new Map();let s=77;const r=()=>(s=s*16807%2147483647)/2147483647;                 // sempre lo stesso bosco
 const ch=(x,z)=>(Math.floor(x/C)+4096)*8192+Math.floor(z/C)+4096,metti=(x,y,z,k,e,l)=>{const c=ch(x,z);A.push(x,y,z,k);B.push(e,l,r());M.has(c)?M.get(c).push(x,z):M.set(c,[x,z])};
 // quante piante attorno a un punto e quanto e' lontana la piu' vicina
 const attorno=(x,z,R)=>{let q=0,m=1e9;const k=Math.ceil(R/C);for(let i=-k;i<=k;i++)for(let j=-k;j<=k;j++){const l=M.get(ch(x+i*C,z+j*C));if(l)for(let a=0;a<l.length;a+=2){const d=Math.hypot(l[a]-x,l[a+1]-z);if(d<R)q++;if(d<m)m=d}}return[q,m]};
 for(let i=0;i<n;i+=st){const j=i*6,x=v[j]/20,y=v[j+1]/20,z=v[j+2]/20,l=v[j+5]/255;let k=v[j+3]/200,e=v[j+4];const p=chiazza(x,z),c=campo(x,z),q=r(),w=r();
  if(MO===2){
   if(c>.5){if(e!==9&&e!==6){if(q<.80)continue;e=q<.90?0:2;k=e?.8+.4*w:1+.5*w}}
   else if(e===5||e===7){if(q<.20+.13*p){e=w<.75?0:1;k=1+.75*r()}else if(q<.26+.13*p&&z<-60){e=4;k=.95+.6*w}else if(q<.34){e=3;k=.9+.5*w}else k*=(.58+.95*w*w)*(1+.24*p)}
   else if(e===3||e===4)k*=.8+.55*w}
  else if(MO===1){if(e<5||e===8)k*=.9+.75*w}
  else{const al_=e===0||e>=4&&e<=8;
   if(c>.5){if(al_){if(q<.74)continue;e=q<.94?3:1;k=e===3?.75+.45*w:.65+.45*w}}
   else if(e===4||e===5){if(p>.30&&q<.62&&y<125){e=3;k=.9+.5*w}else if(p<-.34&&q<.45){e=0;k=.8+.45*w}else if(q>.94){e=1;k=.75+.4*w}else k*=(.62+.62*w)*(1-.12*p)}}
  metti(x,y,z,k,e,l)}
 // la semina: punti a caso sui triangoli del pendio, solo dove il bosco c'e' gia' (mai in paese) e mai addosso a un'altra pianta
 if(g&&!mobile&&MO){const P=g.attributes.position.array,I=g.index.array,T_=[],S=[];let tot=0;const y0=MO===1?9:14,y1=MO===1?150:235,ry=MO===1?.70:.76;
  for(let t=0;t<I.length;t+=3){const a=I[t]*3,b=I[t+1]*3,c=I[t+2]*3,y=(P[a+1]+P[b+1]+P[c+1])/3;if(y<y0||y>y1)continue;const ux=P[b]-P[a],uy=P[b+1]-P[a+1],uz=P[b+2]-P[a+2],vx=P[c]-P[a],vy=P[c+1]-P[a+1],vz=P[c+2]-P[a+2],nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx,L=Math.hypot(nx,ny,nz);if(L<1e-6||Math.abs(ny)/L<ry)continue;tot+=L/2;S.push(tot);T_.push(t)}
  const vuoi=MO===1?1500:2300,rag=MO===1?26:15,min=MO===1?3.4:3.6;let fatti=0;
  for(let i=0;i<vuoi*7&&fatti<vuoi&&tot;i++){const q=r()*tot;let a=0,b=S.length-1;while(a<b){const m=a+b>>1;S[m]<q?a=m+1:b=m}const t=T_[a];let u=r(),w=r();if(u+w>1){u=1-u;w=1-w}const A_=I[t]*3,B_=I[t+1]*3,C_=I[t+2]*3,f=o=>P[A_+o]+(P[B_+o]-P[A_+o])*u+(P[C_+o]-P[A_+o])*w,x=f(0),y=f(1),z=f(2);
   if(campo(x,z)>.3)continue;const p=chiazza(x*1.7,z*1.7),[q_,d]=attorno(x,z,rag);if(q_<2||d<min||MO===1&&p<-.05)continue;const h=r(),k=r();
   if(MO===1)metti(x,y-.1,z,(h<.7?.55:.5)+.55*k,h<.34?0:h<.68?1:h<.80?2:h<.92?3:4,0);
   else metti(x,y-.15,z,h<.40?.85+.7*k:h<.62?.8+.5*k:.55+.5*k,h<.40?(k<.7?0:1):h<.62?2:h<.80?3:9,0);fatti++}}
 return[new Float32Array(A),new Float32Array(B)]}
