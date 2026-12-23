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
  if(q.x<-14.42) c=mix(vec3(.985,.745,.775),vec3(1.,.815,.835),smoothstep(.47,.49,abs(fract(s*.72)-.5)*2.));
  else { vec2 g=vec2(s+q.y,s-q.y)*.56; c=mix(vec3(.872,.772,.972),vec3(.908,.826,.988),mod(floor(g.x)+floor(g.y),2.)); }
  c=mix(c*vec3(.93,.84,.93),c,smoothstep(0.,1.9,q.y)); return mix(c,vec3(1.,.97,.98),.16*smoothstep(3.,7.6,q.y));`,
wall:`return uCol;`""")
    # sunset is rosier, and night leans violet
    r("c*vec3(1.02,.82,.78)+vec3(.05,.01,.03)","c*vec3(1.00,.845,.845)+vec3(.055,.020,.045)"); r("c*vec3(.40,.49,.78)+vec3(.02,.04,.11)","c*vec3(.50,.48,.72)+vec3(.030,.030,.120)")
