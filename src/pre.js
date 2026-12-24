<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.180.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.180.0/examples/jsm/"}}</script>
<script type="module">
let THREE,mergeGeometries,RoundedBoxGeometry;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)], msg=$('#msg');
try{ THREE=await import('three'); ({mergeGeometries}=await import('three/addons/utils/BufferGeometryUtils.js')); ({RoundedBoxGeometry}=await import('three/addons/geometries/RoundedBoxGeometry.js')); }catch(e){ document.body.classList.add('stuck'); msg.textContent='The 3D library could not load. Check your connection and reload.'; throw e; }
let renderer;
try{ renderer=new THREE.WebGLRenderer({canvas:$('#c'),antialias:true}); renderer.debug.checkShaderErrors=false; }catch(e){ document.body.classList.add('stuck'); msg.textContent='This browser has 3D graphics turned off, so the cats cannot be drawn.'; throw e; }
// Colours are authored directly in screen space, so skip colour conversion (as in Friendly Fish Tank).
THREE.ColorManagement.enabled=false; renderer.outputColorSpace=THREE.LinearSRGBColorSpace;
/* motion: 1 is lively, .35 is gentle. Follows the device unless the person chooses, and that choice stays on this device. */
let calm=1, motion0='auto'; try{ motion0=localStorage.getItem('catcafe-motion')||'auto'; }catch(e){} if(!['auto','full','gentle'].includes(motion0)) motion0='auto';
const lessMotion=matchMedia('(prefers-reduced-motion:reduce)');
function setMotion(){ calm=motion0=='gentle'||motion0=='auto'&&lessMotion.matches?.35:1; document.documentElement.classList.toggle('gentle',calm<1); for(const b of $$('[data-motion]')) b.setAttribute('aria-pressed',b.dataset.motion==motion0); }
for(const b of $$('[data-motion]')) b.onclick=()=>{ motion0=b.dataset.motion; try{ localStorage.setItem('catcafe-motion',motion0); }catch(e){} setMotion(); }; lessMotion.addEventListener?.('change',setMotion); setMotion();
const V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z), C=h=>new THREE.Color(h), {clamp,lerp,damp,smoothstep}=THREE.MathUtils;
const rnd=(a,b)=>a+Math.random()*(b-a), pick=a=>a[0|Math.random()*a.length], ease=t=>t*t*(3-2*t), wrap=a=>Math.atan2(Math.sin(a),Math.cos(a));
const scene=new THREE.Scene(), camera=new THREE.PerspectiveCamera(32,1,.5,160);
