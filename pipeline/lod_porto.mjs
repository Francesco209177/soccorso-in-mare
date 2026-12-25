/* Versioni leggere del porto per il telefono: node lod_porto.mjs CARTELLA_CON_MESHOPTIMIZER   (legge ../porto.json, scrive ../porto_l.json)
   Per gli altri mondi: node lod_porto.mjs CARTELLA porto_tropici.json porto_tropici_l.json
   Un solo blocco di vertici: per ogni gruppo di 'porto', 'minuto', 'colline', 'lontano' e per ogni barca all'ormeggio gli intervalli dei triangoli a due livelli.
   Livello 1: scarto di pochi centimetri, si usa a mezza distanza. Livello 2: scarto di una spanna, i pezzetti spariscono; si usa da lontano e nel riflesso. */
import fs from'fs';import zlib from'zlib';const D=process.argv[2],{MeshoptSimplifier:S}=await import(D+'/node_modules/meshoptimizer/meshopt_simplifier.js'),{MeshoptEncoder:E}=await import(D+'/node_modules/meshoptimizer/meshopt_encoder.js');await S.ready;await E.ready;
const J=JSON.parse(fs.readFileSync(new URL('../'+(process.argv[3]||'porto.json'),import.meta.url)));
const apri=o=>{const B=zlib.inflateRawSync(Buffer.from(o.d,'base64')),{n,c,b}=o,out=new Int32Array(n*c);for(let k=0;k<c;k++){let v=0;for(let i=0;i<n;i++){let z=0;for(let q=0;q<b;q++)z|=B[(q*c+k)*n+i]<<(8*q);z>>>=0;v+=(z>>>1)^-(z&1);out[i*c+k]=v}}return out};
const chiudi=(a,c)=>{const n=a.length/c,z=new Uint32Array(n*c);let mx=0;for(let k=0;k<c;k++){let v=0;for(let i=0;i<n;i++){const d=a[i*c+k]-v;v=a[i*c+k];const q=((d<<1)^(d>>31))>>>0;z[i*c+k]=q;if(q>mx)mx=q}}const b=mx<256?1:mx<65536?2:mx<16777216?3:4,B=Buffer.alloc(n*c*b);for(let q=0;q<b;q++)for(let k=0;k<c;k++)for(let i=0;i<n;i++)B[(q*c+k)*n+i]=(z[i*c+k]>>>(8*q))&255;return{n,c,b,d:zlib.deflateRawSync(B,{level:9}).toString('base64')}};
/* quinto argomento 'esatto' (Skarvoy: porto_nord.json porto_nord_l.json esatto): non fonde materiali diversi e tiene conto della neve, se no le grandi pareti di legno cambiano colore */
const esatto=process.argv[5]==='esatto',VI=[],II=[],gr={};let tot=[0,0,0];
/* scarto in metri, frazione massima di triangoli, permissivo (unisce anche oltre i bordi di materiale) */
const LIV={porto:[[.12,.25,1],[.30,.10,1]],minuto:[[.08,.25,1],[.30,.06,1]],colline:[[1,.35,1],[2.2,.14,1]],lontano:[[10,.35,1],[14,.2,1]],barca:[[.04,.35,1],[.12,.14,1]]};
for(const o of J.slice(1)){const liv=LIV[o.m]||(/gozzo|vela|lampara/.test(o.m)?LIV.barca:0);if(!liv)continue;
 const p=apri(o.p),q=apri(o.q),u=apri(o.u),c=apri(o.c),a=apri(o.a),I=Uint32Array.from(apri(o.i)),n=p.length/3,P=new Float32Array(n*3);for(let i=0;i<n*3;i++)P[i]=o.lo[i%3]+(o.hi[i%3]-o.lo[i%3])*p[i]/65535;
 const ca=a.length/n;const G=o.gr||[[0,I.length,0,0,0,0]],out=[];
 // attributi: normale, coordinate della fotografia, luce cotta, materiale
 const NA=esatto?11:10,A=new Float32Array(n*NA);for(let i=0;i<n;i++){for(let k=0;k<3;k++)A[i*NA+k]=q[i*3+k]/127;A[i*NA+3]=u[i*2]/1024;A[i*NA+4]=u[i*2+1]/1024;for(let k=0;k<3;k++)A[i*NA+5+k]=c[i*3+k]/255;A[i*NA+8]=a[i*ca+1];A[i*NA+9]=a[i*ca+2]/255;if(esatto)A[i*NA+10]=a[i*ca+3]/255}
 for(const g of G){const idx=I.subarray(g[0],g[0]+g[1]);tot[0]+=idx.length/3;let src=idx;const r=[];
  // solo i vertici del gruppo, per far prima
  const mappa=new Map,loc=new Uint32Array(idx.length);let m=0;for(let i=0;i<idx.length;i++){let k=mappa.get(idx[i]);if(k===undefined)mappa.set(idx[i],k=m++);loc[i]=k}const ori=new Uint32Array(m);for(const[k,v]of mappa)ori[v]=k;const Pl=new Float32Array(m*3),Al=new Float32Array(m*NA);for(let i=0;i<m;i++){Pl.set(P.subarray(ori[i]*3,ori[i]*3+3),i*3);Al.set(A.subarray(ori[i]*NA,ori[i]*NA+NA),i*NA)}
  let cur=loc;liv.forEach(([err,fr,perm],l)=>{const k=err*(l?.35:.6),W=[k,k,k,l?.03:.25,l?.03:.25,...Array(3).fill(k*(l?2.6:.8)),l?err*.4:2,k*.6,...(esatto?[k*(l?1.6:.8)]:[])];
   // da lontano le finestre, le persiane e i lumi fanno la faccia del paese: restano tutti interi, il resto si semplifica attorno
   let tieni=null;if(l&&o.m==='porto'){const a1=[],b1=[];for(let i=0;i<cur.length;i+=3){const K=Al[cur[i]*NA+8];(K===240||K===19||K===241?a1:b1).push(cur[i],cur[i+1],cur[i+2])}tieni=a1;cur=Uint32Array.from(b1)}
   const tgt=Math.floor(loc.length/3*fr)*3,fl=['ErrorAbsolute','Prune'];if(perm&&!esatto)fl.push('Permissive');
   let[R]=S.simplifyWithAttributes(cur,Pl,3,Al,NA,W,null,tgt,err,fl);
   if(l&&R.length>tgt*1.6){/* case intricate: ancora un giro piu' deciso */[R]=S.simplifyWithAttributes(R,Pl,3,Al,NA,W.map(x=>x*.4),null,tgt,err*1.8,fl)}
   const nr=R.length;cur=tieni?Uint32Array.from([...R,...tieni]):Uint32Array.from(R);tot[l+1]+=cur.length/3;
   // vertici usati, ordinati per la scheda grafica
   const ord=Uint32Array.from(cur),[rm,un]=E.reorderMesh(ord,true,true),inv=new Uint32Array(un);for(let i=0;i<rm.length;i++)if(rm[i]!==0xffffffff)inv[rm[i]]=i;const base=VI.length;for(let i=0;i<un;i++)VI.push([o,ori[inv[i]],tieni&&[240,19,241].includes(Al[inv[i]*NA+8])?.09:0]);const s=II.length;for(const x of ord)II.push(base+x);r.push(s,ord.length)});
  out.push(r)}
 gr[o.m]=out;o._={p,q,u,c,a,ca,P}}
const n=VI.length,lo=[1e9,1e9,1e9],hi=[-1e9,-1e9,-1e9];for(const[o,i]of VI)for(let k=0;k<3;k++){const v=o._.P[i*3+k];if(o.m==='lontano')continue;lo[k]=Math.min(lo[k],v);hi[k]=Math.max(hi[k],v)}
console.log('triangoli',tot,'vertici',n,'indici',II.length/3);for(const k in gr)console.log(k,gr[k].length,'l1',gr[k].reduce((a,r)=>a+r[1]/3,0),'l2',gr[k].reduce((a,r)=>a+r[3]/3,0));
if(process.env.SCRIVI!=='0'){const P=new Int32Array(n*3),Q=new Int32Array(n*3),U=new Int32Array(n*2),C=new Int32Array(n*3),A=new Int32Array(n*4);VI.forEach(([o,i,f],j)=>{const t=o._;for(let k=0;k<3;k++){P[j*3+k]=Math.round((t.P[i*3+k]+(f||0)*t.q[i*3+k]/127)*100);Q[j*3+k]=t.q[i*3+k];C[j*3+k]=t.c[i*3+k]}U[j*2]=t.u[i*2];U[j*2+1]=t.u[i*2+1];for(let k=0;k<t.ca;k++)A[j*4+k]=t.a[i*t.ca+k]});
 const R={gr,p:chiudi(P,3),q:chiudi(Q,3),u:chiudi(U,2),c:chiudi(C,3),a:chiudi(A,4),i:chiudi(Int32Array.from(II),1)};const F_=new URL('../'+(process.argv[4]||'porto_l.json'),import.meta.url);fs.writeFileSync(F_,JSON.stringify(R));console.log('KB',fs.statSync(F_).size>>10)}
