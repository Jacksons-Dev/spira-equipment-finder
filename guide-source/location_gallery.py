import json
import re
from html import escape
from pathlib import Path
from location_supplement import supplemented_locations


def add_location_galleries(page):
    manifest = supplemented_locations()
    for zone, entries in manifest.items():
        figures = []
        for entry in entries:
            filename, label, source = entry[:3]
            provider = entry[3] if len(entry) > 3 else 'Jegged'
            options = entry[4] if len(entry) > 4 else {}
            ring = ''
            if 'ring' in options:
                x,y = options['ring']
                ring = f'<span class="item-ring" style="left:{x}%;top:{y}%" aria-hidden="true"></span>'
            note = ' · ' + escape(options['note']) if 'note' in options else ''
            label = escape(label)
            attribution = f'<a href="{source}">{provider}</a>' if source else provider
            figures.append(
                f'<figure><button class="marked-map map-open" type="button" aria-label="Enlarge {label}">'
                f'<img loading="lazy" src="guide-images/{filename}" alt="{label}">{ring}'
                f'</button><figcaption>{label} · {attribution}{note}</figcaption></figure>'
            )
        gallery = ('<details class="zone-detail location-gallery"><summary>Images · Item locations</summary>'
                   '<p class="map-key-note">Full game screens show the minimap where available. '
                   'The opening ticket dialogue is shown without one. The written route covers gifts and purchases.</p>'
                   + ''.join(figures) + '</details>')

        def replace_zone(match):
            body = match.group(2)
            pattern = r'<details\b[^>]*>\s*<summary>Images\b.*?</details>'
            inserted = False
            def replace_gallery(_):
                nonlocal inserted
                if inserted:
                    return ''
                inserted = True
                return gallery
            body = re.sub(pattern, replace_gallery, body, flags=re.S)
            if not inserted:
                body = gallery + body
            return match.group(1) + body + match.group(3)

        page = re.sub(rf'(<section id="zone-{zone}"[^>]*>)(.*?)(</section>)',
                      replace_zone, page, count=1, flags=re.S)
    page = page.replace('</style>', '''
      .location-gallery .marked-map {width:100%;max-width:100%}
      .location-gallery .marked-map img {width:100%;height:auto}
      .item-ring {position:absolute;transform:translate(-50%,-50%);width:4%;aspect-ratio:1;border:3px solid #ff2727;border-radius:50%;box-shadow:0 0 2px #fff;pointer-events:none}
      dialog.map-viewer {width:min(95vw,1600px)}
      .map-viewer .marked-map {width:100%;max-width:100%}
    </style>''')
    page = page.replace('Version 0.24 · Working draft','Version 0.26 · Working draft')
    page = page.replace('<tbody><tr><td>0.24 · Draft',
                        '<tbody><tr><td>0.26 · Draft</td><td>Expanded item screenshots, restored the ticket and 200 Gil locations, and marked the Besaid Primer.</td></tr><tr><td>0.25 · Draft</td><td>Replaced item maps with full-screen game screenshots showing the minimap.</td></tr><tr><td>0.24 · Draft')
    return page
