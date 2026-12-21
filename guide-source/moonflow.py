import re
from html import escape


def add_moonflow(page):
    source = 'https://jegged.com/Games/Final-Fantasy-X/Walkthrough/14-Moonflow.html'
    def table(headers, rows):
        return '<div class="table-wrap"><table><thead><tr>'+''.join(f'<th>{h}</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{v}</td>' for v in row)+'</tr>' for row in rows)+'</tbody></table></div>'
    def gear(rows):
        return '<h5>Suggested equipment</h5>'+table(['Character','Weapon','Armour'],rows)
    maps = '<details class="zone-detail"><summary>Images · Moonflow item maps</summary>'
    for file,title,markers in [
        ('south-bank-road','South Bank Road',[(31,89,'Level 1 Key Sphere ×3'),(36,58,'X-Potion'),(82,47,'Level 1 Key Sphere ×3'),(89,19,'Belgemine'),(77,14,'Magic Def Sphere')]),
        ('south-bank','South Bank',[]),
        ('south-wharf','South Wharf',[(58,27,'Phoenix Down ×2')]),
        ('north-bank','North Bank',[(10,88,'Rikku joins'),(24,59,'Antidote ×4 · After tutorial')]),
        ('north-bank-road','North Bank Road',[(19,32,'Mega-Potion')]),
    ]:
        dots = ''.join(f'<span class="map-dot" style="left:{x}%;top:{y}%">{i}</span>' for i,(x,y,_) in enumerate(markers,1))
        legend = ''.join(f'<li>{escape(label)}</li>' for _,_,label in markers)
        maps += (f'<figure><button class="marked-map map-open" type="button" aria-label="Enlarge {title} map"><img src="guide-images/moonflow-{file}.webp" alt="{title} map">{dots}</button>'
                 +(f'<ol class="map-key">{legend}</ol>' if legend else '')
                 +f'<figcaption>{title} · Map via <a href="{source}">Jegged</a>.</figcaption></figure>')
    maps += '<p>The 5,000 Gil chest is in the waiting area. The Primer is on the raised platform near O’aka. Other pickups and the tutorial chest are described below.</p></details>'
    initial = gear([
        ('Tidus','Stunning Steel','Nulblaze Shield'),('Yuna','Rod of Wisdom','Soft Ring'),
        ('Wakka','T.K.O.','Lucid Armguard against Confusion; NulFrost Armguard against Ice'),
        ('Lulu','Any available, preferably Magic +%','Tough Bangle'),
        ('Kimahri','Hunter’s Spear','Red Armlet'),('Auron','Sentry','Serene Bracer or Defence / Magic Defence modifiers'),
    ])
    shops = table(['Equipment','Character','Seller','Auto-abilities','Gil'],[
        ('<strong>Danger Armguard</strong>','Wakka','Woman in yellow','SOS NulBlaze, SOS NulShock','1,968'),
        ('<strong>Snakehead</strong>','Kimahri','O’aka','Magic +5%, Poisontouch','3,075'),
        ('<strong>Noxious Cait Sith</strong>','Lulu','Woman in white','Magic +5%, Poisontouch','5,688'),
        ('<strong>White Bracer</strong>','Auron','Large man','Magic Defence +5%, Ice Ward','6,150'),
        ('<strong>Blue Bracer</strong>','Auron','Woman in yellow','Defence +5%, Water Ward','3,843'),
        ('<strong>Serum Bracer</strong>','Auron','O’aka','Poison Ward, SOS NulShock','1,425'),
        ('<strong>Blurry Moon</strong>','Auron','Man beneath the tent','Piercing, Darktouch','6,150'),
    ])
    underwater = gear([('Tidus','Stunning Steel','Nulblaze Shield or HP / Defence modifiers'),
                       ('Wakka','Thunderscout','Danger Armguard or HP / Magic Defence modifiers')])
    after = gear([
        ('Tidus','Stunning Steel or relevant elemental weapon','Nulblaze Shield'),
        ('Yuna','Rod of Wisdom','Soft Ring or Red Ring'),
        ('Wakka','T.K.O.','Danger Armguard; Lucid Armguard against Confusion'),
        ('Lulu','Noxious Cait Sith','Tough Bangle'),
        ('Kimahri','Snakehead','Red Armlet'),
        ('Auron','Sentry or Blurry Moon as needed','Serene Bracer or relevant elemental ward'),
        ('Rikku','Any available','HP, Defence or relevant elemental ward'),
    ])
    south_pre = table(['Formation','Approach'],[
        ('Ochu + Garm','Kill Garm with Wakka and Tidus. Try T.K.O. on Ochu and heal after Poison Claw.'),
        ('Ochu + 2 Bite Bugs','Use Lulu’s Blizzard on the bugs, then target Ochu with T.K.O.'),
        ('Bunyip + Garm + Snow Flan','Auron and Kimahri handle Bunyip. Wakka handles Garm. Lulu uses Fire on Snow Flan.'),
        ('Bunyip + Garm + Bite Bug','Blizzard on Bite Bug, piercing attacks on Bunyip, then Wakka on Garm.'),
        ('2 Gandarewas + Funguar','Remove Gandarewas with Wakka and Water. Leave Funguar until last.'),
        ('Ochu alone','Try T.K.O. and heal after Poison Claw.'),
    ])
    north_post = table(['Formation','Approach'],[
        ('Ochu + Garm','Kill Garm first. Try T.K.O. on Ochu and heal after Poison Claw.'),
        ('Chest + 2 Bite Bugs','Control the bugs with Blizzard or T.K.O. Use Rikku’s Steal on the chest before finishing the encounter.'),
        ('Chest + Bunyip + Garm','Control Garm, then use piercing attacks on Bunyip. Steal from the chest while it is safe.'),
        ('Chest + 2 Bite Bugs + Bunyip','Prioritise the bugs. Use a piercing attack on Bunyip. Steal from the chest before the last fiend falls.'),
        ('Bunyip + Garm + Snow Flan','Auron handles Bunyip, Wakka handles Garm and Lulu uses Fire on Snow Flan.'),
    ])
    checks = [
        ('mf-gil','5,000 Gil collected'),('mf-danger','Danger Armguard (mandatory)'),
        ('mf-snake','Snakehead (mandatory)'),('mf-noxious','Noxious Cait Sith (mandatory)'),
        ('mf-white','White Bracer (mandatory)'),('mf-blue','Blue Bracer (mandatory)'),
        ('mf-serum','Serum Bracer (mandatory)'),('mf-blurry','Blurry Moon (mandatory)'),
        ('mf-double','Double-Edge (optional)'),('mf-pd','Phoenix Down ×2'),
        ('mf-primer','Al Bhed Primer Vol. XII (mandatory)'),('mf-ether','Ether'),
        ('mf-antidote','Antidote ×4'),('mf-mega','Mega-Potion'),
        ('mf-save','Save before leaving for Guadosalam'),
    ]
    checklist = '<details class="zone-detail checklist"><summary>End-of-zone checklist</summary><div>'+''.join(f'<label><input type="checkbox" data-check="{k}"> {v}</label>' for k,v in checks)+'</div></details>'
    section = '''<section id="zone-8" class="walkthrough-page"><h3>Moonflow</h3>
    <h4>South Bank Road</h4>
    <p class="notice party-banner"><strong>Starting party</strong> · Yuna · Tidus · Auron</p>
    <p>Keep Sentry equipped on Auron to prevent ambushes. Restore the starting party after each encounter.</p>
    GEAR
    <details class="zone-detail"><summary>Pre-Rikku · South Bank Road encounters</summary>
    <p>Restore Yuna, Tidus and Auron after each encounter.</p>
    SOUTH_PRE
    <p class="notice"><strong>Ochu warning.</strong> Ochu is weak to Fire. Heal after Poison Claw. Below half HP, Ochu Dance can inflict additional statuses including Confusion. Use Lucid Armguard on Wakka while using T.K.O. if needed.</p>
    </details>
    MAPS
    <h5>Pickups</h5>
    <p>Follow the side path to the right shortly after Shelinda for three Level 1 Key Spheres. After the scene with Biran and Yenke, open the nearby chest for an X-Potion. A second right-hand branch holds three more Level 1 Key Spheres. The left branch beyond Belgemine contains a Magic Def Sphere.</p>
    <p>Speak to Shelinda if desired.</p>
    <h5>Belgemine</h5>
    <p>The optional duel awards Summoner’s Soul, plus two Dragon Scales for winning or six Smoke Bombs for losing. Our challenge prohibits summoning. Decline the duel and obtain Summoner’s Soul at Remiem Temple if needed.</p>
    <h4>South Wharf · Collect the Gil first</h4>
    <p>Open the chest near O’aka for Phoenix Down ×2. Collect <strong>5,000 Gil</strong> behind Lulu beneath the waiting-area tent. Sell the Halberd if you have no use for its Magic +20%.</p>
    <h5>Important purchases</h5>
    <p class="notice"><strong>Skip Fatal Cait Sith here.</strong> It costs 14,892 Gil at Moonflow and 12,825 Gil at Guadosalam. Wait to save 2,067 Gil.</p>
    SHOPS
    <p class="notice"><strong>Total required · 28,299 Gil.</strong> O’aka charges normal prices here regardless of earlier donations. Other merchants charge markups.</p>
    <ul>
    <li><strong>Danger Armguard</strong> — SOS Fire and Lightning protection for Wakka.</li>
    <li><strong>Snakehead</strong> — Poisontouch for Kimahri in Bikanel.</li>
    <li><strong>Noxious Cait Sith</strong> — Poisontouch for Lulu against the first Zu in Bikanel.</li>
    <li><strong>White Bracer</strong> — Ice Ward for Auron against Natus.</li>
    <li><strong>Blue Bracer</strong> — Water Ward for Auron against Natus.</li>
    <li><strong>Serum Bracer</strong> — Poison Ward and SOS NulShock for Thunder Plains and Evrae.</li>
    <li><strong>Blurry Moon</strong> — Darktouch for Auron to control dangerous physical attackers.</li>
    </ul>
    <p>Speak to the Chocobo Knights, leave the South Wharf screen and return to make the woman in white available. Buy Noxious Cait Sith from her.</p>
    <p><strong>Optional · Double-Edge (2,175 Gil).</strong> Firestrike and Icestrike can help Tidus against Sand Wolves. Prioritise the required purchases. Farm South Bank Road if short of Gil.</p>
    <h4>Extractor · Preparation</h4>
    <p class="notice party-banner"><strong>Underwater party</strong> · Tidus · Wakka</p>
    WATER
    <p>Equip Stunning Steel to Tidus and Thunderscout to Wakka. Save before boarding the Shoopuf.</p>
    <div class="boss-guide"><h5>Extractor · 4,000 HP</h5>
    <p><strong>Weakness · Lightning</strong></p>
    <ul><li>Aqua Shooter deals Water damage to one character.</li><li>Readying Depth Charges signals that Extractor has risen.</li><li>Depth Charges damages both characters and can inflict Darkness.</li></ul>
    <ol><li>Attack with Stunning Steel until Slow lands. Watch the turn order.</li>
    <li>When Extractor rises, deal at least 500 damage before its next turn to force it down and cancel Depth Charges.</li>
    <li>Once Slow is confirmed, switch Tidus to Lightningsteel for extra Lightning damage. Keep Thunderscout equipped on Wakka and reach the 500-damage threshold. Repeat until defeated.</li></ol>
    <p>The first cycle has two Aqua Shooters. Later cycles may have only one. After the first Aqua Shooter, a well-timed equipment change or heal can help arrange four attacks during the raised phase. Check the CTB before committing.</p>
    <p><strong>Optional equipment drop.</strong> Extractor always drops equipment. Armour may have SOS elemental protection. The guide assumes no useful drop; refighting is optional.</p>
    <p class="map-key-note"><a href="https://grayfox96.github.io/FFX-Info/monsters/extractor">Extractor mechanics and drops</a></p></div>
    <h4>North Bank · Rikku joins</h4>
    <p>Collect <strong>Al Bhed Primer Vol. XII (mandatory)</strong> on the raised platform near the Shoopuf and O’aka. Open the Ether chest in the western section. Continue until Rikku joins.</p>
    <h5>Forced tutorial</h5>
    <p>The game requires a Mix tutorial. Steal the two Bomb Cores from the chest, then mix <strong>two Power Spheres</strong> to preserve the Bomb Cores. This forced Mix is a challenge exception.</p>
    AFTER
    <p>Rikku has low HP. Keep her protected and heal promptly while stealing.</p>
    <h4>North Bank Road</h4>
    <p>After the tutorial, open the chest on the right for Antidote ×4. The chest near the Guadosalam entrance contains a Mega-Potion.</p>
    <details class="zone-detail"><summary>North Bank Road · Random encounters</summary>
    <p>Rikku is now available. Keep her healed and only use Steal when other threats are controlled.</p>
    NORTH_POST
    <p>Battle chests can be opened with Steal. Leave them intact until Rikku can act. Restore your starting party after each encounter.</p>
    </details>
    <p>Continue to Guadosalam first. Save before leaving. Farming targets will be covered on the return visits.</p>
    <p class="map-key-note">References · <a href="https://gamefaqs.gamespot.com/pc/190170-final-fantasy-x-x-2-hd-remaster/faqs/79145/moonflow">Completionist walkthrough</a> · <a href="https://gamefaqs.gamespot.com/pc/190170-final-fantasy-x-x-2-hd-remaster/faqs/79145/shops">Shop inventory</a></p>
    CHECKLIST</section>'''
    replacements = dict(GEAR=initial,MAPS=maps,SHOPS=shops,WATER=underwater,AFTER=after,
                        SOUTH_PRE=south_pre,NORTH_POST=north_post,CHECKLIST=checklist)
    section = re.sub(r'\b('+'|'.join(replacements)+r')\b',lambda m:replacements[m.group(1)],section)
    page = re.sub(r'<section id="zone-8" class="walkthrough-page">.*?</section>',lambda _:section,page,count=1,flags=re.S)
    page = page.replace('Moonflow <span class="nav-status ">Pending</span>','Moonflow <span class="nav-status draft">Draft</span>')
    page = page.replace('Version 0.19 · Working draft','Version 0.23 · Working draft')
    page = page.replace('<tbody><tr><td>0.19 · Draft','<tbody><tr><td>0.23 · Draft</td><td>Moved South Bank encounters to the opening and kept North Bank encounters after Rikku joins.</td></tr><tr><td>0.22 · Draft</td><td>Separated encounters by bank and moved farming to future return visits.</td></tr><tr><td>0.21 · Draft</td><td>Updated Moonflow shopping, Extractor weapon timing and the route to Guadosalam.</td></tr><tr><td>0.20 · Draft</td><td>Added Moonflow, Extractor, equipment purchases, maps and stealing targets.</td></tr><tr><td>0.19 · Draft')
    return page
