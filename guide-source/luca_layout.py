"""Present Luca as a chronological route with optional preparation details."""
import re


def improve_luca(page):
    start = page.index('<section id="zone-4"')
    end = page.index('</section>', start) + len('</section>')
    old = page[start:end]
    figures = re.findall(r'<figure>.*?</figure>', old, re.S)
    if len(figures) != 5:
        raise ValueError(f'Expected five Luca location screenshots, found {len(figures)}')

    def between(first, last):
        return old[old.index(first):old.index(last)]

    def image(label, index):
        return (f'<button type="button" class="pickup-image" data-opening-image="{80 + index}" '
                f'aria-label="View image: {label}">{label}</button>')

    map_names = [('Luca-Main-Gate', 'Main Gate'), ('Luca-Number-1-Dock', 'Dock 1'),
                 ('Luca-Number-2-Dock', 'Dock 2'), ('Luca-Number-5-Dock', 'Dock 5'),
                 ('Luca-City-Limits', 'City Limits')]
    maps = '<details class="zone-detail"><summary>Luca · Route maps</summary>' + ''.join(
        f'<figure><button class="marked-map map-open" type="button" aria-label="Enlarge {label} map">'
        f'<img src="guide-images/{filename}.webp" alt="{label} map"></button>'
        f'<figcaption>{label} · Map via <a href="https://jegged.com/Games/Final-Fantasy-X/Walkthrough/09-Luca.html">Jegged</a></figcaption></figure>'
        for filename, label in map_names
    ) + '</details>'
    templates = '<div class="opening-image-templates" hidden>' + ''.join(
        f'<template id="opening-image-{80 + i}">{figure}</template>'
        for i, figure in enumerate(figures)
    ) + '</div>'
    purchases = between('<h4>O’aka XXIII', '<h4>Luca Bridge and Square')
    purchases = re.sub(r'<h4>O’aka XXIII.*?</p>', '<p>On Dock 1, speak to O’aka and buy both weapons. Equip each immediately.</p>', purchases, count=1, flags=re.S)
    purchase_table = re.search(r'<div class="table-wrap"><table>.*?</table></div>', purchases, re.S).group()
    rescue_equipment = between('<h4>Yuna’s Rescue', '<h4>Before the Blitzball Match')
    rescue_equipment = rescue_equipment.replace('<h4>Oblitzerator · Preparation</h4>',
        '<details class="zone-detail"><summary>Oblitzerator · Preparation and Lightningsteel retries</summary>')
    rescue_equipment += '</details>'
    match_and_after = between('<h4>Before the Blitzball Match', '<h4>Before Leaving Luca')
    match_and_after = match_and_after.replace('<h4>After the Tournament · Sahagin Chiefs</h4>',
        '<details class="zone-detail"><summary>After the tournament · Sahagin Chiefs</summary>')
    match_and_after = match_and_after.replace('<h4>Vouivre</h4>', '</details><details class="zone-detail"><summary>Auron · Vouivre and Garuda</summary><h5>Vouivre</h5>')
    match_and_after = match_and_after.replace('<h4>Garuda</h4>', '<h5>Garuda</h5>') + '</details>'
    checklist = re.search(r'<details class="zone-detail checklist">.*?</details>', old, re.S).group()
    checklist = checklist.replace('<label><input type="checkbox" data-check="l-winno"> Hi-Potion from S.S. Winno</label>', '')
    checklist = checklist.replace('<label><input type="checkbox" data-check="l-v"> Al Bhed Primer Vol. V (mandatory)</label>', '')
    price_guide = re.search(r'<details class="zone-detail"><summary>O’aka XXIII · Donations and prices</summary>.*?</details>', page, re.S).group()
    section = f'''<section id="zone-4" class="walkthrough-page"><h3>Luca</h3>
<div class="zone-quick-read"><h4>Quick read · Before you begin</h4><ul>
<li>Collect Al Bhed Primers VI and VII and buy Stunning Steel and Rulebreaker from O’aka.</li>
<li>Save at the stadium before the rescue. Aim for Lightningsteel for Tidus after Oblitzerator.</li>
<li>Equip Lightningsteel and Rulebreaker before blitzball. The match is required, and winning is optional.</li>
</ul></div>
<div class="opening-route"><h4>Follow the route</h4><h5>Luca Stadium</h5>
<ol class="route-steps">
<li>After the opening scenes, enter the locker room to the left of the Aurochs’ room. Pick up {image('the primer behind the player in green',0)} for <strong>Al Bhed Primer Vol. VI</strong>.</li>
<li>Open the chest at the far end of the room for <strong>Hi-Potion ×2</strong>.</li>
</ol><h5>Luca Docks</h5><ol class="route-steps" start="3">
<li>On Dock 1, open {image('the chest near the crates',1)} for <strong>600 Gil</strong>. Continue along the dock for Kimahri’s <strong>Tidal Spear</strong>.</li>
<li>Open {image('the chest on Dock 2',2)} for <strong>Phoenix Down ×2</strong>.</li>
<li>Speak to O’aka on Dock 1 and buy both weapons. Equip them to their characters.</li>
</ol></div>
{purchase_table}
{price_guide}
<div class="opening-route"><h5>Luca Square</h5><ol class="route-steps" start="6">
<li>Visit the Sphere Theater reception and pick up {image('the primer near the stairs',3)} for <strong>Al Bhed Primer Vol. VII</strong>.</li>
<li>Open {image('the chest at the top of the northeast stairs',4)} for <strong>1,000 Gil</strong>.</li>
<li>Visit the tavern to advance the story. Save at the stadium before returning to the docks for Yuna’s rescue.</li>
<li>Return to the Dock 1 chest for another <strong>600 Gil</strong>.</li>
</ol></div>
{rescue_equipment}
<div class="opening-route"><h5>Before the tournament</h5><ol class="route-steps" start="10">
<li>Equip <strong>Lightningsteel</strong> to Tidus and <strong>Rulebreaker</strong> to Wakka. Save in the Aurochs’ locker room before speaking to Wakka.</li>
<li>Play the required match against the Luca Goers. Winning awards a Strength Sphere, but the story continues either way. Jecht Shot is especially useful here. The Goers deserve to be taken down a peg or two, so why shouldn’t we win?</li>
</ol></div>
{match_and_after}
<details class="zone-detail"><summary>Optional · Dock 5 rewards</summary><p>Behind the crates are chests containing an HP Sphere and a Magic Sphere.</p></details>
<p class="notice"><strong>Before leaving Luca</strong> — Stock up on 5–10 Phoenix Downs or more as needed. Prioritise the required weapons.</p>
{maps}{checklist}{templates}</section>'''
    return page[:start] + section + page[end:]
