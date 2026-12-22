from pathlib import Path
import json


def supplemented_locations():
    manifest = json.loads((Path(__file__).parent / 'location-manifest.json').read_text(encoding='utf-8'))
    for entries in manifest.values():
        for entry in entries:
            entry[2] = entry[2].replace('.html.html','.html')
    labels = {
        20:'Submerged Ruins · 200 Gil',
        35:'Stairwell · Withered Bouquet location',
        39:'Main Hall · Flint location',
        61:'Besaid Valley · Phoenix Down chest',
        62:'Besaid Valley · Hi-Potion',
        64:'Besaid Valley · Antidote ×2',
        66:'Besaid Village · Phoenix Down',
        68:'Besaid Village · Three chests: 400 Gil, Hi-Potion and Potion ×2',
        69:'Besaid Village · Al Bhed Primer II — red ring marks the book',
        118:'Kilika Village · Ether',
        186:'Mi’ihen Highroad · Remedy',
        196:'Mi’ihen North End · Hi-Potion ×2',
        211:'Mushroom Rock Valley · 1,000 Gil',
        213:'Mushroom Rock Valley · Hi-Potion',
        220:'Mushroom Rock Ridge · Serene Bracer',
        221:'Mushroom Rock Ridge · Mega-Potion',
        230:'Djose Highroad · Phoenix Down ×2',
        234:'Djose Highroad · Bright Bangle',
        236:'Djose Temple courtyard · 4,000 Gil',
        240:'Djose Temple inn · Remedy',
        242:'Djose Temple inn · Mega-Potion',
        266:'Djose Temple inn · Switch Hitter',
        274:'Moonflow South Bank Road · X-Potion',
        286:'Moonflow South Wharf · Phoenix Down ×2',
        299:'Moonflow North Bank Road · Mega-Potion',
    }
    def hxc(i):
        source = f'https://www.hxchector.com/wp-content/uploads/2014/04/final_fantasy_x_walkthrough_screenshot{i}.jpg'
        entry = [f'hxc-{i}.webp',labels[i],source,'hXcHector']
        if i == 69:
            entry.append({'ring': [53.2,74.3]})
        return entry
    def add(zone, ids):
        manifest[str(zone)].extend(hxc(i) for i in ids)
    manifest['1'].insert(0,['lady-in-pink.webp','Zanarkand · Woman in pink — offer the tickets for Potion ×2',
                              'https://vorxu.com/final-fantasy-x/walkthrough/zanarkand','Vorxu',
                              {'note':'Opening dialogue screen; the game does not show a minimap here.'}])
    manifest['1'].insert(2,hxc(20))
    manifest['1'][7:7] = [hxc(35),hxc(39)]
    # Replace the less specific Besaid Valley and village references with the requested views.
    manifest['2'] = [e for e in manifest['2'] if e[0] not in ('location-12.webp','location-14.webp')]
    manifest['2'][2:2] = [hxc(i) for i in (62,64,66,68,69)]
    manifest['2'][2:2] = [['besaid-valley-phoenix-down.png', labels[61], '',
                           'User-supplied screenshot']]
    add(3,[118])
    add(5,[186,196])
    add(6,[211,213,220,221])
    add(7,[230,234,236,240,242,266])
    add(8,[274,286,299])
    return manifest
