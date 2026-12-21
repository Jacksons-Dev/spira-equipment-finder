import re


def add_kilika(page):
    def equipment_table(rows):
        body = ''.join(f'<tr><td>{name}</td><td>{weapon}</td><td>{armour}</td></tr>'
                       for name,weapon,armour in rows)
        return ('<h5>Suggested equipment</h5><div class="table-wrap"><table>'
                '<thead><tr><th>Character</th><th>Weapon</th><th>Armour</th></tr></thead>'
                f'<tbody>{body}</tbody></table></div>')

    defence = 'Defence +% or Magic Defence +%'
    poison = 'Poison Ward or Water Ward; otherwise Defence +% or Magic Defence +%'
    woods_equipment = equipment_table([
        ('Tidus','Strength +%',defence),('Yuna','Magic +%',defence),
        ('Wakka','Any available until Scout is collected',defence),('Lulu','Magic +%',defence),
        ('Kimahri','Strength +%',defence)])
    ochu_equipment = equipment_table([
        (name,weapon,'Poison Ward; otherwise '+defence) for name,weapon in
        [('Tidus','Strength +%'),('Yuna','Magic +%'),('Wakka','Scout'),
         ('Lulu','Magic +%'),('Kimahri','Strength +%')]])
    geneaux_equipment = equipment_table([
        ('Tidus','Strength +%',poison),('Yuna','Magic +%',poison),
        ('Wakka','Remove Scout; use any available alternative',poison),
        ('Lulu','Magic +%',poison),('Kimahri','Strength +% or Piercing',poison)])
    def party(names):
        return f'<p class="notice party-banner"><strong>Starting party</strong> · {names}</p>'
    source = 'https://jegged.com/Games/Final-Fantasy-X/Walkthrough/07-Kilika.html'
    markers = [(92,91,'Mana Sphere ×2 · optional'),(39,80,'Scout · mandatory'),
               (40,60,'Crusader — talk for Remedy now; return to this same Crusader after Lord Ochu for the NulBlaze Shield'),(64,43,'Hi-Potion · Crusader'),
               (30,33,'Luck Sphere · optional')]
    dots = ''.join(f'<span class="map-dot" style="left:{x}%;top:{y}%">{i}</span>'
                   for i,(x,y,_) in enumerate(markers,1))
    legend = ''.join(f'<li>{label}</li>' for _,_,label in markers)
    woods_map = f'''<details class="zone-detail"><summary>Images · Kilika Woods item map</summary>
    <figure><button class="marked-map map-open" type="button" aria-label="Enlarge Kilika Woods map">
    <img src="guide-images/kilika-woods.webp" alt="Kilika Woods map with numbered item locations">{dots}</button>
    <ol class="map-key">{legend}</ol><figcaption>Kilika Woods · Map and marker positions via <a href="{source}">Jegged</a>.</figcaption></figure></details>'''
    checks = [('k-potion','Potion ×3'),('k-ether','Ether'),('k-primer','Al Bhed Primer Vol. IV (mandatory)'),
              ('k-scout','Scout (mandatory)'),('k-remedy','Remedy'),('k-hi','Hi-Potion'),
              ('k-elixir','Elixir'),('k-shield','NulBlaze Shield (mandatory)'),
              ('k-dark','Darktouch for Kimahri or Tidus (mandatory — up to five retries)'),
              ('k-red','Red Armlet (mandatory)')]
    checklist = '<details class="zone-detail checklist"><summary>End-of-zone checklist</summary><div>' + ''.join(
        f'<label><input type="checkbox" data-check="{key}"> {label}</label>' for key,label in checks
    ) + '</div></details>'
    section = '''<section id="zone-3" class="walkthrough-page"><h3>Kilika</h3>
    <p>After the sending, save at the inn and explore the village.</p>
    PARTY
    <p>Restore this party after each random encounter.</p>
    <h4>Kilika Village</h4><div class="table-wrap"><table><thead><tr><th>Item</th><th>Location</th></tr></thead><tbody>
    <tr><td>Potion ×3</td><td>Chest in the hut northwest of the inn.</td></tr>
    <tr><td>Ether</td><td>Save the little girl in the collapsing hut, then collect the chest inside the tavern.</td></tr>
    <tr><td>Al Bhed Primer Vol. IV (mandatory)</td><td>On the tavern counter.</td></tr></tbody></table></div>
    <p class="notice"><strong>Save the child</strong> — Approach the girl before the hut collapses to unlock the Ether reward.</p>
    <p>The equipment merchant near the tavern sells Sensor weapons and HP +5% armour. Sensor weapons for Lulu or Kimahri are optional. Wakka receives a useful free weapon in the woods.</p>
    <details class="zone-detail"><summary>Images · Kilika Village item map</summary>
    <figure><button class="marked-map map-open" type="button" aria-label="Enlarge Kilika Village map">
    <img src="guide-images/kilika-village.png" alt="Kilika Village route map showing the Potion and Ether chests">
    <span class="map-dot" style="left:44%;top:25%">1</span><span class="map-dot" style="left:73%;top:50%">2</span>
    </button><ol class="map-key"><li>Hut — Potion ×3.</li><li>Tavern — Ether after rescuing the girl; Al Bhed Primer Vol. IV on the counter.</li></ol>
    <figcaption>Kilika Village · Map via <a href="https://game8.jp/ff10/314146">Game8</a>. The Japanese labels identify the chest items.</figcaption></figure></details>
    <h4>Kilika Woods</h4>
    <p class="notice party-banner"><strong>Starting party</strong> · Tidus · Yuna · Lulu</p>
    WOODS_EQUIPMENT
    <p>Use any available equipment if the suggested modifiers are unavailable. Explore the eastern branch for optional Mana Spheres, then return to the entrance and take the western path. Find the hidden northward branch for the Scout.</p>
    <p class="notice"><strong>Scout (mandatory)</strong> — Equip it to Wakka immediately. Icestrike lets him one-shot Killer Bees and Dinonix. Sensor displays enemy information.</p>
    <div class="table-wrap"><table><thead><tr><th>Item</th><th>Location</th></tr></thead><tbody>
    <tr><td>Scout (mandatory)</td><td>Chest on the hidden branch off the western path.</td></tr>
    <tr><td>Remedy</td><td>Talk to the Crusader at the first junction until you receive the item.</td></tr>
    <tr><td>Hi-Potion</td><td>Talk to the Crusader at the next junction until you receive the item.</td></tr>
    </tbody></table></div>
    MAP
    <p>Mana Sphere ×2 and the Luck Sphere are optional pickups. They are excluded from the checklist.</p>
    <details class="zone-detail"><summary>Fiend information and armour alerts</summary>
    <div class="table-wrap"><table><thead><tr><th>Fiend</th><th>HP</th><th>Agility</th><th>Weakness</th><th>Approach</th></tr></thead><tbody>
    <tr><td>Dinonix</td><td>140</td><td>13</td><td>Ice</td><td>Wakka with Scout. Tidus can sometimes finish it in one hit.</td></tr>
    <tr><td>Killer Bee</td><td>110</td><td>8</td><td>Ice</td><td>Wakka’s Scout or Lulu’s Blizzard can overkill the Bee.</td></tr>
    <tr><td>Yellow Element</td><td>300</td><td>5</td><td>Water</td><td>Lulu’s Water.</td></tr>
    <tr><td>Ragora</td><td>780</td><td>15</td><td>Fire</td><td>Lulu’s Fire and basic attacks from Tidus and Kimahri. Kimahri’s attack deals more damage than Lancet.</td></tr>
    </tbody></table></div>
    <p><strong>Ronso Rage · Seed Cannon</strong> — Use Lancet on a Ragora once to learn it.</p>
    <p><strong>Armour alert · Poison Ward</strong> — Ragora and Killer Bee can drop useful Poison Ward armour. Equip it before Lord Ochu if available.</p></details>
    <details class="zone-detail"><summary>Enemy formations</summary>
    <div class="table-wrap"><table><thead><tr><th>Formation</th><th>Recommended approach</th></tr></thead><tbody>
    <tr><td>1 × Ragora</td><td>Swap Yuna for Kimahri. Use Fire and basic attacks from Tidus and Kimahri.</td></tr>
    <tr><td>2 × Ragora</td><td>Ragora pairs are dangerous due to their Agility and damage. Focus one down with Fire and basic attacks. Bring Yuna back to heal.</td></tr>
    <tr><td>Dinonix + Killer Bee</td><td>Wakka’s Scout for the Bee. Finish the Dinonix with Tidus or Kimahri.</td></tr>
    <tr><td>Dinonix + Yellow Element</td><td>Wakka or Tidus on Dinonix, Lulu’s Water on the Element.</td></tr>
    <tr><td>Yellow Element + Killer Bee</td><td>Wakka’s Scout on the Bee, Lulu’s Water on the Element.</td></tr>
    <tr><td>Dinonix + Yellow Element + Killer Bee</td><td>Watch for petrification. Use Esuna if needed, Scout on the Bee and Water on the Element.</td></tr>
    <tr><td>Ragora + 2 × Killer Bee</td><td>Remove both Bees with Scout. Use Fire and basic attacks on Ragora.</td></tr>
    </tbody></table></div><p>These strategies assume a normal encounter. Agility alone does not guarantee the first turn. Tidus or Yuna can occasionally act before Dinonix; swap either for Wakka to use Scout on the Dinonix or Bee. Adjust for ambushes and pre-emptive encounters. Blind reduces accuracy, though attacks can still connect.</p>
    <p><strong>After every encounter</strong> — Restore Tidus, Yuna and Lulu.</p></details>
    <h4>Lord Ochu</h4><p>Save before fighting. Defeating Lord Ochu unlocks two useful NPC rewards. Start with Tidus, Yuna and Lulu.</p>
    <div class="boss-guide"><h5>Lord Ochu · 4,649 HP</h5><ol>
    <li>Cast Fire with Lulu and attack with Tidus.</li><li>Heal with Yuna and remove Poison with Esuna.</li>
    <li>When Ochu sleeps and gains Regen, wake him with a physical attack once the party is healthy enough for Earthquake. Waking him removes Regen and triggers the counter.</li>
    <li>Keep Lulu active for Fire. Swap Kimahri in for Tidus if Tidus is poisoned and needs to recover.</li></ol></div>
    <p>Keep a Poisontouch weapon if it drops naturally.</p>
    <div class="table-wrap"><table><thead><tr><th>Reward</th><th>Who to speak to</th></tr></thead><tbody>
    <tr><td>Elixir</td><td>Return south and talk to Luzzu until you receive the item.</td></tr>
    <tr><td>NulBlaze Shield (mandatory)</td><td>Return to the same Crusader at map marker 3 who gave you the Remedy. Talk until you receive the shield.</td></tr></tbody></table></div>
    <p class="notice"><strong>Important armour · NulBlaze Shield</strong> — Keep Tidus’s shield with SOS NulBlaze for later encounters.</p>
    <h4>Pilgrimage Road · Sinspawn Geneaux Preparation</h4>
    <p>Follow the path to the Save Sphere. Heal and save before climbing the stairs.</p>
    <p class="notice party-banner"><strong>Starting party</strong> · Tidus · Yuna · Wakka</p>
    GENAUX_EQUIPMENT
    <p class="notice"><strong>Prepare for the fight</strong> — Unequip Wakka’s Scout. The tentacles resist Ice damage. Use Poison Ward or Water Ward armour if available, with Defence or Magic Defence modifiers as a fallback.</p>
    <h4>Sinspawn Geneaux · Battle</h4>
    <div class="boss-guide"><h5>Sinspawn Geneaux · 3,000 HP</h5><p>Each tentacle has 450 HP.</p><ol>
    <li>Swap Yuna for Kimahri and focus basic attacks on one tentacle at a time. Bring Yuna back when healing is needed.</li>
    <li>Bring Kimahri in for his Piercing attacks while Geneaux is inside the shell. Once both tentacles are down, use Lulu’s Fire alongside Kimahri’s attacks.</li>
    <li>Once Geneaux emerges, Tidus and Wakka’s basic attacks become effective.</li>
    <li>Continue attacking until he falls. Use Yuna to heal and remove Poison with Esuna.</li></ol></div>
    <p class="notice"><strong>Required equipment · Darktouch</strong> — Obtain a Darktouch weapon for Kimahri or Tidus. Save before the fight and retry up to five times if necessary. If all five retries fail, continue with the best available equipment.</p>
    <p class="notice"><strong>After the fight</strong> — Re-equip Wakka’s Scout and restore Tidus, Yuna and Lulu for the return through the woods.</p>
    <h4>Kilika Temple · Cloister of Trials</h4>
    <ol><li>Take the Kilika Sphere from the pedestal and insert it beside the first door. Remove it to pass through.</li>
    <li>Place it in the back wall to reveal the glyph. Move the Glyph Sphere into the side recess, then touch the glyph to open the passage.</li>
    <li>Move the Kilika Sphere from the right wall of the next room to an empty recess in the previous room.</li>
    <li>Move the Glyph Sphere into the recess you emptied to extinguish the flames and reveal the Destruction Sphere.</li>
    <li>Place a Kilika Sphere on the movable pedestal and push it onto the glowing tile. Take the newly revealed Kilika Sphere below.</li>
    <li>Place that sphere by the final door. Insert the Destruction Sphere where you found the last Kilika Sphere.</li>
    <li>Open the revealed chest for the Red Armlet, then remove the sphere beside the final door and proceed.</li></ol>
    <p class="notice"><strong>Important armour · Red Armlet (mandatory)</strong> — Kimahri’s Fire Ward, Ice Ward and Lightning Ward provide useful protection on the journey toward the Calm Lands.</p>
    <p>Speak to the party in the chamber to continue and obtain Ifrit. Return through the woods to the docks when ready for the S.S. Winno.</p>
    CHECKLIST</section>'''
    section = (section.replace('MAP\n', woods_map+'\n').replace('CHECKLIST',checklist)
               .replace('PARTY',party('Tidus · Yuna · Lulu'))
               .replace('WOODS_EQUIPMENT',woods_equipment)
               .replace('GENAUX_EQUIPMENT',geneaux_equipment))
    section = section.replace('<h4>Lord Ochu</h4><p>Save before fighting. Defeating Lord Ochu unlocks two useful NPC rewards. Start with Tidus, Yuna and Lulu.</p>',
        '<h4>Lord Ochu · Preparation</h4><p>Save before fighting. Defeating Lord Ochu unlocks two useful NPC rewards.</p>'
        +party('Tidus · Yuna · Lulu')+ochu_equipment+'<p>Equip available Poison Ward armour where useful.</p>')
    page = re.sub(r'<section id="zone-3" class="walkthrough-page">.*?</section>',lambda _:section,page,count=1,flags=re.S)
    page = page.replace('Kilika <span class="nav-status ">Pending</span>','Kilika <span class="nav-status draft">Draft</span>')
    page = page.replace('Version 0.8 · Working draft','Version 0.9 · Working draft')
    page = page.replace('<tbody><tr><td>0.8 · Draft','<tbody><tr><td>0.9 · Draft</td><td>Added Kilika routes, item map, fiend formations, boss preparation and equipment checklist.</td></tr><tr><td>0.8 · Draft')
    page = page.replace('Version 0.9 · Working draft','Version 0.10 · Working draft')
    page = page.replace('<tbody><tr><td>0.9 · Draft','<tbody><tr><td>0.10 · Draft</td><td>Clarified Kilika’s Crusader reward, party banners, equipment suggestions and Sinspawn preparation.</td></tr><tr><td>0.9 · Draft')
    page = page.replace('</style>', '.party-banner{font-size:1.15rem;border-left-width:5px}.party-banner strong{color:var(--gold)} h5{color:var(--gold);font-size:1rem;margin:1rem 0 .4rem}</style>')
    page = page.replace('Version 0.10 · Working draft','Version 0.11 · Working draft')
    page = page.replace('<tbody><tr><td>0.10 · Draft','<tbody><tr><td>0.11 · Draft</td><td>Added an expandable Kilika Village item map with English labels.</td></tr><tr><td>0.10 · Draft')
    page = page.replace('Version 0.11 · Working draft','Version 0.12 · Working draft')
    page = page.replace('<tbody><tr><td>0.11 · Draft','<tbody><tr><td>0.12 · Draft</td><td>Clarified Kilika encounter timing, optional Sensor purchases, Ochu’s counter and Sinspawn party swaps.</td></tr><tr><td>0.11 · Draft')
    return page
