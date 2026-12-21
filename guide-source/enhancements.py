import re
from html import escape

def enhance(page, old_nav, zones, equipment_rows):
    def anchor(id, title):
        return f'<a href="#{id}">{escape(title)}</a>'
    zone_links = ''.join(
        f'<li><a href="#zone-{i}">{escape(z)} <span class="nav-status {"draft" if i <= 2 else ""}">{"Draft" if i <= 2 else "Pending"}</span></a></li>'
        for i,z in enumerate(zones,1))
    navigation = ''.join(f'<li>{anchor(i,t)}</li>' for i,t in [
        ('foreword','Foreword'),('contents','Contents'),('challenge','About this Challenge'),
        ('characters','Characters'),('equipment','Weapons and Armours')])
    navigation += '<li><details class="nav-group"><summary>Walkthrough</summary><ul><li>'+anchor('walkthrough','Walkthrough overview')+'</li>'+zone_links+'</ul></details></li>'
    navigation += '<li>'+anchor('credits','Credits')+'</li><li>'+anchor('changelog','Version history')+'</li>'
    page = page.replace(old_nav, navigation)
    page = page.replace('<h2>Contents</h2><details open><summary>Browse guide sections</summary><ul>'+navigation+'</ul></details>',
        '<h2>Contents</h2><p>Browse the sections below. Draft zones are available to read; pending zones are planned.</p><details open><summary>Browse guide sections</summary><ul>'+navigation+'</ul></details>')
    names = {'NSG':'No Sphere Grid','NS':'No Summon','NC':'No Customise','NO':'No Overdrives','NE':'No Escape','NNE':'No Encounters equipment prohibited','NBB':'No Blitzball for rare items'}
    for abbreviation, name in names.items():
        page = page.replace(f'<td>{abbreviation}</td>',f'<td><strong>{abbreviation}</strong><br>{name}</td>')
    equipment_table = '''<section id="equipment"><h2>Weapons and Armours</h2>
    <p>Equipment abilities give us options while customization is restricted. These acquisition points are useful early sources for this run.</p>
    <div class="table-wrap"><table><thead><tr><th>Ability</th><th>Use</th><th>Early source</th></tr></thead><tbody>
    <tr><td>Initiative</td><td>Prevents enemy ambushes and improves the chance of a pre-emptive strike.</td><td>Sentry from O’aka at Mushroom Rock; Qactuars can also drop it in Thunder Plains.</td></tr>
    <tr><td>First Strike</td><td>Gives the wearer an opening turn, even during an ambush.</td><td>Sonic Steel for Tidus in Macalania.</td></tr>
    <tr><td>Sensor</td><td>Displays enemy HP and elemental weaknesses.</td><td>Rod of Wisdom for Yuna in Besaid Temple.</td></tr>
    <tr><td>SOS Nul-element</td><td>Protects against the corresponding element at critical HP.</td><td>NulBlaze Shield for Tidus in Kilika. Other variants appear in shops and on enemy equipment drops.</td></tr>
    </tbody></table></div><p>Break Damage Limit and Triple Overdrive are unnecessary for the weapon strategies described here.</p></section>'''
    page = re.sub(r'<section id="equipment">.*?</section>',lambda _: equipment_table,page,flags=re.S)
    darktouch = '''<div class="notice optional-note"><strong>Optional equipment</strong><p>Garuda can drop a Darktouch weapon for Tidus or Wakka. It can help apply Darkness, but there is no need to farm these encounters or reset for a particular drop.</p></div>'''
    page = page.replace('<h4>Besaid Docks</h4>',darktouch+'<h4>Besaid Docks</h4>')
    bosses = '''<h4>S.S. Liki · Boss Guides</h4>
    <div class="boss-guide"><h5>Sin’s Fin</h5><p><strong>HP</strong> 2,000</p>
    <ol><li>Defeat two of the three Sinscales. Leave one alive to avoid another wave.</li>
    <li>Use Wakka’s Attack and Lulu’s magic on the fin. Tidus cannot reach it with a normal attack.</li>
    <li>Switch in Yuna to heal anyone who needs it. If nobody needs healing, Kimahri can use Lancet to damage the fin and recover HP.</li>
    <li>Top up Tidus and Wakka before defeating the fin. They will fight underwater next.</li></ol></div>
    <div class="boss-guide"><h5>Sinspawn Echuilles</h5><p><strong>HP</strong> 2,000</p>
    <ol><li>Use Wakka’s Dark Attack on Echuilles to inflict Darkness.</li>
    <li>Ignore the Sinscales and focus normal attacks on Echuilles with Tidus and Wakka.</li>
    <li>Use Potions to keep both characters healthy. Heal when HP falls near 150, especially before Blender, which hits both characters even while Echuilles is blinded.</li>
    <li>Reapply Dark Attack when Darkness wears off and continue attacking until the fight ends.</li></ol></div>'''
    page = page.replace('<h4>Later Return · Jecht Sphere</h4>',bosses+'<h4>Later Return · Jecht Sphere</h4>')
    def checklist(items):
        labels = ''.join(f'<label><input type="checkbox" data-check="{key}"> {escape(label)}</label>' for key,label in items)
        return '<details class="zone-detail checklist"><summary>End-of-zone checklist</summary><div>'+labels+'</div></details>'
    opening_checks = checklist([
        ('z-potion','Potion ×2 from the woman in pink'),('z-ruins','All Submerged Ruins chests, Flint and Withered Bouquet'),
        ('z-primer','Al Bhed Primer Vol. I'),('z-ship-potion','Potion ×3 from the salvage ship crew')])
    besaid_checks = checklist([
        ('b-crest','Moon Crest and beach chest'),('b-aurochs','All four Aurochs gifts'),
        ('b-valley','All three underwater chests'),('b-village','Village chests and Al Bhed Primer Vol. II'),
        ('b-rod','Rod of Wisdom from the Destruction Sphere chest'),('b-docks','All five dock gifts'),
        ('b-ship','S.S. Liki Remedy, Potions and Al Bhed Primer Vol. III'),('b-oaka','O’aka donation')])
    page = page.replace('</section>\n<section id="zone-2">',opening_checks+'</section>\n<section id="zone-2">')
    page = re.sub(r'</section>(\s*<h3>Upcoming zones</h3>)',lambda m: besaid_checks+'</section>'+m.group(1),page)
    page = page.replace('<div class="marked-map">','<button class="marked-map map-open" type="button" aria-label="Enlarge item map">')
    page = re.sub(r'(<button class="marked-map map-open".*?</img>|<button class="marked-map map-open".*?)(</div>)',r'\1</button>',page,flags=re.S)
    # The opening map is also available in the viewer.
    page = page.replace('<img src="guide-images/submerged-ruins-map.png"', '<img src="guide-images/submerged-ruins-map.png"')
    page = re.sub(r'(<img src="guide-images/submerged-ruins-map.png"[^>]*>)',r'<button class="map-open plain-map" type="button" aria-label="Enlarge Submerged Ruins map">\1</button>',page)
    page = page.replace('Figure 1 · Besaid Beach · Map and marker positions', 'Figure 1 · Besaid Beach · Map and marker positions')
    page = page.replace('>Jegged</a>.</figcaption></figure><figure>', '>Jegged</a>.</figcaption><p class="map-key-note">NPC gifts · Speak to the Aurochs at the beach gathering after the scene. Their gifts are listed in the table below.</p></figure><figure>',1)
    css = '''
    .nav-group{border:0;background:transparent;box-shadow:none;padding:.2rem .45rem}
    .nav-group summary{color:var(--aqua);font-weight:600}
    .nav-group ul{padding-left:.7rem;list-style:none}
    .nav-status{font-size:.65rem;color:#a6b6ca;border:1px solid #40566e;border-radius:10px;padding:.05rem .35rem;white-space:nowrap}
    .nav-status.draft{color:#b4e9cd;border-color:#42755f}
    a[aria-current="location"]{background:#203e53;color:#fff}
    .map-open{cursor:zoom-in;border:0;padding:0;background:transparent;color:inherit}
    .map-open:focus-visible{outline:2px solid var(--gold);outline-offset:3px}
    .map-key-note{color:var(--muted);font-size:.9rem}
    .checklist>div{display:grid;gap:.4rem;margin-top:.8rem}
    .checklist label{display:flex;align-items:baseline;gap:.5rem;cursor:pointer}
    .checklist input{accent-color:#79bfa9}
    .checklist label:has(input:checked){color:var(--muted);text-decoration:line-through}
    .optional-note{border-left-color:#79bfa9}
    .notice strong{color:var(--gold)}
    .boss-guide{border:1px solid var(--line);border-radius:8px;background:#142739;padding:.8rem 1rem;margin:.75rem 0}
    .boss-guide h5{font:normal 1.2rem Georgia,serif;color:var(--gold);margin:.2rem 0}
    .boss-guide ol{padding-left:1.5rem}
    dialog.map-viewer{width:min(92vw,900px);max-height:90vh;overflow:auto;background:#102131;color:var(--ink);border:1px solid var(--line);border-radius:10px;padding:1rem}
    dialog.map-viewer::backdrop{background:#050c16cc}
    .map-viewer .close-map{display:block;margin-left:auto;background:#223348;color:white;border:1px solid var(--line);border-radius:6px;padding:.4rem .8rem;cursor:pointer}
    .map-viewer .marked-map{width:min(100%,550px)}
    .map-viewer .marked-map img,.map-viewer img{width:100%;height:auto;max-width:100%;display:block}
    @media(max-width:760px){.mobile-nav .nav-group{padding:.25rem 0}.mobile-nav ul{list-style:none}}
    '''
    page = page.replace('</style>',css+'</style>')
    viewer = '''<dialog class="map-viewer" aria-label="Enlarged map"><button type="button" class="close-map">Close map</button><div class="map-content"></div></dialog>
    <script>
    (() => {
      const viewer = document.querySelector('.map-viewer');
      document.querySelectorAll('.map-open').forEach(button => button.addEventListener('click', () => {
        const figure = button.closest('figure');
        const copy = figure.cloneNode(true);
        copy.querySelectorAll('.map-open').forEach(el => {
          const div = document.createElement('div');
          div.className = el.classList.contains('marked-map') ? 'marked-map' : '';
          while(el.firstChild) div.append(el.firstChild);
          el.replaceWith(div);
        });
        viewer.querySelector('.map-content').replaceChildren(copy);
        viewer.showModal();
      }));
      viewer.querySelector('.close-map').addEventListener('click', () => viewer.close());
      viewer.addEventListener('click', e => { if(e.target === viewer) viewer.close(); });
      document.querySelectorAll('[data-check]').forEach(input => {
        const key = 'ffx-check-' + input.dataset.check;
        try { input.checked = localStorage.getItem(key) === '1'; } catch (_) {}
        input.addEventListener('change', () => { try { localStorage.setItem(key,input.checked?'1':'0'); } catch (_) {} });
      });
      const links = [...document.querySelectorAll('nav a[href^="#"]')];
      const targets = [...new Set(links.map(a => a.getAttribute('href').slice(1)))]
        .map(id => document.getElementById(id)).filter(Boolean);
      let queued = false, previous = null;
      const update = () => {
        queued = false;
        let active = targets[0];
        targets.forEach(el => { if(el.getClientRects().length && el.getBoundingClientRect().top <= 120) active = el; });
        links.forEach(a => {
          if(active && a.getAttribute('href') === '#' + active.id) a.setAttribute('aria-current','location');
          else a.removeAttribute('aria-current');
        });
        if(active && active.id !== previous) {
          if(active.id.startsWith('zone-')) document.querySelectorAll('.nav-group').forEach(group => group.open = true);
          previous = active.id;
        }
      };
      window.addEventListener('scroll', () => { if(!queued) { queued = true; requestAnimationFrame(update); } }, {passive:true});
      window.addEventListener('hashchange', update);
      update();
    })();
    </script>'''
    page = page.replace('</body>',viewer+'</body>')
    # Keep the rest of the guide continuous while showing one walkthrough zone at a time.
    pending = ''.join(
        f'<section id="zone-{i}" class="walkthrough-page"><h3>{escape(z)}</h3><p class="muted">This zone is pending review.</p></section>'
        for i,z in enumerate(zones,1) if i > 2)
    page = re.sub(r'<h3>Upcoming zones</h3><ol>.*?</ol>',lambda _: pending,page,flags=re.S)
    page = re.sub(r'<section id="(zone-\d+)">',r'<section id="\1" class="walkthrough-page">',page)
    pagination = '''<nav class="walkthrough-pagination" aria-label="Walkthrough pages" hidden>
      <a class="page-prev" href="#zone-1">Previous</a><span class="page-count" aria-live="polite"></span>
      <a class="page-next" href="#zone-2">Next</a>
    </nav>'''
    page = page.replace('<section id="credits">', '<section id="credits">', 1)
    page = re.sub(r'(</section>)(\s*<section id="credits">)',lambda m: pagination+m.group(1)+m.group(2),page,count=1)
    pagination_css = '''
    [hidden]{display:none!important}
    .walkthrough-pagination{display:flex;align-items:center;justify-content:space-between;gap:1rem;margin:2rem 0 1rem;padding-top:1rem;border-top:1px solid var(--line)}
    .walkthrough-pagination a{display:inline-block;border:1px solid #52758a;border-radius:8px;padding:.55rem .9rem;text-decoration:none;background:#173248;color:var(--aqua)}
    .walkthrough-pagination a:hover{background:#24465d;color:white}
    .walkthrough-pagination a[aria-disabled="true"]{opacity:.45;pointer-events:none}
    .page-count{color:var(--muted);font-size:.85rem;text-align:center}
    @media(max-width:520px){.walkthrough-pagination a{padding:.45rem .55rem;font-size:.85rem}.page-count{font-size:.75rem}}
    '''
    page = page.replace('</style>',pagination_css+'</style>')
    pager = '''<script>
    (() => {
      const walkthrough = document.getElementById('walkthrough');
      const pages = [...walkthrough.querySelectorAll('.walkthrough-page')];
      const controls = walkthrough.querySelector('.walkthrough-pagination');
      const prev = controls.querySelector('.page-prev'), next = controls.querySelector('.page-next');
      const count = controls.querySelector('.page-count');
      let index = 0;
      const show = (n, scroll) => {
        index = Math.max(0, Math.min(pages.length - 1, n));
        pages.forEach((p,i) => { p.hidden = i !== index; });
        const title = i => pages[i].querySelector('h3').textContent;
        prev.href = '#' + pages[Math.max(0,index-1)].id;
        next.href = '#' + pages[Math.min(pages.length-1,index+1)].id;
        prev.textContent = index ? '← ' + title(index-1) : '← Previous';
        next.textContent = index < pages.length-1 ? title(index+1) + ' →' : 'Next →';
        prev.setAttribute('aria-disabled',String(index === 0));
        next.setAttribute('aria-disabled',String(index === pages.length-1));
        prev.tabIndex = index === 0 ? -1 : 0;
        next.tabIndex = index === pages.length-1 ? -1 : 0;
        count.textContent = 'Zone ' + (index+1) + ' of ' + pages.length;
        controls.hidden = false;
        if(scroll) walkthrough.scrollIntoView({block:'start',behavior:'instant'});
      };
      const fromHash = (scroll) => {
        const n = pages.findIndex(p => '#' + p.id === location.hash);
        if(n >= 0) show(n,scroll);
      };
      const go = (n) => {
        if(n < 0 || n >= pages.length) return;
        history.pushState(null,'','#' + pages[n].id);
        show(n,true);
        window.dispatchEvent(new Event('scroll'));
      };
      prev.addEventListener('click', e => {e.preventDefault();go(index-1);});
      next.addEventListener('click', e => {e.preventDefault();go(index+1);});
      document.addEventListener('click', e => {
        const link = e.target.closest('a[href^="#zone-"]');
        if(!link || controls.contains(link) || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
        const n = pages.findIndex(p => '#' + p.id === link.getAttribute('href'));
        if(n >= 0) { e.preventDefault(); go(n); }
      });
      window.addEventListener('hashchange', () => fromHash(true));
      window.addEventListener('popstate', () => fromHash(true));
      show(0,false);
      fromHash(false);
    })();
    </script>'''
    page = page.replace('</body>',pager+'</body>')
    page = page.replace('Version 0.5 · Working draft','Version 0.6 · Working draft')
    page = page.replace('<tbody><tr><td>0.5 · Draft','<tbody><tr><td>0.6 · Draft</td><td>Improved navigation, map viewing, checklists, equipment references and Besaid notes.</td></tr><tr><td>0.5 · Draft')
    page = page.replace('Version 0.6 · Working draft','Version 0.7 · Working draft')
    page = page.replace('<tbody><tr><td>0.6 · Draft','<tbody><tr><td>0.7 · Draft</td><td>Added zone-by-zone pagination to the Walkthrough.</td></tr><tr><td>0.6 · Draft')
    page = page.replace('Version 0.7 · Working draft','Version 0.8 · Working draft')
    page = page.replace('<tbody><tr><td>0.7 · Draft','<tbody><tr><td>0.8 · Draft</td><td>Added Sin’s Fin and Sinspawn Echuilles boss guides, including Kimahri’s Lancet option.</td></tr><tr><td>0.7 · Draft')
    return page
