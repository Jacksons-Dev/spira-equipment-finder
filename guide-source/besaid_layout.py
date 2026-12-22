"""Give Besaid the opening zone's route layout and separate S.S. Liki."""

import re
from html import escape


def improve_besaid(page):
    start = page.index('<section id="zone-2"')
    end = page.index('<section id="zone-3"', start)
    old = page[start:end]
    gallery = re.search(r'<details class="zone-detail location-gallery">.*?</details>', old, re.S)
    if not gallery:
        raise ValueError('Besaid image gallery is missing')
    figures = re.findall(r'<figure>.*?</figure>', gallery.group(), re.S)
    if len(figures) != 11:
        raise ValueError(f'Expected 11 Besaid images, found {len(figures)}')

    def image_link(phrase, index):
        phrase = escape(phrase)
        return (f'<button type="button" class="pickup-image" data-opening-image="{index + 10}" '
                f'aria-label="View image: {phrase}">{phrase}</button>')

    templates = '<div class="opening-image-templates" hidden>' + ''.join(
        f'<template id="opening-image-{i + 10}">{figure}</template>'
        for i, figure in enumerate(figures[:8])
    ) + '</div>'
    # The existing ship material remains available, now on its own page.
    ship_start = old.index('<h4>S.S. Liki</h4>')
    checklist_start = old.index('<details class="zone-detail checklist">', ship_start)
    ship_content = old[ship_start:checklist_start].replace('<h4>S.S. Liki</h4>', '', 1)
    ship_gallery = '<details class="zone-detail location-gallery"><summary>Images · Item locations</summary>' + ''.join(figures[8:]) + '</details>'
    ship_content = ship_gallery + ship_content
    ship_content = ship_content.replace('<h4>Later Return · Jecht Sphere</h4>', '<h4>Besaid · Later Return · Jecht Sphere</h4>', 1)

    besaid = f'''<section id="zone-2" class="walkthrough-page"><h3>Besaid</h3>
<div class="zone-quick-read" aria-label="Quick read for Besaid"><h4>Quick read · Before you begin</h4>
<ul><li><strong>Beach:</strong> Open both chests and collect all four Aurochs gifts before following Wakka.</li>
<li><strong>Village and temple:</strong> Collect four village chests, Al Bhed Primer Vol. II and the Rod of Wisdom from the Destruction Sphere chest.</li>
<li><strong>Before boarding:</strong> Speak to all five dock NPCs for their gifts. Boarding the ship ends this section.</li></ul>
<p class="map-key-note">Tap a highlighted pickup location to view its game screenshot. On desktop, hover for a quick preview.</p></div>
<div class="opening-route"><h4>Follow the route</h4>
<h5>Besaid Beach · Before following Wakka</h5><ol class="route-steps">
<li>As soon as Tidus reaches the beach, swim east into {image_link('the secluded cove', 0)} and open the chest for the <strong>Moon Crest</strong>.</li>
<li>On the western side of the beach, open {image_link('the chest by the boats and nets', 1)} for <strong>Antidote ×2</strong>. Approach the Aurochs to meet Wakka.</li>
<li>After the scene, talk to each Aurochs player again until you receive every gift: <strong>200 Gil</strong> from Keepa, <strong>Potion ×2</strong> from Botta, <strong>Potion ×3</strong> from Jassu and a <strong>Hi-Potion</strong> from Datto. Then follow Wakka inland.</li></ol>
<h5>Besaid Valley · Swim with Wakka</h5><ol class="route-steps" start="4">
<li>After Wakka pushes Tidus into the water, swim south and dive beside {image_link('the underwater chest near the western wall', 2)} for a <strong>Phoenix Down</strong>.</li>
<li>Continue southeast and open {image_link('the chest near the bend', 3)} for a <strong>Hi-Potion</strong>.</li>
<li>Follow the waterway as it turns north. Open {image_link('the chest farther along the waterway', 4)} for <strong>Antidote ×2</strong> before climbing out.</li></ol>
<h5>Besaid Village · Before the temple</h5><ol class="route-steps" start="7">
<li>At the village entrance, open {image_link('the chest on the left', 5)} for a <strong>Phoenix Down</strong>.</li>
<li>Take {image_link('the hidden western path behind the huts', 6)} and open its three chests for <strong>Potion ×2</strong>, a <strong>Hi-Potion</strong> and <strong>400 Gil</strong>.</li>
<li>Enter the Crusaders’ Lodge and pick up {image_link('the book on the floor behind Luzzu', 7)} for <strong>Al Bhed Primer Vol. II</strong>.</li></ol>
<h5>Besaid Temple · Cloister of Trials</h5><ol class="route-steps" start="10">
<li>Enter the temple and complete the Cloister. Before finishing it, use the Destruction Sphere to reveal the chest containing the <strong>Rod of Wisdom</strong> for Yuna. Equip it now; it has Magic +5%, Magic +3% and Sensor. Follow the puzzle steps below if needed.</li></ol>
<details class="zone-detail"><summary>Cloister of Trials · Puzzle steps</summary><ol>
<li>Examine the glowing glyph at the end of the entrance hall, then touch the glyph on the right to reveal the stairs.</li>
<li>Collect the Glyph Sphere on the stairs and insert it into the door at the bottom.</li>
<li>Remove the Glyph Sphere from the door and place it in the first recess on the left of the next hallway. This reveals the Destruction Sphere.</li>
<li>Continue to the pedestal. Touch the symbols opposite it and collect the Besaid Sphere from the room that opens.</li>
<li>Place the Besaid Sphere on the pedestal. Before completing the trial, return for the Destruction Sphere.</li>
<li>Place the Destruction Sphere in the recess where you found the Besaid Sphere.</li>
<li>Open the newly revealed chest for the Rod of Wisdom.</li>
<li>Return to the pedestal and push it into position to finish the trial.</li></ol></details>
<h5>Leave the village and return to the beach</h5><ol class="route-steps" start="11">
<li>After resting, accept <strong>Brotherhood</strong> from Wakka during the departure scenes. Save before continuing along the path.</li></ol>
<details class="zone-detail"><summary>Equipment before leaving the village</summary><p>Equip the Rod of Wisdom on Yuna. Give Tidus and Kimahri useful Strength bonuses, Lulu a Magic bonus, and the party available Defence or Magic Defence bonuses. Use what you have; these are suggestions, not required drops.</p></details>
<ol class="route-steps" start="12"><li>Complete the forced Garuda encounters on the road. The first requires a summon; use normal attacks with Valefor. Follow the forced tutorial in the second fight. Continue to the beach.</li></ol>
<details class="zone-detail"><summary>Optional · Garuda equipment drop</summary><p>Garuda can drop a Darktouch weapon for Tidus or Wakka. It can help apply Darkness, but there is no need to reset for a particular drop.</p></details>
<h5>Besaid Docks · Before boarding</h5><ol class="route-steps" start="13">
<li>Speak to the dock NPCs until each gives their gift: the man in green gives an <strong>Ether</strong>; the woman in maroon gives <strong>Phoenix Down ×3</strong>; the priest gives Yuna a <strong>Seeker’s Ring</strong> with HP +10%; the shirtless man gives <strong>400 Gil</strong>; and the boy on the wooden plank gives a <strong>Remedy</strong>.</li>
<li>Check that you have all the beach, village, temple and dock pickups, then board the <strong>S.S. Liki</strong>.</li></ol></div>
<details class="zone-detail"><summary>Besaid fiends · Quick combat reference</summary><p><strong>Starting party:</strong> Tidus · Wakka · Lulu. Restore this party after each encounter.</p>
<div class="table-wrap"><table><thead><tr><th>Fiend</th><th>Approach</th></tr></thead><tbody><tr><td>Dingo</td><td>Tidus’s basic attack.</td></tr><tr><td>Condor</td><td>Wakka’s basic attack.</td></tr><tr><td>Water Flan</td><td>Lulu’s Thunder.</td></tr></tbody></table></div></details>
<details class="zone-detail checklist"><summary>End-of-zone checklist</summary><div>
<label><input type="checkbox" data-check="b-crest"> Moon Crest and Antidote ×2 from the beach chests</label>
<label><input type="checkbox" data-check="b-aurochs"> All four Aurochs gifts</label>
<label><input type="checkbox" data-check="b-valley"> All three underwater chests</label>
<label><input type="checkbox" data-check="b-village"> Four village chests and Al Bhed Primer Vol. II</label>
<label><input type="checkbox" data-check="b-rod"> Rod of Wisdom from the Destruction Sphere chest</label>
<label><input type="checkbox" data-check="b-docks"> All five dock gifts</label></div></details>{templates}</section>
<section id="zone-liki" class="walkthrough-page"><h3>S.S. Liki</h3>{ship_content}<details class="zone-detail checklist"><summary>End-of-zone checklist</summary><div><label><input type="checkbox" data-check="b-ship"> Remedy, Potions and Al Bhed Primer Vol. III</label><label><input type="checkbox" data-check="b-oaka"> O’aka donation</label></div></details></section>
'''
    page = page[:start] + besaid + page[end:]
    # Both the desktop and mobile lists are generated from this navigation.
    besaid_link = re.compile(r'(<li><a href="#zone-2">Besaid <span class="nav-status draft">Draft</span></a></li>)')
    page, count = besaid_link.subn(r'\1<li><a href="#zone-liki">S.S. Liki <span class="nav-status draft">Draft</span></a></li>', page)
    if count < 1:
        raise ValueError('Besaid navigation link is missing')
    for zone_id in (1, 2):
        page = re.sub(r'(<a href="#zone-' + str(zone_id) + r'">.*?) <span class="nav-status draft">Draft</span>(</a>)',
                      r'\1\2', page)
    return page
