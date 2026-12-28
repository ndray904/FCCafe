<script>
// While the game opens: say how it is going, and never leave anyone waiting without a word. This part is on its own, so it still works if the rest does not.
window.opening=(()=>{ const q=s=>document.querySelector(s); let step='load', over=false, told=false, last=Date.now(), by='';
  const say=(t,b)=>{ if(!q('#comein')) return; q('#hi').textContent=t; if(b){ const c=q('#comein'); c.disabled=false; c.textContent=b; c.dataset.again=1; } };
  const fail=(why,e)=>{ if(over||told) return; told=true; console.error(e||why); const m=String(e?.message||e||'').slice(0,140); say(why,'Try Again'); if(m){ const s=q('#title small'); if(s){ by=s.textContent; s.textContent='What happened ('+step+'): '+m; } } };
  const timer=setInterval(()=>{ if(told) return; if(document.hidden){ last=Date.now(); return; } if(Date.now()-last>25000) say(step=='load'?'This is taking a while. Your connection may be slow.':'This is taking longer than it should.','Try Again'); },2000);
  addEventListener('error',e=>{ if(e.error||e.message) fail('Something went wrong while opening. Your cafe is still saved.',e.error||e.message); });
  addEventListener('unhandledrejection',e=>fail('Something went wrong while opening. Your cafe is still saved.',e.reason));
  q('#title').addEventListener('click',e=>{ if(q('#comein').dataset.again){ e.stopImmediatePropagation(); if(e.target.id=='comein') location.reload(); } },true);
  return { step(s,text){ if(over||told) return; step=s; last=Date.now(); const c=q('#comein'); if(!c) return; if(c.dataset.again){ delete c.dataset.again; c.disabled=true; q('#hi').textContent='The cats are just waking up.'; } if(text) c.textContent=text; }, fail, done(){ over=true; clearInterval(timer); const s=q('#title small'); if(by&&s) s.textContent=by; const c=q('#comein'); if(c) delete c.dataset.again; } }; })();
</script>
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.180.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.180.0/examples/jsm/"}}</script>
<script type="module">
let THREE,mergeGeometries,RoundedBoxGeometry;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)], msg=$('#msg');
try{ THREE=await import('three'); ({mergeGeometries}=await import('three/addons/utils/BufferGeometryUtils.js')); ({RoundedBoxGeometry}=await import('three/addons/geometries/RoundedBoxGeometry.js')); }catch(e){ window.opening?.fail('Part of the game could not load. Please check your connection.',e); throw e; }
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
const scene=new THREE.Scene(), camera=new THREE.PerspectiveCamera(32,1,.5,420);
