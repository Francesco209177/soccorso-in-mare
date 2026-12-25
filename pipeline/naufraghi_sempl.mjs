// semplificazione per naufraghi.py: node naufraghi_sempl.mjs CARTELLA_MESHOPT ingresso.json uscita.json   (ingresso: elenco di parti {p,a,i,n:[triangoli per livello]})
import fs from'fs';const[,,D,A,B]=process.argv,{MeshoptSimplifier:S}=await import(D+'/node_modules/meshoptimizer/meshopt_simplifier.js'),{MeshoptEncoder:E}=await import(D+'/node_modules/meshoptimizer/meshopt_encoder.js');await S.ready;await E.ready;
const J=JSON.parse(fs.readFileSync(A)),o=[];for(const q of J){const P=new Float32Array(q.p),T=new Float32Array(q.a),k=q.k;let I=new Uint32Array(q.i),v=0;const l=[],W=q.w;for(const n of q.n){if(I.length/3>n){const lock=q.lock&&!v++?new Uint8Array(q.lock):null; // labbra e palpebre intatte solo da vicino
const[R,e]=S.simplifyWithAttributes(I,P,3,T,k,W,lock,n*3,q.err??.2,q.f??[]);I=R}l.push(Array.from(I))}o.push(l)}
fs.writeFileSync(B,JSON.stringify(o));
