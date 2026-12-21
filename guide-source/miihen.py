import re
from html import escape


def add_miihen(page):
    south_source = 'https://jegged.com/Games/Final-Fantasy-X/Walkthrough/10-Miihen-Highroad-South-Central.html'
    north_source = 'https://jegged.com/Games/Final-Fantasy-X/Walkthrough/11-Miihen-Highroad-Agency-Newroad.html'

    def map_figure(file, title, markers, source):
        dots = ''.join(f'<span class="map-dot" style="left:{x}%;top:{y}%">{i}</span>'
                       for i,(x,y,_) in enumerate(markers,1))
        legend = ''.join(f'<li>{escape(label)}</li>' for _,_,label in markers)
        return (f'<figure><button class="marked-map map-open" type="button" aria-label="Enlarge {title} map">'
                f'<img src="guide-images/miihen-{file}.webp" alt="{title} map">{dots}</button>'
                + (f'<ol class="map-key">{legend}</ol>' if legend else '')
                + f'<figcaption>{title} · Map via <a href="{source}">Jegged</a>.</figcaption></figure>')

    maps = '<details class="zone-detail"><summary>Images · Mi’ihen Highroad item maps</summary>'
    for file,title,markers,source in [
        ('south-end','South End',[(23,42,'Ice Brand'),(75,18,'Belgemine')],south_source),
        ('south','South',[(51,18,'Remedy')],south_source),
        ('central','Central',[(87,55,'2,000 Gil'),(60,5,'Eye Drops ×3')],south_source),
        ('newroad-south','Newroad South',[],north_source),
        ('newroad-north','Newroad North',[(25,32,'Heat Lance · Use the Chocobo feather'),(45,73,'Al Bhed Primer Vol. IX')],north_source),
        ('north-end','North End',[(35,75,'Hi-Potion ×2')],north_source),
        ('oldroad-north','Oldroad North',[(67,70,'Thunder Blade'),(54,92,'Scout · Lightningstrike')],north_source),
        ('oldroad-south','Oldroad South',[(71,22,'Fortune Sphere · Optional'),(63,97,'Mars Crest / Saturn Crest')],north_source),
    ]:
        maps += map_figure(file,title,markers,source)
    maps += '<p class="map-key-note">Travellers move around. Their gifts and identifying details are listed in the route below.</p></details>'

    def equipment(rows):
        body = ''.join(f'<tr><td>{n}</td><td>{w}</td><td>{a}</td></tr>' for n,w,a in rows)
        return ('<h5>Suggested equipment</h5><div class="table-wrap"><table><thead><tr><th>Character</th>'
                f'<th>Weapon</th><th>Armour</th></tr></thead><tbody>{body}</tbody></table></div>')

    def party(names):
        return f'<p class="notice party-banner"><strong>Starting party</strong> · {names}</p>'

    defence = 'Defence +% or Magic Defence +%'
    standard = equipment([
        ('Tidus','Stunning Steel','SOS NulBlaze Shield'),
        ('Yuna','Rod of Wisdom','Seeker’s Ring'),
        ('Wakka','Rulebreaker',defence),
        ('Lulu','Magic +% or any available',defence),
        ('Kimahri','Hunter’s Spear once collected','Red Armlet'),
        ('Auron','Katana or Strength +%',defence)])
    boss = equipment([
        ('Tidus','Stunning Steel','SOS NulBlaze Shield'),
        ('Yuna','Rod of Wisdom','Seeker’s Ring'),
        ('Wakka','Rulebreaker',defence),
        ('Lulu','Magic +% or any available',defence),
        ('Kimahri','Hunter’s Spear','Red Armlet'),
        ('Auron','Katana, Strength +% or Firestrike if obtained',defence)])
    checks = [
        ('m-hunter','Hunter’s Spear (mandatory)'),('m-ice','Ice Brand (mandatory)'),
        ('m-red','Red Ring for Yuna (optional NPC gift)'),
        ('m-bracer','Red Bracer with Fire Ward for Auron (mandatory)'),
        ('m-viii','Al Bhed Primer Vol. VIII (mandatory)'),('m-ix','Al Bhed Primer Vol. IX (mandatory)'),
        ('m-heat','Heat Lance'),('m-thunder','Thunder Blade'),
        ('m-scout','Scout with Lightningstrike for Wakka (mandatory)'),
        ('m-crest','Mars Crest / Saturn Crest (mandatory)'),
        ('m-gil','Reserve 27,750 Gil plus supplies for Operation Mi’ihen (mandatory)'),
        ('m-oaka','Confirm 1,001 Gil total donated to O’aka'),('m-save','Save before Mushroom Rock Road')]
    checklist = '<details class="zone-detail checklist"><summary>End-of-zone checklist</summary><div>' + ''.join(
        f'<label><input type="checkbox" data-check="{key}"> {label}</label>' for key,label in checks) + '</div></details>'
    section = '''<section id="zone-5" class="walkthrough-page"><h3>Mi’ihen Highroad</h3>
    <p>Collect the fixed weapons and gifts, defeat Chocobo Eater and secure Auron’s Fire Ward armour before leaving.</p>
    MAPS
    PARTY
    <p class="notice"><strong>Restore this party after every encounter.</strong> Heal between battles as needed.</p>
    STANDARD
    <p>Use Strength or Magic modifiers where useful. Keep Stunning Steel on Tidus by default and save Ice Brand for the next zone.</p>
    <h4>Highroad · South End</h4>
    <div class="table-wrap"><table><thead><tr><th>Item</th><th>Location</th></tr></thead><tbody>
    <tr><td>Hi-Potion</td><td>Talk to the man in the yellow shirt until you receive it.</td></tr>
    <tr><td>Antidote ×2</td><td>Talk to the girl in the white top until you receive them.</td></tr>
    <tr><td><strong>Hunter’s Spear (mandatory)</strong></td><td>Talk to the man in blue and grey with white trousers until you receive it. Equip it to Kimahri immediately.</td></tr>
    <tr><td><strong>Ice Brand (mandatory)</strong></td><td>Open the hidden chest behind the large circular ruin. Keep it for Tidus.</td></tr>
    </tbody></table></div>
    <h5>Belgemine</h5><p>Speak to Belgemine in the side area and decline the optional Aeon duel. She offers healing for the Aeons. Continue without summoning.</p>
    <h4>Highroad · South</h4>
    <table><thead><tr><th>Item</th><th>Location</th></tr></thead><tbody>
    <tr><td>Red Ring</td><td>Talk to the fast-moving Crusader until you receive it. This is armour for Yuna.</td></tr>
    <tr><td>Soft ×3</td><td>Talk to the boy near the blitzball until you receive them. Leave the ball alone.</td></tr>
    <tr><td>Remedy</td><td>Open the chest behind Elma in the side alcove.</td></tr></tbody></table>
    <h4>Highroad · Central</h4>
    <div class="table-wrap"><table><thead><tr><th>Item</th><th>Location</th></tr></thead><tbody>
    <tr><td>Antidote ×4</td><td>Talk to the female Crusader in green and yellow until you receive them.</td></tr>
    <tr><td>600 Gil</td><td>Talk to the walking male Crusader in green and yellow until you receive it.</td></tr>
    <tr><td>Lv. 1 Key Sphere</td><td>Talk to the man in white and blue armour until you receive it. Optional for this challenge.</td></tr>
    <tr><td>2,000 Gil</td><td>Open the chest on the right-hand branch.</td></tr>
    <tr><td>Ether</td><td>After the wagon moves, talk to the person on the small ledge to the left until you receive it.</td></tr>
    <tr><td>Hi-Potion</td><td>Talk to the woman farther along the left side until you receive it.</td></tr>
    <tr><td>Eye Drops ×3</td><td>Open the chest at the end of Central.</td></tr></tbody></table></div>
    <h4>Fiend information</h4>
    <details class="zone-detail"><summary>Fiends · Weaknesses and approaches</summary>
    <div class="table-wrap"><table><thead><tr><th>Fiend</th><th>HP</th><th>Weakness</th><th>Approach</th></tr></thead><tbody>
    <tr><td>Bomb</td><td>850</td><td>Ice</td><td>Use two Blizzards with Lulu, then finish with Auron. Watch for Self-Destruct.</td></tr>
    <tr><td>Floating Eye</td><td>140</td><td>Lightning</td><td>Use Wakka’s accurate attack or Lulu’s Thunder. Confusion is dangerous.</td></tr>
    <tr><td>Mi’ihen Fang</td><td>160</td><td>Fire, Water</td><td>Tidus can weaken it; Wakka or Lulu can finish. Watch for Sleep.</td></tr>
    <tr><td>Raldo</td><td>240</td><td>Ice</td><td>Auron’s Piercing attack handles its armour.</td></tr>
    <tr><td>White Element</td><td>390</td><td>Fire</td><td>Fire with Lulu followed by Lancet with Kimahri can finish it. Watch for Blizzard.</td></tr>
    <tr><td>Dual Horn</td><td>1,875</td><td>None</td><td>Use Dark Attack, then try Poison and Slow. Defend and heal while poison works.</td></tr>
    <tr><td>Ipiria</td><td>180</td><td>Ice</td><td>On Oldroad, Tidus’s Ice Brand or Wakka’s accuracy helps.</td></tr>
    <tr><td>Thunder Flan</td><td>450</td><td>Water</td><td>On Oldroad, use Lulu’s Water.</td></tr>
    <tr><td>Vouivre</td><td>255</td><td>Ice</td><td>On Oldroad, use Auron’s Piercing attack. Watch for Fire Breath.</td></tr>
    </tbody></table></div></details>
    <details class="zone-detail"><summary>Random encounters · Formations and approaches</summary>
    <p>Restore Tidus, Yuna and Auron after each battle.</p>
    <div class="table-wrap"><table><thead><tr><th>Formation</th><th>Approach</th></tr></thead><tbody>
    <tr><td>2 Floating Eyes + Bomb</td><td>Bring in Wakka for the eyes. Try Poisontouch and finish with Thunder if needed. Watch for Confusion.</td></tr>
    <tr><td>Mi’ihen Fang + Floating Eye + White Element</td><td>Weaken the Fang with Tidus, then use Wakka for the eye. Fire + Lancet handles the Element.</td></tr>
    <tr><td>Bomb</td><td>Two Blizzards with Lulu, then finish with Auron.</td></tr>
    <tr><td>3 Bombs</td><td>Focus on one at a time with Blizzard. Heal as needed. Tidus’s SOS NulBlaze helps at critical HP.</td></tr>
    <tr><td>2 Bombs + Dual Horn</td><td><strong>High risk.</strong> Dark Attack the Horn, then try Slow and Poison. Defend and heal while it is poisoned.</td></tr>
    <tr><td>Mi’ihen Fang + White Element + Raldo</td><td>Tidus and Kimahri handle the Fang, Auron handles Raldo, and Fire + Lancet handles the Element.</td></tr>
    <tr><td>Mi’ihen Fang + Floating Eye + Raldo</td><td>Wakka for the eye, Auron for Raldo, Tidus or Kimahri for the Fang. Use Thunder if needed.</td></tr>
    <tr><td>Floating Eye + White Element + Raldo</td><td>Wakka for the eye, Auron for Raldo, Fire + Lancet for the Element.</td></tr>
    <tr><td>Dual Horn</td><td>Blind, Slow and Poison it where possible.</td></tr>
    <tr><td>Dual Horn + Mi’ihen Fang</td><td>Remove the Fang quickly, then disable the Horn.</td></tr>
    <tr><td>1–3 Mi’ihen Fangs</td><td>On the side paths, use Wakka’s accuracy and remove the fast Fangs first.</td></tr>
    </tbody></table></div>
    <h5>Oldroad formations</h5><table><thead><tr><th>Formation</th><th>Approach</th></tr></thead><tbody>
    <tr><td>2 Bombs + Dual Horn</td><td>Blind and Poison the Horn, then handle the Bombs with Blizzard.</td></tr>
    <tr><td>2 Bombs + Thunder Flan</td><td>Lulu uses Blizzard on Bombs and Water on the Flan.</td></tr>
    <tr><td>2 Dual Horns + Vouivre</td><td>Blind both Horns, then have Auron handle Vouivre. Poison the Horns.</td></tr>
    <tr><td>Dual Horn + Thunder Flan</td><td>Disable the Horn and use Water on the Flan.</td></tr>
    <tr><td>Floating Eye + Ipiria + Vouivre</td><td>Wakka for the eye, Ice Brand for Ipiria, Auron for Vouivre.</td></tr>
    <tr><td>Floating Eye + Thunder Flan + Vouivre</td><td>Wakka, Lulu’s Water and Auron respectively.</td></tr>
    <tr><td>Ipiria + Thunder Flan + Vouivre</td><td>Ice Brand, Water and Auron respectively.</td></tr>
    <tr><td>Thunder Flan + Vouivre</td><td>Water with Lulu and a Piercing attack with Auron.</td></tr></tbody></table>
    <p><a href="https://github.com/Grayfox96/FFX-RNG-tracker/blob/main/ffx_rng_tracker/data/data_files/formations.json">Formation data</a></p>
    </details>
    <h4>Rin’s Travel Agency</h4><p>Save and heal at the Save Sphere. Speak to the young man inside for a Lv. 1 Key Sphere if desired. When attempting to leave, receive <strong>Al Bhed Primer Vol. VIII (mandatory)</strong> and Mega-Potion ×2 from Rin.</p>
    <p>Buy Phoenix Downs as needed. Save before heading north to Chocobo Eater.</p>
    <h4>Chocobo Eater · Preparation</h4>
    BOSS_PARTY
    BOSS_EQUIPMENT
    <div class="boss-guide"><h5>Chocobo Eater · 10,000 HP</h5>
    <table><thead><tr><th>Condition</th><th>Behaviour</th></tr></thead><tbody>
    <tr><td>Standing · 1,201 accumulated damage</td><td>Falls onto its back. Its armour protection is removed while down.</td></tr>
    <tr><td>On its back · over 500 further damage</td><td>Can be shoved one position toward the cliff. If it is not shoved in time, it gets up.</td></tr>
    <tr><td>On its back · below 4,500 HP</td><td>Counters damage with Blizzard on one character when the hit does not shove it to the next position.</td></tr>
    <tr><td>Poisoned</td><td>Loses 500 HP per turn. Rulebreaker’s Poisontouch has approximately a 10% chance per successful hit.</td></tr>
    </tbody></table>
    <ol>
    <li>Attack with Stunning Steel to try to inflict Slow. Use Wakka’s Dark Attack and try Poisontouch with Rulebreaker.</li>
    <li>Bring in Auron for Power Break. Switch in Lulu for Fire and Kimahri for physical attacks.</li>
    <li>Heal with Yuna when needed. When the boss is below 4,500 HP and on its back, watch for the single-target Blizzard counter. Time stronger hits to shove it when practical.</li>
    <li>Let Auron deliver the final blow to improve his chance of receiving equipment. Defeat the boss by reducing its HP.</li>
    </ol>
    <p class="map-key-note">Mechanics reference · <a href="https://www.scribd.com/document/977422906/FFX-UCG-0-9-pBirdman">pBirdman’s enemy AI database</a> · <a href="https://grayfox96.github.io/FFX-Info/monsters/chocobo-eater">Enemy statistics</a></p>
    </div>
    <p class="notice"><strong>Mandatory armour · Red Bracer</strong> — Check the drop for Fire Ward on Auron. If it did not drop, farm Bombs on the screen immediately before the fight.</p>
    <h4>Bomb farming · Red Bracer</h4>
    <p>Use two Blizzards with Lulu, then finish with Auron. Heal with Yuna. If the fight becomes dangerous, swap in Tidus with his SOS NulBlaze Shield. Return to the agency’s Save Sphere to heal when needed.</p>
    <p>Keep Firestrike weapons or the Bomb’s Katana if they drop naturally. They are optional. The Bomb’s weapon damage constant is 18, which can help against Sinspawn Gui. Sell expendable equipment to build the Gil reserve.</p>
    <p><a href="https://grayfox96.github.io/FFX-Info/monsters/bomb">Bomb equipment data</a> · <a href="https://grayfox96.github.io/FFX-Info/monsters/chocobo-eater">Chocobo Eater data</a></p>
    <h4>Newroad · Chocobo ride</h4><p>After winning, heal and save. Speak to the woman outside the agency for a free Chocobo ride. Stay mounted for the hidden equipment.</p>
    <table><thead><tr><th>Item</th><th>Location</th></tr></thead><tbody>
    <tr><td>Heat Lance</td><td>Use the yellow feather at the bend in Newroad North. Kimahri’s weapon has Piercing and Firestrike.</td></tr>
    <tr><td><strong>Al Bhed Primer Vol. IX (mandatory)</strong></td><td>On the ground just beyond the bend.</td></tr>
    <tr><td>Hi-Potion ×2</td><td>Chest at North End near the entrance to the next area.</td></tr></tbody></table>
    <h4>Oldroad · North</h4><p>At the fork, take the southeastern path while mounted. Use the yellow feather on the left. The Chocobo reaches two chests.</p>
    <table><thead><tr><th>Item</th><th>Location</th></tr></thead><tbody>
    <tr><td>Thunder Blade</td><td>First chest. Auron’s weapon has Piercing and Lightningstrike. Keep Katana for enemies that resist Lightning.</td></tr>
    <tr><td><strong>Scout (mandatory)</strong></td><td>Second chest. Wakka’s weapon has Lightningstrike and Sensor. Keep it for Extractor.</td></tr></tbody></table>
    <h4>Oldroad · South</h4><p>The side-path feather leads to an optional Fortune Sphere. Continue past the Save Sphere to the chest at the far southern end for <strong>Mars Crest / Saturn Crest (mandatory)</strong>.</p>
    <h4>O’aka · Final donation and Gil reserve</h4>
    <p>O’aka is near the Oldroad Save Sphere. Our route assumes <strong>1,001 Gil total donated</strong>, giving a 120% price multiplier. If you have already donated 1,001, keep your Gil.</p>
    <p class="notice"><strong>Required reserve · 27,750 Gil plus supplies</strong> — Have this available after donations for the Mushroom Rock purchases.</p>
    <div class="table-wrap"><table><thead><tr><th>Purchase</th><th>Character</th><th>Price</th></tr></thead><tbody>
    <tr><td>NulFrost Armguard</td><td>Wakka</td><td>1,170</td></tr>
    <tr><td>T.K.O.</td><td>Wakka</td><td>6,060</td></tr>
    <tr><td>Red Ring</td><td>Yuna</td><td>7,380</td></tr>
    <tr><td>Lucid Armguard</td><td>Wakka</td><td>2,250</td></tr>
    <tr><td>Sentry</td><td>Auron</td><td>10,890</td></tr>
    <tr><th colspan="2">Total · All mandatory</th><th>27,750</th></tr></tbody></table></div>
    <p>NulFrost Armguard is bought at the Mushroom Rock entrance. Sentry’s Initiative is mandatory for this route. Sell unused Sphere Grid spheres and confirmed expendable equipment, or farm Bombs if you need more Gil.</p>
    <h4>North End · Leaving the Highroad</h4><p>Return to the fork and save. Do not donate to the Crusader at the gate. Approach the gate, then turn back when refused entry. Seymour will assist the party.</p>
    CHECKLIST</section>'''
    for token,value in [('MAPS',maps),('BOSS_PARTY',party('Tidus · Yuna · Wakka')),
                        ('PARTY',party('Tidus · Yuna · Auron')),
                        ('STANDARD',standard),('BOSS_PARTY',party('Tidus · Yuna · Wakka')),
                        ('BOSS_EQUIPMENT',boss),('CHECKLIST',checklist)]:
        section = section.replace(token,value)
    page = re.sub(r'<section id="zone-5" class="walkthrough-page">.*?</section>',lambda _:section,page,count=1,flags=re.S)
    page = page.replace('Mi’ihen Highroad <span class="nav-status ">Pending</span>','Mi’ihen Highroad <span class="nav-status draft">Draft</span>')
    page = page.replace('Version 0.14 · Working draft','Version 0.16 · Working draft')
    page = page.replace('<tbody><tr><td>0.14 · Draft','<tbody><tr><td>0.16 · Draft</td><td>Corrected Chocobo Eater’s preparation formatting and added numerical battle thresholds.</td></tr><tr><td>0.15 · Draft</td><td>Added Mi’ihen’s maps, formations, mandatory Red Bracer farming and the 1,001-Gil O’aka budget.</td></tr><tr><td>0.14 · Draft')
    return page
