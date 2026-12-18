"""Trilingual page for ARA 1454 (EN default, PT, ES): small worlds shelf."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1454 — Dwarf Planets Atlas</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 8% -10%,#4c1d95,transparent),radial-gradient(820px 520px at 112% 112%,#312e81,transparent),#0d0819;color:#f3efff}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(196,181,253,.35);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#ddd6fe;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#c4b5fd,#818cf8);color:#1e1033}
h1{font-size:clamp(30px,5vw,54px);margin:18px 0 4px}.sub{color:#c9bfe8;max-width:760px;line-height:1.55}
.card{background:rgba(255,255,255,.06);border:1px solid rgba(196,181,253,.28);border-radius:26px;padding:22px;backdrop-filter:blur(14px);box-shadow:0 18px 50px rgba(0,0,0,.35)}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin:20px 0}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(196,181,253,.25);border-radius:20px;padding:16px}
.kpi b{font-size:30px;display:block;color:#fff}.kpi span{color:#c4b5fd;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.controls{display:flex;flex-wrap:wrap;gap:16px;align-items:center;margin:6px 0 18px}
.controls label{color:#ddd6fe;font-weight:700}
input[type=range]{accent-color:#c4b5fd;min-width:min(320px,70vw)}
.shelf{margin:26px 0 8px}.shelf h3{margin:0 0 4px;color:#e9e2ff;font-size:20px}
.plank{display:flex;flex-wrap:wrap;gap:18px;align-items:flex-end;padding:18px 18px 14px;border-bottom:10px solid #6d5aa8;border-radius:8px;background:linear-gradient(180deg,rgba(255,255,255,.05),rgba(255,255,255,.02));box-shadow:0 14px 22px rgba(0,0,0,.4)}
.world{cursor:pointer;text-align:center;background:none;border:0;color:#f3efff;font:inherit;padding:4px;border-radius:16px}
.world .orb{margin:auto;border-radius:50%;background:radial-gradient(circle at 32% 30%,#fff8,#0000 45%),var(--c);box-shadow:0 0 22px var(--c);border:2px solid rgba(255,255,255,.55)}
.world.sel .orb{outline:3px solid #c4b5fd;outline-offset:3px}
.world strong{display:block;margin-top:8px}.world small{color:#c9bfe8}
.detail{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:12px;margin-top:14px}
.detail div{background:rgba(255,255,255,.06);border-radius:16px;padding:13px}.detail span{color:#c4b5fd;font-size:12px;text-transform:uppercase;letter-spacing:.07em}.detail b{display:block;font-size:22px;margin-top:4px}
textarea{width:100%;min-height:120px;border-radius:16px;border:1px solid rgba(196,181,253,.4);background:#0a0616;color:#f3efff;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#c4b5fd,#818cf8);color:#1e1033;cursor:pointer;margin-top:12px}
.note{color:#b7a9dd;font-size:14px;line-height:1.55;margin-top:16px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1454</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="kpis">
<div class="kpi"><span data-i18n="worlds"></span><b id="k-count">–</b></div>
<div class="kpi"><span data-i18n="largest"></span><b id="k-largest">–</b></div>
<div class="kpi"><span data-i18n="mean"></span><b id="k-mean">–</b></div>
<div class="kpi"><span data-i18n="moons"></span><b id="k-moons">–</b></div></div>
<section class="card"><h2 data-i18n="shelf"></h2>
<div class="controls"><label for="min" data-i18n="minlabel"></label>
<input type="range" id="min" min="0" max="2400" step="50" value="0">
<strong id="minval">0 km</strong></div>
<p class="note" data-i18n="hint"></p>
<div id="shelves"></div>
<h2 id="d-name">–</h2><div class="detail" id="detail"></div></section>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Dwarf Planets Atlas",subtitle:"Pluto and the small worlds on a violet shelf — real, rounded sizes, orbits and moons, grouped by dynamical region. Private and offline.",worlds:"Worlds",largest:"Largest",mean:"Mean diameter km",moons:"Known moons",shelf:"Small worlds shelf",minlabel:"Minimum diameter",hint:"Drag the filter and click a world on its shelf to see the details. Orb size grows with diameter.",diameter:"Diameter",distance:"Semi-major axis",period:"Orbital period",discovery:"Discovered",regionlabel:"Region",volume:"Volume vs Earth",years:"years",try:"Shelve your worlds",tryhint:"Paste JSON like the example ({\\"worlds\\":[...]}) and analyze locally.",analyze:"Analyze",limits:"Honest limits: diameters, orbits and moon counts are approximate published values and keep being revised as new observations arrive. This atlas does not replace official ephemerides or research catalogues.",asteroid_belt:"Asteroid belt",plutino:"Plutinos (3:2 resonance)",kuiper:"Kuiper belt",scattered:"Scattered disc",detached:"Detached",ok:"Shelf updated.",err:"Invalid JSON or worlds.",empty:"No world passes this diameter filter."},
pt:{title:"Atlas de Planetas Anões",subtitle:"Plutão e os mundos pequenos numa prateleira violeta — tamanhos, órbitas e luas reais e arredondados, agrupados por região dinâmica. Privado e offline.",worlds:"Mundos",largest:"Maior",mean:"Diâmetro médio km",moons:"Luas conhecidas",shelf:"Prateleira de mundos pequenos",minlabel:"Diâmetro mínimo",hint:"Arraste o filtro e clique num mundo na prateleira para ver os detalhes. O tamanho da esfera cresce com o diâmetro.",diameter:"Diâmetro",distance:"Semieixo maior",period:"Período orbital",discovery:"Descoberto em",regionlabel:"Região",volume:"Volume vs Terra",years:"anos",try:"Coloque seus mundos na prateleira",tryhint:"Cole JSON como o exemplo ({\\"worlds\\":[...]}) e analise localmente.",analyze:"Analisar",limits:"Limites honestos: diâmetros, órbitas e contagens de luas são valores publicados aproximados e seguem sendo revisados com novas observações. Este atlas não substitui efemérides oficiais nem catálogos de pesquisa.",asteroid_belt:"Cinturão de asteroides",plutino:"Plutinos (ressonância 3:2)",kuiper:"Cinturão de Kuiper",scattered:"Disco disperso",detached:"Destacados",ok:"Prateleira atualizada.",err:"JSON ou mundos inválidos.",empty:"Nenhum mundo passa neste filtro de diâmetro."},
es:{title:"Atlas de Planetas Enanos",subtitle:"Plutón y los mundos pequeños en una estantería violeta — tamaños, órbitas y lunas reales y redondeados, agrupados por región dinámica. Privado y sin conexión.",worlds:"Mundos",largest:"Mayor",mean:"Diámetro medio km",moons:"Lunas conocidas",shelf:"Estantería de mundos pequeños",minlabel:"Diámetro mínimo",hint:"Arrastra el filtro y haz clic en un mundo de su estantería para ver los detalles. El tamaño de la esfera crece con el diámetro.",diameter:"Diámetro",distance:"Semieje mayor",period:"Período orbital",discovery:"Descubierto en",regionlabel:"Región",volume:"Volumen vs Tierra",years:"años",try:"Pon tus mundos en la estantería",tryhint:"Pega JSON como el ejemplo ({\\"worlds\\":[...]}) y analiza localmente.",analyze:"Analizar",limits:"Límites honestos: diámetros, órbitas y conteos de lunas son valores publicados aproximados y siguen revisándose con nuevas observaciones. Este atlas no sustituye efemérides oficiales ni catálogos de investigación.",asteroid_belt:"Cinturón de asteroides",plutino:"Plutinos (resonancia 3:2)",kuiper:"Cinturón de Kuiper",scattered:"Disco disperso",detached:"Separados",ok:"Estantería actualizada.",err:"JSON o mundos no válidos.",empty:"Ningún mundo pasa este filtro de diámetro."}};
let lang=localStorage.getItem("ara1454-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel="Pluto",minD=0;
const COLORS={asteroid_belt:"#fbbf24",plutino:"#c4b5fd",kuiper:"#818cf8",scattered:"#f472b6",detached:"#38bdf8"};
const ORDER=["asteroid_belt","plutino","kuiper","scattered","detached"];
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.getElementById("k-count").textContent=d.count;
 document.getElementById("k-largest").textContent=d.largest;
 document.getElementById("k-mean").textContent=d.mean_diameter_km;
 document.getElementById("k-moons").textContent=d.total_moons;
 document.getElementById("minval").textContent=minD+" km";
 const visible=d.worlds.filter(w=>w.diameter_km>=minD);
 if(visible.length&&!visible.some(w=>w.name===sel))sel=visible[0].name;
 document.getElementById("shelves").innerHTML=visible.length?ORDER.filter(r=>visible.some(w=>w.region===r)).map(r=>
  '<div class="shelf"><h3>'+t[r]+'</h3><div class="plank">'+visible.filter(w=>w.region===r).map(w=>{
   const s=Math.round(34+Math.sqrt(w.diameter_km)*1.9);
   return '<button class="world'+(w.name===sel?" sel":"")+'" data-name="'+w.name+'"><span class="orb" style="--c:'+COLORS[r]+';width:'+s+'px;height:'+s+'px;display:block"></span><strong>'+w.name+'</strong><small>'+w.diameter_km+' km · '+w.semi_major_au+' AU</small></button>';}).join("")+'</div></div>').join("")
  :'<p class="note">'+t.empty+'</p>';
 document.querySelectorAll("[data-name]").forEach(e=>e.onclick=()=>{sel=e.dataset.name;render();});
 const w=d.worlds.find(x=>x.name===sel)||visible[0];
 if(w){document.getElementById("d-name").textContent=w.name;
  const rows=[[t.diameter,w.diameter_km+" km"],[t.distance,w.semi_major_au+" AU"],[t.period,w.period_years+" "+t.years],[t.moons,w.moons],[t.discovery,w.discovery_year],[t.regionlabel,t[w.region]],[t.volume,(w.volume_earth*100).toFixed(3)+"%"]];
  document.getElementById("detail").innerHTML=rows.map(r=>'<div><span>'+r[0]+'</span><b>'+r[1]+'</b></div>').join("");}}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1454-lang",lang);apply();});
document.getElementById("min").oninput=e=>{minD=+e.target.value;if(data)render();};
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/atlas",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); sel=data.worlds[0].name; render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({worlds:[{name:"Pluto",diameter_km:2377,semi_major_au:39.48,period_years:247.9,moons:5,discovery_year:1930,region:"plutino"}]},null,2);
apply();
</script></body></html>
"""
