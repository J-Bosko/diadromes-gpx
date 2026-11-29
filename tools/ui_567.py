"""One-off patch: lazy route details, interactive elevation profile, open-in-app, share link."""
import sys
p = sys.argv[1]
s = open(p).read()
def rep(a, b):
    global s
    assert a in s, a[:80]
    s = s.replace(a, b, 1)

# --- projection helper shared by shape/sshape and the hover dot
rep('function shape(line,w,h,pad,stroke){', '''function makeP(line,w,h,pad){
  const pts=line.flat();const la=pts.map(p=>p[0]),lo=pts.map(p=>p[1]);
  const mid=(Math.min(...la)+Math.max(...la))/2,k=Math.cos(mid*Math.PI/180);
  const x0=Math.min(...lo)*k,x1=Math.max(...lo)*k,y0=Math.min(...la),y1=Math.max(...la);
  const s=Math.min((w-2*pad)/((x1-x0)||1e-6),(h-2*pad)/((y1-y0)||1e-6));
  const ox=(w-(x1-x0)*s)/2,oy=(h-(y1-y0)*s)/2;
  return p=>[(ox+(p[1]*k-x0)*s),(h-oy-(p[0]-y0)*s)];
}
function shape(line,w,h,pad,stroke){''')

# --- profile: hover elements + data for interaction
rep('''  return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Υψομετρικό προφίλ">${g}''', '''  PROF={X,Y,L,W,Rr,xm,pr,H,B,T};
  return `<svg id="profsvg" viewBox="0 0 ${W} ${H}" role="img" aria-label="Υψομετρικό προφίλ. Πέρασε το δάχτυλο ή το ποντίκι για να δεις το σημείο στον χάρτη.">${g}''')
rep('''  <text x="${W-Rr}" y="${H-6}" text-anchor="end" font-size="11" fill="var(--muted)">km</text></svg>`;''', '''  <text x="${W-Rr}" y="${H-6}" text-anchor="end" font-size="11" fill="var(--muted)">km</text>
  <line id="phl" x1="0" x2="0" y1="${T}" y2="${H-B}" stroke="var(--ink)" stroke-width="1" opacity="0"/>
  <circle id="phc" r="4.5" fill="var(--accent)" stroke="var(--surface)" stroke-width="2" opacity="0"/>
  <rect x="${L}" y="0" width="${W-L-Rr}" height="${H}" fill="transparent" style="cursor:crosshair;touch-action:none" id="phit"/></svg>`;''')

# --- styles
rep('.variant{', '''.pinfo{display:flex;justify-content:space-between;gap:8px;font-size:13px;color:var(--muted);min-height:18px;margin-bottom:4px;font-variant-numeric:tabular-nums}
.pinfo b{color:var(--ink)}
.dl .btn.ghost{padding:11px 14px}
.variant{''')

# --- detail cache + async open
rep('function open(id){\n  const r=R.find(x=>x.id===id);if(!r)return;const lv=r._lv;', '''let PROF=null,hoverMk=null,DCACHE={};
async function detail(id){if(!DCACHE[id]){const res=await fetch("d/"+id+".json");DCACHE[id]=await res.json();}return DCACHE[id];}
const canShareFiles=(()=>{try{return !!(navigator.canShare&&navigator.canShare({files:[new File(["x"],"a.gpx",{type:"application/gpx+xml"})]}))}catch(e){return false}})();
async function open(id){
  const base=R.find(x=>x.id===id);if(!base)return;
  let D={};try{D=await detail(id)}catch(e){}
  const r={...base,...D,prof:D.prof||[]};const lv=r._lv;''')
rep('''<a class="btn ghost" href="https://www.google.com/maps?q=${r.start[0]},${r.start[1]}" target="_blank" rel="noopener">Αφετηρία στο Maps</a></div>''',
    '''${canShareFiles?`<button class="btn ghost" id="appb">Άνοιγμα σε εφαρμογή</button>`:""}<button class="btn ghost" id="shb">Κοινοποίηση</button><a class="btn ghost" href="https://www.google.com/maps?q=${r.start[0]},${r.start[1]}" target="_blank" rel="noopener">Αφετηρία στο Maps</a></div>''')
rep('''<div class="prof">${profile(r.prof)}</div>''', '''<div class="pinfo" id="pinfo"><span>Πέρασε το δάχτυλο πάνω από το προφίλ</span><span></span></div><div class="prof">${profile(r.prof)}</div>''')
rep('''<div class="map"><svg viewBox="0 0 500 340"''', '''<div class="map"><svg id="shapesvg" viewBox="0 0 500 340"''')
rep('''  M&&M.setHl(r.id);surfOverlay(r.id);''', '''  M&&M.setHl(r.id);surfOverlay(r.id,r.sline);
  // share link (7)
  $("#shb").onclick=async()=>{const url=location.origin+location.pathname+"#"+r.id,m=$("#dmsg");count("share/"+r.id,r.title);
    try{if(navigator.share){await navigator.share({title:r.title,text:r.title+" · "+fmt(r.km)+" km",url});return;}}catch(e){if(e&&e.name==="AbortError")return;}
    try{await navigator.clipboard.writeText(url);m.textContent="Ο σύνδεσμος αντιγράφηκε: "+url;}catch(e){m.textContent="Σύνδεσμος: "+url;}};
  // open in app (6): share the GPX file itself, so the phone offers OsmAnd, Locus, Garmin etc.
  const ab=$("#appb");if(ab)ab.onclick=async()=>{const m=$("#dmsg");ab.disabled=true;count("app/"+r.id,r.title);
    try{const blob=await (await fetch("gpx/"+r.id+".gpx")).blob();const f=new File([blob],r.file,{type:"application/gpx+xml"});await navigator.share({files:[f],title:r.title});}
    catch(e){if(!(e&&e.name==="AbortError"))m.textContent="Δεν άνοιξε. Κατέβασε το GPX και άνοιξέ το από τις Λήψεις.";}
    finally{ab.disabled=false}};
  // interactive profile (5)
  const hit=$("#phit");
  if(hit&&r.profc){const svg=$("#profsvg"),P=PROF,shp=$("#shapesvg"),SP=makeP(r.line,500,340,18);
    let dot=shp.querySelector("#sdot");if(!dot){dot=document.createElementNS("http://www.w3.org/2000/svg","circle");dot.id="sdot";dot.setAttribute("r","7");dot.setAttribute("fill","var(--accent)");dot.setAttribute("stroke","#fff");dot.setAttribute("stroke-width","2.5");dot.style.opacity=0;shp.appendChild(dot);}
    const show=ev=>{const pt=svg.createSVGPoint();pt.x=ev.clientX;pt.y=ev.clientY;const x=pt.matrixTransform(svg.getScreenCTM().inverse()).x;
      const km=Math.max(0,Math.min(P.xm,(x-P.L)/(P.W-P.L-P.Rr)*P.xm));let i=0,b=1e9;P.pr.forEach((q,j)=>{const d=Math.abs(q[0]-km);if(d<b){b=d;i=j}});
      const q=P.pr[i],c=r.profc[i],X=P.X(q[0]),Y=P.Y(q[1]);
      $("#phl").setAttribute("x1",X);$("#phl").setAttribute("x2",X);$("#phl").setAttribute("opacity",.5);$("#phc").setAttribute("cx",X);$("#phc").setAttribute("cy",Y);$("#phc").setAttribute("opacity",1);
      $("#pinfo").innerHTML=`<span>Χιλιόμετρο <b>${q[0].toLocaleString("el-GR",{maximumFractionDigits:1})}</b> από ${fmt(P.xm)}</span><span>Υψόμετρο <b>${fmt(q[1])} m</b></span>`;
      const s=SP(c);dot.setAttribute("cx",s[0]);dot.setAttribute("cy",s[1]);dot.style.opacity=1;
      if(M){if(!hoverMk)hoverMk=L.circleMarker(c,{radius:8,color:"#fff",weight:3,fillColor:"#1f6f63",fillOpacity:1,interactive:false}).addTo(M.map);else hoverMk.setLatLng(c).addTo(M.map);}};
    hit.addEventListener("pointermove",show);hit.addEventListener("pointerdown",e=>{hit.setPointerCapture(e.pointerId);show(e);});}''')
# remove hover marker on close; surfOverlay takes the line from details
rep('function close(){surfOverlay(null);', 'function close(){surfOverlay(null);if(hoverMk){hoverMk.remove();}')
rep('''function surfOverlay(id){
  if(!M)return;if(sLayer){M.map.removeLayer(sLayer);sLayer=null;}
  const r=R.find(x=>x.id===id);if(!r||!r.sline)return;''', '''function surfOverlay(id,sline){
  if(!M)return;if(sLayer){M.map.removeLayer(sLayer);sLayer=null;}
  if(!id||!sline)return;const r={sline};''')
open(p, 'w').write(s)
print('ok')
