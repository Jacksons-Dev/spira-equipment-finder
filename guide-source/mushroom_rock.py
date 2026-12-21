import re
from html import escape

def add_mushroom_rock(page):
    source = 'https://jegged.com/Games/Final-Fantasy-X/Walkthrough/12-Mushroom-Rock.html'
    def party(names):
        return f'<p class="notice party-banner"><strong>Starting party</strong> · {names}</p>'
    def equipment(rows):
        return '<h5>Suggested equipment</h5><div class="table-wrap"><table><thead><tr><th>Character</th><th>Weapon</th><th>Armour</th></tr></thead><tbody>' + ''.join(f'<tr><td>{n}</td><td>{w}</td><td>{a}</td></tr>' for n,w,a in rows) + '</tbody></table></div>'
    def table(headers, rows):
        return '<div class="table-wrap"><table><thead><tr>'+''.join(f'<th>{h}</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{v}</td>' for v in row)+'</tr>' for row in rows)+'</tbody></table></div>'
    def map_figure(file,title,markers):
        dots = ''.join(f'<span class="map-dot" style="left:{x}%;top:{y}%">{i}</span>' for i,(x,y,_) in enumerate(markers,1))
        legend = ''.join(f'<li>{escape(label)}</li>' for _,_,label in markers)
        return (f'<figure><button class="marked-map map-open" type="button" aria-label="Enlarge {title} map"><img src="guide-images/mushroom-rock-{file}.webp" alt="{title} map">{dots}</button>'
                + (f'<ol class="map-key">{legend}</ol>' if legend else '')
                + f'<figcaption>{title} · Map via <a href="{source}">Jegged</a>. NPC gifts are described in the route below.</figcaption></figure>')
    maps = '<details class="zone-detail"><summary>Images · Mushroom Rock item maps</summary>'
    maps += map_figure('road','Mushroom Rock Road',[])
    maps += map_figure('valley','Mushroom Rock Valley',[(70,57,'1,000 Gil'),(10,52,'Remedy'),(25,18,'Hi-Potion')])
    maps += map_figure('precipice','Mushroom Rock Precipice',[(17,55,'Serene Armlet'),(17,27,'Al Bhed Primer Vol. X')])
    maps += map_figure('ridge','Mushroom Rock Ridge',[(80,52,'Mega-Potion'),(78,35,'Serene Bracer')])
    maps += map_figure('aftermath','Mushroom Rock Aftermath',[(8,47,'Hi-Potion')]) + '</details>'
    normal = equipment([
        ('Tidus','Ice Brand','Nulblaze Shield'),
        ('Yuna','Rod of Wisdom','Seeker’s Ring'),
        ('Wakka','Rulebreaker; Thunderscout for Floating Eyes','NulFrost Armguard once purchased'),
        ('Lulu','Any available, preferably Magic +%','Tough Bangle once collected'),
        ('Kimahri','Hunter’s Spear','Red Armlet'),
        ('Auron','Katana; retain if using Thunder Blade','Defence +% or Magic Defence +%')])
    boss = equipment([
        ('Tidus','Ice Brand or strongest physical weapon','Nulblaze Shield or HP +%'),
        ('Yuna','Rod of Wisdom','Seeker’s Ring or Red Ring'),
        ('Wakka','T.K.O.','Lucid Armguard'),
        ('Lulu','Any available, preferably Magic +%','Tough Bangle'),
        ('Kimahri','Hunter’s Spear','Red Armlet'),
        ('Auron','Katana or stronger Bomb weapon','Serene Bracer')])
    entrance_fiends = table(['Fiend','HP','Weakness','Approach'],[
        ('Thunder Flan','450','Water','Lulu uses Water twice.'),
        ('Vouivre','255','Ice','Auron’s basic attack. Fire Breath is dangerous.'),
        ('Ipiria','180','Ice','Ice Brand can kill in one hit. Tidus may miss.'),
        ('Bomb','850','Ice','Use Blizzard; Lancet can finish a damaged Bomb.'),
        ('Dual Horn','1,875','None','Use Dark Attack and Poison.'),
        ('Floating Eye','140','Thunder','Wakka with Thunderscout.')])
    entrance_form = table(['Formation','Approach'],[
        ('2 Bombs + Thunder Flan','Prioritise the Flan. Lulu uses Water, then Tidus or Kimahri finishes it.'),
        ('Thunder Flan + Floating Eye + Vouivre','Wakka with Thunderscout handles the Eye, Lulu uses Water and Auron kills Vouivre.'),
        ('2 Dual Horns + Vouivre','Blind both horns with Wakka. Auron kills Vouivre. Poison the horns and defend.'),
        ('Vouivre + Thunder Flan + Ipiria','Ice Brand on Ipiria, Water on the Flan and Auron on Vouivre.'),
        ('Vouivre + Ipiria + Floating Eye','Tidus attacks Ipiria, Wakka handles the Eye and Auron kills Vouivre.'),
        ('Dual Horn + Thunder Flan','Blind the horn if needed, then use Water on the Flan. Poison the horn.'),
        ('2 Bombs + Dual Horn','Blind the horn and deal with the Bombs first.')])
    valley_fiends = table(['Fiend','HP','Agility','Approach'],[
        ('Funguar','540','4','Weak to Fire. Pollen can counter attacks and inflict Sleep on the party. Leave it until last.'),
        ('Gandarewa','148','9','Weak to Water. Wakka attacks, then Lulu uses Water if needed.'),
        ('Garuda','4,000','14','Use Dark Attack, Power Break, Poison and Slow. Poison deals 1,000 damage per tick.'),
        ('Lamashtu','275','6','Weak to Fire. Auron can often kill it in one hit. Keep a follow-up ready for its Ice attack.'),
        ('Raptor','200','14','Weak to Ice. Tidus’s Ice Brand can kill in one hit if it connects.'),
        ('Red Element','450','6','Weak to Ice. Blizzard, a basic attack and Lancet can finish it.')])
    valley_form = table(['Formation','Approach'],[
        ('Garuda','Dark Attack, Power Break, Poison and Slow as needed.'),
        ('Lamashtu + Red Element + Gandarewa','Kill Lamashtu first. Wakka and Lulu handle Gandarewa; use Blizzard on Red Element.'),
        ('Raptor + Red Element + Gandarewa','Prioritise Raptor and Gandarewa. Use Ice Brand and Wakka’s accuracy.'),
        ('Raptor + Red Element + Funguar','Kill Raptor, then Red Element. Leave Funguar until last.'),
        ('Lamashtu + Red Element + Raptor','Remove Raptor and Lamashtu before finishing Red Element.'),
        ('Funguar + Red Element + Gandarewa','Kill Gandarewa and Red Element first. Avoid triggering Pollen.'),
        ('Raptor + 2 Funguars','Kill Raptor first. Finish the Funguars with strong Fire attacks and heal as needed.'),
        ('Garuda + 2 Funguars','<strong>High danger.</strong> Blind Garuda immediately. Apply Power Break and Poison. Heal and defend while Poison works. Leave both Funguars untouched until Garuda dies.')])
    pickups = table(['Item','Location'],[
        ('<strong>Tough Bangle (recommended)</strong>','Backtrack to the Crusader in a maroon-and-yellow shirt and black helmet. HP +20% for Lulu.'),
        ('Remedy','Blue-clad Crusader across the road.'),
        ('Ether','Moving Crusader wearing green trousers.'),
        ('Phoenix Down ×2','Moving Crusader in a green shirt and tan trousers.'),
        ('Hi-Potion','Female Crusader near the entrance.'),
        ('Hi-Potion','Stationary guard before the lift.')])
    valley_items = table(['Item','Location'],[
        ('1,000 Gil','Chest off the main path near Lucil.'),
        ('Potion ×10','Talk to the Crusader beside the 1,000 Gil chest.'),
        ('Remedy','Chest along the winding path.'),
        ('Hi-Potion','Chest behind the rock arch.')])
    precipice = table(['Item','Location'],[
        ('X-Potion','Talk to the soldier just after leaving the lift.'),
        ('Serene Armlet','Take the left branch and smaller lift. Dark Ward and Berserk Ward for Kimahri.'),
        ('400 Gil','Talk to the wandering soldier before the next main lift.'),
        ('<strong>Al Bhed Primer Vol. X (mandatory)</strong>','Follow the narrow southern branch before taking the main lift.'),
        ('Mega-Potion','Talk to the yellow-clad guard near the large lift.')])
    shopping = table(['Equipment','Character','Ability','Price'],[
        ('<strong>T.K.O.</strong>','Wakka','Stonetouch','6,060'),
        ('<strong>Red Ring</strong>','Yuna','Fire Ward, SOS NulTide','7,380'),
        ('<strong>Lucid Armguard</strong>','Wakka','Confuse Ward, Magic Defence +3%','2,250'),
        ('<strong>Sentry</strong>','Auron','Piercing, Initiative','10,890')])
    checks = [
        ('mr-bangle','Tough Bangle (recommended)'),('mr-remedy','Remedy ×2'),
        ('mr-ether','Ether'),('mr-pd','Phoenix Down ×2'),('mr-hi','Hi-Potion ×4'),
        ('mr-gil','1,000 Gil and 400 Gil'),('mr-potion','Potion ×10'),('mr-x','X-Potion'),
        ('mr-armlet','Serene Armlet'),('mr-primer','Al Bhed Primer Vol. X (mandatory)'),
        ('mr-mega','Mega-Potion ×2'),('mr-bracer','Serene Bracer (mandatory)'),
        ('mr-nulfrost','NulFrost Armguard (mandatory)'),('mr-tko','T.K.O. (mandatory)'),
        ('mr-red','Red Ring (mandatory)'),('mr-lucid','Lucid Armguard (mandatory)'),
        ('mr-sentry','Sentry (mandatory)'),('mr-soft','At least 10 Softs (mandatory supplies)'),
        ('mr-dark','Darktouch for Kimahri or Tidus (recommended if missing)'),
        ('mr-alert','Alert Armlet (optional)'),('mr-sleep','Sleepstrike (optional drop)')]
    checklist = '<details class="zone-detail checklist"><summary>End-of-zone checklist</summary><div>'+''.join(f'<label><input type="checkbox" data-check="{k}"> {v}</label>' for k,v in checks)+'</div></details>'
    section = '''<section id="zone-6" class="walkthrough-page"><h3>Mushroom Rock Road &amp; Operation Mi’ihen</h3>
    <p>Continue through the road, the operation and the aftermath. This page ends when control returns on Djose Highroad.</p>
    MAPS
    <h4>Entering Mushroom Rock Road</h4>
    PARTY
    <p class="notice"><strong>Restore this party after each encounter.</strong> Enter at full HP.</p>
    STANDARD
    <h5>Crusader gifts</h5><p>Backtrack from the starting position. Talk until you receive each item.</p>
    PICKUPS
    <p>Equip Lulu’s Tough Bangle when available. Follow the left path when Clasko blocks the road ahead.</p>
    <h5>Entrance fiends</h5>ENTRANCE_FIENDS
    <p class="notice"><strong>Petrification warning.</strong> Use Soft or Esuna immediately unless you can safely finish the battle. Petrified characters can be shattered.</p>
    <details class="zone-detail"><summary>Random encounters · Entrance formations</summary>ENTRANCE_FORM</details>
    <h4>O’aka’s shop</h4>
    <p class="notice"><strong>Mandatory · NulFrost Armguard</strong> — Buy it for Wakka and equip it immediately. HP +5% and SOS NulFrost cost 1,170 Gil with a 1,001-Gil donation.</p>
    <p>Sell expendable equipment. Keep Auron’s Katana if using Thunder Blade. Save at the Valley sphere before continuing.</p>
    <h4>Mushroom Rock Valley</h4>
    PARTY
    STANDARD
    <p>Prioritise Fire Ward or Sleep Ward when available. Use HP, Defence or Magic Defence modifiers as fallbacks.</p>
    <details class="zone-detail"><summary>Fiend information · Valley and Precipice</summary>VALLEY_FIENDS</details>
    <details class="zone-detail"><summary>Random encounters · Valley and Precipice formations</summary>
    <p>Restore Tidus, Yuna and Auron after each battle.</p>VALLEY_FORM</details>
    <p class="notice"><strong>Recommended farm · Darktouch</strong> — Garuda can drop Darktouch weapons. Aim for Kimahri or Tidus if missing one. Equipment drops have a 50% chance; the ability and recipient are random. Blind, Power Break, Poison and Slow help control the fight.</p>
    <p>Funguar can also drop Sleeptouch weapons. Keep a useful one if it drops naturally.</p>
    VALLEY_ITEMS
    <p>Talk to Shelinda for a free HP and MP restore. Continue to the lift.</p>
    <h4>Mushroom Rock Precipice</h4>
    PARTY
    PRECI PICE
    <p>Talk to the nearby soldiers until you receive their gifts. Take the smaller left-hand lift for the Serene Armlet, then return to the main path. Collect the Primer before using the main lift.</p>
    <p>Save before the large lift. Speaking to Gatta twice and encouraging him to join the front lines changes which of Gatta or Luzzu dies. The choice does not affect the equipment plan.</p>
    <h4>Mushroom Rock Plateau</h4><p>Follow the path through the scenes. There are no pickups or random encounters here.</p>
    <h4>Mushroom Rock Ridge · Operation Mi’ihen</h4>
    <p>Find O’aka near the Save Sphere. Our prices assume 1,001 Gil donated earlier.</p>
    <h5>Mandatory purchases</h5>SHOPPING
    <p class="notice"><strong>26,580 Gil</strong> for the four items. Equip T.K.O. and Lucid Armguard on Wakka and Sentry on Auron. Keep Red Ring for Yuna’s upcoming Fire protection. Sentry’s Initiative prevents ambushes while Auron is in the starting party.</p>
    <p>Buy at least 10 Softs at 60 Gil each and replenish Phoenix Downs at 120 Gil each. The four items plus 10 Softs cost <strong>27,180 Gil</strong>, excluding other supplies. Alert Armlet is optional at 300 Gil.</p>
    <p>Sell unused equipment and unneeded Power, Mana, Speed and Ability Spheres. Farm encounters on the road if you need more Gil.</p>
    <h5>Ridge pickups</h5>
    <p>Open the chest near Lulu and Yuna for a Mega-Potion. Open the chest behind the spear rack near Yuna for <strong>Serene Bracer (mandatory)</strong>, with HP +5% and Berserk Ward for Auron.</p>
    <h4>Sinspawn Gui · Preparation</h4>
    BOSS_PARTY
    <p>Heal and save. Equip HP-boosting armour where available. Gui has no elemental weakness. Speak to the guard in the southeastern corner of the command centre when ready. The two fights occur consecutively.</p>
    BOSS_EQUIPMENT
    <div class="boss-guide"><h5>Sinspawn Gui</h5>
    <p><strong>Body 12,000 HP · Head 4,000 HP · Arms 800 HP each</strong></p>
    <ol><li>Switch Tidus for Auron and use Power Break on the body.</li>
    <li>Bring in Wakka and Lulu to attack the head. Yuna heals. Hit the head when it moves suspiciously to interrupt Venom, and destroy it as soon as practical.</li>
    <li>Use Auron and Kimahri’s piercing attacks to weaken both arms. Heal before the final blows, then destroy the arms close together. Lulu can cast directly on the body throughout.</li>
    <li>Once both arms are down, focus physical attacks and magic on the body until the arms regenerate. The timer starts when both arms are KO’d. They return after 3–4 Gui turns, with a 50% chance on turn 3 and guaranteed on turn 4. Watch the turn order and repeat as needed.</li></ol>
    <p>The body alternates physical attacks and Demi for much of the fight. Below 4,000 body HP it can use consecutive Demis. Keep enough HP to survive the next physical hit.</p>
    <h5>Alternative approach</h5><p>After destroying the head, leave the arms alive and damage the body with Lulu’s magic, Kimahri’s Lancet and Auron’s piercing attacks. Lancet restores Kimahri’s HP and MP.</p>
    <h5>Second fight · Seymour</h5><p>Body 6,000 HP, head 1,000 HP, arms 800 HP each. Use Seymour’s black magic on the head, then the body. Heal with Yuna as needed.</p>
    <p><strong>Optional drop · Sleepstrike.</strong> The second Gui can drop a Sleepstrike weapon or Sleepproof armour. Sleepstrike can disable susceptible random fiends with physical hits. Kimahri is a useful recipient because Tidus keeps Stunning Steel, Auron uses Sentry, Wakka uses T.K.O., and Lulu will use FCS (Death) or NCS (Poison). Kimahri cannot act in the second fight, so finishing the first fight with him does not improve the second fight’s drop odds. The guide assumes you do not get it. Reload and repeat both fights only if you want to pursue it.</p>
    <p class="map-key-note">Mechanics · <a href="https://www.scribd.com/document/977422906/FFX-UCG-0-9-pBirdman">pBirdman’s enemy AI database</a> · <a href="https://www.gamerguides.com/final-fantasy-x-hd/guide/bestiary/bosses/sinspawn-gui/">Second battle party</a> · <a href="https://samurai-gamers.com/final-fantasy-x-x2-hd-remaster/sinspawn-gui-boss-guide/">Equipment drops</a></p>
    </div>
    <h4>Mushroom Rock Aftermath</h4>
    <p>Save when control returns. Follow the beach toward the remaining Crusader and open the chest to the left for a Hi-Potion. Continue through the scenes. Shelinda can heal the party.</p>
    <p class="notice"><strong>Final supply check.</strong> O’aka is available again. Have at least 10 Softs before leaving. Check Wakka’s T.K.O. and Lucid Armguard and Auron’s Sentry.</p>
    <p>Continue until you gain control on Djose Highroad.</p>
    <p class="map-key-note">References · <a href="https://gamefaqs.gamespot.com/pc/190170-final-fantasy-x-x-2-hd-remaster/faqs/79145/mushroom-rock">Completionist walkthrough</a> · <a href="https://grayfox96.github.io/FFX-Info/monsters/garuda">Garuda data</a> · <a href="https://github.com/Grayfox96/FFX-RNG-tracker/blob/main/ffx_rng_tracker/data/data_files/formations.json">Formation data</a></p>
    CHECKLIST</section>'''
    replacements = dict([('MAPS',maps),('PARTY',party('Tidus · Yuna · Auron')),('STANDARD',normal),
                         ('PICKUPS',pickups),('ENTRANCE_FIENDS',entrance_fiends),('ENTRANCE_FORM',entrance_form),
                         ('VALLEY_FIENDS',valley_fiends),('VALLEY_FORM',valley_form),('VALLEY_ITEMS',valley_items),
                         ('PRECI PICE',precipice),('SHOPPING',shopping),('BOSS_PARTY',party('Lulu · Yuna · Tidus')),
                         ('BOSS_EQUIPMENT',boss),('CHECKLIST',checklist)])
    pattern = r'\b(' + '|'.join(re.escape(k) for k in replacements) + r')\b'
    section = re.sub(pattern, lambda m: replacements[m.group(1)], section)
    page = re.sub(r'<section id="zone-6" class="walkthrough-page">.*?</section>',lambda _:section,page,count=1,flags=re.S)
    page = page.replace('Mushroom Rock Road <span class="nav-status ">Pending</span>','Mushroom Rock Road <span class="nav-status draft">Draft</span>')
    page = page.replace('Version 0.16 · Working draft','Version 0.18 · Working draft')
    page = page.replace('<tbody><tr><td>0.16 · Draft','<tbody><tr><td>0.18 · Draft</td><td>Clarified Gui’s arm regeneration and the optional Sleepstrike drop.</td></tr><tr><td>0.17 · Draft</td><td>Added Mushroom Rock, Operation Mi’ihen and the aftermath, including maps, formations and equipment preparation.</td></tr><tr><td>0.16 · Draft')
    return page


