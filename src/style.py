# The look: soft warm light, plum-brown outlines, glossy edges and patterned wallpaper. Applied to the cat maker's shader.
def apply(r):
    # outlines are a warm plum-brown version of whatever they surround
    r("vec3 c=vT*vec3(.42,.32,.46);","vec3 c=vT*vec3(.50,.32,.36)+vec3(.045,.010,.025);")
    r("*vec3(.42,.32,.46);","*vec3(.50,.32,.36)+vec3(.045,.010,.025);")
    r("mv.xyz+=vN*2.*uPx*-mv.z;","mv.xyz+=vN*2.15*uPx*-mv.z;")
    # two gentle steps of shade that melt into each other, with rosy shadows and a creamy glow from above
    r("a=smoothstep(.36,.385,l), b=smoothstep(.60,.625,l);","a=smoothstep(.30,.47,l), b=smoothstep(.50,.72,l);")
    r("vec3 c=base*mix(vec3(.66,.62,.90),mix(vec3(.88,.85,.98),vec3(1.),b),a);","vec3 c=base*mix(vec3(.80,.66,.80),mix(vec3(.955,.885,.94),vec3(1.),b),a); c+=(1.-c)*vec3(.16,.11,.09)*smoothstep(.72,1.,l);")
    r("c=mix(c,vec3(1.),rim*.28);","c=mix(c,vec3(1.,.97,.94),rim*.30);")
    r("smoothstep(.968,.974,dot(n,normalize(vec3(-.32,.74,.60))))*uGloss","(smoothstep(.962,.976,dot(n,normalize(vec3(-.32,.74,.60))))+.35*smoothstep(.86,.97,dot(n,normalize(vec3(-.32,.74,.60)))))*uGloss")
    r("'tint','#fff',o);","'tint','#fff',{gloss:.34,...o});")
    # wallpaper: lavender diamonds in the play room, pink stripes in the cafe, plain cream outside
    r("wall:`return uCol;`","""paper:`
  float s=q.x+q.z; if(q.x>1.17||q.x<-22.62) return vec3(1.,.87,.78); vec3 c;
  float up=step(7.85,q.y); if(up>.5&&q.x<-14.45&&q.z>-12.35) return vec3(1.,.87,.78); int k=int((up>.5?uPaperC:q.x<-14.42?uPaperB:uPaperA)+.5); vec2 p=vec2(s,q.y);
  if(k==0){ vec2 g=vec2(p.x+p.y,p.x-p.y)*.56; c=mix(vec3(.872,.772,.972),vec3(.908,.826,.988),mod(floor(g.x)+floor(g.y),2.)); }
  else if(k==1) c=mix(vec3(.985,.745,.775),vec3(1.,.815,.835),smoothstep(.47,.49,abs(fract(s*.72)-.5)*2.));
  else if(k==2) c=mix(vec3(.925,.985,.945),vec3(.735,.905,.820),(smoothstep(.49,.51,abs(fract(p.x*.95)-.5)*2.)+smoothstep(.49,.51,abs(fract(p.y*.95)-.5)*2.))*.5);
  else { float z=k==3?.52:k==4?.95:k==5?1.35:k==6?1.15:k==8?.92:.95; vec2 g=p*z; float row=floor(g.y); g.x+=mod(row,2.)*.5; vec2 id=floor(g), f=fract(g)-.5; float h=fract(sin(dot(id,vec2(127.1,311.7)))*43758.5);
    if(k==3){ f+=vec2(h-.5,fract(h*7.)-.5)*.22; float d=min(length(f*vec2(1.,1.25))-.17,min(length((f-vec2(.17,-.035))*vec2(1.,1.2))-.115,length((f+vec2(.17,.040))*vec2(1.,1.2))-.105)); c=mix(vec3(1.,.985,1.),vec3(.780,.885,.985),smoothstep(0.,.012,d)); }
    else if(k==4){ f+=vec2(h-.5,fract(h*7.)-.5)*.5; float r2=h>.55?.15:.07; vec2 a2=abs(f)/r2; float d=pow(a2.x,.6)+pow(a2.y,.6); c=mix(vec3(1.,.930,.700),vec3(.660,.635,.905),smoothstep(.90,1.04,d)); }
    else if(k==8){ float t=atan(f.x,f.y), r2=length(f), m=abs(fract(t*.79577+.5)-.5)*2.; c=mix(mix(vec3(1.),vec3(1.,.945,.70),step(.72,h)),vec3(.800,.828,.985),smoothstep(-.004,.010,r2-mix(.105,.052,m))); }
    else if(k==5) c=mix(vec3(1.,.855,.590),vec3(1.,.950,.830),smoothstep(.155,.175,length(f)));
    else if(k==6){ vec2 w=vec2(abs(f.x),f.y+.02)/.19; float d=length(w-vec2(.46,.36))-.56; d=min(d,max((w.x+(-w.y))*.707-.60,max(-w.y*1.-1.05,w.y-.36))); d=w.y<.36&&w.x-(w.y+1.05)*.72<0.&&w.y>-1.05?-1.:d; d=min(d,length(w-vec2(.46,.36))-.56); c=mix(vec3(1.,.715,.800),vec3(1.,.905,.930),smoothstep(-.02,.06,length(w-vec2(.46,.36))-.56)); if(w.y<.40&&w.y>-1.02&&w.x<(w.y+1.02)*.735) c=vec3(1.,.715,.800); }
    else { float t=(h-.5)*1.2; f=mat2(cos(t),-sin(t),sin(t),cos(t))*f; float d=length((f+vec2(0.,.07))*vec2(.85,1.05))-.115; vec2 m=vec2(abs(f.x),f.y); d=min(d,min(length(m-vec2(.155,.045))-.048,length(m-vec2(.060,.145))-.052)); c=mix(vec3(.900,.800,.720),vec3(.985,.945,.890),smoothstep(0.,.014,d)); } }
  c=mix(c*vec3(.93,.84,.93),c,smoothstep(0.,1.9,q.y-up*7.9)); return mix(c,vec3(1.,.97,.98),.16*smoothstep(3.,7.6,q.y-up*7.9));`,
wall:`return uCol;`""")
    # sunset is rosier, and night leans violet
    r("c*vec3(1.02,.82,.78)+vec3(.05,.01,.03)","c*vec3(1.00,.845,.845)+vec3(.055,.020,.045)"); r("c*vec3(.40,.49,.78)+vec3(.02,.04,.11)","c*vec3(.50,.48,.72)+vec3(.030,.030,.120)")
