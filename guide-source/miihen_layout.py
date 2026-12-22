"""Arrange Mi’ihen’s route, combat reference and Chocobo detours in reading order."""
import re


def improve_miihen(page):
    start = page.index('<section id="zone-5"')
    end = page.index('</section>', start) + len('</section>')
    old = page[start:end]

    def part(first, last):
        return old[old.index(first):old.index(last)]

    map_names = [
        ('south-end', 'South End', [(23,42,'Ice Brand'),(75,18,'Belgemine')]),
        ('south', 'South', [(51,18,'Remedy')]),
        ('central', 'Central', [(87,55,'2,000 Gil'),(60,5,'Eye Drops ×3')]),
        ('newroad-south', 'Newroad South', []),
        ('newroad-north', 'Newroad North', [(25,32,'Heat Lance'),(45,73,'Al Bhed Primer Vol. IX')]),
        ('north-end', 'North End', [(35,75,'Hi-Potion ×2')]),
        ('oldroad-north', 'Oldroad North', [(67,70,'Thunder Blade'),(54,92,'Scout')]),
        ('oldroad-south', 'Oldroad South', [(71,22,'Fortune Sphere'),(63,97,'Mars Crest / Saturn Crest')]),
    ]
    maps = '<details class="zone-detail"><summary>Mi’ihen Highroad · Route maps</summary>'
    for filename, label, markers in map_names:
        source = '10-Miihen-Highroad-South-Central' if filename in ('south-end','south','central') else '11-Miihen-Highroad-Agency-Newroad'
        dots = ''.join(f'<span class="map-dot" style="left:{x}%;top:{y}%">{i}</span>' for i,(x,y,_) in enumerate(markers,1))
        legend = ''.join(f'<li>{name}</li>' for _,_,name in markers)
        maps += (f'<figure><button class="marked-map map-open" type="button" aria-label="Enlarge {label} map">'
                 f'<img src="guide-images/miihen-{filename}.webp" alt="{label} map">{dots}</button>'
                 + (f'<ol class="map-key">{legend}</ol>' if legend else '')
                 + f'<figcaption>{label} · Map via <a href="https://jegged.com/Games/Final-Fantasy-X/Walkthrough/{source}.html">Jegged</a></figcaption></figure>')
    maps += '</details>'

    equipment = re.search(r'<h5>Suggested equipment</h5>.*?</table></div>', old, re.S).group()
    fiends = part('<h4>Fiend information</h4>', '<h4>Rin’s Travel Agency</h4>')
    fiends = fiends.replace('<h4>Fiend information</h4>', '')
    boss = part('<h4>Chocobo Eater · Preparation</h4>', '<h4>Newroad · Chocobo ride</h4>')
    boss = boss.replace('<h4>Chocobo Eater · Preparation</h4>',
                        '<details class="zone-detail"><summary>Chocobo Eater · Preparation and tactics</summary>')
    boss = boss.replace('<h4>Bomb farming · Red Bracer</h4>',
                        '</details><details class="zone-detail"><summary>Bomb farming · Red Bracer</summary>') + '</details>'
    budget = part('<h4>O’aka · Final donation and Gil reserve</h4>', '<h4>North End · Leaving the Highroad</h4>')
    budget = budget.replace('<h4>O’aka · Final donation and Gil reserve</h4>', '')
    budget = budget.replace('Our route assumes <strong>1,001 Gil total donated</strong>, giving a 120% price multiplier. If you have already donated 1,001, keep your Gil.',
        'Our route assumes <strong>1,001 Gil total donated</strong>, giving a 120% price multiplier. Add only the difference if you have donated less. If you have already donated 1,001, keep your Gil.')
    prices = re.search(r'<details class="zone-detail"><summary>O’aka XXIII · Donations and prices</summary>.*?</details>', page, re.S).group()
    checklist = re.search(r'<details class="zone-detail checklist">.*?</details>', old, re.S).group()
    numbers = [336,353,356,366,375,377,379,382,388,389]
    templates = '<div class="opening-image-templates" hidden>' + ''.join(
        f'<template id="opening-image-{100+i}"><figure><button class="marked-map map-open" type="button" aria-label="Enlarge screenshot">'
        f'<img src="guide-images/miihen-screen-{n}.webp" alt="Mi’ihen Highroad · Screenshot {n}"></button>'
        f'<figcaption>Mi’ihen Highroad · <a href="https://jegged.com/Games/Final-Fantasy-X/Walkthrough/{ "10-Miihen-Highroad-South-Central" if n < 360 else "11-Miihen-Highroad-Agency-Newroad" }.html">Jegged</a></figcaption></figure></template>'
        for i,n in enumerate(numbers)
    ) + '</div>'

    def image(label, number):
        return (f'<button type="button" class="pickup-image" data-opening-image="{100+numbers.index(number)}" '
                f'aria-label="View image: {label}">{label}</button>')

    section = f'''<section id="zone-5" class="walkthrough-page"><h3>Mi’ihen Highroad</h3>
<div class="zone-quick-read"><h4>Quick read · Before you begin</h4><ul>
<li>Collect Hunter’s Spear and Ice Brand, then the two Al Bhed Primers along the road.</li>
<li>Defeat Chocobo Eater and secure Fire Ward armour for Auron. Farm Bombs if needed.</li>
<li>Ride a Chocobo for the hidden weapons. Aim for 1,001 Gil donated to O’aka and reserve 27,750 Gil plus supplies for Mushroom Rock.</li>
</ul></div>
<details class="zone-detail"><summary>Party and equipment</summary>
<p>Start with Tidus, Yuna and Auron. Restore the party and heal after encounters. Keep Stunning Steel on Tidus and save Ice Brand for Oldroad.</p>{equipment}</details>
<div class="opening-route"><h4>Follow the route</h4><h5>Highroad · South End</h5>
<ol class="route-steps">
<li>Save at the entrance. Talk to the man in the yellow shirt for a <strong>Hi-Potion</strong> and the girl in white for <strong>Antidote ×2</strong>.</li>
<li>Talk to the man in blue and grey with white trousers for <strong>Hunter’s Spear</strong>. Equip it to Kimahri.</li>
<li>Open {image('the hidden chest behind the circular ruin',336)} for <strong>Ice Brand</strong>. Keep it for Tidus.</li>
<li>Speak to Belgemine in the side area. Decline the optional Aeon duel on this route. She offers to heal your Aeons.</li>
</ol><h5>Highroad · South</h5><ol class="route-steps" start="5">
<li>Talk to the fast-moving Crusader for <strong>Red Ring</strong> for Yuna. Keep it if received.</li>
<li>Leave the blitzball alone and speak to the boy nearby for <strong>Soft ×3</strong>.</li>
<li>Open the chest behind Elma in the side alcove for a <strong>Remedy</strong>.</li>
</ol><h5>Highroad · Central</h5><ol class="route-steps" start="8">
<li>Talk to the female Crusader in green and yellow for <strong>Antidote ×4</strong>, and the walking male Crusader in similar colours for <strong>600 Gil</strong>.</li>
<li>Speak to the man in white and blue armour for an optional <strong>Lv. 1 Key Sphere</strong>.</li>
<li>Open {image('the chest on the right-hand branch',353)} for <strong>2,000 Gil</strong>.</li>
<li>After the wagon moves, speak to the person on the small left ledge for an <strong>Ether</strong>. Talk to the woman farther along the left side for a <strong>Hi-Potion</strong>.</li>
<li>Open {image('the chest at the end of Central',356)} for <strong>Eye Drops ×3</strong>.</li>
</ol></div>
{fiends}
<div class="opening-route"><h5>Rin’s Travel Agency</h5><ol class="route-steps" start="13">
<li>Save and heal. Speak to the young man inside for an optional Lv. 1 Key Sphere.</li>
<li>As you leave, speak to Rin for <strong>Al Bhed Primer Vol. VIII</strong> and <strong>Mega-Potion ×2</strong>. Buy Phoenix Downs as needed and save before heading north.</li>
</ol></div>
<p>Prepare for {image("Chocobo Eater",366)} before leaving the agency.</p>
{boss}
<div class="opening-route"><h5>Newroad · Ride a Chocobo</h5><ol class="route-steps" start="15">
<li>After defeating Chocobo Eater, heal and save. Speak to the woman outside the agency for a free Chocobo. Stay mounted for the hidden chests.</li>
<li>At the bend in Newroad North, use {image('the yellow feather',375)} to reach <strong>Heat Lance</strong> for Kimahri.</li>
<li>Pick up {image('the book just beyond the bend',377)} for <strong>Al Bhed Primer Vol. IX</strong>.</li>
<li>Have the Chocobo open {image('the North End chest',379)} for <strong>Hi-Potion ×2</strong>.</li>
</ol><h5>Oldroad · North and South</h5><ol class="route-steps" start="19">
<li>At the fork, take the southeastern path. Use {image('the yellow feather on the left',382)} while mounted to reach <strong>Thunder Blade</strong> for Auron and <strong>Scout</strong> for Wakka. Keep Scout for Extractor.</li>
<li>In Oldroad South, the side-path feather leads to an optional Fortune Sphere.</li>
<li>Speak to {image('O’aka near the Save Sphere',388)} for the final donation opportunity.</li>
<li>Continue to {image('the chest at the far southern end',389)} for <strong>Mars Crest / Saturn Crest</strong>.</li>
</ol></div>
{prices}
<details class="zone-detail"><summary>O’aka · Final donation and Gil reserve</summary>{budget}</details>
<div class="opening-route"><h5>Leave the Highroad</h5><ol class="route-steps" start="23">
<li>Return to the North End fork and save. Do not donate to the Crusader at the gate. Approach the gate, then turn back when refused entry. Seymour will assist the party.</li>
</ol></div>
{maps}{checklist}{templates}</section>'''
    return page[:start] + section + page[end:]
