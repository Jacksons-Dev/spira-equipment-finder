import re
from html import escape


def add_djose_return(page):
    def table(headers, rows):
        return ('<div class="table-wrap"><table><thead><tr>'
                + ''.join(f'<th>{h}</th>' for h in headers)
                + '</tr></thead><tbody>'
                + ''.join('<tr>' + ''.join(f'<td>{v}</td>' for v in row) + '</tr>' for row in rows)
                + '</tbody></table></div>')

    targets = table(['Item', 'Fiend', 'Target'], [
        ('Petrify Grenade', 'Basilisk', '<strong>20</strong>'),
        ('Silence Grenade', 'Funguar', '<strong>10</strong>'),
        ('Smoke Bomb', 'Simurgh', '<strong>10</strong>'),
    ])
    gear = table(['Character', 'Weapon', 'Armour'], [
        ('Tidus', 'Stunning Steel · Lightning Steel after Slow is applied', 'Nulblaze Shield'),
        ('Yuna', 'Rod of Wisdom', '<strong>Soft Ring</strong>'),
        ('Wakka', 'T.K.O.', 'Lucid Armguard or Danger Armguard'),
        ('Lulu', 'Magic +% weapon', 'Tough Bangle'),
        ('Kimahri', 'Hunter’s Spear or Stonetouch if obtained', 'Red Armlet'),
        ('Auron', '<strong>Sentry</strong>', 'Serene Bracer or Defence / Magic Defence modifiers'),
        ('Rikku', 'Stonetouch if obtained, otherwise any available', 'Yellow Targe or best available defensive armour'),
    ])
    fiends = table(['Fiend', 'Approach'], [
        ('Basilisk', 'Steal with Rikku. Apply Slow, Poison and Darkness as needed. Keep Yuna available to cure petrification.'),
        ('Funguar', 'Steal Silence Grenades once the other enemies are dealt with. Finish with Lulu’s Fire or another strong attack.'),
        ('Simurgh', 'Steal Smoke Bombs with Rikku. Finish with Wakka’s accurate attacks or Lulu’s Fire.'),
        ('Bite Bug', 'Use Lulu’s Blizzard or Wakka.'),
        ('Garm', 'Use Wakka or exploit Fire and Lightning weaknesses.'),
        ('Bunyip', 'Use Auron or Kimahri’s piercing attacks, or Lulu’s Water or Blizzard.'),
        ('Gandarewa', 'Use Wakka or Lulu’s Water.'),
        ('Snow Flan', 'Use Lulu’s Fire.'),
        ('Lamashtu', 'Use Auron or Kimahri. Watch for party-wide Ice damage.'),
        ('Raptor', 'Use an accurate attacker or exploit its Ice weakness.'),
    ])
    formations = table(['Formation', 'Approach'], [
        ('Basilisk + 2 Funguars', '<strong>High danger.</strong> Leave both Funguars untouched. Slow the Basilisk with Stunning Steel, apply Poison or Darkness as useful, and steal with Rikku. Heal or cure petrification with Yuna. Once the Basilisk dies, steal from the Funguars individually.'),
        ('2 Basilisks', 'Apply Slow and Poison where possible. Keep Yuna’s Soft Ring equipped and cure petrification immediately. Steal with Rikku on spare turns.'),
        ('2 Gandarewas + Funguar', 'Remove the Gandarewas with Wakka or Water. Steal from the Funguar once it is alone.'),
        ('Garm + Bunyip + Simurgh', 'Deal with the faster enemies first. Steal from Simurgh before finishing it, then clear the remaining enemies.'),
        ('2 Bite Bugs + Basilisk', 'Remove the Bite Bugs quickly with Blizzard or Wakka. Slow the Basilisk and use Rikku’s remaining turns to steal.'),
    ])
    checks = ['Petrify Grenade ×20', 'Silence Grenade ×10', 'Smoke Bomb ×10',
              'Additional Stonetouch weapon for Rikku or Kimahri (optional)']
    checklist = ''.join(f'<label><input type="checkbox"> {escape(c)}</label>' for c in checks)
    section = '''<section id="zone-10" class="walkthrough-page"><h3>Djose Highroad (Pt 2)</h3>
    <p>Return from Guadosalam through the Moonflow to collect items with Rikku.</p>
    <h4>Farming targets</h4>TARGETS
    <p class="notice"><strong>Optional equipment alert</strong> — If a Basilisk drops a Stonetouch weapon for Rikku or Kimahri, keep it. Another character able to petrify enemies can make later encounters safer. The recipient is random.</p>
    <p class="notice party-banner"><strong>Starting party</strong> · Rikku · Auron · Yuna</p>
    <p class="notice"><strong>Restore this formation after every encounter.</strong> Auron’s Sentry provides Initiative and prevents normal random ambushes. Yuna heals and has Stoneproof with the Soft Ring. Rikku steals.</p>
    <h4>Suggested equipment</h4>GEAR
    <ul><li><strong>Yuna</strong> — Stoneproof protects her against Basilisk’s petrification.</li>
    <li><strong>Tidus</strong> — Nulblaze Shield provides Fire protection at critical HP.</li>
    <li><strong>Wakka</strong> — T.K.O. can petrify susceptible enemies. Basilisks are immune.</li>
    <li><strong>Auron</strong> — Keep Sentry equipped.</li>
    <li><strong>Rikku</strong> — Prioritise stealing. Stonetouch is optional.</li></ul>
    <details class="zone-detail"><summary>Fiend information and combat approaches</summary>FIENDS</details>
    <details class="zone-detail"><summary>Random encounter formations</summary>
    <p>Funguars can counter actions with Pollen, which can put the party to sleep. Avoid provoking them while another dangerous enemy remains.</p>
    FORMATIONS</details>
    <p>Once the targets are reached, return through the Moonflow and continue the story.</p>
    <details class="zone-detail checklist"><summary>Farming checklist</summary><div>CHECKLIST</div></details>
    <p class="map-key-note">References · <a href="https://grayfox96.github.io/FFX-Info/monsters/basilisk">Basilisk data</a> · <a href="https://grayfox96.github.io/FFX-Info/monsters/funguar">Funguar data</a> · <a href="https://grayfox96.github.io/FFX-Info/monsters/simurgh">Simurgh data</a></p>
    </section>'''
    replacements = dict(TARGETS=targets, GEAR=gear, FIENDS=fiends, FORMATIONS=formations, CHECKLIST=checklist)
    section = re.sub(r'\b(' + '|'.join(replacements) + r')\b', lambda m: replacements[m.group()], section)
    page, count = re.subn(r'<section id="zone-10" class="walkthrough-page">.*?</section>', lambda _: section, page, count=1, flags=re.S)
    if count != 1:
        raise ValueError('Djose return section placeholder missing')
    page = page.replace('Djose Highroad (Pt 2) <span class="nav-status ">Pending</span>',
                        'Djose Highroad (Pt 2) <span class="nav-status draft">Draft</span>')
    page = page.replace('Version 0.26 · Working draft', 'Version 0.27 · Working draft')
    page = page.replace('<tbody><tr><td>0.26 · Draft',
                        '<tbody><tr><td>0.27 · Draft</td><td>Added the Djose return farming targets, equipment and combat approaches.</td></tr><tr><td>0.26 · Draft')
    return page
