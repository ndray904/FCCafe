module.exports=async({open,step})=>{ let p=await open(390,780,1); await step(p,1);
 for(const seg of [0,1,2,3]){
 console.log(JSON.stringify(await p.evaluate(seg=>{ const g=__game; g.renderer.render=()=>{}; g.toyMode(true); const out=[]; let n=0;
  for(const [t,v] of [['yarn','garden'],['yarn','up'],['spring','cafe'],['mouse','garden'],['wand','in']]){ g.goView(v,true); for(let i=0;i<10;i++) g.frame(1/30); g.choosePlay(t);
   for(let r=0;r<10;r++){ t=='wand'?g.toyDown(200,470,true):g.toss(90+r*25,430+(r%3)*50); for(let i=0;i<400;i++){ window.PT={}; const a=performance.now(); g.frame(1/30); const e=performance.now()-a; n++; if(e>50){ let z=performance.now(),q=0; for(let i=0;i<2e6;i++) q+=Math.sqrt(i); out.push([t,Math.round(e),Object.entries(PT).map(([k,[ms,c]])=>k+' '+ms.toFixed(1)+'/'+c).join(', '),'then '+(performance.now()-z).toFixed(0)]); } } if(t=='wand') g.toyUp(200,470); } } return {n,out,heap:Math.round(performance.memory.usedJSHeapSize/1e6)}; },seg))); } };
