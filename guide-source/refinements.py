import re


def refine_opening_and_besaid(page):
    def update_zone(number, transform):
        nonlocal page
        page = re.sub(rf'(<section id="zone-{number}"[^>]*>)(.*?)(</section>)',
                      lambda m: m[1]+transform(m[2])+m[3], page, count=1, flags=re.S)

    def equipment(rows):
        body = ''.join(f'<tr><td>{name}</td><td>{weapon}</td><td>{armour}</td></tr>'
                       for name,weapon,armour in rows)
        return ('<h5>Suggested equipment</h5><div class="table-wrap"><table>'
                '<thead><tr><th>Character</th><th>Weapon</th><th>Armour</th></tr></thead>'
                f'<tbody>{body}</tbody></table></div>')

    defence = 'Defence +% or Magic Defence +%'
    standard = equipment([(name,weapon,defence) for name,weapon in
        [('Tidus','Strength +%'),('Yuna','Rod of Wisdom (mandatory)'),
         ('Wakka','Any available'),('Lulu','Magic +%'),('Kimahri','Strength +%')]])
    ship = equipment([(name,weapon,defence) for name,weapon in
        [('Tidus','Brotherhood'),('Yuna','Rod of Wisdom'),('Wakka','Any available'),
         ('Lulu','Magic +%'),('Kimahri','Strength +%')]])

    def opening(s):
        s = s.replace('Auron’s forced Overdrive is an exception to the challenge rules.', '')
        s = s.replace('<h4>Items to pick up</h4>',
            '<p class="notice"><strong>Challenge exception</strong> — Auron’s opening Overdrive is forced. '
            'Use it when the game requires it.</p><h4>Items to pick up</h4>')
        s = s.replace('You can sell them for early Gil or keep them for Rikku to use while farming other items.',
            'You can sell them in Besaid for early Gil or keep them for Rikku to use while farming other items.')
        return s

    def besaid(s):
        s = s.replace('It has Magic +5%, Magic +3% and Sensor.</li>',
            'It has Magic +5%, Magic +3% and Sensor. Equip it to Yuna immediately.</li>')
        s = s.replace('<h4>Leaving the Village</h4>',
            '<p class="notice"><strong>Mandatory equipment</strong> — Equip the Rod of Wisdom to Yuna.</p>'
            '<h4>Leaving the Village</h4>')
        s = s.replace('<h4>Garuda', standard+'<p>Use any available equipment when the suggested modifiers are unavailable.</p>'
            '<h4>Garuda')
        s = s.replace('<h4>Besaid Docks</h4>',
            '<h4>Besaid fiends</h4><p class="notice party-banner"><strong>Starting party</strong> · Tidus · Wakka · Lulu</p>'
            '<div class="table-wrap"><table><thead><tr><th>Fiend</th><th>Approach</th></tr></thead><tbody>'
            '<tr><td>Dingo</td><td>Tidus’s basic attack.</td></tr>'
            '<tr><td>Condor</td><td>Wakka’s basic attack.</td></tr>'
            '<tr><td>Water Flan</td><td>Lulu’s Thunder.</td></tr></tbody></table></div>'
            '<p>Restore Tidus, Wakka and Lulu after each random encounter.</p><h4>Besaid Docks</h4>')
        s = s.replace('If you farmed and sold Grenades in Besaid, donate',
            'If you farmed Grenades beside the salvage ship earlier and sold them in Besaid, donate')
        s = s.replace('If you did not farm them or kept them, donate',
            'If you did not farm them or kept them, donate')
        s = s.replace('<h4>S.S. Liki · Boss Guides</h4>',
            '<h4>S.S. Liki · Boss Preparation</h4><p class="notice party-banner"><strong>Starting party</strong> · Tidus · Wakka · Lulu</p>'
            +ship+'<p>Have Tidus and Wakka ready for the underwater fight after Sin’s Fin.</p>'
            '<h4>S.S. Liki · Boss Guides</h4>')
        s = s.replace('Switch in Yuna to heal anyone who needs it. If nobody needs healing,',
            'Switch in Yuna to heal Lulu or Wakka after Spines hits them. If nobody needs healing,')
        s = s.replace('<p><strong>HP</strong> 2,000</p>\n    <ol><li>Use Wakka’s Dark Attack',
            '<p><strong>HP</strong> 2,000</p><p class="notice party-banner"><strong>Starting party</strong> · Tidus · Wakka</p>\n    <ol><li>Use Wakka’s Dark Attack')
        return s

    update_zone(1, opening)
    update_zone(2, besaid)
    page = page.replace('Version 0.12 · Working draft','Version 0.13 · Working draft')
    page = page.replace('<tbody><tr><td>0.12 · Draft',
        '<tbody><tr><td>0.13 · Draft</td><td>Highlighted the opening exception and refined Besaid’s party, equipment, fiend and donation notes.</td></tr><tr><td>0.12 · Draft')
    return page
