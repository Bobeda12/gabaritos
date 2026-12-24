"""Helpers de figura (geometria) compartilhados pelos módulos de conteúdo novos."""
from gab import svgbox

def box(id_, w, xr, yr, label):
    """svg com a mesma escala em x e em y (círculo aparece redondo)."""
    return svgbox(id_, w, round(56 + (w - 56) * yr / xr), label, scroll=False)

HELP = r'''
const AZ='#1d4f91',OU='#a67c1f',VE='#1f7a4d',VM='#b3261e',RX='#7a3db8',CI='#767676',PR='#0d0d0d';
function seg(g,s,a,b,c,d,w){el('line',{x1:g.X(a[0]),y1:g.Y(a[1]),x2:g.X(b[0]),y2:g.Y(b[1]),stroke:c,'stroke-width':w||2,'stroke-dasharray':d||'none','stroke-linecap':'round'},s);}
function rot(s,x,y,t,c,anc){el('text',{x:x,y:y,'font-size':12.5,'font-weight':700,fill:c||'#222','text-anchor':anc||'start','paint-order':'stroke',stroke:'#fffdf8','stroke-width':4},s,t);}
function txt(g,s,x,y,t,c,anc){rot(s,g.X(x),g.Y(y),t,c,anc);}
function area(g,s,pts,c,op){el('polygon',{points:pts.map(p=>g.X(p[0])+','+g.Y(p[1])).join(' '),fill:c,'fill-opacity':op||.2,stroke:'none'},s);}
function pt(g,s,x,y,t,c,dx,dy){el('circle',{cx:g.X(x),cy:g.Y(y),r:4.5,fill:c||PR,stroke:'#fff','stroke-width':1.5},s);if(t)rot(s,g.X(x)+(dx==null?7:dx),g.Y(y)+(dy==null?-7:dy),t,c||PR);}
function circ(g,s,x,y,r,c,op,d){el('circle',{cx:g.X(x),cy:g.Y(y),r:r*(g.X(1)-g.X(0)),fill:c,'fill-opacity':op==null?.1:op,stroke:c,'stroke-width':2.2,'stroke-dasharray':d||'none'},s);}
function un(v){const n=Math.hypot(v[0],v[1]);return [v[0]/n,v[1]/n];}
function reto(g,s,v,a,b,c,k){k=k||.35;const u=un(a),w=un(b),p=[v[0]+u[0]*k,v[1]+u[1]*k],q=[v[0]+w[0]*k,v[1]+w[1]*k],m=[p[0]+w[0]*k,p[1]+w[1]*k];
  el('polyline',{points:[p,m,q].map(z=>g.X(z[0])+','+g.Y(z[1])).join(' '),fill:'none',stroke:c||'#555','stroke-width':1.5},s);}
function fig(id,o,curvas,f){const s=document.getElementById(id);if(s)f(plot(s,o,curvas,[]),s);}
'''
