import re
from html import escape


def add_djose(page):
    source = 'https://jegged.com/Games/Final-Fantasy-X/Walkthrough/13-Djose-Highroad-and-Temple.html'

    def table(headers, rows):
        return '<div class="table-wrap"><table><thead><tr>'+''.join(f'<th>{h}</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{v}</td>' for v in row)+'</tr>' for row in rows)+'</tbody></table></div>'

    def party():
        return '<p class="notice party-banner"><strong>Starting party</strong> · Yuna · Tidus · Auron</p>'

    def maps():
        result = '<details class="zone-detail"><summary>Images · Djose item maps</summary>'
        for file, title, markers in [
            ('highroad','Djose Highroad',[(9,56,'Phoenix Down ×2'),(22,51,'Al Bhed Primer Vol. XI'),(21,37,'Bright Bangle')]),
            ('temple','Djose Temple courtyard',[(90,10,'Ability Sphere ×4'),(6,58,'4,000 Gil')]),
            ('pilgrimage-road','Djose Pilgrimage Road',[]),
        ]:
            dots = ''.join(f'<span class="map-dot" style="left:{x}%;top:{y}%">{i}</span>' for i,(x,y,_) in enumerate(markers,1))
            legend = ''.join(f'<li>{escape(label)}</li>' for _,_,label in markers)
            result += (f'<figure><button class="marked-map map-open" type="button" aria-label="Enlarge {title} map">'
                       f'<img src="guide-images/djose-{file}.webp" alt="{title} map">{dots}</button>'
                       +(f'<ol class="map-key">{legend}</ol>' if legend else '')
                       +f'<figcaption>{title} · Map via <a href="{source}">Jegged</a>. NPC gifts are described in the route below.</figcaption></figure>')
        return result+'</details>'

    gear = table(['Character','Weapon','Armour'],[
        ('Tidus','Stunning Steel','Nulblaze Shield'),
        ('Yuna','Rod of Wisdom','Soft Ring once collected'),
        ('Wakka','T.K.O.','Lucid Armguard against Confusion; NulFrost Armguard against Ice'),
        ('Lulu','Any available, preferably Magic +%','Tough Bangle'),
        ('Kimahri','Hunter’s Spear','Red Armlet'),
        ('Auron','Sentry','Serene Bracer or Defence / Magic Defence modifiers'),
    ])
    pickups = table(['Item','Location'],[
        ('<strong>Soft Ring (mandatory)</strong>','Talk to the Crusader in a maroon shirt and tan trousers until you receive it. Equip on Yuna immediately.'),
        ('Variable Steel','Talk to the man in blue until he gives it to you. Strength +3% for Tidus.'),
        ('Hi-Potion','Talk to the priest until you receive it.'),
        ('Ether','Talk to the man in green and tan until you receive it.'),
        ('Phoenix Down ×2','Chest in a small alcove near the beginning of the road.'),
        ('<strong>Al Bhed Primer Vol. XI (mandatory)</strong>','On the ground behind a pillar on the southeastern side of the road.'),
        ('Bright Bangle','Chest in a small recess along the northern cliff. Dark Ward for Lulu.'),
        ('Mega-Potion','Talk to the soldier in green trousers farther along the road.'),
    ])
    fiends = table(['Fiend','HP','Agility','Weakness','Approach'],[
        ('Bite Bug','200','15','Ice','Lulu’s Blizzard kills it. Wakka’s T.K.O. can petrify it.'),
        ('Basilisk','2,025','9','—','Immune to Petrification. Use Poison, Slow, Dark Attack and Power Break as needed.'),
        ('Garm','240','16','Fire, Lightning','Try T.K.O. or Wakka’s Thunderscout.'),
        ('Bunyip','400','6','Water, Ice','Try T.K.O. or use Auron and Kimahri’s piercing attacks.'),
        ('Snow Flan','600','7','Fire','Two Fires from Lulu or a successful Petrify from Wakka.'),
        ('Simurgh','200','17','Fire','Lulu’s Fire or Wakka’s accurate attack.'),
        ('Funguar','540','4','Fire','Leave it until last to avoid triggering Pollen while other enemies remain.'),
        ('Lamashtu','275','6','Fire','Auron or Kimahri can kill it quickly. Watch for its party-wide Ice attack.'),
        ('Raptor','200','14','Ice','Tidus with Ice Brand if needed, or use Wakka to finish it.'),
        ('Gandarewa','148','9','Water','Wakka attacks, then Lulu’s Water if needed.'),
    ])
    south = table(['Formation','Approach'],[
        ('2 Bite Bugs + Basilisk','Switch in Lulu for Blizzard on one bug. Try T.K.O. on the other. Slow and Poison the Basilisk. Cure Petrification immediately.'),
        ('2 Basilisks','Keep Stoneproof Yuna available. Poison and Slow both. Use Rulebreaker for Poisontouch if needed. Defend and heal while Poison works.'),
        ('2 Bite Bugs + Funguar','Kill the bugs first with Blizzard and Wakka. Leave Funguar until last.'),
        ('Lamashtu + Raptor + Funguar','Remove Raptor and Lamashtu first. Use Auron on Lamashtu, then handle Funguar with Fire or Tidus.'),
    ])
    north = table(['Formation','Approach'],[
        ('Garm + Bunyip + Simurgh','Fire on Simurgh, T.K.O. on Bunyip, then deal with Garm.'),
        ('Basilisk + 2 Funguars','<strong>High danger.</strong> Blind, Slow and Poison the Basilisk. Leave both Funguars untouched until it dies. Heal with Yuna.'),
        ('Garm + Bunyip + Snow Flan','Try T.K.O. on Bunyip and Garm. Wakka’s SOS NulFrost helps against Snow Flan at critical HP.'),
        ('2 Bite Bugs + Simurgh','Lulu uses Blizzard on the bugs and Fire on Simurgh. Wakka can finish survivors.'),
        ('2 Gandarewas + Snow Flan','Prioritise Gandarewas with Wakka and Water. Finish Snow Flan with Fire or T.K.O.'),
        ('2 Gandarewas + Funguar','Remove Gandarewas with Wakka and Water. Leave Funguar until last.'),
        ('2 Basilisks','Repeat the southern Highroad strategy.'),
    ])
    outbound = table(['Formation','Approach'],[
        ('Ochu + Garm','Kill Garm with Wakka and Tidus. Try T.K.O. on Ochu. Heal after Poison Claw.'),
        ('Ochu + 2 Bite Bugs','Blizzard on the bugs, then use Wakka against Ochu.'),
        ('Bunyip + Garm + Bite Bug','Blizzard on Bite Bug, Auron and Kimahri on Bunyip, then Wakka on Garm.'),
        ('2 Gandarewas + Funguar','Remove Gandarewas with Wakka and Water. Leave Funguar until last.'),
        ('Ochu alone','Try T.K.O. and heal after Poison Claw.'),
    ])
    checks = [
        ('soft-ring','Soft Ring for Yuna (mandatory)'),('variable-steel','Variable Steel'),
        ('dj-hi','Hi-Potion ×3'),('dj-ether','Ether ×2'),('dj-pd','Phoenix Down ×2'),
        ('dj-primer','Al Bhed Primer Vol. XI (mandatory)'),('bright-bangle','Bright Bangle'),
        ('dj-mega','Mega-Potion'),('dj-gil','4,000 Gil (mandatory pickup)'),
        ('dj-remedy','Remedy'),('dj-megaphoenix','Mega Phoenix'),
        ('dj-destruction','Complete the Destruction Sphere trial (mandatory)'),
        ('switch-hitter','Switch Hitter'),('halberd','Halberd'),('dj-potions','Potion ×10'),
        ('dj-stock','Restock Softs and Phoenix Downs'),('dj-stone','Additional Stonetouch weapon (optional)'),
    ]
    checklist = '<details class="zone-detail checklist"><summary>End-of-zone checklist</summary><div>'+''.join(f'<label><input type="checkbox" data-check="{k}"> {v}</label>' for k,v in checks)+'</div></details>'
    section = '''<section id="zone-7" class="walkthrough-page"><h3>Djose Highroad &amp; Djose Temple</h3>
    <h4>Djose Highroad</h4>
    PARTY
    <p class="notice"><strong>Restore the starting party after every encounter.</strong> Equip Auron’s Sentry to prevent ambushes.</p>
    GEAR
    <p class="notice"><strong>Wakka · Confusion protection.</strong> While using T.K.O., equip Lucid Armguard whenever enemies can inflict Confusion. A confused Wakka can petrify allies. Use NulFrost Armguard when Ice protection is more useful.</p>
    <p>Keep any useful Sleepstrike weapon available if you obtained one from Gui.</p>
    MAPS
    <h5>Mandatory armour · Soft Ring</h5>
    <p>Talk to the Crusader in maroon and tan until you receive the Soft Ring. Equip it on Yuna immediately. Stoneproof protects her from Petrification so she can use Esuna on allies. Keep it for Braska’s Final Aeon.</p>
    PICKUPS
    <p>Variable Steel and Bright Bangle can be sold if you have no use for them.</p>
    <details class="zone-detail"><summary>Fiend information</summary>FIENDS</details>
    <p class="notice"><strong>Petrification warning.</strong> Use Esuna or Soft immediately unless you can safely finish the battle. Petrified characters can be shattered. All three active characters petrified means Game Over.</p>
    <p>Kimahri can learn Stone Breath with Lancet on a Basilisk. This is optional for the challenge.</p>
    <p><strong>Optional equipment · Stonetouch.</strong> Basilisks can drop Stonetouch weapons. Wakka already has T.K.O.; farm another only if you want additional flexibility.</p>
    <details class="zone-detail"><summary>Random encounters · Southern Highroad</summary> SOUTH </details>
    <details class="zone-detail"><summary>Random encounters · Northern Highroad</summary> NORTH
    <p>Against Basilisk and two Funguars, leave the Funguars untouched while the Basilisk lives. Tidus’s Nulblaze Shield helps against Fire at critical HP. Keep Yuna available to heal.</p></details>
    <h4>Djose Temple</h4>
    <p>At the fork, take the temple road. Speak to the Chocobo Knights and continue to the courtyard. Save before entering.</p>
    <h5>Courtyard pickups</h5>
    <p>Open the chest on the far left near the Chocobo Knights for <strong>4,000 Gil</strong>. Behind the building on the right is a chest with four Ability Spheres.</p>
    <p>Stock up on Phoenix Downs, Potions and Softs as needed. Reserve Gil for the equipment purchases at the Moonflow.</p>
    <h5>Great Hall</h5>
    <p>After meeting Isaaru, check the dark area beside the left-hand room near the stairs for an Ether. Open the chest inside that room for a Remedy. The right-hand room contains the <strong>Mega Phoenix</strong>. Save it for emergencies.</p>
    <h4>Cloister of Trials · Written solution</h4>
    <p class="notice"><strong>Complete the Destruction Sphere portion before leaving.</strong> Its chest contains a Magic Sphere and counts toward unlocking Anima.</p>
    <ol>
    <li>Place the two Djose Spheres beside the entrance into the door recesses.</li>
    <li>In the main chamber, move the two spheres from the far wall into the two recesses on the right-hand wall.</li>
    <li>Push the pedestal right beneath the glowing structure to charge its sphere.</li>
    <li>Remove the charged sphere and place it in the recess to the right of the main door.</li>
    <li>Move the two spheres from the right-hand wall into the sides of the pedestal.</li>
    <li>Push the pedestal through the doorway and use it to cross the electrified gap.</li>
    <li>Push the pedestal into the wall on the far side.</li>
    <li>Jump back and step on the glowing reset tile to the left of the floor glyph.</li>
    <li>Remove both spheres from the pedestal and return them to the entrance recesses.</li>
    <li>Move the charged sphere from beside the main door into the remaining recess on the left.</li>
    <li>Ride the completed floor glyph upstairs. Push all five pedestals into the surrounding walls.</li>
    <li><strong>Before leaving, ride the lift back down.</strong> Examine the faintly glowing glyph on the wall to the left of the lift.</li>
    <li>Collect the Destruction Sphere from the revealed compartment.</li>
    <li>Ride upstairs and insert it into the newly available pedestal.</li>
    <li>Open the chest behind the revealed wall for the Magic Sphere, then leave through the upstairs doorway.</li></ol>
    <p class="map-key-note"><a href="https://guides.flactem.com/final-fantasy-x/walkthrough/djose-temple/">Written puzzle reference</a></p>
    <h4>Leaving Djose Temple</h4>
    <p>When prompted, name the new Aeon, normally Ixion. Once Tidus wakes outside, return to the temple and speak to the woman looking after Yuna to reunite the party.</p>
    <p>Enter the shop building and open the chest behind the counter for <strong>Switch Hitter</strong>, with Strength +3% and Strength +5% for Wakka. Keep T.K.O. equipped while Petrification is useful.</p>
    <h5>Pilgrimage Road gifts</h5>
    GIFT
    <p>The Halberd can be sold for Gil if you have no use for its Magic modifier.</p>
    <h4>Return toward the Moonflow</h4>
    <p>Switch Yuna from Soft Ring to Red Ring when leaving for the Moonflow. Keep Soft Ring available for future Petrification threats.</p>
    <p><strong>Ochu · 7,200 HP · Agility 6.</strong> Fire is effective. Try T.K.O. and heal after Poison Claw. Ochu can drop Poisontouch weapons; keep a useful drop if it occurs.</p>
    <details class="zone-detail"><summary>Random encounters · Moonflow approach</summary> OUTBOUND </details>
    <p>Continue to the Moonflow.</p>
    <p class="map-key-note">References · <a href="https://gamefaqs.gamespot.com/pc/190170-final-fantasy-x-x-2-hd-remaster/faqs/79145/djose">Completionist walkthrough</a> · <a href="https://grayfox96.github.io/FFX-Info/monsters/basilisk">Basilisk data</a> · <a href="https://github.com/Grayfox96/FFX-RNG-tracker/blob/main/ffx_rng_tracker/data/data_files/formations.json">Formation data</a></p>
    CHECKLIST</section>'''
    gifts = table(['Item','Location'],[
        ('Halberd','Talk to the man in purple until you receive it. Magic +20% for Kimahri.'),
        ('Hi-Potion ×2','Talk to the wandering priest until you receive them.'),
        ('Potion ×10','Talk to the man in blue until you receive them.'),
    ])
    replacements = dict(PARTY=party(), GEAR=gear, MAPS=maps(), PICKUPS=pickups, FIENDS=fiends,
                        SOUTH=south, NORTH=north, GIFT=gifts, OUTBOUND=outbound, CHECKLIST=checklist)
    section = re.sub(r'\b('+'|'.join(replacements)+r')\b',lambda m:replacements[m.group(1)],section)
    page = re.sub(r'<section id="zone-7" class="walkthrough-page">.*?</section>',lambda _:section,page,count=1,flags=re.S)
    page = page.replace('Djose Highroad <span class="nav-status ">Pending</span>','Djose Highroad <span class="nav-status draft">Draft</span>')
    page = page.replace('Version 0.18 · Working draft','Version 0.19 · Working draft')
    page = page.replace('<tbody><tr><td>0.18 · Draft','<tbody><tr><td>0.19 · Draft</td><td>Added Djose Highroad and Temple, written trial solution, maps and Wakka’s Confusion protection.</td></tr><tr><td>0.18 · Draft')
    return page
