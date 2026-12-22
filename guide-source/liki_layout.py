"""Present the S.S. Liki route in reading order."""
import re


def improve_liki(page):
    start = page.index('<section id="zone-liki"')
    end = page.index('<section id="zone-3"', start)
    old = page[start:end]
    figures = re.findall(r'<figure>.*?</figure>', old, re.S)
    if len(figures) != 3:
        raise ValueError('Expected three S.S. Liki screenshots')
    bosses = old[old.index('<h4>S.S. Liki · Boss Preparation</h4>'):old.index('<h4>Besaid · Later Return')]
    bosses = bosses.replace('<h5>Sin’s Fin</h5>', '<h5>Sin’s Fin</h5><p class="muted">Boss video planned.</p>')
    bosses = bosses.replace('<h5>Sinspawn Echuilles</h5>', '<h5>Sinspawn Echuilles</h5><p class="muted">Boss video planned.</p>')
    later = old[old.index('<h4>Besaid · Later Return'):old.index('<details class="zone-detail checklist">')]
    templates = ''.join(f'<template id="opening-image-{30+i}">{figure}</template>' for i, figure in enumerate(figures))
    def link(text, index):
        return f'<button type="button" class="pickup-image" data-opening-image="{30+index}" aria-label="View image: {text}">{text}</button>'
    section = f'''<section id="zone-liki" class="walkthrough-page"><h3>S.S. Liki</h3>
<div class="zone-quick-read"><h4>Quick read · Before you begin</h4><ul>
<li>Collect Al Bhed Primer Vol. III and the Remedy.</li>
<li>Kick the suitcase for Potions until you have 20.</li>
<li>Donate 1,001 Gil to O’aka if you sold the farmed Grenades, otherwise donate 101 Gil.</li>
<li>Prepare Tidus and Wakka for the underwater fight after Sin’s Fin.</li></ul></div>
<div class="opening-route"><h4>Follow the route</h4><h5>Below deck · Before continuing</h5><ol class="route-steps">
<li>Speak to O’aka XXIII below deck. Donate <strong>1,001 Gil</strong> if you farmed and sold the Grenades in Besaid, or <strong>101 Gil</strong> if you kept them or skipped farming. Donations accumulate across encounters.</li>
<li>Enter {link('the cabin opposite O’aka',0)} and open the chest for a <strong>Remedy</strong>.</li>
<li>Kick {link('the suitcase in the same cabin',1)} until your inventory reaches <strong>20 Potions</strong>.</li>
<li>Go down to the power room and pick up {link('the book on the floor',2)} for <strong>Al Bhed Primer Vol. III</strong>.</li>
</ol></div>
<details class="zone-detail"><summary>O’aka XXIII · Donations and prices</summary>
<p>Donations add up across encounters. They affect the prices of his shops at Mushroom Rock and during Operation Mi’ihen, where we need to buy equipment. Donating does not change his stock. Keep enough Gil for those purchases.</p>
<table><thead><tr><th>Total donated</th><th>Price relative to base</th></tr></thead><tbody>
<tr><td>0–100 Gil</td><td>200%</td></tr><tr><td>101–1,000 Gil</td><td>150%</td></tr>
<tr><td>1,001–10,000 Gil</td><td>120%</td></tr><tr><td>10,001+ Gil</td><td>70%</td></tr></tbody></table>
<p>Use 101 Gil if funds are tight or 1,001 Gil if you sold the Besaid Grenades. The 10,001 tier costs much more up front. Later donations can bring your total to the next threshold.</p>
<p><a href="https://gamefaqs.gamespot.com/pc/190170-final-fantasy-x-x-2-hd-remaster/faqs/79145/shops">Shop pricing reference</a></p></details>
{bosses}
<details class="zone-detail checklist"><summary>End-of-zone checklist</summary><div>
<label><input type="checkbox" data-check="liki-remedy"> Remedy</label>
<label><input type="checkbox" data-check="liki-potions"> 20 Potions</label>
<label><input type="checkbox" data-check="liki-primer"> Al Bhed Primer Vol. III</label>
<label><input type="checkbox" data-check="b-oaka"> O’aka donation</label>
<label><input type="checkbox" data-check="liki-bosses"> Sin’s Fin and Sinspawn Echuilles defeated</label>
</div></details><div class="opening-image-templates" hidden>{templates}</div></section>'''
    page = page[:start] + section + page[end:]
    besaid_start = page.index('<section id="zone-2"')
    besaid_end = page.index('</section>', besaid_start)
    return page[:besaid_end] + '<details class="zone-detail"><summary>Later return · Jecht Sphere</summary>' + later + '</details>' + page[besaid_end:]
