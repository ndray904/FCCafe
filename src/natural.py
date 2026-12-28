# A touch more real: soft fur, colorful irises, upper eyelids, whisker freckles and gentler proportions, applied to the cats as the last step of the build.
P='../index.html'; s=open(P,encoding='utf-8').read()
def rp(a,b,n=1):
    global s
    assert s.count(a)==n,('natural.py',s.count(a),a[:90]); s=s.replace(a,b)
# build: the head a little smaller, the legs a little longer. Kittens (added later) keep their big round heads.
rp("const CATS=[\n","for(const k in SHAPES){ const q=SHAPES[k]; q.head*=.945; q.leg*=1.10; q.R*=.98; q.lr*=.95; q.neck+=.02; }\nconst CATS=[\n")
# fur: short tapering strokes that follow the body, and markings with feathery edges. Curly and hairless cats have a surface of their own.
rp("a=smoothstep(.30,.47,l), b=smoothstep(.50,.72,l);","a=smoothstep(.24,.56,l), b=smoothstep(.44,.80,l);")
rp("vec3 n=normalize(vN), base=pat(vP/uDim,vUv.x);","""vec3 n=normalize(vN), Q=vP/uDim; float U=vUv.x, fs=0.;
    #if defined(FURRY)
      { vec2 h;
      #if PART==1
        vec3 d=Q-vec3(.80,-.16,0.); h=vec2(atan(d.z,d.y+.02)*.15915+.5,length(d));
        fs=hairs(h.x,h.y,120.,6.)*smoothstep(.10,.34,h.y); Q+=normalize(d+1e-4)*fs*.040;
      #elif PART==0
        h=vec2(vUv.y,1.-vUv.x); fs=hairs(h.x,h.y*2.,104.,5.5); Q.x-=fs*.08; Q.y+=fs*.035;
      #else
        h=vec2(vUv.y,1.-vUv.x); fs=hairs(h.x,h.y*1.8,42.,5.); U=clamp(U-fs*.016,0.,1.);
      #endif
      }
    #elif defined(COATED)
      #if COATED==2
        fs=hairs(atan(vP.z,vP.x)*.15915+.5,vP.y*1.6+2.,72.,3.5);
      #else
        fs=hairs(vP.x*.9+.5,vP.y*2.2,34.,4.);
      #endif
    #endif
    vec3 base=pat(Q,U);
    #if defined(FURRY)||defined(COATED)
      base*=1.+vec3(.098,.106,.102)*fs; base=mix(base,base*vec3(1.02,.93,.90),smoothstep(-.2,-.9,fs)*.35);
    #endif""")
rp("base=fur(base,vP/uDim,vUv.x);","base=fur(base,Q,U);")
rp("#ifdef TEX\n#if PART==1\n  #define CURLS","""#if defined(FURRY)||defined(COATED)
float h1(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }
float lock(float a,float r,float N,float L){ float x=a*N, id=mod(floor(x),N), y=r*L+h1(vec2(id,3.))*7., c=floor(y), f=y-c, w=1.-f*.85, d=abs(fract(x)-.5)*2., fw=fwidth(x); return (h1(vec2(id,c))*2.-1.)*smoothstep(w+.12,w-.40,d)*smoothstep(0.,.22,f)*(1.-smoothstep(.35,1.1,fw)); }
float hairs(float a,float r,float N,float L){ return .62*lock(a,r,N,L)+.50*lock(a+.37/N,r+.31,floor(N*1.75),L*1.6); }
#endif
#ifdef TEX
#if PART==1
  #define CURLS""")
rp("defines:{...(o.outline&&{OUTLINE:1}),","defines:{...(!o.outline&&(o.part??-1)>=0&&o.tex!=1&&o.tex!=4&&{FURRY:1}),...(!o.outline&&o.coated&&{COATED:+o.coated}),...(o.outline&&{OUTLINE:1}),")
rp("(1.-smoothstep(uCheekR*.86,uCheekR,length(vec3(vP.xy,abs(vP.z))-uCheek)))*.55)","(1.-smoothstep(uCheekR*.10,uCheekR,length(vec3(vP.xy,abs(vP.z))-uCheek)))*.34)")
rp("mv.xyz+=vN*2.15*uPx*-mv.z;","mv.xyz+=vN*OUTW*uPx*-mv.z;")
rp("#ifdef TINT\n  attribute vec3 tint;","#ifndef OUTW\n  #define OUTW 2.15\n#endif\n#ifdef TINT\n  attribute vec3 tint;")
rp("...(o.outline&&{OUTLINE:1}),","...(o.outline&&{OUTLINE:1,...(kind!='tint'&&{OUTW:'1.60'})}),")
# the head: a soft bridge and muzzle, eye sockets and a slightly slimmer jaw
rp("p.setXYZ(i,x*.88,y*.82,z*(1+.09*THREE.MathUtils.smoothstep(-y,-.3,.6))); }","const w=faceAt(x,y*.82,z); p.setXYZ(i,x*.88+w[0],y*.82,z*(1+.09*THREE.MathUtils.smoothstep(-y,-.3,.6))*w[1]); }",2)
rp("const headGeo=()=>","const bump=(a,b,s)=>Math.exp(-(((a-b)/s)**2)), faceAt=(x,Y,z)=>[x>0?bump(z,0,.30)*bump(Y,-.27,.21)*.085+bump(z,0,.17)*bump(Y,-.02,.20)*.030-bump(Y,.082,.164)*bump(Math.abs(z),.42,.20)*.030:0,1-.05*THREE.MathUtils.smoothstep(-Y/.82,.35,.95)];\nconst headGeo=()=>")
rp("cache.head??=(()=>{ const g=new THREE.SphereGeometry(1,34,24)","cache.head??=(()=>{ const g=new THREE.SphereGeometry(1,46,32)")
rp("px=front(-.25,.13)-.045-(d.flat?.06:0);","px=front(-.25,.13)-(d.flat?.06:0);")
rp(".scale(.175,.145,.175).translate(px,-.25,s*.125),muzCol]);",".scale(.158,.135,.165).translate(px,-.25,s*.117),muzCol]); L.push([new THREE.SphereGeometry(1,16,12).scale(.092,.060,.112).translate(px+.012,-.372,0),muzCol]);")
rp("const q=1-((y+.25)/.145)**2-((Math.abs(z)-.125)/.175)**2; return Math.max(q>0?px+.175*Math.sqrt(q):0,front(y,z)); };","const q=1-((y+.25)/.135)**2-((Math.abs(z)-.117)/.165)**2; return Math.max(q>0?px+.158*Math.sqrt(q):0,front(y,z)+faceAt(1,y,z)[0]); };")
rp("nose.scale(.055,.055,.082).translate(muz(-.20,.05)+.005,d.flat?-.09:-.135,0); L.push([nose,d.nose||(d.coat=='point'||d.coat=='locket'?'#e08a9c':'#ff8f9e')]);","const ny=d.flat?-.105:-.155, nx=muz(-.20,.05)-.012; nose.scale(.055,.050,.076).translate(nx,ny,0); L.push([nose,'#'+C(d.nose||(d.coat=='point'||d.coat=='locket'?'#e08a9c':'#ff8f9e')).lerp(C('#c9767c'),d.nose?.15:.45).getHexString()]); for(const s of [1,-1]) L.push([new THREE.SphereGeometry(.013,8,6).scale(.6,.75,1.3).translate(nx+.048,ny-.017,s*.036),'#7a3a48']);")
rp("[[-.185,0],[-.265,.015],[-.325,.075],[-.325,.150],[-.275,.215]]","[[-.195,0],[-.265,.008],[-.312,.045],[-.325,.100],[-.300,.165]]")
rp("18,.0155,6),ink]);","18,.0115,6),ink]); { const fc='#'+C(muzCol).lerp(C('#6b4258'),.45).getHexString(); for(const s of [1,-1]) for(const [y,z] of [[-.215,.13],[-.245,.17],[-.275,.13],[-.235,.09]]) L.push([new THREE.SphereGeometry(.0085,6,4).translate(muz(y,z),y,s*z),fc]); }")
rp("for(const [y,up] of [[-.17,.13],[-.24,0],[-.31,-.12]])","for(const [y,up] of [[-.16,.17],[-.20,.09],[-.24,.01],[-.28,-.07],[-.32,-.15]])")
rp("pts=>{ const g=new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),10,.013,5)","pts=>{ const g=new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),10,.0085,4)")
rp("cheekR:.135,gloss:.35}","cheekR:.17,gloss:.10}"); rp("gloss:fl?0:.35}","gloss:fl?0:.12}")
# eyes: a ring of color that lightens toward a big soft pupil, and an upper lid with a fine lash line
rp("const er=.262*(d.flat?1.04:1);","const er=.250*(d.flat?1.04:1);")
rp("e.scale.set(er*.98,er*1.10,er*.70);","e.scale.set(er*1.05,er*1.05,er*.70); e.rotateZ(s*.05);")
rp("eyes=='cat'?d.iris2:'#ffffff',{line:false}));","eyes=='cat'?d.iris2:'#f3ead9',{line:false}));")
rp("[add(.92,1.012,s<0&&d.irisB||d.iris),add(.68,1.026,'#1c2038'),add(.27,1.042,'#ffffff',-.42,-.34),add(.13,1.042,'#ffffff',.36,.32)]","iris(add,s<0&&d.irisB||d.iris,s<0&&d.irisB?'':d.iris2)")
rp("function makeCat(d,shapeId,eyes){","""function iris(add,a,b){ const I=C(a), J=b&&b!=a?C(b).lerp(I,.05):I.clone().offsetHSL(.015,.04,.13), h=q=>'#'+q.getHexString(), K=[add(1.19,1.010,h(I.clone().multiplyScalar(.42)))], v=V(); for(let i=0;i<6;i++) K.push(add(1.10-i*.068,1.013+i*.0024,h(I.clone().lerp(J,i/5))));
  const ray=[[],[]], at=(r,w)=>v.set(Math.sin(r)*Math.cos(w),Math.sin(r)*Math.sin(w),Math.cos(r)).multiplyScalar(1.031).toArray(); for(let i=0;i<26;i++){ const w=i/26*Math.PI*2; ray[i%2].push(...at(.64,w-.045),...at(.64,w+.045),...at(.95*(.86+.14*(i*7%5)/4),w)); } ray.forEach((p,i)=>{ const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.Float32BufferAttribute(p,3)); g.setAttribute('normal',new THREE.Float32BufferAttribute(p.map(q=>q/1.031),3)); g.setAttribute('uv',new THREE.Float32BufferAttribute(new Array(p.length/3*2).fill(0),2)); K.push([g,h(i?I.clone().multiplyScalar(.74):J.clone().lerp(C('#ffffff'),.26))]); });
  const g=cap(.73), P=g.attributes.position; for(let i=0;i<P.count;i++){ v.set(P.getX(i)*.90,P.getY(i),P.getZ(i)).normalize().multiplyScalar(1.040); P.setXYZ(i,v.x,v.y,v.z); } K.push([g,'#191b2e'],add(.27,1.056,'#ffffff',-.42,-.34),add(.12,1.056,'#ffffff',.40,.32)); return K; }
function makeCat(d,shapeId,eyes){""")
rp("e.add(lid); const lash","e.add(lid); lid.add(part(cache.brow??=new THREE.TubeGeometry(new THREE.CatmullRomCurve3(Array.from({length:13},(_,i)=>{ const a=(i/12-.5)*Math.PI*.94; return V(Math.sin(a)*1.10,0,Math.cos(a)*1.10); })),24,.030,5),'flat',d.coat=='locket'||d.coat=='tuxedo'?'#1b1730':ink,{line:false})); const lash")
rp("e.lid.rotation.set(lerp(-1.62,1.30,shut),0,e.s*.34*(1-shut),'ZXY'); e.lid.visible=e.lid.rotation.x>-1.45; e.lash.visible=shut>.86;","e.lid.rotation.set(lerp(-1.06,1.30,shut),0,e.s*1.35*shut*(1-shut),'ZXY'); e.lid.children[0].visible=shut>.15; e.lid.children[1].visible=shut<=.86; e.lash.visible=shut>.86;")
# ears a little taller, and fur on ears, ruffs and cheeks
rp("ear.add(part(cache['ear'+(d.ears||'mid')]??=E.out(),'flat',s<0&&d.ear2||d.ear));","ear.scale.y=1.10; ear.add(part(cache['ear'+(d.ears||'mid')]??=E.out(),'flat',s<0&&d.ear2||d.ear,{coated:tex!=1&&tex!=4}));")
rp("'flat','#ffb3b3',{line:false}));","'flat','#f3b1a8',{line:false}));")
rp("{tex:tex==1?1:0}); body.add(c.ruff)","{tex:tex==1?1:0,coated:tex!=1&&2}); body.add(c.ruff)")
rp("tuft(3,.10,.34,.26)),'flat',d.col[0])","tuft(3,.10,.34,.26)),'flat',d.col[0],{coated:tex!=1})")
# paws: a little longer, with three toe lines
rp("m.scale.set(r*1.38,r*.86,","m.scale.set(r*1.46,r*.80,"); rp("(d.poly?[-2,-.68,.68,2]:[-1,1])","(d.poly?[-2,-.68,.68,2]:[-1.35,0,1.35])")
# long-haired tails are smoother now that the fur shows
rp("{N:tex==1?60:34,M:tex==1?30:14,blunt:5","{N:tex==1?60:fl?46:34,M:tex==1?30:fl?28:14,blunt:5")
open(P,'w',encoding='utf-8').write(s)
