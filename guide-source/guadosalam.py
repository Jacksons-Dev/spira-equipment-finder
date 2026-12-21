import re
from html import escape


def add_guadosalam(page):
    source = 'https://jegged.com/Games/Final-Fantasy-X/Walkthrough/15-Guadosalam.html'

    def table(headers, rows):
        return ('<div class="table-wrap"><table><thead><tr>'
                + ''.join(f'<th>{h}</th>' for h in headers)
                + '</tr></thead><tbody>'
                + ''.join('<tr>'+''.join(f'<td>{v}</td>' for v in row)+'</tr>' for row in rows)
                + '</tbody></table></div>')

    images = [
        ('FFX-HD-00542-Guadosalam-Mega-Potion.webp', 'Mega-Potion · Right of Seymour’s mansion'),
        ('FFX-HD-00544-Guadosalam-Al-Bhed-Primer-Circle.webp', 'Al Bhed Primer XIII · Western building'),
        ('FFX-HD-00545-Guadosalam-Elixir.webp', 'Elixir · Lower dead end'),
        ('FFX-HD-00549-Guadosalam-Mansion-Hi-Potion.webp', 'Hi-Potion ×2 · Mansion upstairs'),
        ('FFX-HD-00558-Guadosalam-Road-Farplane-Lightning-Marble.webp', 'Lightning Marble ×8 · Road to the Farplane'),
    ]
    pictures = '<details class="zone-detail"><summary>Images · Guadosalam item locations</summary>'
    for filename, label in images:
        pictures += (f'<figure><button class="marked-map map-open" type="button" aria-label="Enlarge {escape(label)}">'
                     f'<img src="guide-images/{filename}" alt="{escape(label)}"></button>'
                     f'<figcaption>{escape(label)} · <a href="{source}">Jegged</a></figcaption></figure>')
    pictures += '</details>'
    equipment = table(['Character','Weapon','Armour'], [
        ('Tidus','Brotherhood','NulShock or Lightning Ward if available; otherwise useful Defence modifiers'),
        ('Yuna','Any available, preferably Magic +%','Useful ward or Magic Defence +%'),
        ('Wakka','T.K.O.','Danger Armguard if available for SOS NulShock'),
        ('Lulu','<strong>Fatal Cait Sith</strong>','Lightning Ward if available; otherwise Magic Defence +%'),
        ('Kimahri','Hunter’s Spear or best Strength modifier','Lightning Ward from Kilika if obtained'),
        ('Auron','Sentry','<strong>Yellow Bracer</strong>'),
        ('Rikku','Any available, preferably Strength +%','<strong>Yellow Targe</strong> if purchased'),
    ])
    shopping = table(['Equipment','Character','Abilities','Gil','Priority'], [
        ('Fatal Cait Sith','Lulu','Magic +5%, Deathtouch','12,825','Mandatory'),
        ('Yellow Bracer','Auron','Lightning Ward, Empty','2,325','Mandatory'),
        ('Yellow Targe','Rikku','Lightning Ward, Empty','2,325','Recommended'),
    ])
    section = '''<section id="zone-9" class="walkthrough-page"><h3>Guadosalam</h3>
    <p>There are no random encounters here. Visit Seymour’s mansion and the Farplane, collect the items and shop before returning towards Djose.</p>
    <p class="notice"><strong>Shop before entering the Thunder Plains.</strong> O’aka leaves Guadosalam once you step into the Thunder Plains. Buy Fatal Cait Sith for 12,825 Gil here. The Moonflow merchant charges 14,892 Gil.</p>
    PICTURES
    <h4>Arriving in Guadosalam</h4>
    <ol><li>Head towards Seymour’s large red doors. Open the chest to the right for a <strong>Mega-Potion</strong>.</li>
    <li>Enter the western building. Pick up <strong>Al Bhed Primer Vol. XIII</strong> beside the tree pillar, then open the chest behind the pillar for <strong>3,000 Gil</strong>. O’aka is inside this building.</li>
    <li>Leave the building and follow the lower path behind the two talking Guado. Open the dead-end chest for an <strong>Elixir</strong>.</li></ol>
    <h4>Seymour’s mansion</h4>
    <p>Enter the red doors and go upstairs. Check behind the central staircase for <strong>Hi-Potion ×2</strong> before approaching the downstairs door. Speak to the party members in the banquet room to progress.</p>
    <h4>Road to the Farplane</h4>
    <p class="notice"><strong>Important item · Lightning Marble ×8.</strong> Immediately inside the passage to the Farplane, check behind the pillar on the left. Open the hidden chest.</p>
    <p>Inside the Farplane, speak to Wakka, Lulu and Yuna. The story upgrades Brotherhood with Strength +10%, Waterstrike and Sensor alongside Strength +5%.</p>
    <h4>Return to Guadosalam</h4>
    <p>Follow the scenes back to the mansion. Approach the Thunder Plains exit to meet Shelinda, then return to the party outside the mansion. Go back to the Farplane and open the chest on the left for the <strong>Venus Crest</strong>, used to upgrade Lulu’s Celestial Weapon.</p>
    <h4>O’aka’s shop</h4>
    <p>Return to the western building and speak to O’aka.</p>
    SHOPPING
    <p><strong>Total for all three · 17,475 Gil.</strong> Equip Fatal Cait Sith on Lulu. Keep Yellow Bracer for Auron’s Natus preparation. Equip Yellow Targe on Rikku if purchased.</p>
    <h5>Other yellow armour</h5>
    <p>Yellow Shield, Yellow Ring, Yellow Armguard, Yellow Bangle and Yellow Armlet are also 2,325 Gil each. Skip unless needed. Kimahri may already have Lightning Ward from Kilika.</p>
    <h4>Suggested equipment</h4>
    GEAR
    <h4>Return route</h4>
    <p class="notice"><strong>Backtrack to Djose Highroad.</strong> Finish shopping and collecting the items, then return through the Moonflow to Djose Highroad (Pt 2). Leave the Thunder Plains for after the stealing route and the return through Moonflow (Pt 2).</p>
    <p class="map-key-note">References · <a href="https://gamefaqs.gamespot.com/pc/190170-final-fantasy-x-x-2-hd-remaster/faqs/79145/guadosalam">Completionist walkthrough</a> · <a href="https://drslice.com/games/ffx/shop/20">O’aka’s inventory</a> · <a href="https://strategywiki.org/wiki/Final_Fantasy_X/Guadosalam">Location reference</a></p>
    <details class="zone-detail checklist"><summary>End-of-zone checklist</summary><div>
    CHECKLIST
    </div></details></section>'''
    checks = ['Mega-Potion','Al Bhed Primer Vol. XIII','3,000 Gil','Elixir','Hi-Potion ×2',
              'Lightning Marble ×8','Venus Crest','Fatal Cait Sith (mandatory)',
              'Yellow Bracer (mandatory)','Yellow Targe (recommended)']
    checklist = ''.join(f'<label><input type="checkbox"> {escape(c)}</label>' for c in checks)
    for key, value in [('PICTURES',pictures),('SHOPPING',shopping),('GEAR',equipment),('CHECKLIST',checklist)]:
        section = section.replace(key,value)
    page = re.sub(r'<section id="zone-9" class="walkthrough-page">.*?</section>',lambda _:section,page,count=1,flags=re.S)
    page = page.replace('Guadosalam <span class="nav-status ">Pending</span>',
                        'Guadosalam <span class="nav-status draft">Draft</span>')
    page = page.replace('Version 0.23 · Working draft','Version 0.24 · Working draft')
    page = page.replace('<tbody><tr><td>0.23 · Draft',
                        '<tbody><tr><td>0.24 · Draft</td><td>Added Guadosalam and the return-route navigation for Djose Highroad (Pt 2) and Moonflow (Pt 2).</td></tr><tr><td>0.23 · Draft')
    return page
