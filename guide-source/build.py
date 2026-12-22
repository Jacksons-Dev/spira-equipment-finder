from pathlib import Path
from html import escape

zones = ['Zanarkand & Al Bhed Boat','Besaid','Kilika','Luca','Mi’ihen Highroad','Mushroom Rock Road','Djose Highroad','Moonflow','Guadosalam','Thunder Plains','Macalania Woods','Macalania Lake','Bikanel Island','Home','Bevelle','Via Purifico','Highbridge','Calm Lands','Cavern of the Stolen Fayth','Mount Gagazet','Zanarkand','Airship & Capturing','Sin','Further Capturing','Omnis','Omega Ruins & Inside Sin','Final Equipment Hunting','Braska’s Final Aeon']
zones[9:9] = ['Djose Highroad (Pt 2)', 'Moonflow (Pt 2)']
sections = [('foreword','Foreword'),('changelog','Version history'),('challenge','About this Challenge'),('characters','Characters'),('equipment','Weapons and Armours'),('walkthrough','Walkthrough'),('credits','Credits')]
def link(id, title): return f'<a href="#{id}">{escape(title)}</a>'
nav = ''.join(f'<li>{link(i,t)}</li>' for i,t in sections[:5]) + '<li>'+link('walkthrough','Walkthrough')+'<ul>'+''.join(f'<li>{link("zone-"+str(n),z)}</li>' for n,z in enumerate(zones,1))+'</ul></li><li>'+link('credits','Credits')+'</li>'
zone_list = ''.join(f'<li id="zone-{n}">{escape(z)} <span class="muted">— pending</span></li>' for n,z in enumerate(zones,1))
credits = [('Zzanmato','Original challenge guide and a major source of inspiration for this project.'),('Thundaka','His NSGNSNO guide inspired zzanmato.'),('Dark Locke and TrueDFX','Credited with the original NSGNSNCNO challenge concept. TrueDFX also attempted the challenge early on.'),('KADFC and Yunas Secret Child','Credited with adding the no-escape and no-encounters-equipment restrictions. Yunas Secret Child also contributed late-game capturing strategies.'),('Blitz_Ace470','Strategy advice and extensive information, including boss strategies.'),('Kazi1212','Contributed information and challenge discussions.'),('Split Infinity','Reference material for enemy encounters.'),('pbirdman','Reference material for Moonflow chests.'),('SoulSpark','Proofreading.'),('g3rr','Thunder Plains encounter information and strategies.'),('branimirb','Advice on obtaining the Sentry and the first Seymour battle.'),('Machines_of_Dogs','Information on purchasing Wakka’s First Goal.'),('Steaver370, GangstaL and Survivor276','Challenge discussions.'),('Square Enix','Creation of Final Fantasy X.')]
credit_html = ''.join(f'<li><strong>{escape(n)}</strong> — {escape(d)}</li>' for n,d in credits)
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Final Fantasy X | NSGNSNCNONENNENBB Challenge Guide</title><style>
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#101722;color:#e4eaf3;font:16px/1.65 system-ui,sans-serif}a{color:#89d4ef}a:hover{text-decoration:underline;color:white}header{padding:2.5rem max(5vw,1rem);background:#19283a;border-bottom:1px solid #35475d}h1{font-size:clamp(1.7rem,4vw,3rem);line-height:1.16;margin:.4rem 0}h2,h3{line-height:1.3;color:#fff}h2{border-bottom:1px solid #35475d;padding-bottom:.5rem}p{max-width:78ch}.eyebrow,.muted{color:#a6b6ca}.layout{display:grid;grid-template-columns:255px minmax(0,1fr);max-width:1500px;margin:auto}aside{padding:1.2rem;background:#151e2b;border-right:1px solid #35475d}aside nav{position:sticky;top:1rem;max-height:94vh;overflow:auto}aside ul{list-style:none;padding-left:0}aside ul ul{padding-left:1rem;font-size:.9rem}aside a{text-decoration:none;display:block;padding:.18rem 0}main{padding:1.3rem clamp(1rem,4vw,4rem) 5rem;min-width:0}section{scroll-margin-top:1rem;margin-bottom:2.6rem}details{border:1px solid #35475d;border-radius:8px;padding:.7rem 1rem;background:#192334}summary{cursor:pointer;font-weight:650}table{border-collapse:collapse;width:100%;font-size:.94rem}th,td{text-align:left;vertical-align:top;padding:.7rem;border-bottom:1px solid #35475d}th{color:#a8dced}li{margin:.25rem 0}.table-wrap{overflow:auto}.tag{display:inline-block;background:#263b50;border-radius:20px;padding:.15rem .7rem;font-size:.85rem}.mobile-nav{display:none}@media(max-width:760px){.layout{display:block}aside{display:none}.mobile-nav{display:block;margin:1rem}.mobile-nav ul{padding-left:1.2rem}main{padding:1rem}}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
</style></head><body><header><div class="eyebrow">Final Fantasy X · Equipment Finder</div><h1>NSGNSNCNONENNENBB Challenge Guide</h1><span class="tag">Version 0.1 · Working draft</span></header><details class="mobile-nav"><summary>Section navigation</summary><nav aria-label="Mobile sections"><ul>NAV</ul></nav></details><div class="layout"><aside><nav aria-label="Section navigation"><strong>Guide sections</strong><ul>NAV</ul></nav></aside><main>
<section id="foreword"><h2>Foreword</h2><p>This guide is being developed from my own experience playing the challenge. The aim is to make routes, equipment decisions and battle plans easy to follow, with each zone reviewed in turn.</p><p>First and foremost, thank you to Zzanmato. His original guide introduced me to the challenge and remains the foundation for this project. I have been unable to find a contact email for him, and I apologise for being unable to reach out directly.</p><p>Thanks also to the players whose contributions are credited in the original guide. Future revisions will document changes and acknowledge additional contributors.</p></section>
<section id="changelog"><h2>Version history</h2><table><thead><tr><th>Version</th><th>Changes</th></tr></thead><tbody><tr><td>0.1 · Draft</td><td>Created the guide structure, navigation, foreword, credits and introductory reference sections. Zone walkthroughs are pending.</td></tr></tbody></table></section>
<section id="contents"><h2>Contents</h2><details open><summary>Browse guide sections</summary><ul>NAV</ul></details></section>
<section id="challenge"><h2>About this Challenge</h2><p>This challenge assumes familiarity with Final Fantasy X. Expect spoilers throughout and plan around the conditional turn-based (CTB) order, equipment drops and limited resources.</p><div class="table-wrap"><table><thead><tr><th>Rule</th><th>Restriction</th></tr></thead><tbody>RULES</tbody></table></div></section>
<section id="characters"><h2>Characters</h2><p>Base values and approximate damage from the original guide are starting references. Damage varies with targets and equipment.</p><div class="table-wrap"><table><thead><tr><th>Character</th><th>HP / Agility</th><th>Role</th></tr></thead><tbody>CHARS</tbody></table></div></section>
<section id="equipment"><h2>Weapons and Armours</h2><p>Equipment abilities and their acquisition routes will be expanded as each zone is reviewed.</p><table><thead><tr><th>Ability</th><th>Use</th></tr></thead><tbody>EQUIP</tbody></table></section>
<section id="walkthrough"><h2>Walkthrough</h2><p>Zone entries are planned for later revisions. Routes and maps will be added as each section is reviewed.</p><ol>ZONES</ol></section>
<section id="credits"><h2>Credits</h2><p>Contributions below are attributed as described in the original guide.</p><ul>CREDITS</ul></section>
</main></div></body></html>'''
def rows(items): return ''.join('<tr>'+''.join(f'<td>{escape(str(v))}</td>' for v in row)+'</tr>' for row in items)
rules=[('NSG','No Sphere Grid — do not activate any nodes.'),('NS','No Summon — except the four forced summons.'),('NC','No Customise — celestial weapons may be fully upgraded.'),('NO','No Overdrives — except the two forced uses.'),('NE','No Escape — do not flee battles.'),('NNE','No use of the No Encounters equipment ability.'),('NBB','No Blitzball for rare items.')]
chars=[('Tidus','520 / 10','Stunning Steel and Sonic Steel support turn control.'),('Wakka','618 / 7','Accurate attacks and TKO are useful against evasive enemies.'),('Lulu','380 / 5','Elemental spells and later Deathstrike options help against suitable foes.'),('Yuna','475 / 10','Healing and Esuna are useful early on; also heals outside battle.'),('Kimahri','644 / 6','Physical damage, elemental protection and Lancet.'),('Auron','1030 / 5','Strong physical attacks and Power Break.'),('Rikku','360 / 16','High agility and item use make her central to many strategies.')]
equip=[('Initiative','Prevents enemy ambushes and improves the chance of a pre-emptive strike.'),('First Strike','Allows the wearer to act at the start of battle. Sonic Steel is a key early option.'),('Sensor','Displays enemy HP and elemental weaknesses.'),('SOS Nul-element','Provides elemental protection while the wearer is at critical HP.')]
import re
history = re.search(r'<section id="changelog">.*?</section>', page, re.S).group()
page = page.replace(history, '').replace('</main>', history+'</main>')
page = page.replace('</style>', """
/* Navigation and scrollbars */
*{scrollbar-width:thin;scrollbar-color:#405a73 #151e2b}
::-webkit-scrollbar{width:9px;height:9px}
::-webkit-scrollbar-track{background:#151e2b;border-radius:10px}
::-webkit-scrollbar-thumb{background:#405a73;border:2px solid #151e2b;border-radius:10px}
::-webkit-scrollbar-thumb:hover{background:#62839e}
aside{padding:1rem .8rem}
aside nav{padding-right:.35rem;scrollbar-gutter:stable}
.side-heading{display:flex;align-items:center;justify-content:space-between;gap:.4rem;padding:.25rem .35rem .7rem;border-bottom:1px solid #35475d}
.side-toggle{background:#223348;border:1px solid #40566e;color:#d6eaf7;border-radius:7px;cursor:pointer;display:grid;place-items:center;width:34px;height:34px;flex-shrink:0}
.side-toggle:hover,.side-toggle:focus-visible{background:#304861;outline-color:#89d4ef}
.side-toggle svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
aside a{border-radius:5px;padding:.25rem .45rem}
aside a:hover,aside a[aria-current="location"]{background:#26394d;text-decoration:none}
.layout{transition:grid-template-columns .18s ease}
body.sidebar-collapsed .layout{grid-template-columns:58px minmax(0,1fr)}
body.sidebar-collapsed aside{padding:.8rem .5rem}
body.sidebar-collapsed aside nav{padding:0;scrollbar-gutter:auto;overflow:hidden}
body.sidebar-collapsed .side-heading{padding:0;border:0;justify-content:center}
body.sidebar-collapsed .side-heading strong,body.sidebar-collapsed aside nav>ul{display:none}
body.sidebar-collapsed .side-toggle svg{transform:rotate(180deg)}
@media(max-width:760px){body.sidebar-collapsed .layout{display:block}}
@media(prefers-reduced-motion:reduce){.layout{transition:none}}
</style>""")
page = page.replace('<strong>Guide sections</strong><ul>NAV', '''<div class="side-heading"><strong>Guide sections</strong><button class="side-toggle" type="button" aria-label="Minimize sidebar" title="Minimize sidebar" aria-expanded="true"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16v14H4zM9 5v14m7-11-3 4 3 4"/></svg></button></div><ul>NAV''')
page = page.replace('</body>', '''<script>
(() => {
 const button = document.querySelector('.side-toggle');
 const apply = collapsed => {
   document.body.classList.toggle('sidebar-collapsed', collapsed);
   button.setAttribute('aria-expanded', String(!collapsed));
   button.setAttribute('aria-label', collapsed ? 'Expand sidebar' : 'Minimize sidebar');
   button.title = collapsed ? 'Expand sidebar' : 'Minimize sidebar';
 };
 try { apply(localStorage.getItem('ffx-guide-sidebar') === 'collapsed'); } catch (_) { apply(false); }
 button.addEventListener('click', () => {
   const collapsed = !document.body.classList.contains('sidebar-collapsed');
   apply(collapsed);
   try { localStorage.setItem('ffx-guide-sidebar', collapsed ? 'collapsed' : 'expanded'); } catch (_) {}
 });
})();
</script></body>''')
nav = nav.replace('<li>'+link('changelog','Version history')+'</li>', '') + '<li>'+link('changelog','Version history')+'</li>'
page = page.replace('</style>', """
/* Spiran blue, gold and water-inspired accents */
:root{color-scheme:dark;--ink:#eaf2fa;--muted:#acbed0;--gold:#e2c58b;--line:#35546b;--aqua:#8edcf1}
body{background:radial-gradient(ellipse at 88% 0%,#17384c 0%,transparent 35rem),#0c1725;color:var(--ink)}
header{position:relative;overflow:hidden;background:linear-gradient(115deg,#112538,#163c53 65%,#20546a);border-bottom:2px solid #b69b64;padding:2.7rem max(5vw,1rem)}
header::after{content:"";position:absolute;pointer-events:none;inset:0 0 0 54%;opacity:.24;background:repeating-radial-gradient(ellipse at 85% 110%,transparent 0 17px,#83c9dd 18px 19px,transparent 20px 33px);mask-image:linear-gradient(90deg,transparent,#000)}
header>*{position:relative;z-index:1}
h1,h2,h3{font-family:Georgia,'Times New Roman',serif;font-weight:normal;letter-spacing:.015em}
h1{color:#f5f1df;text-shadow:0 2px 10px #091421;margin:.4rem 0 .85rem}
.header-emblem{position:absolute;right:5%;top:50%;transform:translateY(-50%);width:clamp(85px,15vw,195px);opacity:.65;pointer-events:none}
header>.header-emblem{position:absolute;z-index:0}
header h1{max-width:75%}
@media(max-width:600px){header>.header-emblem{display:none}header h1{max-width:100%}}
h2{color:#f1dcad;border-bottom:1px solid var(--line);position:relative;padding-bottom:.65rem}
h2::after{content:"";position:absolute;bottom:-1px;left:0;width:4rem;height:2px;background:var(--gold)}
.eyebrow{color:#b9dfed;letter-spacing:.15em;text-transform:uppercase;font-size:.72rem;font-weight:650}
.tag{background:#153044;border:1px solid #52758a;color:#e3d3ac}
aside{background:linear-gradient(180deg,#12283a,#101e2d);border-color:var(--line)}
.side-heading{border-color:var(--line)}
.side-heading strong{color:var(--gold);font-family:Georgia,serif;font-size:1.08rem;font-weight:normal}
a{color:var(--aqua)}
aside a:hover,aside a[aria-current="location"]{background:#203e53;color:#fff}
.side-toggle,details{background:#172c3e;border-color:var(--line)}
details{box-shadow:inset 0 1px 0 #29485c}
summary{color:#dfd4b8}
th{color:#b6dfec;background:#172d40}
th,td{border-color:var(--line)}
tbody tr:nth-child(even){background:#122435}
::-webkit-scrollbar-track{background:#102131}
::-webkit-scrollbar-thumb{background:#41677e;border-color:#102131}
*{scrollbar-color:#41677e #102131}
:focus-visible{outline:2px solid var(--gold);outline-offset:3px}
</style>""")
page = page.replace('Final Fantasy X · Equipment Finder', 'Final Fantasy X · Challenge Guide')
page = page.replace('</span></header>', '''</span><svg class="header-emblem" viewBox="0 0 180 180" aria-hidden="true">
<g fill="none" stroke-linecap="round">
<circle cx="90" cy="90" r="70" stroke="#d9bd80" stroke-width="1.5"/>
<circle cx="90" cy="90" r="63" stroke="#81c9de" stroke-width="1"/>
<path d="M35 105 Q63 80 91 101 T146 95 M40 117 Q65 96 91 113 T140 109 M50 130 Q72 113 94 125 T130 124" stroke="#9adcee" stroke-width="3"/>
<path d="M60 86 Q65 49 93 47 Q116 47 125 67 Q106 57 94 70 Q83 83 92 96" stroke="#e3c88b" stroke-width="3"/>
<path d="M90 28v9 M90 143v9 M28 90h9 M143 90h9" stroke="#d9bd80" stroke-width="2"/>
</g></svg></header>''')
about = '''<section id="challenge"><h2>About this Challenge</h2>
<p>NSGNSNCNONENNENBB is a Final Fantasy X challenge run with restrictions on character growth, summons, customization, overdrives, escaping, encounter prevention and Blitzball rewards. This guide assumes you have completed the game before. Story and boss spoilers appear throughout.</p>
<h3>Challenge rules</h3><div class="table-wrap"><table><thead><tr><th>Rule</th><th>Restriction</th></tr></thead><tbody>RULES</tbody></table></div>
<h3>What to expect</h3><p>Study the conditional turn-based (CTB) bar before choosing actions. With no Sphere Grid growth, equipment abilities, item use and turn order become especially important. Some bosses may take repeated attempts to drop the equipment you want.</p>
<p>Stealing supplies from enemies can take considerable time. Plan ahead for consumable items and keep track of useful equipment as you travel. Zzanmato recommends capturing five of each fiend to improve the odds against Braska’s Final Aeon.</p></section>'''
character_rows=[
('Tidus','520 / 10','~130 / ~200','Stunning Steel adds Slowtouch and Sonic Steel provides First Strike. His agility helps with turn control in encounters where escaping is forbidden.'),
('Wakka','618 / 7','~110 / ~170','His accuracy makes him particularly useful against evasive fiends before Moonflow. TKO is a valuable weapon, and Dark Attack can help in selected battles.'),
('Lulu','380 / 5','~230 / ~350 (spells)','Her elemental spells are especially useful before Djose. Fatal Cait Sith offers Deathtouch after Guadosalam. Her evasion can also help her survive physical attacks.'),
('Yuna','475 / 10','—','Cure and Esuna are useful early on. Later she often heals outside battle. Her evasion is helpful, and a Phoenix Down can leave her at critical HP after revival.'),
('Kimahri','644 / 6','~180 / ~270','A strong physical attacker with relatively high HP. The Red Armlet from Kilika provides Fire, Lightning and Ice Ward. Lancet heals him and has a shorter recovery time than a normal attack.'),
('Auron','1030 / 5','~280 / ~420','His high HP lets him withstand attacks that may defeat others. He deals strong physical damage, and Power Break helps against many fiends.'),
('Rikku','360 / 16','—','Her high agility and ability to use items make her central to both boss fights and ordinary encounters. Stocking useful items is especially important once she joins.')]
character_html = '''<section id="characters"><h2>Characters</h2><p>These are the base values and approximate damage figures given in the original guide. Physical figures show a normal attack followed by an attack with the appropriate elemental strike. Actual damage depends on the target and equipment.</p><div class="table-wrap"><table><thead><tr><th>Character</th><th>HP / Agility</th><th>Approx. damage</th><th>Role and equipment</th></tr></thead><tbody>''' + rows(character_rows) + '</tbody></table></div></section>'
equipment_rows=[
('Initiative','Prevents enemy ambushes and increases the chance of a pre-emptive strike. This is particularly valuable from Thunder Plains onward. The Sentry is an earlier purchase option; Qactuars can drop Initiative weapons.'),
('First Strike','Lets the wearer act first at the start of battle, including during an ambush. Tidus’s Sonic Steel is available in Macalania. Auron’s Masamune also has First Strike later in the game. Check the CTB bar for the next turn.'),
('Sensor','Displays enemy HP and elemental weaknesses. It can help you choose an attack or element when an unfamiliar encounter appears. The Rod of Wisdom is an early source.'),
('SOS Nul-element','Protects against the corresponding element while the wearer is at critical HP. These armour abilities are useful in random encounters. Some shops sell them, and Machina can drop them.')]
equipment_html = '''<section id="equipment"><h2>Weapons and Armours</h2><p>Equipment abilities are a major source of flexibility when customization is restricted. Check shops and enemy drops for useful abilities as you progress. The original guide highlights the following options.</p><div class="table-wrap"><table><thead><tr><th>Ability</th><th>Use and acquisition</th></tr></thead><tbody>''' + rows(equipment_rows) + '''</tbody></table></div><p>Break Damage Limit and Triple Overdrive are not required for the weapon strategies described here. The zone walkthroughs will record specific equipment pickups and purchases as they are reviewed.</p></section>'''
for section_id, replacement in [('challenge',about),('characters',character_html),('equipment',equipment_html)]:
    page = re.sub(r'<section id="'+section_id+r'">.*?</section>', lambda _: replacement, page, flags=re.S)
page = page.replace('Version 0.1 · Working draft','Version 0.2 · Working draft').replace('<tbody><tr><td>0.1 · Draft','<tbody><tr><td>0.2 · Draft</td><td>Expanded the challenge rules, character roles and equipment ability notes using the original guide.</td></tr><tr><td>0.1 · Draft')
for key,value in [('NAV',nav),('RULES',rows(rules)),('CHARS',rows(chars)),('EQUIP',rows(equip)),('ZONES',zone_list),('CREDITS',credit_html)]: page=page.replace(key,value)
page = page.replace('Zzanmato recommends capturing five of each fiend to improve the odds against Braska’s Final Aeon.', 'During this run, we will capture at least five of every fiend in the game to give us the best chance against Braska’s Final Aeon (BFA).')
page = page.replace('His original guide introduced me to the challenge and remains the foundation for this project.', 'His challenge guide introduced me to the challenge and helped shape this project.')
page = page.replace('Base values and approximate damage from the original guide are starting references.', 'Base values and approximate damage are starting references.')
page = page.replace('The original guide highlights the following options.', 'The following abilities are particularly useful.')
page = page.replace('Contributions below are attributed as described in the original guide.', 'The following contributors helped develop the strategies and information that inspired this project.')
page = page.replace('players whose contributions are credited in the original guide', 'players whose contributions helped shape the challenge')
page = page.replace('the base values and approximate damage figures given in the original guide', 'the base values and approximate damage figures used as starting references')
page = page.replace('Version 0.2 · Working draft','Version 0.3 · Working draft').replace('using the original guide.', 'with additional detail.').replace('<tbody><tr><td>0.2 · Draft','<tbody><tr><td>0.3 · Draft</td><td>Clarified the capture goal and refined the introductory wording.</td></tr><tr><td>0.2 · Draft')
opening = '''<section id="walkthrough"><h2>Walkthrough</h2>
<section id="zone-1"><h3>Zanarkand &amp; the Al Bhed Boat</h3>
<p>Explore the road to the stadium before moving on. After the opening scenes, search the Submerged Ruins for every chest and the materials needed to light the fire. Collect the salvage ship gifts before diving into the water again.</p>
<details class="zone-detail"><summary>Images · Zanarkand and Submerged Ruins</summary>
<figure><img src="guide-images/lady-in-pink.webp" alt="The woman in pink on the road to the Zanarkand stadium"><figcaption>Figure 1 · Zanarkand — Speak to the woman in pink twice and offer her spare tickets. Image via <a href="https://vorxu.com/final-fantasy-x/walkthrough/zanarkand">Vorxu</a>.</figcaption></figure>
<figure><img src="guide-images/submerged-ruins-map.png" alt="Submerged Ruins map with Potion, 200 Gil, Hi-Potion, X-Potion and Ether chest markers"><figcaption>Figure 2 · Submerged Ruins — Chest locations. The 200 Gil chest is on the eastern side of the first flooded area.</figcaption></figure>
</details>
<h4>Items to pick up</h4><div class="table-wrap"><table><thead><tr><th>Area</th><th>Item</th><th>Location</th></tr></thead><tbody>
<tr><td>Zanarkand</td><td>Potion ×2</td><td>Speak to the woman in pink on the road to the stadium twice and offer her spare tickets. Collect before entering the stadium.</td></tr>
<tr><td>Zanarkand</td><td>Longsword</td><td>Auron gives this to Tidus during the opening battle.</td></tr>
<tr><td>Submerged Ruins</td><td>Potion ×2</td><td>Just south of the Al Bhed Compilation Sphere on the western side of the first flooded area.</td></tr>
<tr><td>Submerged Ruins</td><td>200 Gil</td><td>On the eastern side of the first flooded area, near the Al Bhed sign.</td></tr>
<tr><td>Underwater Hall</td><td>Hi-Potion</td><td>Take the left branch of the walkway past the Save Sphere.</td></tr>
<tr><td>Main Hall</td><td>Flint · Key item</td><td>Examine the damaged desk in the small room beside the Save Sphere.</td></tr>
<tr><td>Main Hall</td><td>X-Potion</td><td>Check beside the locked eastern door, on the hall side.</td></tr>
<tr><td>Stairwell</td><td>Ether</td><td>Look for the hidden chest near the entrance at the foot of the stairs.</td></tr>
<tr><td>Stairwell</td><td>Withered Bouquet · Key item</td><td>Examine the dried flowers at the top of the stairs.</td></tr>
<tr><td>Upper walkway</td><td>Hi-Potion</td><td>Follow the balcony to its end.</td></tr>
<tr><td>Al Bhed Salvage Ship</td><td>Al Bhed Primer Vol. I</td><td>Pick up the book in the northeastern corner of the deck.</td></tr>
<tr><td>Al Bhed Salvage Ship</td><td>Potion ×3</td><td>Speak to the Al Bhed man on the left side of the deck.</td></tr>
</tbody></table></div>
<p class="notice"><strong>Before lighting the fire</strong> — Open every chest in the ruins and collect the Flint and Withered Bouquet. Once you leave with the Al Bhed, the opening area is no longer available.</p>
<p>The Al Bhed Compilation Sphere is also on the western platform. It can import Primer progress from another save. Auron’s forced Overdrive is an exception to the challenge rules.</p>
<details class="zone-detail"><summary>Optional · Farm 99 Grenades</summary>
<p>Once ???? joins the party, you can farm Grenades from Piranhas near the salvage ship using Steal. Climb back aboard to heal and save whenever you need to. Continue the salvage operation when you are ready.</p>
<p>I usually collect 99. You can sell them for early Gil or keep them for Rikku to use while farming other items. Keeping a supply can make those fights safer and save you buying expensive Grenades later. Dealer’s choice.</p>
</details>
</section>
<h3>Upcoming zones</h3><ol>UPCOMING</ol></section>'''
page = re.sub(r'<section id="walkthrough">.*?</section>', lambda _: opening, page, flags=re.S)
page = page.replace('UPCOMING', ''.join(f'<li id="zone-{n}">{escape(z)} <span class="muted">— pending</span></li>' for n,z in enumerate(zones,1) if n > 1))
page = page.replace('</style>', '''.zone-detail{margin:1rem 0}.zone-detail figure{margin:1rem 0 1.5rem}.zone-detail img{display:block;max-width:100%;height:auto;border-radius:6px;border:1px solid var(--line)}figcaption{color:var(--muted);font-size:.9rem;margin-top:.5rem}.notice{border-left:3px solid var(--gold);background:#172c3e;padding:.8rem 1rem}h4{color:var(--gold);font-size:1.1rem;margin:1.4rem 0 .5rem}</style>''')
page = page.replace('Version 0.3 · Working draft','Version 0.4 · Working draft').replace('<tbody><tr><td>0.3 · Draft','<tbody><tr><td>0.4 · Draft</td><td>Added the opening zone, pickup locations, labeled images and optional Grenade farming note.</td></tr><tr><td>0.3 · Draft')
def marked_map(filename, title, markers, source):
    dots = ''.join(f'<span class="map-dot" style="left:{x}%;top:{y}%">{i}</span>' for i,(x,y,label) in enumerate(markers,1))
    legend = ''.join(f'<li>{escape(label)}</li>' for x,y,label in markers)
    return f'<figure><div class="marked-map"><img src="guide-images/{filename}" alt="{escape(title)} item map">{dots}</div><ol class="map-key">{legend}</ol><figcaption>{escape(title)} · Map and marker positions via <a href="{source}">Jegged</a>.</figcaption></figure>'
island_source = 'https://jegged.com/Games/Final-Fantasy-X/Walkthrough/04-Besaid-Island.html'
village_source = 'https://jegged.com/Games/Final-Fantasy-X/Walkthrough/05-Besaid-Village.html'
maps = marked_map('besaid-beach.webp','Figure 1 · Besaid Beach',[(63,40,'Moon Crest'),(17,56,'Antidote ×2')],island_source)
maps += marked_map('besaid-valley.webp','Figure 2 · Besaid Valley',[(37,82,'Phoenix Down'),(52,87,'Hi-Potion'),(88,80,'Antidote ×2')],island_source)
maps += marked_map('besaid-village.webp','Figure 3 · Besaid Village',[(37,72,'Phoenix Down'),(4,67,'Potion ×2'),(2,73,'Hi-Potion'),(16,71,'400 Gil')],village_source)
besaid = '''<section id="zone-2"><h3>Besaid</h3>
<p>Collect the beach gifts and underwater chests before entering the village. Take the hidden western path in the village, and complete the Destruction Sphere puzzle in the temple.</p>
<details class="zone-detail"><summary>Images · Besaid item maps</summary>MAPS</details>
<h4>Besaid Beach</h4><div class="table-wrap"><table><thead><tr><th>Item</th><th>Location</th></tr></thead><tbody>
<tr><td>Moon Crest</td><td>Swim east into the secluded alcove and open the chest.</td></tr>
<tr><td>Antidote ×2</td><td>Open the chest on the western beach near the boats and nets.</td></tr></tbody></table></div>
<p>After the Aurochs scene, speak to each player below until you receive the item.</p>
<table><thead><tr><th>Player</th><th>Gift</th></tr></thead><tbody>
<tr><td>Keepa</td><td>200 Gil</td></tr><tr><td>Botta</td><td>Potion ×2</td></tr><tr><td>Jassu</td><td>Potion ×3</td></tr><tr><td>Datto</td><td>Hi-Potion</td></tr></tbody></table>
<h4>Besaid Valley</h4><p>After Wakka pushes Tidus into the water, dive for all three chests before climbing out.</p>
<table><thead><tr><th>Item</th><th>Location</th></tr></thead><tbody>
<tr><td>Phoenix Down</td><td>Swim south and dive near the western wall.</td></tr>
<tr><td>Hi-Potion</td><td>Continue southeast toward the bend.</td></tr>
<tr><td>Antidote ×2</td><td>Follow the waterway as it turns north.</td></tr></tbody></table>
<h4>Besaid Village</h4><table><thead><tr><th>Item</th><th>Location</th></tr></thead><tbody>
<tr><td>Phoenix Down</td><td>Chest to the left of the village entrance.</td></tr>
<tr><td>Potion ×2</td><td>Hidden western path behind the huts.</td></tr>
<tr><td>Hi-Potion</td><td>Chest at the end of the same path.</td></tr>
<tr><td>400 Gil</td><td>Another chest on the hidden western path.</td></tr>
<tr><td>Al Bhed Primer Vol. II</td><td>On the floor near the desk inside the Crusaders’ Lodge.</td></tr></tbody></table>
<h4>Besaid Temple · Cloister of Trials</h4>
<ol><li>Examine the glowing glyph at the end of the entrance hall, then touch the glyph on the right to reveal the stairs.</li>
<li>Collect the Glyph Sphere on the stairs and insert it into the door at the bottom.</li>
<li>Remove the Glyph Sphere from the door and place it in the first recess on the left of the next hallway. This reveals the Destruction Sphere.</li>
<li>Continue to the pedestal. Touch the symbols opposite it and collect the Besaid Sphere from the room that opens.</li>
<li>Place the Besaid Sphere on the pedestal. Before completing the trial, return for the Destruction Sphere.</li>
<li>Place the Destruction Sphere in the recess where you found the Besaid Sphere.</li>
<li>Open the chest in the newly revealed passage for the <strong>Rod of Wisdom</strong> for Yuna. It has Magic +5%, Magic +3% and Sensor.</li>
<li>Return to the pedestal and push it into position to finish the trial.</li></ol>
<h4>Leaving the Village</h4><p>After resting, Wakka gives Tidus <strong>Brotherhood</strong> during the departure scenes. Save before continuing along the path.</p>
<h4>Garuda · Forced Encounters</h4><p>For the first Garuda, the game requires a summon. Use normal attacks with Valefor. For the second Garuda, follow the forced tutorial and finish with normal attacks.</p>
<h4>Besaid Docks</h4><p>Before boarding, speak to each person until you receive their gift.</p>
<table><thead><tr><th>Person</th><th>Gift</th></tr></thead><tbody>
<tr><td>Man in green</td><td>Ether</td></tr><tr><td>Woman in maroon</td><td>Phoenix Down ×3</td></tr>
<tr><td>Priest</td><td>Seeker’s Ring for Yuna · HP +10%</td></tr><tr><td>Shirtless man</td><td>400 Gil</td></tr>
<tr><td>Boy on the wooden plank</td><td>Remedy</td></tr></tbody></table>
<h4>S.S. Liki</h4><table><thead><tr><th>Item</th><th>Location</th></tr></thead><tbody>
<tr><td>Remedy</td><td>Chest in the cabin opposite O’aka.</td></tr>
<tr><td>Potion</td><td>Kick the suitcase in the same cabin until your inventory reaches 20 Potions.</td></tr>
<tr><td>Al Bhed Primer Vol. III</td><td>On the floor in the lower power room.</td></tr></tbody></table>
<h4>O’aka XXIII</h4><p>Speak to O’aka below deck to donate. If you farmed and sold Grenades in Besaid, donate <strong>1,001 Gil</strong>. If you did not farm them or kept them, donate <strong>101 Gil</strong>. Donations accumulate across encounters.</p>
<h4>Later Return · Jecht Sphere</h4><p>After obtaining the first Jecht Sphere in Macalania Woods, the Besaid sphere becomes available to the right of the temple entrance. In versions with Dark Aeons, consider backtracking during the early window before Dark Valefor blocks the village.</p>
</section>'''.replace('MAPS',maps)
page = page.replace('<li id="zone-2">Besaid <span class="muted">— pending</span></li>', '')
page = page.replace('<h3>Upcoming zones</h3>', besaid+'<h3>Upcoming zones</h3>')
page = page.replace('</style>', '.marked-map{position:relative;display:inline-block;max-width:100%}.marked-map img{width:auto;max-width:100%;border:0}.map-dot{position:absolute;transform:translate(-50%,-50%);background:#12283a;color:#ffe0a0;border:2px solid #ffe0a0;border-radius:50%;width:24px;height:24px;text-align:center;line-height:20px;font-weight:700;box-shadow:0 1px 4px #111}.map-key{margin:.4rem 0}</style>')
page = page.replace('Version 0.4 · Working draft','Version 0.5 · Working draft').replace('<tbody><tr><td>0.4 · Draft','<tbody><tr><td>0.5 · Draft</td><td>Added Besaid pickups, item maps, written Cloister steps, Garuda notes and the O’aka donation rule.</td></tr><tr><td>0.4 · Draft')
from enhancements import enhance
page = enhance(page, nav, zones, equipment_rows)
from kilika import add_kilika
page = add_kilika(page)
from refinements import refine_opening_and_besaid
page = refine_opening_and_besaid(page)
from luca import add_luca
page = add_luca(page)
from miihen import add_miihen
page = add_miihen(page)



from mushroom_rock import add_mushroom_rock
page = add_mushroom_rock(page)
from djose import add_djose
page = add_djose(page)
from moonflow import add_moonflow
page = add_moonflow(page)
from guadosalam import add_guadosalam
page = add_guadosalam(page)
from location_gallery import add_location_galleries
page = add_location_galleries(page)
from djose_return import add_djose_return
page = add_djose_return(page)


page = __import__('re').sub(r'<script>\s*\(\(\) => \{\s*const walkthrough = document.getElementById\(\'walkthrough\'\);.*?</script>', '', page, flags=__import__('re').S)
page = page.replace('<body>', '<body class="guide-site">', 1)
page = page.replace('</head>', '<link rel="stylesheet" href="../spira-theme.css"></head>', 1)
destination = Path(__file__).resolve().parent.parent / 'challenge-guide'
destination.mkdir(exist_ok=True)
page = page.replace('<header>', '<header><a class="site-return" href="../">← Spira Challenge · Equipment and tools</a>', 1)
page = page.replace('</style>', '.site-return{display:inline-block;position:relative;z-index:1;margin-bottom:1rem;text-decoration:none;font-size:.95rem}.site-return:focus-visible{outline:2px solid currentColor;outline-offset:4px}</style>', 1)
from opening_layout import improve_opening
page = improve_opening(page)
from intro_layout import improve_intro
page = improve_intro(page)
from besaid_layout import improve_besaid
page = improve_besaid(page)
from liki_layout import improve_liki
page = improve_liki(page)
from kilika_layout import improve_kilika
page = improve_kilika(page)
from luca_layout import improve_luca
page = improve_luca(page)
from miihen_layout import improve_miihen
page = improve_miihen(page)
from temple_layout import fold_temple_solutions
page = fold_temple_solutions(page)
for zone, label in [('liki', 'S.S. Liki'), ('3', 'Kilika'), ('winno', 'S.S. Winno'), ('4', 'Luca'), ('5', 'Mi’ihen Highroad')]:
    import re
    page = re.sub(r'(<a href="#zone-' + zone + r'">' + re.escape(label) + r') <span class="nav-status[^"]*">(?:Draft|Pending)</span>(</a>)', r'\1\2', page)
page = __import__('re').sub(r'[ \t]+(?=\r?$)', '', page, flags=__import__('re').M)
(destination / 'index.html').write_text(page, encoding='utf-8')
