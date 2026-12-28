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
const dye=(g,c)=>{ const k=C(c), hard=HARD.test(g.type)&&!g.userData.keep; g=g.index?g.toNonIndexed():g; const m=g.attributes.position.count, q=new Float32Array(m*3), rim=new Int8Array(m*4); for(let i=0;i<m;i++){ q[i*3]=k.r; q[i*3+1]=k.g; q[i*3+2]=k.b; }
  if(hard){ const P=g.attributes.position.array, N=g.attributes.normal.array, at=new Map(), key=new Array(m); for(let i=0;i<m;i++){ const a=i*3, id=key[i]=Math.round(P[a]*2e3)+','+Math.round(P[a+1]*2e3)+','+Math.round(P[a+2]*2e3); let s=at.get(id); if(!s) at.set(id,s=[0,0,0,new Set()]); const w=(N[a]*50|0)+'_'+(N[a+1]*50|0)+'_'+(N[a+2]*50|0); if(!s[3].has(w)){ s[3].add(w); s[0]+=N[a]; s[1]+=N[a+1]; s[2]+=N[a+2]; } } for(let i=0;i<m;i++){ const s=at.get(key[i]), l=Math.hypot(s[0],s[1],s[2]); if(l>.2) for(let j=0;j<3;j++) rim[i*4+j]=Math.round(s[j]/l*127); } }
  g.setAttribute('tint',new THREE.BufferAttribute(q,3)); g.setAttribute('rim',new THREE.BufferAttribute(rim,4,true)); return g; };""")
# Everything made of merged shapes: painted-on details go last and are left out of the outline, and whatever is outside the picture is not drawn.
r("const kit=(list,o={})=>part(mergeGeometries(list.map(([g,c])=>dye(g,c))),'tint','#fff',{gloss:.34,...o});",
"""const kit=(list,o={})=>{ const L=[...list.filter(p=>!p[0].userData.plain),...list.filter(p=>p[0].userData.plain)], lined=L.length-list.filter(p=>p[0].userData.plain).length; let n=0; const D=L.map(([g,c],i)=>{ const q=dye(g,c); if(i<lined) n+=q.attributes.position.count; return q; }), m=part(mergeGeometries(D),'tint','#fff',{gloss:.34,...o}), s=m.children[0]; m.frustumCulled=true; m.geometry.userData.own=1; /* belongs to this one thing alone, so it can go when the thing goes */
  if(s){ s.frustumCulled=true; if(lined<L.length){ const g=new THREE.BufferGeometry(); for(const k in m.geometry.attributes) g.setAttribute(k,m.geometry.attributes[k]); g.setDrawRange(0,n); m.geometry.computeBoundingSphere(); g.boundingSphere=m.geometry.boundingSphere; g.userData.own=1; s.geometry=g; } } return m; };""")
r("  c.gape=damp(c.gape,a.gape||0,14,dt);","  if(c.charm) charmSwing(c,t);\n  c.gape=damp(c.gape,a.gape||0,14,dt);")
# cats of your own: a marbled coat, a color for white markings, and markings painted over any coat
r("van:`","""marble:`
  #if PART==1
    float a=abs(q.z), hi=q.y-.3*a; vec3 c=mix(uCol,uCol2,1.-smoothstep(-.30,-.10,q.y+.62*a*a-.02*sin(q.z*12.))); c=mix(c,uCol2,.42*(1.-smoothstep(.05,.09,abs(length(vec2(a-.43,(q.y-.08)*.9))-.29)))*(1.-smoothstep(.16,.32,q.y))*smoothstep(.10,.26,a)*smoothstep(.1,.3,q.x));
    float w=.012*sin(q.y*31.)+.10*(q.y-.4), k=1.-smoothstep(.022,.036,min(abs(a-.060-w*.5),min(abs(a-.165-w),abs(a-.275-w*1.5)))); k*=smoothstep(.33,.38,hi)*smoothstep(-.3,.0,sin(q.y*23.+a*9.)+.75);
    float y1=q.y+.10-.30*(q.x-.2)+.03*sin(q.x*12.); k=max(k,(1.-smoothstep(.030,.046,min(abs(y1),abs(y1+.17))))*smoothstep(.60,.68,a+.06*q.x)*step(-.62,q.x));
    { float bk=sin(q.z*15.+2.2*sin(q.y*5.+1.)+1.2*sin(q.x*7.)); k=max(k,smoothstep(.0,.25,bk+1.5*uAmt-1.05)*smoothstep(-.02,-.22,q.x+.10*sin(q.y*9.+q.z*3.))); } k=max(k,.72*(1.-smoothstep(.075,.110,a))*smoothstep(-.20,-.13,q.y)*(1.-smoothstep(.10,.26,q.y))*step(.4,q.x));
    return mix(c,uCol3,k);
  #elif PART==0
    float sg=q.z<0.?1.:0., v=abs(atan(q.z,q.y)); vec2 p=vec2(q.x*2.7+sg*2.3,v*1.45+sg*.7); for(int i=0;i<3;i++){ float j=float(i); p+=.52*vec2(sin(p.y*1.8+1.7*j+.6),cos(p.x*1.6+2.1*j)); }
    float f=sin(p.x*1.5+p.y*1.15), th=mix(.62,-.78,uAmt), k=smoothstep(th,th+.12,f); vec3 c=mix(uCol,uCol2,.45*(1.-smoothstep(-1.,th-.10,f)));
    vec3 d=mix(uCol3,mix(uCol3,uCol,.22),smoothstep(th+.55,th+.95,f)*(1.-smoothstep(.92,1.,f))); k=max(k,1.-smoothstep(.34+.06*sin(q.x*15.),.44+.06*sin(q.x*15.),v));
    float ch=smoothstep(.62,.74,q.x-.35*q.y); k=mix(k,smoothstep(.35,.60,sin(q.y*17.+3.*abs(q.z)+1.)),ch*step(q.y,.55)); float b=smoothstep(2.35,2.60,v); c=mix(c,uCol2,b); k*=1.-b*smoothstep(-.35,-.15,sin(q.x*17.+1.));
    return mix(c,d,k);
  #elif PART==2
    float e=sin(vUv.y*6.283+uID*2.), k=smoothstep(.0,.18,sin(u*21.+1.3*e+uID)-mix(-1.25,.86,smoothstep(.05,.86,u))-.25+.4*uAmt); return mix(mix(uCol,uCol2,smoothstep(.72,.95,u)*.55),uCol3,k);
  #else
    float k=1.-smoothstep(.62,.76,sin(u*23.+.5+.7*sin(vUv.y*6.283)))*(1.-step(.70,u)); return mix(uCol,uCol3,k);
  #endif`,
van:`""")
r("uCheek,uDim; uniform float uCheekR,","uCheek,uDim,uCol4; uniform vec4 uMk,uMk2; uniform float uAmt,uCheekR,")
r("""vec3 pat(vec3 q,float u){ ${coats[kind]}
}""","""vec3 pat${own?0:''}(vec3 q,float u){ ${coats[kind]}
}
${own?`vec3 pat(vec3 q,float u){ vec3 c=pat0(q,u); float a=abs(q.z);
  #if PART==0
    float k=uMk.y*smoothstep(.0,.05,q.x*1.05-mix(.98,.60,uMk.y)-.75*q.y-.25*a); k=max(k,step(.5,uMk2.x)*(1.-smoothstep(-.62,-.55,q.y+.05*sin(q.x*11.)))); return mix(c,uCol4,min(1.,k*1.6));
  #elif PART==1
    float k=step(.5,uMk2.y)*(1.-smoothstep(0.,.03,q.y+.17+.60*a*a-.02*sin(a*14.))); k=max(k,step(.05,uMk.z)*(1.-smoothstep(0.,.03,a-.05-.13*uMk.z+.20*q.y*uMk.z))*step(q.y,.62)*step(0.,q.x)*step(-.30,q.y)); return mix(c,uCol4,k);
  #elif PART==2
    return mix(c,uCol4,step(.02,uMk.x)*smoothstep(1.-uMk.x,1.03-uMk.x,u+.03*sin(vUv.y*19.)));
  #elif PART==3
    return mix(c,uCol4,step(.02,uMk.w)*smoothstep(1.-uMk.w,1.03-uMk.w,u+.03*sin(vUv.y*19.)));
  #else
    return c;
  #endif
}`:''}""")
r("const frag=(kind,part)=>","const frag=(kind,part,own)=>"); r("fragmentShader:frag(kind,o.part??-1)","fragmentShader:frag(kind,o.part??-1,!!o.own)")
r("uID:{value:o.id||0},","uID:{value:o.id||0},uAmt:{value:o.amt??.6},...(o.own&&{uCol4:{value:C(o.own.white)},uMk:{value:new THREE.Vector4(...o.own.mk)},uMk2:{value:new THREE.Vector4(...o.own.mk2)}}),")
for i in (0,1,2,3): r("{part:%d,tex,"%i,"{part:%d,tex,own:d.own,amt:d.amt,"%i)
r("d.coat=='point'||d.coat=='locket'?'#e08a9c':'#ff8f9e'","d.nose||(d.coat=='point'||d.coat=='locket'?'#e08a9c':'#ff8f9e')")
r("'flat',d.coat=='locket'||d.coat=='tuxedo'?'#2a2542':'#6b4258'","'flat',d.rim||(d.coat=='locket'||d.coat=='tuxedo'?'#2a2542':'#6b4258')")
r("d.coat=='mitted'?'#ffffff':['point'","d.ruff?d.ruff:d.coat=='mitted'?'#ffffff':['point'")
open('../index.html','w',encoding='utf-8').write(open('head.html',encoding='utf-8').read().replace('<!--TITLE-->',open('title.html',encoding='utf-8').read().strip())+open('pre.js',encoding='utf-8').read()+m+open('main.js',encoding='utf-8').read().replace('//SEASONS//',open('seasons.js',encoding='utf-8').read()+open('trims.js',encoding='utf-8').read()+open('outfits.js',encoding='utf-8').read()+open('oven.js',encoding='utf-8').read()).replace('//TOYS//',open('toys.js',encoding='utf-8').read()+open('brush.js',encoding='utf-8').read()+open('petting.js',encoding='utf-8').read()+open('quirks.js',encoding='utf-8').read()+open('design.js',encoding='utf-8').read()).replace('//DRIFT//',open('drift.js',encoding='utf-8').read()).replace('//TITLE//',open('title.js',encoding='utf-8').read()).replace('//VISITORS//',open('visitors.js',encoding='utf-8').read()).replace('//DECOR//',open('decor.js',encoding='utf-8').read()+open('gifts.js',encoding='utf-8').read()+open('joys.js',encoding='utf-8').read()).replace('//MOMENTS//',open('moments.js',encoding='utf-8').read()).replace('//COZY//',open('cozy.js',encoding='utf-8').read()).replace('//UPSTAIRS//',open('up.js',encoding='utf-8').read()).replace('//WALLS//',open('walls.js',encoding='utf-8').read()).replace('//BREEDS//',open('breeds.js',encoding='utf-8').read()))
