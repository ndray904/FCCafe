# Draws the title letters into src/title.html. Only needed when the logo itself changes:
#   python3 src/logo.py path/to/grandstander-latin-900-normal.woff2      (font: Grandstander, SIL Open Font License)
import sys,os,math
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
F=TTFont(sys.argv[1]); G=F.getGlyphSet(); M=F.getBestCmap(); capH=F['OS/2'].sCapHeight or 700
HUES=[('#ffc6db','#ff93bd'),('#ffe9ad','#ffcd62'),('#c6efd9','#84d3ac'),('#c9e7fc','#8cc6f2'),('#dfcffb','#b697f0'),('#ffd3c0','#ffa98a')]
def glyph(ch,size):
    k=size/capH; g=G[M[ord(ch)]]; b=BoundsPen(G); g.draw(b); x0,y0,x1,y1=b.bounds; cx=(x0+x1)/2; p=SVGPathPen(G,ntos=lambda v:('%.1f'%v).rstrip('0').rstrip('.')); g.draw(TransformPen(p,(k,0,0,-k,-cx*k,0))); return p.getCommands(),(x1-x0)*k
L=[]
def line(word,size,y,gap,space,tilt,hue,lift):
    W=[]; x=0
    for ch in word:
        if ch==' ': x+=space; continue
        d,w=glyph(ch,size); W.append([ch,d,x+w/2,w]); x+=w+gap
    x-=gap
    for i,(ch,d,cx,w) in enumerate(W): L.append((ch,d,cx-x/2,y+lift[i%len(lift)],tilt[i%len(tilt)],hue[i%len(hue)],size))
line('Friendly',68,96,7,0,[-5,3,-2,4,-3,2,-4,5],[0,1,2,3,4,5,0,1],[0,-8,0,-7,1,-7,-2,0])
n=len(L)
line('Cat Cafe',102,219,11,34,[-4,4,-3,4,-4,3,-3],[4,0,3,1,2,5,4],[0,1,-4,0,2,-5,0])
defs=''.join(f'<linearGradient id="lg{i}" x1="0" y1="0" x2="0" y2="1"><stop offset=".46" stop-color="{a}"/><stop offset=".46" stop-color="{b}"/></linearGradient>' for i,(a,b) in enumerate(HUES))
shape=[]; top=[]
for i,(ch,d,x,y,t,h,s) in enumerate(L):
    extra=''; paint=f'<path d="{d}" fill="url(#lg{h})"/>'
    if i==2: # the dot of the i is a paw-print cookie
        c='M-14 -66a14 14 0 1 0 28 0a14 14 0 1 0 -28 0z'; j=d.find('M',1); parts=['M'+q for q in d.split('M') if q]
        ys=[min(float(v) for v in q.replace('M',' ').replace('L',' ').replace('Q',' ').replace('C',' ').replace('H',' ').replace('V',' ').replace('Z','').replace(',',' ').split()[1:2]) for q in parts]; body=parts[ys.index(max(ys))]; d=body+c
        paint=f'<path d="{body}" fill="url(#lg{h})"/><path d="{c}" fill="#f0b878"/><g fill="#a5674f"><ellipse cx="0" cy="-62" rx="5.4" ry="4.4"/><circle cx="-7.6" cy="-67.6" r="2.4"/><circle cx="-2.8" cy="-72.4" r="2.5"/><circle cx="2.8" cy="-72.4" r="2.5"/><circle cx="7.6" cy="-67.6" r="2.4"/></g>'
    if i==n: # the first C is a cat: two ears on top
        a,b='M-34 -84L-37 -127Q-36 -131 -32 -129L-4 -108Z','M34 -88L40 -127Q39 -131 35 -129L6 -109Z'; d+=a+b; paint=f'<path d="{a}{b}" fill="#dfcffb"/><path d="M-29 -100L-30 -117L-16 -107ZM29 -101L32 -117L18 -108Z" fill="#ff93bd" stroke="#ff93bd" stroke-width="3"/>'+paint
    if i==len(L)-1: # a heart over the last e, like the accent on a cafe
        c='M4 -88c-33 -22 -26 -42 -11.500 -39q8.600 2 11.500 9.500q2.900 -7.500 11.500 -9.500c14.500 -3 21.500 17 -11.500 39z'; d+=c; paint+=f'<path d="{c}" fill="#ff6f9f"/><ellipse cx="-5.500" cy="-117" rx="4" ry="2.800" transform="rotate(-35 -5.500 -117)" fill="#ffc6db"/>'
    shape.append((f'<path id="l{i}" d="{d}"/>',f'<g transform="translate({x:.1f} {y:.1f}) rotate({t})"><use href="#l{i}" class="lt" style="--n:{i%8}"/></g>')); top.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({t})"><g class="lt" style="--n:{i%8}">{paint}</g></g>')
U=''.join(u for _,u in shape)
svg=f'<svg viewBox="-392 -14 784 262" aria-hidden="true"><defs>{defs}{"".join(s for s,_ in shape)}</defs><g stroke-linejoin="round" stroke-linecap="round"><g fill="#fffaf5" stroke="#fffaf5" stroke-width="42"><g transform="translate(0 5)">{U}</g></g><g fill="#5a3350" stroke="#5a3350" stroke-width="23"><g transform="translate(0 9)">{U}</g>{U}</g>{"".join(top)}</g></svg>'
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'title.html'),'w').write(f'<div id="title"><h1 id="logo" aria-label="Friendly Cat Cafe">{svg}<canvas id="snooze" hidden></canvas></h1><div id="pals" aria-hidden="true"></div><p id="hi" role="status">The cats are just waking up</p><button class="btn hot" id="comein" disabled>Opening the cat flap…</button><small>Designed by Noah and Claude</small></div>\n')
print(round(max(abs(q[2]) for q in L)), len(svg))
