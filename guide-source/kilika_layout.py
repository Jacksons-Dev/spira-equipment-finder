import re


def improve_kilika(page):
    start = page.index('<section id="zone-3"')
    end = page.index('<section id="zone-4"', start)
    old = page[start:end]
    figures = re.findall(r'<figure>.*?</figure>', old, re.S)
    def figure_for(filename):
        return next(f for f in figures if filename in f)
    route_figures = [figure_for('location-20.webp'), figure_for('location-23.webp'), figure_for('hxc-118.webp')]
    templates = ''.join(f'<template id="opening-image-{40+i}">{fig}</template>' for i, fig in zip((0,1,5),route_figures))
    def image(text, index):
        if index >= len(figures):
            return text
        return f'<button type="button" class="pickup-image" data-opening-image="{40+index}" aria-label="View image: {text}">{text}</button>'
    def extract(first, last):
        return old[old.index(first):old.index(last)]
    fiends = extract('<details class="zone-detail"><summary>Fiend information', '<h4>Lord Ochu')
    ochu_start = old.index('<h4>Lord Ochu')
    ochu_end = old.index('</ol></div>', ochu_start) + len('</ol></div>')
    ochu = old[ochu_start:ochu_end] + '<p>Keep a Poisontouch weapon if it drops naturally.</p>'
    geneaux = extract('<h4>Pilgrimage Road', '<h4>Kilika Temple')
    temple_start = old.index('<h4>Kilika Temple')
    temple_end = old.index('</ol>', temple_start) + len('</ol>')
    temple = old[temple_start:temple_end] + '<p class="notice"><strong>Mandatory · Red Armlet</strong> — Equip Kimahri with the Fire, Ice and Lightning Ward armour.</p>'
    departure = '<p>Speak to the party in the chamber to continue and obtain Ifrit. Return through the woods to the docks when ready and board the S.S. Winno.</p>'
    checklist = re.search(r'<details class="zone-detail checklist">.*?</details>', old, re.S).group()
    woods_map = '''<details class="zone-detail"><summary>Kilika Woods · Route map</summary>
<figure><button class="marked-map map-open" type="button" aria-label="Enlarge Kilika Woods map"><img src="guide-images/kilika-woods.webp" alt="Kilika Woods item map"></button>
<figcaption>Kilika Woods · Item locations via <a href="https://jegged.com/Games/Final-Fantasy-X/Walkthrough/07-Kilika.html">Jegged</a></figcaption></figure></details>'''
    section = f'''<section id="zone-3" class="walkthrough-page"><h3>Kilika</h3>
<div class="zone-quick-read"><h4>Quick read · Before you begin</h4><ul>
<li>Save the child in the burning hut for the Ether and collect Al Bhed Primer Vol. IV.</li>
<li>Equip Wakka’s Scout before exploring the woods. Return for Tidus’s NulBlaze Shield after Lord Ochu.</li>
<li>Prepare for Sinspawn Geneaux and collect Kimahri’s Red Armlet in the temple.</li></ul></div>
<div class="opening-route"><h4>Follow the route</h4><h5>Kilika Village · After the sending</h5>
<ol class="route-steps"><li>Save at the inn. Open {image('the chest in the hut northwest of the inn',0)} for <strong>Potion ×3</strong>.</li>
<li>Approach the little girl before the hut collapses to unlock {image('the chest inside the tavern',5)} for an <strong>Ether</strong>.</li>
<li>Pick up <strong>Al Bhed Primer Vol. IV</strong> from the tavern counter.</li></ol>
<details class="zone-detail"><summary>Optional · Shop equipment</summary><p>The merchant near the tavern sells Sensor weapons and HP +5% armour. Sensor for Lulu or Kimahri is optional.</p></details>
<h5>Kilika Woods</h5><ol class="route-steps" start="4">
<li>Explore the eastern branch for optional Mana Sphere ×2, then return to the entrance and take the western path.</li>
<li>Open {image('the chest on the hidden northward branch',1)} for <strong>Scout</strong>. Equip it to Wakka for Icestrike and Sensor.</li>
<li>Talk to the Crusader at the first junction for a <strong>Remedy</strong>. Speak to the Crusader at the next junction for a <strong>Hi-Potion</strong>.</li>
<li>Save before Lord Ochu. If desired, collect the optional Luck Sphere along the route.</li></ol></div>
{woods_map}
{fiends}
{ochu}
<div class="opening-route"><h5>After Lord Ochu</h5><ol class="route-steps" start="8">
<li>Return south and speak to Luzzu for an <strong>Elixir</strong>.</li>
<li>Speak again to the Crusader who gave you the Remedy for <strong>NulBlaze Shield</strong>. Equip it to Tidus for SOS NulBlaze.</li></ol></div>
{geneaux}
{temple}
<div class="opening-route"><h5>Leave Kilika</h5><ol class="route-steps" start="10"><li>Obtain Ifrit after the temple scenes. Return through the woods to the docks and board the <strong>S.S. Winno</strong>.</li></ol></div>
{checklist}<div class="opening-image-templates" hidden>{templates}</div></section>
<section id="zone-winno" class="walkthrough-page"><h3>S.S. Winno</h3><p class="muted">This section is pending review.</p></section>'''
    # Use the existing map viewer for the maps while route screenshots are expanded.
    page = page[:start] + section + page[end:]
    pattern = r'(<li><a href="#zone-3">Kilika <span class="nav-status draft">Draft</span></a></li>)'
    page, count = re.subn(pattern, r'\1<li><a href="#zone-winno">S.S. Winno <span class="nav-status ">Pending</span></a></li>', page)
    if not count:
        raise ValueError('Kilika navigation link missing')
    # Move the existing ship material out of Luca.
    a = page.index('<section id="zone-4"')
    b = page.index('</section>', a)
    luca = page[a:b]
    ship = re.search(r'<h4>S.S. Winno</h4>.*?(?=<h4>Luca Stadium</h4>)', luca, re.S)
    if ship:
        page = page[:a] + luca.replace(ship.group(), '', 1) + page[b:]
        page = page.replace('<h3>S.S. Winno</h3><p class="muted">This section is pending review.</p>',
                            '<h3>S.S. Winno</h3>' + ship.group().replace('<h4>S.S. Winno</h4>', '', 1), 1)
    ship_figures = [next(f for f in figures if f'location-{n}.webp' in f) for n in (28, 30)]
    ship_templates = ''.join(f'<template id="opening-image-{52+2*i}">{fig}</template>' for i, fig in enumerate(ship_figures))
    ship_images = '<div class="opening-image-templates" hidden>' + ship_templates + '</div>'
    page = page.replace('<h3>S.S. Winno</h3>', '<h3>S.S. Winno</h3>' + ship_images, 1)
    a = page.index('<section id="zone-winno"')
    b = page.index('</section>', a)
    ship = page[a:b]
    pending = '<p class="muted">This section is pending review.</p>'
    if pending in ship:
        ship = ship.replace(pending, '''<div class="zone-quick-read"><h4>Quick read · Before you begin</h4><p>Collect the Hi-Potion and Al Bhed Primer Vol. V before reaching Luca.</p></div>
<div class="opening-route"><h4>Follow the route</h4><ol class="route-steps">
<li>Open <button type="button" class="pickup-image" data-opening-image="52" aria-label="View image: lower deck cabin">the chest in the lower deck cabin</button> for a <strong>Hi-Potion</strong>.</li>
<li>Pick up <button type="button" class="pickup-image" data-opening-image="54" aria-label="View image: bridge floor">the book on the bridge floor near the captain</button> for <strong>Al Bhed Primer Vol. V</strong>.</li>
</ol></div><details class="zone-detail"><summary>Optional · Jecht Shot</summary><p>Save before approaching the blitzball on deck and complete the challenge to learn Jecht Shot. It is especially useful in our one required blitzball match against the Luca Goers. Winning or losing does not affect the challenge route, but the Goers deserve to be taken down a peg or two. Why shouldn’t we win?</p></details>
<details class="zone-detail"><summary>O’aka XXIII</summary><p>Speak to O’aka if you wish to donate. Donations accumulate and affect his prices at Mushroom Rock and during Operation Mi’ihen. Aim for the next useful threshold only if it fits your equipment budget. See the donation guide on S.S. Liki for the full price tiers.</p></details>
<details class="zone-detail checklist"><summary>End-of-zone checklist</summary><div><label><input type="checkbox" data-check="winno-hi"> Hi-Potion</label><label><input type="checkbox" data-check="winno-primer"> Al Bhed Primer Vol. V</label></div></details>''', 1)
        page = page[:a] + ship + page[b:]
        b = a + len(ship)
    ship = page[a:b]
    table = re.search(r'<div class="table-wrap"><table>.*?</table></div>', ship, re.S)
    if table:
        ship = ship.replace(table.group(), '''<div class="opening-route"><h4>Follow the route</h4>
<ol class="route-steps"><li>Open <button type="button" class="pickup-image" data-opening-image="52" aria-label="View image: lower deck cabin">the chest in the lower deck cabin</button> for a <strong>Hi-Potion</strong>.</li>
<li>Pick up <button type="button" class="pickup-image" data-opening-image="54" aria-label="View image: bridge floor">the book on the bridge floor near the captain</button> for <strong>Al Bhed Primer Vol. V</strong>.</li></ol></div>''', 1)
        page = page[:a] + ship + page[b:]
    a = page.index('<section id="zone-winno"')
    b = page.index('</section>', a)
    ship = page[a:b]
    ship = ship.replace('Save before approaching the blitzball on deck. Complete the challenge to learn Jecht Shot for the upcoming tournament. Winning the tournament is optional.',
        'Save before approaching the blitzball on deck and complete the challenge to learn Jecht Shot. It is especially useful in our one required blitzball match against the Luca Goers. Winning or losing does not affect the challenge route, but the Goers deserve to be taken down a peg or two. Why shouldn’t we win?')
    ship = ship.replace('<p>Collect the following before arriving in Luca. Speak to O’aka if you wish to donate.</p>',
        '<div class="zone-quick-read"><h4>Quick read · Before you begin</h4><p>Collect the Hi-Potion and Al Bhed Primer Vol. V. Learn Jecht Shot before reaching Luca.</p></div>')
    donation_guide = re.search(r'<details class="zone-detail"><summary>O’aka XXIII · Donations and prices</summary>.*?</details>', page, re.S)
    if not donation_guide:
        raise ValueError('O’aka donation guide missing')
    ship += donation_guide.group()
    page = page[:a] + ship + page[b:]
    return re.sub(r'(?m)^[ \t]+$', '', page)

