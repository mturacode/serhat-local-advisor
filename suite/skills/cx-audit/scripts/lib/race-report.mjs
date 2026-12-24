// race-report.mjs: race.json → race.html (self-contained replay) and RACE.md.
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
import { PERSONAL_TR, personalTr } from './race-core.mjs';
const TONE = { VALUE: 'ok', DATA_WALL: 'wall', DEAD_END: 'muted', MAX_STEPS: 'muted', BLOCKED: 'muted', ERROR: 'muted' };

export function renderMd(race, findings) {
  const L = [`# Rakip yarışı · ${race.task}`, '', `${race.viewport === 'mobile' ? 'Mobil (390 px)' : 'Masaüstü (1440 px)'} · ${race.at.slice(0, 10)} · durum ${race.status}`, '',
    `Her site aynı görevle, ilk kez gelen bir ziyaretçi gibi açıldı. Araç hiçbir alana yazmadı ve hiçbir form göndermedi; fiyat görününce ya da kişisel veri istenince durdu. ${race.note}`, '',
    '| Sıra | Site | Sonuç | Tık | Görülen alan | İstenen kişisel veri | Ekranda kelime | Ortanca seçenek | Fiyat |', '|---|---|---|---|---|---|---|---|---|'];
  race.ranking.forEach((name, i) => { const s = race.sites.find(x => x.name === name), m = s.summary;
    L.push(`| ${i + 1} | ${esc(name)}${s.client ? ' (müşteri)' : ''} | ${m.outcomeLabel} | ${m.clicks} | ${m.fieldsSeen} | ${m.personalAsked.map(personalTr).join(', ') || '—'} | ${m.wordsInView} | ${m.choicesMedian} | ${m.price || '—'} |`); });
  if (race.verdicts) { L.push('', '## Sözler (hedefler)', '', '| Hedef | Site | Sonuç | Ölçüm |', '|---|---|---|---|');
    for (const v of race.verdicts) L.push(`| ${v.id} | ${esc(v.site)} | ${v.status} | ${v.checks.map(c => `${c.what}: ${c.got} (${c.want})`).join('; ') || 'ölçülemedi'} |`); }
  L.push('', '## Yol', '');
  for (const s of race.sites) { L.push(`### ${s.name}`, '', ...s.steps.map(st => `${st.n}. ${st.clicked ? `«${esc(st.clicked.text).slice(0, 60)}» → ` : ''}${esc(st.h1 || st.title || st.url).slice(0, 80)} · ${st.choices} seçenek · ${st.viewportWords} kelime${st.fields.length ? ` · alanlar: ${st.fields.map(f => f.personal ? `**${personalTr(f.personal)}**` : esc(f.label || f.type)).join(', ')}` : ''}${st.prices.length ? ` · fiyat ${st.prices[0]}` : ''} ([ekran](${st.screenshot}))`), ''); }
  L.push('## Taslak bulgular', '', 'Yalnızca ölçülen olgular. Bir kişi gözden geçirip `reviewedBy` alanına adını yazana kadar taslaktır; CX_AUDIT.md\'ye `CX-` kimliğiyle taşınabilir.', '');
  for (const f of findings) L.push(`- **${f.id}** ${esc(f.title)} (${f.evidence.join(', ')})`);
  if (!findings.length) L.push(race.sites.some(x => x.client) ? '- Ölçümler müşteri ile rakipler arasında belirgin bir fark göstermedi.' : '- Bu koşuda müşteri kulvarı yok (pazar taraması). Bulgu taslağı müşteri ile kıyas gerektirir.');
  L.push('', '## Yöntem ve sınırlar', '', '- Bir sonraki adım, görev kelimeleri ve teklif sözcükleriyle en çok eşleşen görünür bağlantı ya da düğmedir; altbilgi, giriş, çerez ve hukuk bağlantıları elenir. Gerçek bir kullanıcı başka bir yol seçebilir.',
    '- "Kişisel veri" sınıfı etiket, ad, placeholder ve autocomplete değerinden çıkarılır; kaçırılan alan olabilir.',
    `- Okuma süresi varsayımı: dakikada ${race.wpm} kelime. "Ortanca seçenek": ekranda görünen tıklanabilir öğe sayısının ortancası (Hick-Hyman: seçenek arttıkça karar süresi artar).`,
    '- Bot korumalı siteler "engelledi" olarak raporlanır; bu bir kullanıcı deneyimi bulgusu değildir.');
  return L.join('\n') + '\n';
}

export function renderHtml(race, findings) {
  const data = JSON.stringify({ race, findings }).replace(/</g, '\\u003c');
  const maxN = Math.max(...race.sites.map(s => s.steps.length));
  return `<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Rakip yarışı · ${esc(race.task)}</title>
<style>
:root{--bg:#f6f5f1;--ink:#16161a;--mut:#6b6a66;--line:#e4e1d9;--ok:#0f7a4a;--okbg:#e3f4ea;--wall:#b4232c;--wallbg:#fbe7e7;--card:#fff;--acc:#16161a}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.45 ui-sans-serif,system-ui,-apple-system,"Segoe UI",Inter,sans-serif}
header{padding:28px 32px 8px;display:flex;flex-wrap:wrap;gap:16px 32px;align-items:flex-end;justify-content:space-between}
h1{font-size:30px;line-height:1.1;margin:0;letter-spacing:-.02em}h1 small{display:block;font-size:14px;color:var(--mut);font-weight:500;letter-spacing:0;margin-top:6px}
.ctl{display:flex;gap:8px;align-items:center}.ctl button{font:inherit;font-weight:600;border:1px solid var(--ink);background:var(--ink);color:#fff;border-radius:999px;padding:9px 18px;cursor:pointer}
.ctl button.ghost{background:transparent;color:var(--ink)}.ctl output{font-variant-numeric:tabular-nums;color:var(--mut);min-width:90px}
.board{margin:12px 32px 20px;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}
.score{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px 16px;position:relative}
.score .pos{position:absolute;top:12px;right:14px;font-size:28px;font-weight:700;color:var(--line);font-variant-numeric:tabular-nums}
.score b{font-size:16px}.score .client{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--mut);margin-left:6px}
.badge{display:inline-block;margin:8px 0 10px;padding:3px 10px;border-radius:999px;font-size:12px;font-weight:700}
.badge.ok{background:var(--okbg);color:var(--ok)}.badge.wall{background:var(--wallbg);color:var(--wall)}.badge.muted{background:#eeece6;color:var(--mut)}
.kv{display:grid;grid-template-columns:auto 1fr;gap:2px 12px;font-size:13px}.kv span:nth-child(odd){color:var(--mut)}.kv span:nth-child(even){font-weight:600;font-variant-numeric:tabular-nums}
.track{margin:0 32px;display:grid;gap:14px}
.lane{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:14px 16px 16px;display:grid;grid-template-columns:150px 1fr;gap:16px;align-items:start}
.lane.client{border-color:var(--ink);box-shadow:0 0 0 1px var(--ink) inset}
.who b{display:block;font-size:15px}.who a{color:var(--mut);font-size:12px;word-break:break-all}
.frames{display:flex;gap:12px;overflow-x:auto;padding-bottom:4px;align-items:flex-start}
.f{flex:0 0 auto;width:150px;opacity:.18;transform:translateY(6px);transition:opacity .35s,transform .35s}
.f.on{opacity:1;transform:none}.f.now img{outline:3px solid var(--ink);outline-offset:2px}
.f img{width:150px;aspect-ratio:390/844;object-fit:cover;object-position:top;border-radius:14px;border:1px solid var(--line);display:block;cursor:zoom-in;background:#eee}
.f .cap{font-size:12px;margin-top:6px;color:var(--mut);min-height:34px}.f .cap q{color:var(--ink);font-weight:600;quotes:"«" "»"}
.f .chips{display:flex;flex-wrap:wrap;gap:4px;margin-top:4px}.chip{font-size:11px;padding:1px 7px;border-radius:999px;background:#f0eee8;color:#3c3b38}
.chip.p{background:var(--wallbg);color:var(--wall);font-weight:700}.chip.v{background:var(--okbg);color:var(--ok);font-weight:700}
.end{flex:0 0 auto;width:110px;align-self:center;text-align:center;font-weight:700;font-size:13px;opacity:0;transition:opacity .4s}.end.on{opacity:1}
.end .ic{font-size:34px;line-height:1;display:block;margin-bottom:4px}.end.ok{color:var(--ok)}.end.wall{color:var(--wall)}.end.muted{color:var(--mut)}
section.fx{margin:22px 32px 40px;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px 20px}
section.fx h2{font-size:18px;margin:0 0 4px}section.fx p{margin:0 0 12px;color:var(--mut);font-size:13px}section.fx li{margin:6px 0}
dialog{border:0;border-radius:18px;padding:0;max-width:min(920px,94vw);box-shadow:0 30px 80px rgba(0,0,0,.3)}dialog::backdrop{background:rgba(20,20,24,.55)}
.dlg{display:grid;grid-template-columns:minmax(0,390px) 1fr;gap:20px;padding:20px}.dlg img{width:100%;border-radius:14px;border:1px solid var(--line)}
.dlg h3{margin:0 0 6px}.dlg table{border-collapse:collapse;font-size:13px;width:100%}.dlg td{border-top:1px solid var(--line);padding:5px 4px;vertical-align:top}
.dlg .x{position:absolute;top:10px;right:14px;border:0;background:transparent;font-size:22px;cursor:pointer}
footer{margin:0 32px 40px;color:var(--mut);font-size:12px}
@media (max-width:720px){.lane{grid-template-columns:1fr}.dlg{grid-template-columns:1fr}header,.board,.track,section.fx,footer{margin-left:14px;margin-right:14px}header{padding-left:14px;padding-right:14px}}
@media (prefers-reduced-motion:reduce){.f,.end{transition:none}}
</style></head><body>
<header><h1>Rakip yarışı: «${esc(race.task)}»<small>${race.viewport === 'mobile' ? 'Mobil, 390 px' : 'Masaüstü, 1440 px'} · ${esc(race.at.slice(0, 10))} · araç hiçbir alana yazmadı, hiçbir form göndermedi · ${esc(race.status)}</small></h1>
<div class="ctl"><button id="play" type="button">▶ Oynat</button><button id="all" class="ghost" type="button">Hepsini göster</button><output id="step">adım 0 / ${maxN}</output></div></header>
<div class="board" id="board"></div><div class="track" id="track"></div>
${race.verdicts ? `<section class="fx"><h2>Sözler</h2><p>Teklifteki ölçülebilir hedefler, bu koşuda.</p><ul>${race.verdicts.map(v => `<li><b class="badge ${v.status === 'PASS' ? 'ok' : v.status === 'FAIL' ? 'wall' : 'muted'}">${v.status}</b> ${esc(v.id)} · ${esc(v.site)} · ${esc(v.checks.map(c => `${c.what} ${c.got} (${c.want})`).join(', ') || 'ölçülemedi')}</li>`).join('')}</ul></section>` : ''}
<section class="fx"><h2>Taslak bulgular</h2><p>Yalnızca ölçülen olgular; bir kişi gözden geçirene kadar taslaktır.</p><ul id="fx"></ul></section>
<footer>${esc(race.note)} Sonraki adım, görev kelimeleriyle en çok eşleşen görünür bağlantıdır; gerçek kullanıcı başka yol seçebilir. Okuma varsayımı: dakikada ${race.wpm} kelime.</footer>
<dialog id="dlg"></dialog>
<script>
const {race,findings}=${data};
const P=${JSON.stringify(PERSONAL_TR)};const pt=k=>P[k]||k;
const TONE=${JSON.stringify(TONE)};const IC={VALUE:'🏁',DATA_WALL:'🧱',DEAD_END:'⤫',MAX_STEPS:'…',BLOCKED:'⛔',ERROR:'⚠'};
const e=(t,a={},...k)=>{const n=document.createElement(t);for(const[x,y]of Object.entries(a))x==='class'?n.className=y:x==='html'?n.innerHTML=y:n.setAttribute(x,y);k.flat().forEach(c=>n.append(c));return n};
const order=race.ranking.map(n=>race.sites.find(s=>s.name===n));
order.forEach((s,i)=>{const m=s.summary;document.getElementById('board').append(e('div',{class:'score'},e('span',{class:'pos'},String(i+1)),e('b',{},s.name),s.client?e('span',{class:'client'},'müşteri'):'',e('div',{},e('span',{class:'badge '+TONE[m.outcome]},m.outcomeLabel)),
 e('div',{class:'kv'},e('span',{},'Tık'),e('span',{},String(m.clicks)),e('span',{},'Kişisel veri'),e('span',{},m.personalAsked.map(pt).join(', ')||'—'),e('span',{},'Ekranda kelime'),e('span',{},m.wordsInView+' (~'+m.readMinutes+' dk)'),e('span',{},'Ortanca seçenek'),e('span',{},String(m.choicesMedian)),e('span',{},'Fiyat'),e('span',{},m.price||'—'))))});
const lanes=order.map(s=>{const fr=e('div',{class:'frames'});const items=s.steps.map(st=>{const chips=e('div',{class:'chips'},e('span',{class:'chip'},st.choices+' seçenek'),e('span',{class:'chip'},st.viewportWords+' kelime'),
  ...st.fields.map(f=>e('span',{class:'chip'+(f.personal?' p':'')},f.personal?pt(f.personal):(f.label||f.type||'alan').slice(0,18))),...st.prices.slice(0,1).map(p=>e('span',{class:'chip v'},p)));
  const img=e('img',{src:st.screenshot,alt:s.name+' adım '+st.n,loading:'lazy'});img.onclick=()=>show(s,st);
  const f=e('div',{class:'f'},img,e('div',{class:'cap',html:(st.n)+'. '+(st.clicked?'<q>'+esc(st.clicked.text).slice(0,40)+'</q>':'giriş')}),chips);fr.append(f);return f});
 const m=s.summary;const end=e('div',{class:'end '+TONE[m.outcome]},e('span',{class:'ic'},IC[m.outcome]||''),m.outcomeLabel);fr.append(end);
 document.getElementById('track').append(e('div',{class:'lane'+(s.client?' client':'')},e('div',{class:'who'},e('b',{},s.name),e('a',{href:s.url,target:'_blank',rel:'noopener'},s.url.replace(/^https?:\\/\\//,''))),fr));return{items,end}});
function esc(t){return String(t??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
const N=${maxN};let k=0,timer=null;const out=document.getElementById('step');
function paint(){lanes.forEach(l=>{l.items.forEach((f,i)=>{f.classList.toggle('on',i<k);f.classList.toggle('now',i===k-1)});l.end.classList.toggle('on',k>=l.items.length)});out.textContent='adım '+Math.min(k,N)+' / '+N}
document.getElementById('play').onclick=()=>{clearInterval(timer);k=0;paint();const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;timer=setInterval(()=>{k++;paint();if(k>N){clearInterval(timer)}},reduce?250:1100)};
document.getElementById('all').onclick=()=>{clearInterval(timer);k=N+1;paint()};
findings.forEach(f=>document.getElementById('fx').append(e('li',{html:'<b>'+f.id+'</b> '+esc(f.title)})));if(!findings.length)document.getElementById('fx').append(e('li',{},race.sites.some(x=>x.client)?'Belirgin bir fark ölçülmedi.':'Bu koşuda müşteri kulvarı yok (pazar taraması). Bulgu taslağı müşteri ile kıyas gerektirir.'));
const dlg=document.getElementById('dlg');
function show(s,st){dlg.innerHTML='';const rows=[['Adres',st.url],['Başlık (h1)',st.h1||'—'],['Tıklanan',st.clicked?st.clicked.text+' (puan '+st.clicked.score+(st.clicked.newTab?', yeni sekme':'')+')':'giriş sayfası'],['Seçenek',st.choices],['Ekranda kelime',st.viewportWords],
 ['Alanlar',st.fields.map(f=>(f.personal?'⚠ '+pt(f.personal)+': ':'')+(f.label||f.type)+(f.required?' *':'')).join(' · ')||'—'],['Fiyat',st.prices.join(', ')||'—'],['Süre (bu koşu)',(st.atMs/1000).toFixed(1)+' sn']];
 dlg.append(e('div',{class:'dlg'},e('button',{class:'x',type:'button','aria-label':'Kapat'},'×'),e('img',{src:st.screenshot,alt:''}),e('div',{},e('h3',{},s.name+' · adım '+st.n),e('table',{},...rows.map(([a,b])=>e('tr',{},e('td',{},a),e('td',{},String(b))))))));
 dlg.querySelector('.x').onclick=()=>dlg.close();dlg.showModal()}
dlg.addEventListener('click',ev=>{if(ev.target===dlg)dlg.close()});
k=N+1;paint();
</script></body></html>`;
}
