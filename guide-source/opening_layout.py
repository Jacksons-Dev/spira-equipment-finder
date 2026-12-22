"""First-zone reading layout and contextual location images."""

import re
from html import escape


def improve_opening(page):
    start = page.index('<section id="zone-1"')
    end = page.index('<section id="zone-2"', start)
    zone = page[start:end]

    gallery = re.search(r'<details class="zone-detail location-gallery">.*?</details>', zone, re.S)
    if not gallery:
        raise ValueError('Opening image gallery is missing')
    figures = re.findall(r'<figure>.*?</figure>', gallery.group(), re.S)
    if len(figures) != 10:
        raise ValueError(f'Expected 10 opening images, found {len(figures)}')
    zone = zone[:gallery.start()] + zone[gallery.end():]

    summary = '''<div class="zone-quick-read" aria-label="Quick read for Zanarkand and the Al Bhed Boat">
<h4>Quick read · Before you begin</h4>
<ul><li><strong>Do not miss:</strong> Get the two Potions from the woman in pink before entering the stadium.</li>
<li><strong>Before lighting the fire:</strong> Collect every ruins chest, the Flint and the Withered Bouquet. You cannot return after leaving with the Al Bhed.</li>
<li><strong>On the salvage ship:</strong> Pick up Al Bhed Primer Vol. I and ask the crewman for three Potions.</li>
<li><strong>Challenge exception:</strong> Auron's opening Overdrive is forced.</li></ul>
<p class="map-key-note">Tap a highlighted pickup location to view its game screenshot. On desktop, you can also hover for a quick preview.</p>
</div>'''
    zone = zone.replace('<p>Explore the road', summary + '<p>Explore the road', 1)

    # Link the place to collect each item, rather than a repeated item name.
    def image_link(phrase, index):
        return (f'<button type="button" class="pickup-image" data-opening-image="{index}" '
                f'aria-label="View image: {escape(phrase, quote=True)}">{escape(phrase)}</button>')

    table = re.search(r'<h4>Items to pick up</h4><div class="table-wrap">.*?</table></div>', zone, re.S)
    if not table:
        raise ValueError('Opening pickup table is missing')
    rows = re.findall(r'<tr>.*?</tr>', table.group().split('<tbody>', 1)[1], re.S)
    if len(rows) != 12:
        raise ValueError('Opening pickup rows changed')
    walkthrough = f'''<div class="opening-route">
<h4>Follow the route</h4>
<h5>Zanarkand · Before the stadium</h5>
<ol class="route-steps">
<li>Walk towards the stadium. Speak to the {image_link('woman in pink on the road to the stadium', 0)} twice and offer her your spare tickets. Collect <strong>Potion ×2</strong> before entering the stadium.</li>
<li>Continue into the opening battles. Auron gives Tidus the <strong>Longsword</strong>. Use Auron’s Overdrive when the game requires it; this is a challenge exception.</li>
</ol>
<h5>Submerged Ruins · Before lighting the fire</h5>
<ol class="route-steps" start="3">
<li>In the first flooded area, go to the western side. Open the chest {image_link('just south of the Al Bhed Compilation Sphere', 1)} for <strong>Potion ×2</strong>. The sphere can import Primer progress from another save.</li>
<li>Cross to the eastern side of the same area. Open the chest {image_link('near the Al Bhed sign', 2)} for <strong>200 Gil</strong>.</li>
<li>Continue past the Save Sphere into the underwater hall. Take the {image_link('left branch of the walkway', 3)} and open the chest for a <strong>Hi-Potion</strong>.</li>
<li>In the main hall, examine the {image_link('damaged desk in the small room beside the Save Sphere', 8)} to collect the <strong>Flint</strong>. Before leaving the hall, check {image_link('beside the locked eastern door', 4)} for an <strong>X-Potion</strong>.</li>
<li>Enter the stairwell and open the {image_link('hidden chest near its entrance', 5)} for an <strong>Ether</strong>. At the top of the stairs, examine the {image_link('dried flowers', 7)} to collect the <strong>Withered Bouquet</strong>.</li>
<li>Follow the {image_link('upper walkway to its end', 6)} and open the chest for another <strong>Hi-Potion</strong>. Check that you have every ruins chest, the Flint and the Withered Bouquet before lighting the fire and continuing.</li>
</ol>
<h5>Al Bhed Salvage Ship · Before diving again</h5>
<ol class="route-steps" start="9">
<li>On the ship’s deck, pick up {image_link('the book in the northeastern corner', 9)} for <strong>Al Bhed Primer Vol. I</strong>.</li>
<li>Speak to the Al Bhed man on the left side of the deck to receive <strong>Potion ×3</strong>. Collect these gifts before diving back into the water.</li>
<li>Speak to the Al Bhed girl at the south end of the deck to begin the salvage operation. Dive and follow the chain down towards the underwater ruins. Steal Grenades from Piranhas along the way if you want a supply.</li>
</ol>
<details class="zone-detail"><summary>Optional · Farm Grenades</summary>
<p>Before entering the underwater ruins, you can stay in the water near the salvage ship and steal Grenades from Piranhas. Climb back aboard to heal and save when needed. Continue along the chain when you are ready.</p>
<p>Collecting up to 99 is optional. You can sell them in Besaid for early Gil or keep them for Rikku to use later.</p>
</details>
<h5>Underwater Ruins · Salvage operation</h5>
<ol class="route-steps" start="12">
<li>Enter the underwater ruins and use the Save Sphere if needed. Examine the nearby control to open the door. Follow the passage to the far end and activate the machinery, then return towards the entrance.</li>
<li>Fight Tros when it appears on the return route.</li>
</ol></div>'''
    zone = zone.replace(table.group(), walkthrough, 1)
    zone = zone.replace('<p>Explore the road to the stadium before moving on. After the opening scenes, search the Submerged Ruins for every chest and the materials needed to light the fire. Collect the salvage ship gifts before diving into the water again.</p>', '', 1)
    zone = zone.replace('<p class="notice"><strong>Challenge exception</strong> — Auron’s opening Overdrive is forced. Use it when the game requires it.</p>', '', 1)
    zone = re.sub(r'<p class="notice"><strong>Before lighting the fire</strong>.*?</p>', '', zone, count=1, flags=re.S)
    zone = re.sub(r'<details class="zone-detail"><summary>Optional · Farm 99 Grenades</summary>.*?</details>', '', zone, count=1, flags=re.S)
    zone = re.sub(r'<p>The Al Bhed Compilation Sphere is also on the western platform\..*?</p>', '', zone, count=1, flags=re.S)

    templates = '<div class="opening-image-templates" hidden>' + ''.join(
        f'<template id="opening-image-{index}">{figure}</template>'
        for index, figure in enumerate(figures)
    ) + '</div>'
    zone = zone.replace('</section>', templates + '</section>', 1)
    page = page[:start] + zone + page[end:]

    page = page.replace('</style>', '''
    .zone-quick-read{border:1px solid var(--line);border-left:4px solid var(--gold);border-radius:8px;background:#172c3e;padding:.8rem 1.1rem;margin:1rem 0 1.5rem;max-width:78ch}
    .zone-quick-read h4{margin:.1rem 0 .5rem}.zone-quick-read ul{margin:.4rem 0;padding-left:1.35rem}.zone-quick-read p{margin:.7rem 0 0}
    .opening-route{max-width:78ch}.opening-route h5{font-size:1.12rem;margin:1.5rem 0 .55rem}.route-steps{padding-left:1.65rem;margin:.5rem 0 1.4rem}.route-steps li{padding-left:.3rem;margin:0 0 1rem}.route-steps li::marker{color:var(--gold);font-weight:700}
    .pickup-image{font:inherit;color:var(--aqua);background:none;border:0;border-bottom:1px dotted currentColor;padding:0;cursor:zoom-in;text-align:left}
    .pickup-image:hover{color:#fff;border-bottom-style:solid}.pickup-image:focus-visible{outline:2px solid var(--gold);outline-offset:3px}
    dialog.opening-image-viewer{width:min(94vw,1100px);max-height:92dvh;overflow:auto;background:#102131;color:var(--ink);border:1px solid var(--line);border-radius:10px;padding:1rem}
    dialog.opening-image-viewer::backdrop{background:#050c16d9}
    .opening-image-viewer .close-opening-image{display:block;margin:0 0 .7rem auto;background:#223348;color:white;border:1px solid var(--line);border-radius:6px;padding:.3rem .75rem;cursor:pointer;font-size:1.35rem;line-height:1}
    .opening-image-viewer figure{margin:0}.opening-image-viewer .marked-map{display:block;position:relative;width:fit-content;margin:auto}.opening-image-viewer img{display:block;max-width:100%;height:auto;margin:auto}.opening-image-viewer figcaption{margin-top:.6rem}
    .opening-image-preview{position:fixed;z-index:20;max-width:min(360px,45vw);padding:.35rem;background:#102131;border:1px solid var(--line);border-radius:7px;box-shadow:0 8px 24px #000a;pointer-events:none}
    .opening-image-preview[hidden]{display:none!important}.opening-image-preview .marked-map{position:relative;display:block}.opening-image-preview img{display:block;max-width:100%;max-height:240px;object-fit:contain}
    @media(hover:none){.opening-image-preview{display:none}}
    </style>''', 1)

    script = '''<dialog class="opening-image-viewer" aria-label="Pickup location image"><button type="button" class="close-opening-image" aria-label="Close image">×</button><div class="opening-image-content"></div></dialog>
<div class="opening-image-preview" hidden aria-hidden="true"></div>
<script>(() => {
  const viewer = document.querySelector('.opening-image-viewer');
  const content = viewer.querySelector('.opening-image-content');
  const preview = document.querySelector('.opening-image-preview');
  let opener = null;
  const figureFor = button => {
    const template = document.getElementById('opening-image-' + button.dataset.openingImage);
    const figure = template.content.querySelector('figure').cloneNode(true);
    const imageButton = figure.querySelector('.map-open');
    const image = imageButton.querySelector('img');
    image.removeAttribute('loading');
    const imageFrame = document.createElement('div');
    imageFrame.className = 'marked-map';
    imageFrame.replaceChildren(...imageButton.childNodes);
    imageButton.replaceWith(imageFrame);
    return figure;
  };
  document.querySelectorAll('.pickup-image').forEach(button => {
    button.addEventListener('click', () => {
      opener = button;
      content.replaceChildren(figureFor(button));
      preview.hidden = true;
      viewer.showModal();
      viewer.querySelector('.close-opening-image').focus();
    });
    button.addEventListener('pointerenter', event => {
      if (event.pointerType !== 'mouse') return;
      const imageFrame = figureFor(button).querySelector('.marked-map');
      preview.replaceChildren(imageFrame);
      const rect = button.getBoundingClientRect();
      preview.style.left = Math.max(8, Math.min(rect.left, innerWidth - 380)) + 'px';
      preview.style.top = (rect.bottom + 12 + 250 < innerHeight ? rect.bottom + 8 : Math.max(8, rect.top - 260)) + 'px';
      preview.hidden = false;
    });
    button.addEventListener('pointerleave', () => { preview.hidden = true; });
  });
  viewer.querySelector('.close-opening-image').addEventListener('click', () => viewer.close());
  viewer.addEventListener('click', event => { if (event.target === viewer) viewer.close(); });
  viewer.addEventListener('close', () => { if (opener) opener.focus({preventScroll:true}); });
  window.addEventListener('scroll', () => { preview.hidden = true; }, true);
})();</script>'''
    page = page.replace('</body>', script + '</body>', 1)
    return page
