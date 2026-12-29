# Puts the game together: python3 src/build.py  ->  index.html
# The cat shapes and toon shading come from extras/meet-the-cats.html, then get the changes below.
import os,sys
sys.dont_write_bytecode=True
os.chdir(os.path.dirname(os.path.abspath(__file__)))
s=open('../extras/meet-the-cats.html',encoding='utf-8').read()
a=s.index('/* ---------- shared look'); b=s.index('/* ---------- backdrop'); m=s[a:b]
def r(x,y,n=1):
    global m
    assert m.count(x)==n,(m.count(x),x); m=m.replace(x,y)
r("const G={uTime:{value:0},uPx:{value:.001}};","""const G={uTime:{value:0},uPx:{value:.001},uNight:{value:0},uDusk:{value:0},uLamp:{value:Array.from({length:8},()=>new THREE.Vector4(0,0,0,.001))},uLampC:{value:Array.from({length:8},()=>V(1,1,1))},uLamps:{value:0},uSnow:{value:0}};
// A warm wash at sunset, moonlit blues at night, and stepped pools of light round the lamps, as in the fish tank.
const GRADE=/*glsl*/`uniform float uNight,uDusk; uniform vec4 uLamp[8]; uniform vec3 uLampC[8]; uniform int uLamps;
vec3 grade(vec3 c,vec3 w){ vec3 o=mix(c,c*vec3(1.02,.82,.78)+vec3(.05,.01,.03),uDusk); o=mix(o,c*vec3(.40,.49,.78)+vec3(.02,.04,.11),uNight);
  if(uNight>.01){ vec3 l=vec3(0.); for(int i=0;i<uLamps;i++){ float q=1.-length(w-uLamp[i].xyz)/uLamp[i].w; if(q>0.) l+=uLampC[i]*(.40*q+.16*smoothstep(0.,.03,q)+.14*smoothstep(.33,.36,q)+.12*smoothstep(.62,.65,q)); } o+=c*min(l,vec3(1.15))*uNight*.62; } return o; }`;""")
r("uniform float uPx; varying vec3 vN,vP,vV;","uniform float uPx; varying vec3 vN,vP,vV,vW;")
r("vec4 mv=modelViewMatrix*vec4(p,1.); vN","vec4 mv=modelViewMatrix*vec4(p,1.); vW=(modelMatrix*vec4(p,1.)).xyz; vN")
r("uCheekR,uGloss,uID; varying vec3 vN,vP,vV; varying vec2 vUv;","uCheekR,uGloss,uID; varying vec3 vN,vP,vV,vW; varying vec2 vUv;\n${GRADE}")
r("gl_FragColor=vec4(c,1.);","gl_FragColor=vec4(grade(c,vW),1.);")
r("new THREE.SphereGeometry(1,44,32)","new THREE.SphereGeometry(1,34,24)")
r("{N:40,M:32,blunt","{N:30,M:24,blunt")
r("const N=o.N||30,M=o.M||20","const N=o.N||20,M=o.M||14")
r("new THREE.SphereGeometry(1,26,18)","new THREE.SphereGeometry(1,20,14)")
r("  case 'stretch':","  case 'scratch': return P([[-L*.62,leg+R*.50,0],[-L*.42,leg+R*1.5,0],[L*.05,leg+R*2.3,0],[L*.30,leg+L*1.75,0]],[L*.34+head*.30,leg+L*1.75+head*.55,0],[0,.10,0],[[L*1.12,leg+L*1.95,z*.8],[L*1.12,leg+L*1.75,-z*.8],[-L*.30,0,z*1.2],[-L*.45,0,-z*1.2]],[[-.40*T,-.05,.04],[-.75*T,-.12,.12],[-1.0*T,.12,.2]]);\n  case 'stretch':")
r("if(a.kick&&","if(a.paws&&i<2) foot.y+=Math.sin(a.paws*13+i*Math.PI)*.13; if(a.kick&&")
r("const muzCol=d.coat","const muzCol=d.muz?d.muz:d.coat=='calico'?'#fffaf0':d.coat")
r("  case 'scratch':","  case 'peek': { const q=R*.86; return P([[-L*.62,q,0],[-L*.3,q+.07,0],[L*.2,q+.06,0],[L*.5,q+.08,0]],[L*.5+head*.26,q+.14+head*.60,0],[0,0,0],[[L*.62,0,z*.7],[L*.62,0,-z*.7],[-L*.10,0,R*.7],[-L*.10,0,-R*.7]],[[-.02*T,-q*.55,.18*T],[.10*T,-q*.72,.34*T],[.44*T,-q*.72,.34*T]],.1); }\ncase 'peekup': { const H=leg*.92+R*1.55; return P([[-L*.52,R*.78,0],[-L*.56,R*1.45,0],[-L*.02,H*.72,0],[L*.12,H,0]],[L*.12+head*.34,H+head*.52,0],[0,0,0],[[L*.42,0,.15],[L*.42,0,-.15],[-L*.05,0,R*.7],[-L*.05,0,-R*.7]],[[-.02*T,-R*.45,.18*T],[.10*T,-R*.60,.34*T],[.44*T,-R*.60,.34*T]]); }\n  case 'ready': { const q=leg*.42+R*.72; return P([[-L*.84,q+R*.16,0],[-L*.3,q+R*.26,0],[L*.35,q-.02,0],[L*.84,q,0]],[L*.84+head*.40,q+head*.52,0],[0,.10,0],[[L*.72,0,z],[L*.72,0,-z],[-L*.42,0,z*1.35],[-L*.42,0,-z*1.35]],[[-.24*T,.12,0],[-.20*T,.48*T,.04],[.04*T,.66*T,.10]]); }\n  case 'eat': { const q=y*.98; return P([[-L*.94,q+.03,0],[-L*.4,q+.06,0],[L*.35,q-.04,0],[L*.88,q-.16,0]],[L*.88+head*.62,leg*.60+head*.52,0],[0,-.42,0],[[L*.62,0,z],[L*.62,0,-z],[-L*.70,0,z],[-L*.70,0,-z]],up,.25); }\n  case 'scratch':")
r("  #endif\n  gl_FragColor=vec4(grade(c,vW),1.);","  #ifdef FROST\n    if(uSnow>.01&&!(vW.x<1.25&&vW.z<.12&&vW.y<(vW.x>-14.6?max(7.7,min(vW.x+14.4,1.1-vW.x)<1.25?mix(11.2,15.65,max(0.,min(vW.x+14.4,1.1-vW.x))/1.25):max(12.65,15.65-(min(vW.x+14.4,1.1-vW.x)-1.25)*1.017))+.03:5.25)&&vW.y>-.1)){ float up=(vec4(n,0.)*viewMatrix).y; c=mix(c,vec3(.95,.97,1.)*mix(vec3(.86,.87,.98),vec3(1.),a),smoothstep(.66,.72,up)*uSnow*.95); }\n  #endif\n  #endif\n  gl_FragColor=vec4(grade(c,vW),1.);")
r("uCheekR,uGloss,uID; varying vec3 vN,vP,vV,vW;","uCheekR,uGloss,uID,uSnow; varying vec3 vN,vP,vV,vW;")
from cats_patch import apply
apply(r,None)
import style
style.apply(r)
r("uNight:{value:0},uDusk:{value:0},","uNight:{value:0},uDusk:{value:0},uCozy:{value:0},uPaperA:{value:0},uPaperB:{value:1},uPaperC:{value:8},")
r("const GRADE=/*glsl*/`uniform float uNight,uDusk;","const GRADE=/*glsl*/`uniform float uNight,uDusk,uCozy;")
r("  if(uNight>.01){ vec3 l=vec3(0.);","  // on a rainy day it is softly grey outside and a little dim indoors, so the lamps come on\n  o=mix(o,o*vec3(.86,.85,.93),uCozy);\n  if(uNight+uCozy>.01){ vec3 l=vec3(0.);")
r("l+=uLampC[i]*(.40*q+.16*smoothstep(0.,.03,q)+.14*smoothstep(.33,.36,q)+.12*smoothstep(.62,.65,q));","l+=uLampC[i]*.82*smoothstep(0.,.8,q);") # soft pools of light that melt into each other
r("o+=c*min(l,vec3(1.15))*uNight*.62;","vec3 dim=o; o+=c*1.25*(1.-exp(-1.15*l))*(uNight*.62+uCozy*.26); o=max(dim,min(o,c*vec3(1.02,.965,.955)+.01));") # lamplight brightens things up to their own daytime color, and no further
r("if(a.paws&&i<2) foot.y","if(a.knead&&i<2){ const q=Math.sin((a.kt||0)+i*Math.PI); foot.y+=Math.max(0,q)*.13*a.knead; foot.x+=q*.05*a.knead; } if(a.twitch&&i<2) foot.x+=Math.sin(t*19+i*2)*.022*a.twitch*Math.max(0,Math.sin(t*2.3+i)); if(a.paws&&i<2) foot.y")
r("  case 'belly':","  case 'knead': { const q=leg*.62+R*.70; return P([[-L*.86,q+R*.10,0],[-L*.35,q+R*.22,0],[L*.32,q+.02,0],[L*.80,q-.02,0]],[L*.80+head*.42,q+head*.42,0],[0,-.16,0],[[L*.94,.0,z*.8],[L*.94,.0,-z*.8],[-L*.46,0,z*1.3],[-L*.46,0,-z*1.3]],[[-.34*T,.02,0],[-.60*T,.12,.10],[-.80*T,.34,.16]],.3); }\n  case 'belly':")
r("uCheekR,uGloss,uID,uSnow;","uCheekR,uGloss,uID,uSnow,uPaperA,uPaperB,uPaperC;")
# Outlines: a tin, a pot or an ear has a hard edge where two faces meet, and pushing each face out by itself tears the line there. "rim" is one shared direction for each corner, so the line stays whole.
r("  attribute vec3 tint; varying vec3 vT;","  attribute vec3 tint; varying vec3 vT;\n  #ifdef OUTLINE\n    attribute vec4 rim;\n  #endif")
r("  vec3 p=position,n=normal; vP=position; vUv=uv;","  vec3 p=position,n=normal; vP=position; vUv=uv;\n  #if defined(TINT)&&defined(OUTLINE)\n    if(dot(rim.xyz,rim.xyz)>.1) n=rim.xyz;\n  #endif")
r("const dye=(g,c)=>{ const k=C(c), n=g.attributes.position.count, t=new Float32Array(n*3); for(let i=0;i<n;i++) t.set([k.r,k.g,k.b],i*3); g=g.index?g.toNonIndexed():g; const m=g.attributes.position.count, q=new Float32Array(m*3); for(let i=0;i<m;i++) q.set([k.r,k.g,k.b],i*3); g.setAttribute('tint',new THREE.BufferAttribute(q,3)); return g; };",
"""const HARD=/^(Cylinder|Cone|Extrude|Lathe)/;
// Corners that neighbors share are kept once, so the graphics chip works each of them out once instead of up to six times. The given shape is left as it is.
const weld=(g,bends)=>{ const o=new THREE.BufferGeometry(), A=g.attributes; if(g.index){ o.setAttribute('position',A.position); o.setAttribute('normal',A.normal); if(bends) o.setAttribute('uv',A.uv); o.setIndex(g.index); return o; } if(bends){ for(const k of ['position','normal','uv']) o.setAttribute(k,A[k]); o.setIndex(Array.from({length:A.position.count},(_,i)=>i)); return o; } /* things that bend along a body need to know how far along they are */ const P=A.position.array, N=A.normal.array, m=A.position.count, first=new Map(), next=new Int32Array(m).fill(-1), from=new Int32Array(m), ix=new Uint32Array(m); let n=0;
  for(let i=0;i<m;i++){ const a=i*3, x=P[a], y=P[a+1], z=P[a+2], key=((Math.round(x*4e3)+65536)*131072+Math.round(y*4e3)+65536)*131072+Math.round(z*4e3)+65536; let j=first.get(key)??-1; const head=j; while(j>=0){ const b=from[j]*3; if(Math.abs(P[b]-x)+Math.abs(P[b+1]-y)+Math.abs(P[b+2]-z)<1e-5&&Math.abs(N[b]-N[a])+Math.abs(N[b+1]-N[a+1])+Math.abs(N[b+2]-N[a+2])<.004) break; j=next[j]; } if(j<0){ j=n++; from[j]=i; next[j]=head; first.set(key,j); } ix[i]=j; }
  const p=new Float32Array(n*3), q=new Float32Array(n*3); for(let j=0;j<n;j++) for(let c=0,b=from[j]*3;c<3;c++){ p[j*3+c]=P[b+c]; q[j*3+c]=N[b+c]; } o.setAttribute('position',new THREE.BufferAttribute(p,3)); o.setAttribute('normal',new THREE.BufferAttribute(q,3)); o.setIndex(new THREE.BufferAttribute(ix,1)); return o; };
const dye=(g,c,bends)=>{ const k=C(c), hard=HARD.test(g.type)&&!g.userData.keep; g=weld(g,bends); const m=g.attributes.position.count, q=new Float32Array(m*3), rim=new Int8Array(m*4); for(let i=0;i<m;i++){ q[i*3]=k.r; q[i*3+1]=k.g; q[i*3+2]=k.b; }
  if(hard){ const P=g.attributes.position.array, N=g.attributes.normal.array, at=new Map(), key=new Array(m); for(let i=0;i<m;i++){ const a=i*3, id=key[i]=((Math.round(P[a]*2e3)+65536)*131072+Math.round(P[a+1]*2e3)+65536)*131072+Math.round(P[a+2]*2e3)+65536; let s=at.get(id); if(!s) at.set(id,s=[0,0,0]); const w=((N[a]*50|0)+64)*16384+((N[a+1]*50|0)+64)*128+(N[a+2]*50|0)+64; if(s.indexOf(w,3)<0){ s.push(w); s[0]+=N[a]; s[1]+=N[a+1]; s[2]+=N[a+2]; } } for(let i=0;i<m;i++){ const s=at.get(key[i]), l=Math.hypot(s[0],s[1],s[2]); if(l>.2) for(let j=0;j<3;j++) rim[i*4+j]=Math.round(s[j]/l*127); } }
  g.setAttribute('tint',new THREE.BufferAttribute(q,3)); g.setAttribute('rim',new THREE.BufferAttribute(rim,4,true)); return g; };""")
# Everything made of merged shapes: painted-on details go last and are left out of the outline, and whatever is outside the picture is not drawn.
r("const kit=(list,o={})=>part(mergeGeometries(list.map(([g,c])=>dye(g,c))),'tint','#fff',{gloss:.34,...o});",
"""const kit=(list,o={})=>{ const L=[...list.filter(p=>!p[0].userData.plain),...list.filter(p=>p[0].userData.plain)], lined=L.length-list.filter(p=>p[0].userData.plain).length; let n=0; const D=L.map(([g,c],i)=>{ const q=dye(g,c,o.soft); if(i<lined) n+=q.index.count; return q; }), m=part(mergeGeometries(D),'tint','#fff',{gloss:.34,...o}), s=m.children[0]; m.frustumCulled=true; m.geometry.userData.own=1; /* belongs to this one thing alone, so it can go when the thing goes */
  if(s){ s.frustumCulled=true; if(lined<L.length){ const g=new THREE.BufferGeometry(); for(const k in m.geometry.attributes) g.setAttribute(k,m.geometry.attributes[k]); g.setIndex(m.geometry.index); g.setDrawRange(0,n); m.geometry.computeBoundingSphere(); g.boundingSphere=m.geometry.boundingSphere; g.userData.own=1; s.geometry=g; } } return m; };""")
r("  c.gape=damp(c.gape,a.gape||0,14,dt);","  if(c.charm) charmSwing(c,t);\n  c.gape=damp(c.gape,a.gape||0,14,dt);")
# cats of your own: a marbled coat, a color for white markings, and markings painted over any coat
r("van:`","""marble:`
  #if PART==1
    float a=abs(q.z), hi=q.y-.3*a; vec3 c=mix(uCol,uCol2,1.-smoothstep(-.30,-.10,q.y+.62*a*a-.02*sin(q.z*12.))); c=mix(c,uCol2,.42*(1.-smoothstep(.05,.09,abs(length(vec2(a-.43,(q.y-.08)*.9))-.29)))*(1.-smoothstep(.16,.32,q.y))*smoothstep(.10,.26,a)*smoothstep(.1,.3,q.x));
    float w=.012*sin(q.y*31.)+.10*(q.y-.4), k=1.-smoothstep(.022,.036,min(abs(a-.060-w*.5),min(abs(a-.165-w),abs(a-.275-w*1.5)))); k*=smoothstep(.33,.38,hi)*smoothstep(-.3,.0,sin(q.y*23.+a*9.)+.75);
    float y1=q.y+.10-.30*(q.x-.2)+.03*sin(q.x*12.); k=max(k,(1.-smoothstep(.030,.046,min(abs(y1),abs(y1+.17))))*smoothstep(.60,.68,a+.06*q.x)*step(-.62,q.x));
    /* swirls run up the neck and over the back of the head, right to the ears, with a dark line down the middle */
    { vec2 p=vec2(q.y*4.1+q.x*1.9+(q.z<0.?1.7:.4),a*3.3-q.x*3.5+(q.z<0.?1.1:.2)); for(int i=0;i<3;i++){ float j=float(i); p+=.52*vec2(sin(p.y*1.8+1.7*j+.6),cos(p.x*1.6+2.1*j)); } float f=sin(p.x*1.5+p.y*1.15), th=mix(.78,-.52,uAmt), sw=smoothstep(th,th+.12,f), ar=smoothstep(.20,.04,q.x+.05*sin(q.y*11.)+.10*smoothstep(-.1,-.5,q.y)); sw=max(sw,(1.-smoothstep(.07,.11,a+.015*sin(q.y*17.)))*smoothstep(-.02,-.25,q.x)); c=mix(c,mix(uCol,uCol2,.45*(1.-smoothstep(-1.,th-.10,f))),ar); k=mix(k,sw*(1.-.30*smoothstep(th+.50,th+.85,f)*(1.-smoothstep(.90,1.,f))),ar); } k=max(k,.72*(1.-smoothstep(.075,.110,a))*smoothstep(-.20,-.13,q.y)*(1.-smoothstep(.10,.26,q.y))*step(.4,q.x));
    return mix(c,uCol3,k);
  #elif PART==0
    float sg=q.z<0.?1.:0., v=abs(atan(q.z,q.y)); vec2 p=vec2(q.x*2.7+sg*2.3,v*1.45+sg*.7); for(int i=0;i<3;i++){ float j=float(i); p+=.52*vec2(sin(p.y*1.8+1.7*j+.6),cos(p.x*1.6+2.1*j)); }
    float f=sin(p.x*1.5+p.y*1.15), th=mix(.62,-.78,uAmt), k=smoothstep(th,th+.12,f); vec3 c=mix(uCol,uCol2,.45*(1.-smoothstep(-1.,th-.10,f)));
    vec3 d=mix(uCol3,mix(uCol3,uCol,.22),smoothstep(th+.55,th+.95,f)*(1.-smoothstep(.92,1.,f))); k=max(k,1.-smoothstep(.34+.06*sin(q.x*15.),.44+.06*sin(q.x*15.),v));
    float ch=smoothstep(.62,.74,q.x-.35*q.y)*smoothstep(1.55,1.95,v); k=mix(k,smoothstep(.35,.60,sin(q.y*17.+3.*abs(q.z)+1.)),ch*step(q.y,.55)); float b=smoothstep(2.35,2.60,v); c=mix(c,uCol2,b); k*=1.-b*smoothstep(-.35,-.15,sin(q.x*17.+1.));
    return mix(c,d,k);
  #elif PART==2
    float e=sin(atan(q.y,q.z)+uID*2.), k=smoothstep(.0,.18,sin(u*21.+1.3*e+uID)-mix(-1.25,.86,smoothstep(.05,.86,u))-.25+.4*uAmt); return mix(mix(uCol,uCol2,smoothstep(.72,.95,u)*.55),uCol3,k);
  #else
    float k=1.-smoothstep(.62,.76,sin(u*23.+.5+.7*sin(atan(q.y,q.z))))*(1.-step(.70,u)); return mix(uCol,uCol3,k);
  #endif`,
van:`""")
r("uCheek,uDim; uniform float uCheekR,","uCheek,uDim,uCol4,uCol5,uWarm; uniform vec4 uMk,uMk2; uniform float uAmt,uCheekR,")
r("""vec3 pat(vec3 q,float u){ ${coats[kind]}
}""","""vec3 pat${own?0:''}(vec3 q,float u){ ${coats[kind]}
}
${own?`vec3 pat(vec3 q,float u){ vec3 c=pat0(q,u); float a=abs(q.z);
  #if PART==0
    float k=uMk.y*smoothstep(.0,.05,q.x*1.05-mix(.98,.60,uMk.y)-.75*q.y-.25*a); c=mix(c,uCol5,step(.5,uMk2.x)*min(1.,1.6*(1.-smoothstep(-.62,-.55,q.y+.05*sin(q.x*11.))))); return mix(c,uCol4,min(1.,k*1.6));
  #elif PART==1
    float k=step(.5,uMk2.y)*(1.-smoothstep(0.,.03,q.y+.17+.60*a*a-.02*sin(a*14.))); c=mix(c,uCol5,step(.05,uMk.z)*(1.-smoothstep(0.,.03,a-(.05+.13*uMk.z-.16*max(0.,q.y)*uMk.z)*sqrt(clamp((.60-q.y)*4.,0.,1.))))*step(q.y,.60)*step(0.,q.x)*step(-.30,q.y)); return mix(c,uCol4,k);
  #elif PART==2
    return mix(c,uCol4,step(.02,uMk.x)*smoothstep(1.-uMk.x,1.03-uMk.x,u+.03*sin(vUv.y*19.)));
  #elif PART==3
    return mix(c,uCol4,step(.02,uMk.w)*smoothstep(1.-uMk.w,1.03-uMk.w,u+.03*sin(vUv.y*19.)));
  #else
    return c;
  #endif
}`:''}""")
r("const frag=(kind,part)=>","const frag=(kind,part,own)=>"); r("fragmentShader:frag(kind,o.part??-1)","fragmentShader:frag(kind,o.part??-1,!!o.own)")
r("uID:{value:o.id||0},","uID:{value:o.id||0},uAmt:{value:o.amt??.6},...(o.own&&{uCol4:{value:C(o.own.cols[o.part]?.[0]||o.own.white)},uCol5:{value:C(o.own.cols[o.part]?.[1]||o.own.white)},uWarm:{value:C(o.own.warm||'#ffffff')},uMk:{value:new THREE.Vector4(...o.own.mk)},uMk2:{value:new THREE.Vector4(...o.own.mk2)}}),")
for i in (0,1,2,3): r("{part:%d,tex,"%i,"{part:%d,tex,own:d.own,amt:d.amt,"%i)
r("d.coat=='point'||d.coat=='locket'?'#e08a9c':'#ff8f9e'","d.nose||(d.coat=='point'||d.coat=='locket'?'#e08a9c':'#ff8f9e')")
r("'flat',d.coat=='locket'||d.coat=='tuxedo'?'#2a2542':'#6b4258'","'flat',d.rim||(d.coat=='locket'||d.coat=='tuxedo'?'#2a2542':'#6b4258')")
r("d.coat=='mitted'?'#ffffff':['point'","d.ruff?d.ruff:d.coat=='mitted'?'#ffffff':['point'")
# the mackerel tabby: narrow broken stripes, a dark spine, an M over the eyes, lines sweeping back from them, and pale spectacles
r("van:`","""mackerel:`
  float tk=smoothstep(.62,.80,sin(q.x*37.+sin(q.y*19.+q.z*11.)*2.)*sin(q.y*29.-q.z*23.+q.x*9.));
  #if PART==1
    float a=abs(q.z), fr=smoothstep(.02,.22,q.x); vec3 c=mix(uCol,mix(uCol,uCol3,.30),smoothstep(.25,.62,q.y)*.8+.25*(1.-fr)); c=mix(c,uCol3,tk*.22*smoothstep(.0,.3,q.y+.5*(1.-fr)));
    c=mix(c,uCol2,1.-smoothstep(-.36,-.22,q.y+.55*a*a-.02*sin(q.z*12.))); float ring=length(vec2(a-.43,(q.y-.085)*.88)); c=mix(c,uCol2,.80*(1.-smoothstep(.325,.375,ring))*(1.-.75*smoothstep(.22,.34,q.y))*smoothstep(.12,.22,a)*fr);
    /* one bold M: up from the inner brow, over a peak, and down to a point in the middle. Each peak runs on back over the crown. */
    vec2 P=vec2(a,q.y), A=vec2(.300,.370), B=vec2(.205,.615), D=vec2(0.,.430); float s1=clamp(dot(P-A,B-A)/dot(B-A,B-A),0.,1.), s2=clamp(dot(P-B,D-B)/dot(D-B,D-B),0.,1.), dm=min(length(P-A-s1*(B-A))-.018-.022*s1,length(P-B-s2*(D-B))-.038+.006*s2), k=(1.-smoothstep(0.,.016,dm))*step(.05,q.x);
    /* behind the M, side by side lines run from the crown down to the neck */
    float back=smoothstep(.60,.72,q.y+2.*max(0.,.20-q.x)), wv=.012*sin(q.y*19.+q.x*5.)+.07*(q.y-.4); vec3 L=abs(vec3(a-.068-wv*.4,a-.205-wv,a-.335-wv*1.5));
    k=max(k,(1.-smoothstep(.026,.044,min(L.x,min(L.y,L.z+.006))))*back*mix(1.,.60,smoothstep(.10,.40,q.x))*smoothstep(-.52,-.32,q.y)); k=max(k,(1.-smoothstep(.022,.040,abs(a-.475-.10*sin(q.y*5.))))*(1.-fr)*smoothstep(-.45,-.25,q.y)*(1.-smoothstep(.35,.55,q.y)));
    float y1=q.y+.02-.26*(q.x-.2)+.025*sin(q.x*11.), w1=.030-.012*q.x; k=max(k,(1.-smoothstep(w1,w1+.018,min(abs(y1),abs(y1+.175)+.004)))*smoothstep(.62,.69,a+.05*q.x)*smoothstep(-.50,-.36,q.x));
    k=max(k,.22*(1.-smoothstep(.055,.085,abs(a-.10)))*smoothstep(-.14,-.04,q.y)*(1.-smoothstep(.22,.36,q.y))*fr); return mix(c,uCol3,k*.94);
  #elif PART==0
    float sg=q.z<0.?1.:0., v=abs(atan(q.z,q.y)), x=q.x*23.+1.1*sin(v*1.9+sg*.9)+.55*sin(q.x*6.+v*3.1+sg*2.), id=floor(x/6.2832+.25); vec3 c=mix(uCol,mix(uCol,uCol3,.30),1.-smoothstep(.25,1.25,v)); c=mix(c,uCol3,tk*.26);
    float b=smoothstep(2.30,2.62,v+.06*sin(q.x*13.)); c=mix(c,uCol2,b);
    float gap=sin(v*5.1+id*2.4+sg*1.7), k=smoothstep(.42+.34*smoothstep(.1,.9,gap),.78+.22*smoothstep(.1,.9,gap),sin(x)); k*=1.-smoothstep(.86,.98,gap)*smoothstep(.5,.8,v); k*=1.-.75*b;
    float sd=.12+.25*smoothstep(-.92,-.50,q.x)*(1.-smoothstep(.10,.50,q.x))+.035*sin(q.x*19.+sg)+.02*sin(q.x*43.); k=max(k,1.-smoothstep(sd,sd+.09,v)); k=max(k,.9*(1.-smoothstep(.040,.085,abs(v-sd-.25-.03*sin(q.x*9.))))*smoothstep(-.55,-.10,sin(q.x*16.+sg*1.3))*(1.-smoothstep(.45,.62,q.x)));
    float ch=smoothstep(.70,.80,q.x-.30*q.y)*step(q.y,.6); k=mix(k,smoothstep(.55,.80,sin(q.y*13.+2.*abs(q.z)+.6)),ch); k*=smoothstep(-1.,-.90,q.x); c=mix(uCol,c,smoothstep(-1.,-.90,q.x)); return mix(c,uCol3,k*.93);
  #elif PART==2
    float e=sin(atan(q.y,q.z)+uID*2.), k=smoothstep(.30,.62,sin(u*26.+.9*e+uID)-.55*smoothstep(.55,.90,u)); return mix(mix(mix(uCol,uCol3,.16*(1.-u)),uCol2,smoothstep(.68,.95,u)*.45),uCol3,max(k*.92,tk*.2));
  #else
    float k=smoothstep(.10,.42,sin(u*30.+.4)); k=max(k,smoothstep(.83,.86,u)); return mix(mix(uCol,uCol3,tk*.2),uCol3,k*.94);
  #endif`,
van:`""")
r("float a=abs(q.z);\n  #if PART==0\n    float k=uMk.y","""float a=abs(q.z);
  if(uMk2.z>.5){ vec3 g=q; float o=0.;
    #if PART>1
      g=vec3(u*3.+uID*2.1,normalize(q.yz+vec2(1e-5,0.))*.7);
    #endif
    o=sin(g.x*4.3+1.2*sin(g.z*3.1+.7)+1.)+.75*sin(g.y*3.9+g.z*2.7+.9*sin(g.x*3.)+.5)+.3*sin(g.x*11.+g.z*9.); c=mix(c,uMk2.w>.5?uWarm*mix(.70,1.,smoothstep(.35,.95,dot(c,vec3(.333))/max(.05,dot(uCol,vec3(.333))))):min(vec3(1.),c*vec3(1.30,.95,.52)+vec3(.10,.03,0.)),smoothstep(.40,1.05,o)*.85); }
  #if PART==0
    float k=uMk.y""")
# curls: plump locks that bulge out of the coat, each with a swirl in it. CURL here and curlAt in the shapes agree on where the locks are.
a=m.index("  #if TEX==1\n"); b=m.index("  #elif TEX==2"); m=m[:a]+"""  #if TEX==1
    float S=CURLS; vec3 w=q*S, ce=floor(w), C1=vec3(0.); float d1=9., d2=9., h1=0.; for(int i=-1;i<2;i++) for(int j=-1;j<2;j++) for(int k=-1;k<2;k++){ vec3 g=ce+vec3(float(i),float(j),float(k)), h=fract(vec3(dot(g,vec3(.7549,.5698,.4301)),dot(g,vec3(.3247,.8193,.6717)),dot(g,vec3(.5497,.2451,.9126)))), o=g+.5+(h-.5)*.7; float d=dot(w-o,w-o); if(d<d1){ d2=d1; d1=d; C1=o; h1=h.x; } else if(d<d2) d2=d; }
    d1=sqrt(d1); d2=sqrt(d2); vec3 nn=normalize(PART==1||PART<0?C1:vec3(0.,C1.y,C1.z)+.001), t1=normalize(cross(nn,PART==1||PART<0?vec3(.21,.31,.93):vec3(1.,0.,0.))), t2=cross(nn,t1), l=w-C1; vec2 f=vec2(dot(l,t1),dot(l,t2)); float r0=length(f), sp=abs(fract(r0*2.7-(h1>.5?1.:-1.)*atan(f.y,f.x)*.15915+h1)-.5)*2.;
    float ln=(1.-smoothstep(.20,.40,sp))*smoothstep(.05,.13,r0)*(1.-smoothstep(.42,.58,r0)), cr=1.-smoothstep(.02,.20,d2-d1), hi=(1.-smoothstep(.16,.34,abs(sp-.78)))*smoothstep(.08,.16,r0)*(1.-smoothstep(.30,.50,r0))*smoothstep(-.1,.25,f.y+f.x*.3);
    return mix(c*(1.-vec3(.24,.30,.20)*max(ln,cr*.42)*face),vec3(1.),hi*.20*face);
"""+m[b:]
for q,v in (("uniform float uMk_",""),): pass
r("vec3 fur(vec3 c,vec3 q,float u){","#if PART==1\n  #define CURLS 2.7\n#elif PART==0\n  #define CURLS 2.5\n#elif PART==3\n  #define CURLS 2.1\n#elif PART==2\n  #define CURLS 1.9\n#else\n  #define CURLS 2.6\n#endif\nvec3 fur(vec3 c,vec3 q,float u){")
r("const curve=()=>","""const fr1=x=>x-Math.floor(x); function curlAt(x,y,z,S){ x*=S; y*=S; z*=S; const X=Math.floor(x),Y=Math.floor(y),Z=Math.floor(z); let a=9,b=9; for(let i=-1;i<2;i++) for(let j=-1;j<2;j++) for(let k=-1;k<2;k++){ const g=X+i,h=Y+j,l=Z+k, d=(x-g-.5-(fr1(g*.7549+h*.5698+l*.4301)-.5)*.7)**2+(y-h-.5-(fr1(g*.3247+h*.8193+l*.6717)-.5)*.7)**2+(z-l-.5-(fr1(g*.5497+h*.2451+l*.9126)-.5)*.7)**2; if(d<a){ b=a; a=d; } else if(d<b) b=d; } a=Math.sqrt(a); b=Math.sqrt(b); return Math.sqrt(Math.min(1,(b-a)*2.1))*(1-.35*a); }
function curly(g,S,amp,dim,tube){ const p=g.attributes.position, t=g.attributes.uv; for(let i=0;i<p.count;i++){ const x=p.getX(i),y=p.getY(i),z=p.getZ(i); let e,f=1; if(tube){ const u=t.getX(i); e=curlAt(u*2.6,y/dim.y*.68,z/dim.z*.68,S); f=Math.sin(Math.PI*u)**.4; if(tube==2) f*=1-THREE.MathUtils.smoothstep(u,.80,.95); } else e=curlAt(x/dim.x,y/dim.y,z/dim.z,S); if(tube===undefined&&dim.face){ const X=x, q=1-THREE.MathUtils.smoothstep(X-.75*Math.max(0,y-.15),.50,.66); f=q; } const k=1+amp*(e-.35)*f; p.setXYZ(i,dim.face||dim.all?x*k:x,y*k,z*k); } g.computeVertexNormals(); const n=g.attributes.normal, M=dim.seam; if(M) for(let i=0;i<p.count;i+=M){ const j=i+M-1; const v=V(n.getX(i)+n.getX(j),n.getY(i)+n.getY(j),n.getZ(i)+n.getZ(j)).normalize(); n.setXYZ(i,v.x,v.y,v.z); n.setXYZ(j,v.x,v.y,v.z); } return g; }
const headCurl=()=>cache.headc??=(()=>{ const W=84, g=new THREE.SphereGeometry(1,W,60), p=g.attributes.position; for(let i=0;i<p.count;i++){ const x=p.getX(i),y=p.getY(i),z=p.getZ(i); p.setXYZ(i,x*.88,y*.82,z*(1+.09*THREE.MathUtils.smoothstep(-y,-.3,.6))); } return curly(g,2.7,.105,{x:1,y:1,z:1,face:1,seam:W+1}); })();
const curve=()=>""")
r("cache[shapeId+fl+id]","cache[shapeId+fl+(tex==1?'c':'')+id]"); r("part(headGeo(),d.coat","part(tex==1?headCurl():headGeo(),d.coat")
r("q=vec3(u*2.6,sin(vUv.y*6.283),cos(vUv.y*6.283));","q=vec3(u*2.6,normalize(q.yz+vec2(1e-5,0.)));")
r("#if TEX==1\n    float S=CURLS; vec3 w=q*S","#if TEX==1\n    #if PART>1\n      q.yz=vP.yz/uDim.yz*.68;\n    #endif\n    float S=CURLS; vec3 w=q*S")
r("k('body',()=>soft(","k('body',()=>curled(tex,2.5,.10+.05*fl,dim,undefined,soft("); r("{N:30,M:24,blunt:2.7,fluff:.05*fl}))","{N:tex==1?66:30,M:tex==1?52:24,blunt:2.7,fluff:tex==1?0:.05*fl})))")
r("k('leg'+hind,()=>soft(","k('leg'+hind,()=>curled(tex,1.9,.17,V(1,r,r),2,soft("); r("undefined,{blunt:4}))","undefined,tex==1?{blunt:4,N:34,M:28}:{blunt:4})))")
r("k('tail',()=>soft(","k('tail',()=>curled(tex,2.1,fl?.24:.19,V(1,r,r),1,soft("); r("{N:34,blunt:5,fluff:T0=='pom'?.16:.12*fl}))","{N:tex==1?60:34,M:tex==1?30:14,blunt:5,fluff:tex==1?0:T0=='pom'?.16:.12*fl})))")
r("soft:true,f:F,","soft:true,f:F,dim:tex==1?V(1,r,r):undefined,"); r("soft:true,f:c.T}","soft:true,f:c.T,dim:tex==1?V(1,r,r):undefined}")
r("const headCurl=()=>","const curled=(tex,S,amp,dim,tube,g)=>tex==1?curly(g,S,amp,dim,tube):g;\nconst headCurl=()=>")
r("a.setXYZ(i,x*f,y*(1+.10*Math.abs(Math.sin(w*5))),z*f); } g.computeVertexNormals(); return g; }),'flat',","a.setXYZ(i,x*f,y*(1+.10*Math.abs(Math.sin(w*5))),z*f); } g.computeVertexNormals(); return tex==1?curly(new THREE.SphereGeometry(1,64,44),2.6,.13,{x:1,y:1,z:1,all:1,seam:65}):g; }),'flat',")
r("d.col[0]:d.col[1]); body.add(c.ruff)","d.col[0]:d.col[1],{tex:tex==1?1:0}); body.add(c.ruff)")
m=m.replace('sin(vUv.y*19.)','sin(3.*atan(q.y,q.z))')
open('../index.html','w',encoding='utf-8').write(open('head.html',encoding='utf-8').read().replace('<!--TITLE-->',open('title.html',encoding='utf-8').read().strip())+open('pre.js',encoding='utf-8').read()+m+open('main.js',encoding='utf-8').read().replace('//SEASONS//',open('seasons.js',encoding='utf-8').read()+open('trims.js',encoding='utf-8').read()+open('outfits.js',encoding='utf-8').read()+open('oven.js',encoding='utf-8').read()).replace('//TOYS//',open('toys.js',encoding='utf-8').read()+open('brush.js',encoding='utf-8').read()+open('petting.js',encoding='utf-8').read()+open('quirks.js',encoding='utf-8').read()+open('design.js',encoding='utf-8').read()).replace('//DRIFT//',open('drift.js',encoding='utf-8').read()).replace('//TITLE//',open('title.js',encoding='utf-8').read()).replace('//VISITORS//',open('visitors.js',encoding='utf-8').read()).replace('//DECOR//',open('decor.js',encoding='utf-8').read()+open('gifts.js',encoding='utf-8').read()+open('detail.js',encoding='utf-8').read()+open('joys.js',encoding='utf-8').read()+open('stories.js',encoding='utf-8').read()+open('customers.js',encoding='utf-8').read()+open('furnish.js',encoding='utf-8').read()+open('playthings.js',encoding='utf-8').read()).replace('//MOMENTS//',open('moments.js',encoding='utf-8').read()).replace('//COZY//',open('cozy.js',encoding='utf-8').read()).replace('//UPSTAIRS//',open('up.js',encoding='utf-8').read()).replace('//WALLS//',open('art.js',encoding='utf-8').read()+open('walls.js',encoding='utf-8').read()).replace('//BREEDS//',open('breeds.js',encoding='utf-8').read()))
exec(open('natural.py',encoding='utf-8').read())
