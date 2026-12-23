# breeds: new coats, fur textures, builds, ears and tails, added to the cat maker
def apply(r,sub):
    r("wall:`return uCol;`","""ticked:`
  float s=smoothstep(.70,.80,sin(q.x*31.+sin(q.y*17.+q.z*9.)*2.)*sin(q.y*23.-q.z*19.+q.x*7.));
  #if PART==1
    vec3 c=mix(uCol,uCol2,1.-smoothstep(-.21,-.17,q.y+.55*q.z*q.z)); float a=abs(q.z), k=(1.-smoothstep(.030,.045,min(a,abs(a-.19-.10*(q.y-.4)))))*smoothstep(.38,.42,q.y-.3*a);
    return mix(c,uCol3,max(k*.7,s*.30*smoothstep(.25,.35,q.y)));
  #elif PART==0
    vec3 c=mix(uCol2,uCol,smoothstep(-.52,-.45,q.y+.07*sin(q.x*9.))); c=mix(c,uCol3,(1.-smoothstep(.12,.40,abs(q.z)))*step(.4,q.y)*.45); return mix(c,uCol3,s*.38*step(-.45,q.y));
  #elif PART==3
    return mix(uCol,uCol3,max(smoothstep(.78,.82,u),s*.3));
  #else
    return mix(uCol,uCol2,smoothstep(.80,.84,u)*.6);
  #endif`,
spots:`
  #if PART==1
    vec3 c=mix(uCol,uCol2,1.-smoothstep(-.21,-.17,q.y+.55*abs(q.z)*abs(q.z)));
    float a=abs(q.z), k=(1.-smoothstep(.040,.055,min(a,abs(a-.19-.10*(q.y-.4)))))*smoothstep(.36,.40,q.y-.3*a); k=max(k,smoothstep(.45,.6,sin(q.y*19.+1.))*smoothstep(.76,.82,a+.1*q.x)*step(q.y,.2)*step(-.3,q.y));
    return mix(c,uCol3,k);
  #elif PART==0
    float w=atan(q.z,q.y), v=cos(q.x*11.+.5*sin(w*3.))*cos(w*5.); vec3 c=mix(uCol2,uCol,smoothstep(-.52,-.45,q.y+.07*sin(q.x*9.))); return mix(c,uCol3,smoothstep(.50,.58,abs(v))*step(-.75,q.y));
  #else
    float k=smoothstep(.55,.68,sin(u*(PART==3?30.:23.)+.6)); if(PART==2) k*=1.-smoothstep(.70,.74,u); else k=max(k,smoothstep(.86,.88,u)); return mix(uCol,uCol3,k);
  #endif`,
rosette:`
  #if PART==1
    vec3 c=mix(uCol,uCol2,1.-smoothstep(-.21,-.17,q.y+.55*abs(q.z)*abs(q.z)));
    float a=abs(q.z), k=(1.-smoothstep(.040,.055,min(a,abs(a-.19-.10*(q.y-.4)))))*smoothstep(.36,.40,q.y-.3*a); k=max(k,smoothstep(.45,.6,sin(q.y*19.+1.))*smoothstep(.76,.82,a+.1*q.x)*step(q.y,.2)*step(-.3,q.y));
    return mix(c,uCol3,k);
  #elif PART==0
    float w=atan(q.z,q.y), v=abs(cos(q.x*8.+.6*sin(w*3.))*cos(w*3.5)); vec3 c=mix(uCol2,uCol,smoothstep(-.52,-.45,q.y+.07*sin(q.x*9.)));
    float k=smoothstep(.34,.40,v)*(1.-smoothstep(.70,.76,v))*smoothstep(-.80,-.70,sin(w*7.+q.x*19.)); return mix(mix(c,uCol3,smoothstep(.70,.76,v)*.35),uCol3,k*step(-.70,q.y));
  #else
    float k=smoothstep(.45,.6,sin(u*(PART==3?30.:23.)+.6)); if(PART==2) k*=1.-smoothstep(.70,.74,u); else k=max(k,smoothstep(.86,.88,u)); return mix(uCol,uCol3,k);
  #endif`,
van:`
  #if PART==1
    float a=abs(q.z); return mix(uCol,uCol2,smoothstep(.30,.33,q.y+.10*a-.02*sin(q.z*13.))*smoothstep(.07,.10,a+.10*(q.y-.3)));
  #elif PART==0
    return mix(uCol,uCol2,1.-smoothstep(.36,.40,length(vec2(q.x+.85,q.z*.8))+step(q.y,.1)));
  #elif PART==2
    return uCol;
  #else
    return mix(uCol2,uCol3,smoothstep(.35,.5,sin(u*26.))*.7);
  #endif`,
mitted:`
  #if PART==1
    float d=length(vec3((q.x-.88)*.6,(q.y+.12)*1.05,q.z*.95)), a=abs(q.z); vec3 c=mix(uCol2,uCol,smoothstep(.55,.60,d+.02*sin(atan(q.y,q.z)*9.)));
    float k=max(1.-smoothstep(0.,.03,q.y+.10+.9*a*a),(1.-smoothstep(0.,.025,a-.075+.10*q.y))*step(q.y,.42)*step(0.,q.x)); return mix(c,vec3(1.),k);
  #elif PART==0
    return mix(mix(uCol,uCol3,smoothstep(.30,.34,q.y+.1*sin(q.x*4.+1.))*.8),vec3(1.),smoothstep(.0,.05,q.x*1.05-.72-.75*q.y-.25*abs(q.z)));
  #elif PART==2
    return mix(mix(uCol,uCol2,smoothstep(.30,.34,u)),vec3(1.),smoothstep(.66,.69,u+.03*sin(vUv.y*19.)));
  #else
    return uCol2;
  #endif`,
shaded:`
  #if PART==1
    return mix(uCol,mix(uCol,uCol3,.55),smoothstep(.36,.42,q.y+.03*sin(q.z*17.)));
  #elif PART==0
    return mix(mix(uCol2,uCol,smoothstep(-.5,-.42,q.y)),uCol3,smoothstep(.20,.26,q.y+.05*sin(q.x*17.))*.5+smoothstep(.62,.68,q.y+.05*sin(q.x*13.+1.))*.3);
  #else
    return mix(uCol,uCol3,PART==3?.25+.45*smoothstep(.72,.78,u):0.);
  #endif`,
wall:`return uCol;`""")
    # fur textures: curls, wire, patches, wrinkles
    r("vec3 pat(vec3 q,float u){ ${coats[kind]}\n}","""vec3 pat(vec3 q,float u){ ${coats[kind]}
}
#ifdef TEX
vec3 fur(vec3 c,vec3 q,float u){
  #if PART==1
    float face=1.-smoothstep(.56,.66,q.x-.75*max(0.,q.y-.15));
  #else
    float face=1.;
  #endif
  #if PART>1
    q=vec3(u*2.6,sin(vUv.y*6.283),cos(vUv.y*6.283));
  #endif
  #if TEX==1
    #if PART<2
      vec2 e=vec2(q.x*4.4,atan(q.z,q.y)*(PART==1?1.75:1.6));
    #else
      vec2 e=vec2(u*(PART==3?11.:8.),vUv.y*4.);
    #endif
    float row=floor(e.x); e.y+=.5*mod(row,2.)+.12*sin(row*7.); vec2 f=vec2(fract(e.x),fract(e.y)-.5); float d=length(f*vec2(.95,1.05)), w=max(0.,1.-smoothstep(.07,.11,abs(d-.52)))*step(.12,f.x), hi=(1.-smoothstep(.05,.08,abs(d-.36)))*step(.1,f.x)*step(f.y,.12); return mix(c*(1.-vec3(.17,.20,.13)*w*face),vec3(1.),hi*.20*face);
  #elif TEX==2
    float w=sin(q.x*27.+q.y*15.)*sin(q.y*21.-q.z*19.); return c*(1.-vec3(.16,.18,.12)*smoothstep(.45,.6,w)*face);
  #elif TEX==3
    float w=sin(q.x*25.+sin(q.y*11.)*2.)*sin(q.y*17.+q.z*13.+q.x*5.); vec3 o=mix(c,vec3(.90,.87,.90),smoothstep(.42,.55,w)*.85);
    #if PART==1
      o=mix(o,uCol2,smoothstep(.50,.58,q.x-.35*max(0.,q.y-.10))*.85);
    #endif
    return o;
  #else
    float k=0.;
    #if PART==1
      float a=abs(q.z); for(int i=0;i<3;i++) k=max(k,1.-smoothstep(.008,.022,abs(q.y-.40-.10*float(i)-.05*cos(q.z*(8.+float(i)))))); k*=step(a,.36-.05*q.y)*step(0.,q.x);
    #elif PART==0
      k=smoothstep(.95,.985,sin(q.x*13.+1.2*q.y*q.y))*step(-.4,q.y);
    #else
      k=smoothstep(.93,.98,sin(u*21.))*(1.-smoothstep(.75,.8,u));
    #endif
    return c*(1.-vec3(.12,.22,.20)*k);
  #endif
}
#endif""")
    r("base=pat(vP/uDim,vUv.x);\n","base=pat(vP/uDim,vUv.x);\n    #ifdef TEX\n      base=fur(base,vP/uDim,vUv.x);\n    #endif\n")
    r("...(kind=='tint'&&{TINT:1})","...(kind=='tint'&&{TINT:1}),...(o.tex&&!o.outline&&{TEX:o.tex})")
    r(" round:  {L:.62,R:.42,leg:.36,head:.64,tail:.95,lr:.150,neck:0},",""" round:  {L:.62,R:.42,leg:.36,head:.64,tail:.95,lr:.150,neck:0},
 cobby:  {L:.60,R:.445,leg:.31,head:.68,tail:.84,lr:.160,neck:0},
 slim:   {L:.65,R:.375,leg:.42,head:.61,tail:1.06,lr:.134,neck:.02},
 long:   {L:.67,R:.340,leg:.49,head:.575,tail:1.18,lr:.120,neck:.04},
 short:  {L:.64,R:.415,leg:.20,head:.64,tail:.92,lr:.150,neck:0},""")
    r("const p=SHAPES[shapeId], c={d,p,","const S0=SHAPES[d.build||shapeId], T0=d.tail||'long', p=T0=='long'?S0:{...S0,tail:T0=='none'?.16:.30}, tex=d.tex||0, size=d.size||1; shapeId=(d.build||shapeId)+T0; const c={d,p,size,key:shapeId+size,")
    r("d.coat,d.col,{part:0,soft:true","d.coat,d.col,{part:0,tex,soft:true"); r("d.coat,d.col,{part:2,soft:true","d.coat,d.col,{part:2,tex,soft:true"); r("d.coat,d.col,{part:3,soft:true","d.coat,d.col,{part:3,tex,soft:true"); r("d.coat,d.col,{part:1,cheek","d.coat,d.col,{part:1,tex,cheek")
    r("m.scale.set(r*1.38,r*.86,r*1.16);","m.scale.set(r*1.38,r*.86,r*(d.poly?1.42:1.16));")
    r("const toes=part(k('toes',()=>mergeGeometries([-1,1].map(","const toes=part(k('toes'+(d.poly?5:4),()=>mergeGeometries((d.poly?[-2,-.68,.68,2]:[-1,1]).map(")
    r("const r=p.lr*(fl?2.1:.95); body.add(","const r=p.lr*(T0=='pom'?1.85:T0=='bob'?1.15:T0=='none'?.8:fl?2.1:.95); if(T0!='none') body.add(")
    r("u=>r*(fl?.55","u=>r*(T0=='pom'?.75+.45*Math.sin(Math.PI*u):fl?.55"); r("fluff:.12*fl})),d.coat,d.col,{part:3","fluff:T0=='pom'?.16:.12*fl})),d.coat,d.col,{part:3")
    r("h.scale.setScalar(p.head);","h.scale.set(1,1,1).multiplyScalar(p.head); if(d.flat) h.scale.multiply(V(.97,.96,1.05)); if(d.build=='long') h.scale.multiply(V(1.02,.98,.95));")
    r("px=front(-.25,.13)-.045;","px=front(-.25,.13)-.045-(d.flat?.06:0);")
    r(".translate(muz(-.20,.05)+.005,-.135,0)",".translate(muz(-.20,.05)+.005,d.flat?-.09:-.135,0)")
    r("for(const s of [1,-1]) for(const [y,up] of [[-.17,.13]","if(tex!=4) for(const s of [1,-1]) for(const [y,up] of [[-.17,.13]")
    r("const er=.262;","const er=.262*(d.flat?1.04:1);")
    r(":[add(.92,1.012,d.iris),",":[add(.92,1.012,s<0&&d.irisB||d.iris),")
    r("ear.position.set(-.02,.56,s*.52);","const E=EARS[d.ears||'mid']; ear.position.set(E.x??-.02,E.y??.56,s*(E.z??.52));")
    r("part(cache.ear??=fin([[-.30,-.12],[0,-.05],[.30,-.12]],[[-.25,.18],[0,.56],[.25,.18]],.12).rotateY(-Math.PI/2),'flat'","part(cache['ear'+(d.ears||'mid')]??=E.out(),'flat'")
    r("const inn=part(cache.inn??=fin([[-.17,0],[0,.02],[.17,0]],[[-.15,.16],[0,.40],[.15,.16]],.045).rotateY(-Math.PI/2).translate(.095,0,0),'flat','#ffb3b3',{line:false}); ear.add(inn);","if(E.in) ear.add(part(cache['inn'+(d.ears||'mid')]??=E.in(),'flat','#ffb3b3',{line:false})); if(d.tufts){ const q=part(cache.tip??=new THREE.ConeGeometry(.055,.26,7),'flat',d.coat=='smoke'?d.col[2]:d.col[2]||d.ear); q.position.set(-.01,E.top+.06,0); ear.add(q); }")
    r("const cache={};","""const cache={};
// ears: outer flap, pink inside, and where they sit
const earOf=(w,h,round=0)=>()=>fin([[-w,-.12],[0,-.05],[w,-.12]],round?[[-w*.86,h*.32],[-w*.5,h*.86],[0,h],[w*.5,h*.86],[w*.86,h*.32]]:[[-w*.84,h*.32],[0,h],[w*.84,h*.32]],.12).rotateY(-Math.PI/2);
const innOf=(w,h)=>()=>fin([[-w,0],[0,.02],[w,0]],[[-w*.88,h*.4],[0,h],[w*.88,h*.4]],.045).rotateY(-Math.PI/2).translate(.095,0,0);
const bend=(f,k,y0)=>()=>{ const g=f(), p=g.attributes.position; for(let i=0;i<p.count;i++){ const y=p.getY(i)-y0; if(y>0) p.setXYZ(i,p.getX(i)-k*y*y,y0+y*(1-.45*k*y*y),p.getZ(i)); } g.computeVertexNormals(); return g; };
const EARS={mid:{top:.56,out:earOf(.30,.56),in:innOf(.17,.40)},small:{top:.42,out:earOf(.27,.40,1),in:innOf(.15,.28)},big:{top:.68,out:earOf(.33,.68),in:innOf(.19,.50)},huge:{top:.84,y:.52,z:.56,out:earOf(.38,.84),in:innOf(.23,.62)},
 curl:{top:.5,out:bend(earOf(.32,.66,1),1.25,.10),in:bend(innOf(.19,.50),1.25,.10)},fold:{top:.2,x:-.06,y:.80,z:.47,out:()=>earOf(.31,.50,1)().rotateZ(-1.86)}};""")
    r("e.ear.rotation.x=e.s*(.34","e.ear.rotation.x=e.s*(d.ears=='huge'?.46:.34")
    r("return g; }),'flat',d.col[1]); body.add(c.ruff);","return g; }),'flat',d.coat=='mitted'?'#ffffff':['point','van','calico'].includes(d.coat)?d.col[0]:d.col[1]); body.add(c.ruff);")
    # legs keep their length: a paw reaches about as far as the leg is long, whatever it is aimed at
    r("at.z+=q.s*p.R*.50*(c.name=='curl'?.3:1); const len=at.distanceTo(foot);","at.z+=q.s*p.R*.50*(c.name=='curl'?.3:1); { const most=(p.leg+p.R*.55)*(a.paw&&i==a.paw.i?1.22-.02*a.paw.k:1.55), d=foot.distanceTo(at); if(d>most) foot.sub(at).multiplyScalar(most/d).add(at); } const len=at.distanceTo(foot);")
