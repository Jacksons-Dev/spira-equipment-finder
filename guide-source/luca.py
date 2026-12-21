import re


def add_luca(page):
    source = 'https://jegged.com/Games/Final-Fantasy-X/Walkthrough/09-Luca.html'
    def map_figure(filename, title, markers):
        dots = ''.join(f'<span class="map-dot" style="left:{x}%;top:{y}%">{i}</span>'
                       for i,(x,y,_) in enumerate(markers,1))
        legend = ''.join(f'<li>{label}</li>' for _,_,label in markers)
        return (f'<figure><button class="marked-map map-open" type="button" aria-label="Enlarge {title} map">'
                f'<img src="guide-images/{filename}.webp" alt="{title} map">{dots}</button>'
                + (f'<ol class="map-key">{legend}</ol>' if markers else '')
                + f'<figcaption>{title} · Map via <a href="{source}">Jegged</a>.</figcaption></figure>')
    maps = '<details class="zone-detail"><summary>Images · Luca Main Gate and Docks</summary>'
    maps += map_figure('Luca-Main-Gate','Luca Main Gate',[])
    maps += map_figure('Luca-Number-1-Dock','Dock 1',[(50,37,'600 Gil · replenishes during the rescue'),(12,26,'Tidal Spear')])
    maps += map_figure('Luca-Number-2-Dock','Dock 2',[(38,59,'Phoenix Down ×2')])
    maps += map_figure('Luca-Number-5-Dock','Dock 5',[(94,10,'HP Sphere · optional'),(94,4,'Magic Sphere · optional')])
    maps += '</details>'
    city_map = '<details class="zone-detail"><summary>Images · Luca City Limits</summary>'+map_figure(
        'Luca-City-Limits','City Limits',[(94,32,'1,000 Gil')])+'</details>'
    def equipment(rows):
        body = ''.join(f'<tr><td>{name}</td><td>{weapon}</td><td>{armour}</td></tr>' for name,weapon,armour in rows)
        return ('<h5>Suggested equipment</h5><div class="table-wrap"><table><thead><tr><th>Character</th>'
                f'<th>Weapon</th><th>Armour</th></tr></thead><tbody>{body}</tbody></table></div>')
    def party(names):
        return f'<p class="notice party-banner"><strong>Starting party</strong> · {names}</p>'
    defence = 'Defence +% or Magic Defence +%'
    rescue = equipment([('Tidus','Stunning Steel','NulBlaze Shield or '+defence),
        ('Yuna','Rod of Wisdom',defence),('Wakka','Rulebreaker',defence),
        ('Lulu','Magic +%',defence),('Kimahri','Strength +% or Piercing','Red Armlet')])
    before_match = equipment([('Tidus','Lightningsteel (Lightningstrike)','NulBlaze Shield'),
        ('Wakka','Rulebreaker',defence),('Yuna','Rod of Wisdom',defence),
        ('Lulu','Magic +%',defence),('Kimahri','Strength +% or Piercing','Red Armlet')])
    underwater = equipment([('Tidus','Lightningsteel','NulBlaze Shield'),('Wakka','Rulebreaker',defence)])
    garuda = equipment([('Tidus','Lightningsteel', 'NulBlaze Shield'),('Wakka','Rulebreaker',defence),
                        ('Auron','Katana or Strength +%',defence),('Yuna','Rod of Wisdom',defence),
                        ('Lulu','Magic +%',defence),('Kimahri','Strength +% or Piercing','Red Armlet')])
    checks = [('l-winno','Hi-Potion from S.S. Winno'),('l-v','Al Bhed Primer Vol. V (mandatory)'),
        ('l-vi','Al Bhed Primer Vol. VI (mandatory)'),('l-hi','Hi-Potion ×2'),
        ('l-gil1','600 Gil from Dock 1'),('l-tidal','Tidal Spear'),('l-phoenix','Phoenix Down ×2'),
        ('l-stun','Stunning Steel (mandatory)'),('l-rule','Rulebreaker (mandatory)'),
        ('l-vii','Al Bhed Primer Vol. VII (mandatory)'),('l-gil2','1,000 Gil from City Limits'),
        ('l-gil3','Second 600 Gil from Dock 1'),('l-light','Lightningsteel for Tidus (mandatory)'),
        ('l-equip','Equip Lightningsteel and Rulebreaker before the tournament'),
        ('l-stock','5–10 Phoenix Downs, or more as needed')]
    checklist = '<details class="zone-detail checklist"><summary>End-of-zone checklist</summary><div>' + ''.join(
        f'<label><input type="checkbox" data-check="{key}"> {label}</label>' for key,label in checks
    ) + '</div></details>'
    section = '''<section id="zone-4" class="walkthrough-page"><h3>Luca</h3>
    <h4>S.S. Winno</h4><p>Collect the following before arriving in Luca. Speak to O’aka if you wish to donate.</p>
    <div class="table-wrap"><table><thead><tr><th>Item</th><th>Location</th></tr></thead><tbody>
    <tr><td>Hi-Potion</td><td>Chest in the lower deck cabin.</td></tr>
    <tr><td>Al Bhed Primer Vol. V (mandatory)</td><td>On the bridge floor near the captain.</td></tr></tbody></table></div>
    <details class="zone-detail"><summary>Optional · Jecht Shot</summary><p>Save before approaching the blitzball on deck. Complete the challenge to learn Jecht Shot for the upcoming tournament. Winning the tournament is optional.</p></details>
    <h4>Luca Stadium</h4><p>After the opening scenes, visit the other locker room to the left of the Aurochs’ room.</p>
    <div class="table-wrap"><table><thead><tr><th>Item</th><th>Location</th></tr></thead><tbody>
    <tr><td>Al Bhed Primer Vol. VI (mandatory)</td><td>Behind the player in green.</td></tr>
    <tr><td>Hi-Potion ×2</td><td>Chest at the far end of the room.</td></tr></tbody></table></div>
    <h4>Luca Docks</h4><p>Explore the docks before advancing to Luca Square.</p>
    <div class="table-wrap"><table><thead><tr><th>Area</th><th>Item</th><th>Location</th></tr></thead><tbody>
    <tr><td>Dock 1</td><td>600 Gil</td><td>Chest near the crates. Check again during the rescue.</td></tr>
    <tr><td>Dock 1</td><td>Tidal Spear</td><td>Further along the dock. Piercing and Waterstrike for Kimahri.</td></tr>
    <tr><td>Dock 2</td><td>Phoenix Down ×2</td><td>Chest along the dock.</td></tr>
    <tr><td>Dock 5</td><td>HP Sphere and Magic Sphere</td><td>Optional chests behind the crates. Excluded from the checklist.</td></tr>
    </tbody></table></div>MAPS
    <h4>O’aka XXIII · Mandatory Purchases</h4><p>O’aka is on Dock 1. Buy both weapons and equip them to their characters.</p>
    <div class="table-wrap"><table><thead><tr><th>Weapon</th><th>Character</th><th>Ability</th></tr></thead><tbody>
    <tr><td>Stunning Steel (mandatory)</td><td>Tidus</td><td>Slowtouch</td></tr>
    <tr><td>Rulebreaker (mandatory)</td><td>Wakka</td><td>Poisontouch</td></tr></tbody></table></div>
    <p class="notice"><strong>Donations</strong> — Further donations are optional. Contribute towards 10,001 Gil if you intend to reach that total by the final donation opportunity at Mushroom Rock Road. Otherwise, keep your Gil for equipment and supplies.</p>
    <div class="table-wrap"><table><thead><tr><th>Total donated</th><th>Price at Mushroom Rock</th></tr></thead><tbody>
    <tr><td>0–100 Gil</td><td>200%</td></tr><tr><td>101–1,000 Gil</td><td>150%</td></tr>
    <tr><td>1,001–10,000 Gil</td><td>120%</td></tr><tr><td>10,001+ Gil</td><td>70%</td></tr></tbody></table></div>
    <h4>Luca Bridge and Square</h4>
    <div class="table-wrap"><table><thead><tr><th>Item</th><th>Location</th></tr></thead><tbody>
    <tr><td>Al Bhed Primer Vol. VII (mandatory)</td><td>Sphere Theater reception, near the stairs.</td></tr>
    <tr><td>1,000 Gil</td><td>Chest at the top of the northeast stairs from Luca Square.</td></tr></tbody></table></div>CITY_MAP
    <p>Visit the tavern in Luca Square to advance the story.</p>
    <h4>Yuna’s Rescue · Preparation</h4>
    PARTY_RESCUE
    <p>Save at the stadium before returning to the docks. Collect the replenished 600 Gil from the same Dock 1 chest.</p>
    RESCUE_EQUIPMENT
    <details class="zone-detail"><summary>Fiend information and armour alerts</summary>
    <div class="table-wrap"><table><thead><tr><th>Fiend</th><th>HP</th><th>Weakness</th><th>Approach</th></tr></thead><tbody>
    <tr><td>Worker</td><td>300</td><td>Lightning</td><td>Lulu’s Thunder. Focus one target at a time.</td></tr></tbody></table></div>
    <p>Workers can drop SOS Nul-element armour and healing items. These drops are optional.</p></details>
    <details class="zone-detail"><summary>Forced encounters · Workers</summary><p>Use Thunder with Lulu. Tidus and Kimahri can finish damaged Workers. Heal as needed between groups.</p></details>
    <h4>Oblitzerator · Preparation</h4>
    PARTY_RESCUE
    <p class="notice"><strong>Save before fighting</strong> — Save at the stadium before entering Dock 4. Lightningsteel for Tidus is required for this route. Keep a save available for retries.</p>
    RESCUE_EQUIPMENT
    <div class="boss-guide"><h5>Oblitzerator · 6,000 HP</h5><ol>
    <li>Cast Thunder on the crane three times with Lulu.</li>
    <li>Use Tidus’s Trigger Command to operate the powered crane. It removes 93.75% of the boss’s current HP and disables its attacks.</li>
    <li>After using the crane, only let Tidus attack Oblitzerator. Finish the fight with Tidus.</li>
    <li>Check the equipment. If Tidus did not receive a Lightningstrike weapon, reload and retry.</li></ol></div>
    <p class="notice"><strong>Required equipment · Lightningsteel</strong> — The character landing the killing blow has an increased chance of receiving the equipment. The result is random. This is the best opportunity for the upcoming Sahagin Chiefs and Extractor.</p>
    <h4>Before the Blitzball Match</h4>
    <p class="notice"><strong>Equip immediately</strong> — Once you regain control, equip Lightningsteel to Tidus and Rulebreaker to Wakka before speaking to Wakka to start the tournament.</p>
    MATCH_EQUIPMENT
    <p>Save in the Aurochs’ locker room. The match is required for story progression. Winning awards a Strength Sphere, which is excluded from the checklist. There is no need to reset for a win.</p>
    <h4>After the Tournament · Sahagin Chiefs</h4>
    PARTY_WATER
    WATER_EQUIPMENT
    <p>Tidus’s Lightningstrike can one-shot the 170 HP Chiefs. Prioritise enemies you can defeat before their turns. Heal with Potions as needed and restore both characters to full HP before the final Chief falls.</p>
    <h4>Vouivre</h4><p>Auron fights alone. Use his basic attack.</p>
    <h4>Garuda</h4>
    PARTY_GARUDA
    GARUDA_EQUIPMENT
    <p>Use Slowtouch and Poisontouch when they connect. Keep the party healthy and finish with basic attacks.</p>
    <h4>Before Leaving Luca</h4><p class="notice"><strong>Recommended stock · 5–10 Phoenix Downs</strong> — Buy more as needed. Prioritise the mandatory weapons first.</p>
    CHECKLIST</section>'''
    for token,value in [('MAPS',maps),('CITY_MAP',city_map),('PARTY_RESCUE',party('Tidus · Lulu · Kimahri')),
                        ('RESCUE_EQUIPMENT',rescue),('MATCH_EQUIPMENT',before_match),
                        ('PARTY_WATER',party('Tidus · Wakka')),('WATER_EQUIPMENT',underwater),
                        ('PARTY_GARUDA',party('Tidus · Wakka · Auron')),('GARUDA_EQUIPMENT',garuda),
                        ('CHECKLIST',checklist)]:
        section = section.replace(token,value)
    page = re.sub(r'<section id="zone-4" class="walkthrough-page">.*?</section>',lambda _:section,page,count=1,flags=re.S)
    page = page.replace('Luca <span class="nav-status ">Pending</span>','Luca <span class="nav-status draft">Draft</span>')
    page = page.replace('Version 0.13 · Working draft','Version 0.14 · Working draft')
    page = page.replace('<tbody><tr><td>0.13 · Draft','<tbody><tr><td>0.14 · Draft</td><td>Added Luca’s maps, purchases, O’aka pricing, boss preparation and required Lightningstrike pickup.</td></tr><tr><td>0.13 · Draft')
    return page
