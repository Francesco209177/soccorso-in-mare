/* node lod.mjs CARTELLA_MESHOPT ENTRATA.bin USCITA.bin quota1 quota2 ... : versioni leggere di una maglia, solo elenchi di triangoli (i vertici restano gli stessi).
   Entrata: Int32 [nv, ni, na] poi indici Uint32, posizioni Float32x3, attributi Float32 x na (normale e uv), pesi degli attributi Float32 x na, bloccati Uint8 */
import {readFileSync,writeFileSync} from 'fs';import {pathToFileURL} from 'url';
const [,,M,A,B,...Q]=process.argv,{MeshoptSimplifier:S}=await import(pathToFileURL(M+'/node_modules/meshoptimizer/meshopt_simplifier.js').href);await S.ready;
const b=readFileSync(A),h=new Int32Array(b.buffer.slice(b.byteOffset,b.byteOffset+12)),[nv,ni,na]=h;let o=b.byteOffset+12;const f=(T,n)=>{const r=new T(b.buffer.slice(o,o+n*T.BYTES_PER_ELEMENT));o+=n*T.BYTES_PER_ELEMENT;return r};
const I=f(Uint32Array,ni),P=f(Float32Array,nv*3),X=f(Float32Array,nv*na),W=f(Float32Array,na),L=f(Uint8Array,nv),out=[];
for(const q of Q){const[k,e]=q.split(':').map(Number);const [r,err]=S.simplifyWithAttributes(I,P,3,X,na,[...W],L,Math.floor(ni*k/3)*3,e||.02,['LockBorder'].slice(0,0));out.push(r);console.log(k,ni/3,'->',r.length/3,'errore',err.toFixed(4))}
const n=out.reduce((a,r)=>a+r.length,0),u=new Uint32Array(1+out.length+n);u[0]=out.length;let p=1+out.length;out.forEach((r,i)=>{u[1+i]=r.length;u.set(r,p);p+=r.length});writeFileSync(B,Buffer.from(u.buffer));
