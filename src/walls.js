/* ---------- cozy things on the walls. Each is built flat, facing you (x across, y up, z out from the wall), then hung in place. ---------- */
const VINES=[]; // trailing plants low enough for a cat to bat: where they hang, where to stand and which way to face
const WALLS=[]; // the parts that stick out, so furniture keeps clear of them
(function dressWalls(){ const wood='#f7cf98', dark='#c08a62', ink='#5a3350', cream='#fff8ec', pink='#ff9fc0', lilac='#c79cf0', gold='#ffd166', mint='#a9dcc3', sky='#8fcdee', leaf=['#7cc862','#93d672','#a9e27f'], out={}, sticks=[];
  const orb=(x,y,z,r,c,sx=1,sy=1,sz=1)=>[new THREE.SphereGeometry(r,r<.1?6:r<.2?8:14,r<.1?4:r<.2?6:9).scale(sx,sy,sz).translate(x,y,z),c]; // small and many, so kept simple
  const flat=(pts,x,y,z,c,d=.04)=>{ const s=new THREE.Shape(pts.map(a=>new THREE.Vector2(...a))); return [new THREE.ExtrudeGeometry(s,{depth:d,bevelEnabled:false}).translate(x,y,z),c]; };
  const heart=(x,y,z,r,c,d=.05)=>flat(Array.from({length:16},(_,i)=>{ const t=i/16*Math.PI*2; return [r/16*16*Math.sin(t)**3,r/16*(13*Math.cos(t)-5*Math.cos(2*t)-2*Math.cos(3*t)-Math.cos(4*t))]; }).reverse(),x,y,z,c,d);
  const star=(x,y,z,r,c)=>flat(Array.from({length:10},(_,i)=>{ const a=Math.PI/2+i*Math.PI/5, q=i%2?r*.52:r; return [Math.cos(a)*q,Math.sin(a)*q]; }),x,y,z,c);
  const ear=(x,y,z,r,c)=>[new THREE.ConeGeometry(r,r*1.9,4).scale(1,1,.35).translate(x,y,z),c];
  const face=(x,y,z,r,c)=>[orb(x,y,z,r,c,1.18,.94,.28),ear(x-r*.68,y+r*.92,z,r*.42,c),ear(x+r*.68,y+r*.92,z,r*.42,c),orb(x-r*.44,y-.02*r,z+r*.27,r*.13,ink,.9,1.2,.4),orb(x+r*.44,y-.02*r,z+r*.27,r*.13,ink,.9,1.2,.4),orb(x,y-r*.22,z+r*.29,r*.09,'#ff8fae',1.3,.8,.4)];
  const paw=(x,y,z,r,c)=>[orb(x,y-r*.25,z,r*.55,c,1.15,.9,.25),...[[-.72,.22],[-.27,.62],[.27,.62],[.72,.22]].map(([a,b])=>orb(x+a*r,y+b*r,z,r*.23,c,1,1.2,.4))];
  const fish=(x,y,z,r,c)=>[orb(x,y,z,r*.62,c,1.35,.85,.25),flat([[0,0],[r*.6,-r*.45],[r*.6,r*.45]],x+r*.62,y,z-.02,c),orb(x-r*.42,y+r*.10,z+r*.13,r*.09,ink)];
  const yarn=(x,y,z,r,c)=>[orb(x,y,z,r*.8,c,1,1,.3),...[-.5,.1,.7].map(a=>[new THREE.TorusGeometry(r*.56,r*.05,5,18).scale(1,.42,.3).rotateZ(a).translate(x,y,z+r*.20),'#fff3f7'])];
  const cup=(x,y,z,r,c)=>[cyl(x,y-r*.5,y+r*.42,z,r*.40,r*.56,c,16),[new THREE.TorusGeometry(r*.24,r*.08,6,14).translate(x+r*.64,y,z),c],cyl(x,y+r*.36,y+r*.45,z,r*.49,r*.49,'#a86a42',16)];
  const cake=(x,y,z,r,c)=>[cyl(x,y-r*.7,y-r*.05,z,r*.42,r*.60,'#e8a868',14),orb(x,y+r*.08,z,r*.62,c,1.05,.7,1),orb(x,y+r*.40,z,r*.40,c,1,.75,1),orb(x,y+r*.74,z,r*.16,'#ff6f7f')];
  const frame=(x,y,w,h,c,back,art)=>[box(x-w/2,x+w/2,y-h/2,y+h/2,0,.09,c,.04),box(x-w/2+.09,x+w/2-.09,y-h/2+.09,y+h/2-.09,.05,.105,back,.02),...art];
  const oval=(x,y,r,c,back,art)=>[orb(x,y,.03,r,c,1,1.18,.10),orb(x,y,.06,r*.82,back,1,1.18,.09),...art];
  const leaves=(x,y,n,s,sway=1)=>Array.from({length:n},(_,i)=>orb(x+sway*.10*Math.sin(i*1.9)+.02*i*sway,y-i*.15*s,.17+.03*Math.cos(i*2.3),.12*s*(1-.35*i/n),leaf[i%3],1.15,.9,.7));
  const pot=(x,y,z,c,r=.15)=>[cyl(x,y,y+r*1.7,z,r*.75,r,c,14),cyl(x,y+r*1.5,y+r*1.9,z,r*1.14,r*1.14,c,14)];
  const plant=(x,y,z,c,r=.15)=>[...pot(x,y,z,c,r),...[[-.7,2.5],[.7,2.6],[0,3.2],[-.2,2.3],[.35,2.2]].map(([a,b],i)=>orb(x+a*r,y+b*r,z+(i>2?r*.4:0),r*.72,leaf[i%3],1,1.15,.9))];
  const shelf=(x,y,w,d=.34)=>(sticks.push([x-w/2,x+w/2,y-.34,y+.5,d]),[box(x-w/2,x+w/2,y-.10,y,0,d,wood,.04),...[-1,1].map(s=>box(x+s*(w/2-.18)-.05,x+s*(w/2-.18)+.05,y-.34,y-.08,0,d*.6,dark,.03))]);
  const books=(x,y,cs)=>{ let q=x; return cs.map((c,i)=>{ const w=.09+.03*(i%3), h=.36+.05*((i*2)%3); q+=w; return box(q-w,q-.01,y,y+h,.05,.28,c,.02); }); };
  const mug=(x,y,z,c)=>[cyl(x,y,y+.20,z,.09,.10,c,12),[new THREE.TorusGeometry(.06,.018,5,10).translate(x+.12,y+.10,z),c]];
  const jar=(x,y,z,c)=>[cyl(x,y,y+.30,z,.12,.12,c,14),cyl(x,y+.29,y+.37,z,.13,.13,dark,14),orb(x,y+.16,z+.115,.055,cream,1.1,1,.3)];
  const rope=(x0,x1,y,sag,z=.07,c='#b9774f')=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(Array.from({length:9},(_,i)=>V(lerp(x0,x1,i/8),y-sag*Math.sin(i/8*Math.PI),z))),18,.014,4),c];
  const along=(x0,x1,y,sag,n,f)=>Array.from({length:n},(_,i)=>{ const u=(i+.5)/n; return f(lerp(x0,x1,u),y-sag*Math.sin(u*Math.PI),i); }).flat();
  const flowers=(L,x,y,z,n,w,cs)=>{ for(let i=0;i<n;i++){ const a=x-w/2+w*(i+.5)/n; L.push(orb(a,y,z,.13,leaf[i%3],1.1,.9,1)); const c=cs[i%cs.length], Y=y+.13+.05*(i%2); for(let q=0;q<5;q++) L.push([new THREE.SphereGeometry(.052,6,4).translate(a+Math.cos(q*1.257)*.06,Y+Math.sin(q*1.257)*.06,z+.10),c]); L.push([new THREE.SphereGeometry(.036,6,4).translate(a,Y,z+.14),gold]); } };
  const windowBox=(x,y,w,h,shut)=>{ sticks.push([x-w/2-.1,x+w/2+.1,y-h/2-.45,y-h/2+.25,.36]); const L=[box(x-w/2-.1,x+w/2+.1,y-h/2-.1,y+h/2+.1,0,.08,cream,.04),box(x-w/2,x+w/2,y-h/2,y+h/2,.04,.10,'#ffe3a1',.02),box(x-.035,x+.035,y-h/2,y+h/2,.08,.13,cream,.01),box(x-w/2,x+w/2,y-.035,y+.035,.08,.13,cream,.01)]; for(const s of [-1,1]){ const X=x+s*(w/2+.36); L.push(box(X-.24,X+.24,y-h/2-.06,y+h/2+.06,0,.09,shut,.04),heart(X,y+h*.20,.07,.12,cream,.045)); for(let i=0;i<4;i++) L.push(box(X-.17,X+.17,y-h*.42+i*.14,y-h*.42+i*.14+.06,.06,.115,'#fff3f8',.02)); } L.push(box(x-w/2-.12,x+w/2+.12,y-h/2-.42,y-h/2-.14,0,.34,dark,.05)); flowers(L,x,y-h/2-.10,.20,6,w+.1,[pink,cream,gold]); return L; };
  const lantern=(x,y,c=gold)=>[box(x-.03,x+.03,y+.42,y+.48,0,.34,ink,.02),cyl(x,y+.30,y+.44,.30,.012,.012,ink,5),[new THREE.ConeGeometry(.20,.16,10).translate(x,y+.26,.30),ink],cyl(x,y-.10,y+.19,.30,.12,.14,'#fff0b0',12),cyl(x,y-.15,y-.09,.30,.15,.15,ink,12)];
  const hang=(L,turn,x,z,y=0)=>{ (out[turn==0?'front':(x<XL-5?'far':x<XL?'cafe':x<XW-5?'left':x<XW?'right':'garden')]??=[]).push(...L.map(([g,c])=>[g.rotateY(turn).translate(x,y,z),c])); const s=Math.sign(turn); for(const [a,b,c,e,d] of sticks.splice(0)) WALLS.push([Math.min(x,x+s*d),Math.max(x,x+s*d),c+y,e+y,Math.min(z-s*a,z-s*b),Math.max(z-s*a,z-s*b),'wall shelf']); };
  const E=Math.PI/2; // facing the right-hand side of the home (x across runs toward the back); -E faces left (x across runs toward the front)

  // play room, left wall: a gallery, a signpost shelf over the cafe door, and a reading corner
  { const L=[]; const g=(x,y,...q)=>L.push(...q);
    L.push(...frame(-1.6,4.25,1.25,1.05,gold,'#fff3f8',face(-1.6,4.2,.12,.30,'#ffb27a')),...frame(-.35,4.42,.85,1.1,pink,'#eaf6ff',fish(-.42,4.42,.12,.26,'#ff9a7a')),...frame(-1.95,3.0,.85,.95,mint,cream,yarn(-1.95,3.0,.12,.28,pink)),...oval(-.95,3.05,.44,lilac,'#fff6dd',paw(-.95,3.05,.12,.26,'#b98be6')),...frame(.0,3.02,.80,.95,wood,'#ffe6ef',[heart(0,3.02,.10,.24,'#ff7f9f')]),...frame(.72,4.15,.8,.8,sky,'#5a4a8a',[orb(.70,4.15,.12,.22,'#ffe9a3',1,1,.25),orb(.79,4.21,.15,.18,'#5a4a8a',1,1,.25),star(.98,4.38,.10,.07,'#fff'),star(.50,3.92,.10,.05,'#fff')]));
    L.push(rope(-2.6,1.3,5.75,.45),...along(-2.6,1.3,5.75,.45,7,(x,y,i)=>[box(x-.17,x+.17,y-.50,y-.08,.05,.08,cream,.02),box(x-.13,x+.13,y-.40,y-.12,.07,.095,[pink,sky,gold,mint][i%4],.01),orb(x,y-.05,.10,.035,dark,.7,1.4,.8)]));
    hang(L,E,XL+.10,-6.95); }
  { const L=[...shelf(0,3.25,1.9),...plant(-.68,3.25,.19,pink),...mug(-.25,3.25,.18,sky),...mug(.05,3.25,.18,gold),...books(.30,3.25,[lilac,'#ff9a7a',mint,pink]),...leaves(-.86,3.28,6,.9,-.6),box(-.62,.62,4.05,4.55,0,.10,wood,.06),...cup(-.30,4.28,.16,.22,pink),heart(.24,4.29,.09,.15,'#ff7f9f')]; hang(L,E,XL+.10,DZ); }
  { const L=[...oval(0,3.7,.50,gold,'#dff1ff',[orb(-.12,3.86,.09,.12,'#ffffff',1.3,.6,.2)]),ear(-.34,4.25,.05,.17,gold),ear(.34,4.25,.05,.17,gold),...shelf(0,2.55,1.0,.28),...jar(-.24,2.55,.14,'#ffb8cf'),...plant(.18,2.55,.14,lilac,.12)]; hang(L,E,XL+.10,-1.25); }

  // play room, right wall: floating shelves, a big soft heart hanging and paper stars
  { const L=[...shelf(-1.35,2.75,1.7),...books(-2.05,2.75,[pink,sky,gold,lilac,mint,'#ff9a7a']),...plant(-.78,2.75,.19,sky),...leaves(-.62,2.80,7,.9,.6),...shelf(.55,3.65,1.5),...jar(.05,3.65,.18,mint),...jar(.42,3.65,.18,pink),...face(.95,3.88,.16,.22,cream),...shelf(-1.2,4.75,1.4),...plant(-1.55,4.75,.19,gold),...yarn(-1.0,4.95,.17,.24,lilac),...leaves(-1.75,4.80,6,.9,-.6),
      box(.15,1.05,5.58,5.64,.02,.08,dark,.02),[new THREE.TubeGeometry(new THREE.LineCurve3(V(.2,5.62,.05),V(.6,5.95,.03)),2,.014,4),'#b9774f'],[new THREE.TubeGeometry(new THREE.LineCurve3(V(1.0,5.62,.05),V(.6,5.95,.03)),2,.014,4),'#b9774f'],orb(.6,5.95,.05,.05,gold),box(.22,.98,4.55,5.60,.02,.07,'#ffe3ee',.03),heart(.60,5.18,.06,.26,pink),...Array.from({length:7},(_,i)=>box(.24+i*.105,.31+i*.105,4.38,4.58,.03,.06,i%2?cream:pink,.02)),
      ...frame(1.9,2.75,.9,1.1,lilac,cream,cake(1.9,2.70,.13,.28,pink)),...oval(2.75,3.45,.38,pink,'#f2e6ff',[star(2.75,3.45,.10,.20,gold)]),...frame(1.95,4.15,1.0,.8,wood,'#e2f6ea',[...fish(1.75,4.15,.12,.20,sky),...fish(2.2,4.05,.12,.14,pink)])];
    hang(L,-E,XW-.10,-7.4); }
  { const L=[...face(0,2.35,.08,.27,cream),rope(-.9,.9,3.55,.35,.07,'#e8a85a'),...along(-.9,.9,3.55,.35,5,(x,y,i)=>[star(x,y-.16,.05,.15,i%2?'#ffe9a3':gold)])]; hang(L,-E,XW-.10,-.95); }

  // cafe, left wall: a cake shelf, cups on hooks and sweet pictures
  { const L=[...shelf(-1.0,2.65,2.0),...cake(-1.7,2.86,.18,.20,pink),...cake(-1.25,2.86,.18,.20,'#fff3dc'),...jar(-.78,2.65,.18,mint),...jar(-.40,2.65,.18,lilac),...plant(-.15,2.65,.18,sky,.12),
      box(.75,2.65,2.95,3.10,0,.07,dark,.03),...[0,1,2,3].flatMap(i=>{ const x=1.0+i*.47; return [cyl(x,2.82,2.98,.12,.012,.012,ink,5),...mug(x-.05,2.60,.14,[pink,sky,gold,mint][i])]; }),
      ...frame(-1.6,3.85,.9,.85,cream,'#ffdfe9',cup(-1.65,3.83,.13,.25,sky)),...oval(-.55,3.85,.38,gold,'#fff6ea',[heart(-.55,3.88,.10,.19,'#ff7f9f')]),...frame(.45,3.85,.85,.85,lilac,'#fff6dd',cake(.45,3.80,.13,.24,gold)),...frame(1.75,3.85,1.2,.85,wood,'#eaf6ff',[...face(1.5,3.78,.12,.19,'#ffb27a'),...face(2.0,3.78,.12,.19,'#9d92b8')])];
    hang(L,E,XC+.10,-4.6); }
  { const L=[rope(-3.8,4.2,4.82,.30,.07,'#e8a85a'),...along(-3.8,4.2,4.82,.30,15,(x,y,i)=>[flat([[-.20,0],[0,-.36],[.20,0]],x,y,.05,[pink,cream,lilac][i%3],.03)])]; hang(L,E,XC+.10,-4.5); }

  // cafe, right wall: a little tea shelf and a round sign above the door
  { const L=[...oval(0,3.25,.46,pink,cream,cup(-.05,3.25,.13,.28,lilac)),...leaves(-.62,3.75,7,.9,-.3),...leaves(.62,3.75,7,.9,.3),...along(-.7,.7,3.85,-.12,6,(x,y,i)=>[orb(x,y,.12,.15,leaf[i%3],1.1,.9,.6),orb(x+.05,y+.02,.22,.06,i%2?pink:cream)])]; hang(L,-E,XL-.10,DZ); }
  { const L=[...shelf(-.2,2.75,1.8),...cup(-.75,2.86,.18,.24,cream),...jar(-.30,2.75,.18,gold),...books(.0,2.75,[pink,mint,lilac]),...plant(.52,2.75,.18,pink),...leaves(.68,2.80,6,.85,.5),...frame(-.7,3.95,.9,.95,gold,'#ffe9f1',face(-.7,3.90,.12,.24,'#fff')),...frame(.4,3.95,.85,.95,mint,cream,paw(.4,3.97,.12,.26,'#ff9fb5'))]; hang(L,-E,XL-.10,-6.8); }
  { const L=[...frame(0,2.7,.85,1.0,lilac,'#fff6dd',yarn(0,2.7,.12,.27,sky)),...oval(0,3.85,.36,wood,'#ffe6ef',[star(0,3.85,.10,.19,gold)])]; hang(L,-E,XL-.10,-1.35); }

  const vine=(x,y,z,n,yaw,stand)=>{ const seg=[], per=Math.ceil(n/3); let up=home, h=0; for(let j=0;j<3;j++){ const L=[], g=new THREE.Group(); g.position.set(0,j?-per*.155:0,0); for(let i=0;i<per;i++){ const q=j*per+i; L.push(orb(.02*Math.sin(q*2.1),-i*.155,.10*Math.sin(q*1.9),.13*(1-.25*q/n),leaf[q%3],.75,.95,1.15)); if(q%4==2) L.push(orb(.08*Math.sign(stand[1]-x),-i*.155+.03,.10*Math.sin(q*1.9),.05,q%8==2?pink:cream)); } g.add(kit(L)); up.add(g); up=g; seg.push(g); } seg[0].position.set(x,y,z); VINES.push({x,z,seg,yaw,stand,a:0,v:0,lag:0,tip:V(x,1,z)}); };
  vine(XC+.36,2.62,-2.6,12,Math.PI,['cafe',XC+1.02,-2.6]);
  hang([box(-.04,.04,3.38,3.46,0,.36,dark,.02),box(-.05,.05,3.18,3.50,0,.05,dark,.02),...[-1,0,1].map(s=>[new THREE.TubeGeometry(new THREE.LineCurve3(V(0,3.38,.32),V(s*.17,2.84,.28+(s?0:.12))),2,.010,4),'#fff3dc']),...pot(0,2.62,.28,lilac,.20),...[[-.14,.10],[.14,.10],[0,.18],[-.05,.02],[.09,.0]].map(([a,b],i)=>orb(a,2.98+b,.28+(i>2?.10:0),.15,leaf[i%3],1.1,.95,1))],-E,XW-.10,-3.55); vine(XW-.44,2.92,-3.55,13,0,['room',XW-1.12,-3.55]);

  // garden side of the home: a shuttered window with flowers, climbing roses, a bird house and a lantern
  { const L=[...windowBox(-.4,3.6,1.3,1.35,lilac),box(-1.25,.45,4.44,4.54,0,.42,pink,.03)]; for(let i=0;i<6;i++) L.push(orb(-1.1+i*.28,4.42,.36,.16,i%2?cream:pink,1,.8,.5)); hang(L,E,XW+.10,-8.3); }
  { const L=[]; for(const x of [-.55,0,.55]) L.push(box(x-.035,x+.035,.1,5.6,.02,.08,cream,.02)); for(let i=0;i<8;i++) L.push(box(-.68,.68,.55+i*.65,.62+i*.65,.04,.10,cream,.02)); for(let i=0;i<34;i++){ const y=.0+i*.165, x=.46*Math.sin(i*.85); L.push(orb(x,y,.13,.17+.03*(i%3),leaf[i%3],1.1,.9,.55)); if(i%3==1) L.push(orb(x+.12,y+.05,.24,.095,[pink,'#ff7f9f','#ffd3e1'][i%9/3|0]),orb(x+.12,y+.06,.31,.045,'#ffe3ee')); } hang(L,E,XW+.10,-11.1,GY); }
  { const L=[box(-.32,.32,5.55,6.15,.02,.42,sky,.05),[new RoundedBoxGeometry(.56,.08,.60,1,.03).rotateZ(.62).translate(-.21,6.27,.26),pink],[new RoundedBoxGeometry(.56,.08,.60,1,.03).rotateZ(-.62).translate(.21,6.27,.26),pink],orb(0,5.90,.42,.12,ink,1,1,.2),cyl(0,5.66,5.70,.50,.03,.03,dark,6),heart(0,6.17,.42,.08,cream,.03),...lantern(3.1,3.3)]; hang(L,E,XW+.10,-6.9); }

  // far side of the cafe
  { const L=[...windowBox(-2.2,2.75,1.3,1.3,pink),...windowBox(2.1,2.75,1.3,1.3,pink),...cup(-.12,3.10,.16,.62,cream),...face(-.12,3.05,.44,.20,pink),ear(-.42,3.55,.16,.16,cream),ear(.18,3.55,.16,.16,cream),heart(-.32,3.85,.05,.10,pink),heart(.05,4.10,.05,.14,pink),...lantern(-3.7,2.9)]; for(let i=0;i<30;i++){ const x=-4.3+i*.295; L.push(orb(x,.12+.06*Math.sin(i*1.7),.12,.20+.05*(i%3),leaf[i%3],1.1,.95,.6)); if(i%3==0) L.push(orb(x+.05,.30,.24,.08,[pink,cream,gold][i%9/3|0])); } hang(L,-E,XC-.10,-4.6,GY*.5); }

  // lanterns and hanging baskets on the front posts
  for(const [x,y] of [[XL,3.1],[XW,3.1],[XC+.02,3.1]]) hang([...lantern(0,y),box(-.03,.03,y-.62,y-.56,0,.30,ink,.02),...pot(0,y-1.12,.28,pink,.17),...[-1,0,1].map(s=>orb(s*.14,y-.78,.30,.14,leaf[s+1])),orb(-.12,y-.70,.42,.06,cream),orb(.10,y-.68,.42,.06,gold),orb(0,y-.80,.44,.055,'#ff8fae')],0,x,.16);
  for(const k in out){ const m=kit(out[k]); m.geometry.computeBoundingSphere(); m.traverse(q=>q.frustumCulled=true); home.add(m); } })(); // each wall is only drawn when it is in view
