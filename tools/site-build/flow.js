
/* ===================== FLOW WIDGET (new pages) =====================
   Columns of selectable nodes feeding one outcome. Click a node to toggle it; lit paths carry moving signals.
   Uses the GO node helpers from the Glass Orbit theme. Illustrative only. */
function initFlow(host, cfg){
  if (!host) return;
  const cv = host.querySelector('canvas'), cx = cv.getContext('2d');
  const card = host.closest('.card'), sum = card && card.querySelector('.gsum');
  const RMF = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const cols = cfg.cols, sel = cols.map(c => new Set(c.on || [0]));
  let W = 0, H = 0, dpr = 1, hov = null, parts = [], fr = 0, vis = false;
  const narrow = () => W < 520;
  const font = () => narrow() ? '600 10.5px "PP Mori", "Hanken Grotesk", sans-serif' : '600 12.5px "PP Mori", "Hanken Grotesk", sans-serif';
  const colX = k => W * (narrow() ? .1 : .09) + k * (W * (narrow() ? .58 : .62) / Math.max(1, cols.length - 1));
  const outX = () => W * (narrow() ? .86 : .88);
  const nodeY = (k, i) => { const n = cols[k].n.length; return H * .2 + (n === 1 ? H * .34 : i * (H * .66 / (n - 1))); };
  function rect(k, i){ cx.font = font(); const w = cx.measureText(cols[k].n[i]).width + (narrow() ? 14 : 24), h = narrow() ? 24 : 30; return [colX(k) - w/2, nodeY(k,i) - h/2, w, h]; }
  function size(){ const r = host.getBoundingClientRect(); dpr = Math.min(2, devicePixelRatio || 1); W = r.width; H = r.height; cv.width = W*dpr; cv.height = H*dpr; cx.setTransform(dpr,0,0,dpr,0,0); }
  const bz = (a,b,c,d,t) => { const u = 1-t; return u*u*u*a + 3*u*u*t*b + 3*u*t*t*c + t*t*t*d; };
  function link(a, b){ const xm = (a[0]+b[0])/2; cx.beginPath(); cx.moveTo(a[0],a[1]); cx.bezierCurveTo(xm,a[1],xm,b[1],b[0],b[1]); }
  function pts(){ return cols.map((c,k) => c.n.map((_,i) => [colX(k), nodeY(k,i)])); }
  function summary(){ if (!sum) return; sum.innerHTML = `<b>${cfg.out}</b> via ` + cols.map((c,k) => [...sel[k]].sort().map(i => c.n[i]).join(', ')).join(' · '); }
  function draw(){
    cx.clearRect(0,0,W,H); const P = pts(), O = [outX(), H*.53];
    cx.fillStyle = '#667391'; cx.font = '11.5px "PP Mori", "Hanken Grotesk", sans-serif'; cx.textAlign = 'center';
    cols.forEach((c,k) => cx.fillText(c.t, colX(k), H*.08)); cx.fillText(cfg.outT || 'Outcome', O[0], H*.08);
    for (let k = 0; k < cols.length; k++) cols[k].n.forEach((_, i) => {
      const targets = k < cols.length-1 ? cols[k+1].n.map((_,j) => [P[k+1][j], sel[k].has(i) && sel[k+1].has(j)]) : [[[O[0] - (narrow()?36:58), O[1]], sel[k].has(i)]];
      targets.forEach(([b,on]) => { cx.strokeStyle = on ? '#F26B1D' : 'rgba(11,18,32,.07)'; cx.lineWidth = on ? 2 : 1; link(P[k][i], b); cx.stroke(); });
    });
    if (!RMF && fr % 6 === 0){ const path = sel.map((s,k) => { const a = [...s]; return P[k][a[Math.random()*a.length|0]]; }); path.push([O[0] - (narrow()?36:58), O[1]]); parts.push({path, t:0}); }
    for (let q = parts.length-1; q >= 0; q--){ const p = parts[q]; p.t += .008; if (p.t >= 1){ parts.splice(q,1); continue; }
      const segs = p.path.length-1, s = p.t*segs, si = Math.min(segs-1, Math.floor(s)), tt = s-si, a = p.path[si], b = p.path[si+1], xm = (a[0]+b[0])/2;
      cx.fillStyle = '#fff'; cx.strokeStyle = '#F26B1D'; cx.lineWidth = 1.5; cx.beginPath(); cx.arc(bz(a[0],xm,xm,b[0],tt), bz(a[1],a[1],b[1],b[1],tt), 3, 0, 6.283); cx.fill(); cx.stroke(); }
    cols.forEach((c,k) => c.n.forEach((lab,i) => { const [x,y,w,h] = rect(k,i), on = sel[k].has(i), isH = hov && hov[0]===k && hov[1]===i;
      cx.fillStyle = GO.node(cx,x,y,w,h,on,isH,15); cx.font = font(); cx.textAlign = 'center'; cx.fillText(lab, colX(k), nodeY(k,i) + (narrow()?3.5:4.5)); }));
    const ow = narrow() ? 72 : 112, oh = narrow() ? 52 : 64;
    cx.fillStyle = GO.out(cx, O[0]-ow/2, O[1]-oh/2, ow, oh, 16); cx.font = narrow() ? '600 10.5px "PP Mori", "Hanken Grotesk", sans-serif' : '600 13px "PP Mori", "Hanken Grotesk", sans-serif'; cx.textAlign = 'center';
    const words = cfg.out.split(' '); if (words.length > 1 && cfg.out.length > 12){ const half = Math.ceil(words.length/2); cx.fillText(words.slice(0,half).join(' '), O[0], O[1]-3); cx.fillText(words.slice(half).join(' '), O[0], O[1]+13); } else cx.fillText(cfg.out, O[0], O[1]+4);
  }
  function hit(mx,my){ for (let k = 0; k < cols.length; k++) for (let i = 0; i < cols[k].n.length; i++){ const [x,y,w,h] = rect(k,i); if (mx>=x-4 && mx<=x+w+4 && my>=y-4 && my<=y+h+4) return [k,i]; } return null; }
  cv.style.pointerEvents = 'auto';
  cv.addEventListener('pointermove', e => { const r = cv.getBoundingClientRect(); hov = hit(e.clientX-r.left, e.clientY-r.top); cv.style.cursor = hov ? 'pointer' : 'default'; });
  cv.addEventListener('pointerleave', () => { hov = null; });
  cv.addEventListener('click', e => { const r = cv.getBoundingClientRect(), h = hit(e.clientX-r.left, e.clientY-r.top); if (!h) return; const s = sel[h[0]];
    if (s.has(h[1])) { if (s.size > 1) s.delete(h[1]); } else s.add(h[1]); summary(); });
  new IntersectionObserver(es => es.forEach(en => { vis = en.isIntersecting; }), {rootMargin:'80px'}).observe(host);
  addEventListener('resize', size); size(); summary();
  (function loop(){ fr++; if (vis || fr < 3) draw(); requestAnimationFrame(loop); })();
}
