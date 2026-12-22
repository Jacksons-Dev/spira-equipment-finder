"""Refine the guide's introductory reference sections."""

import re


def improve_intro(page):
    sections = {
        'foreword': '''<section id="foreword"><h2>Foreword</h2>
<p>I have attempted this challenge repeatedly over the years, but Yunalesca has always stopped my progress. I am writing this guide alongside a new run, recording the items I need, the route I take and how I get through each boss.</p>
<p>The walkthrough is a record of that progress. I will add a linked video to each boss guide in future so you can watch how I handled the fight as well as read the steps.</p>
<p>First and foremost, thank you to Zzanmato. His challenge guide introduced me to this run and helped shape this project. I have been unable to find a contact email for him, and I apologise for being unable to reach out directly. Thanks also to the players whose work and discussions made this challenge possible.</p></section>''',
        'contents': '''<section id="contents"><h2>Contents</h2>
<p>A short map of the guide. Use the section navigation to jump between individual walkthrough zones.</p>
<ol class="contents-list"><li><a href="#challenge">About this Challenge</a> — origins, rules and what to expect</li>
<li><a href="#characters">Characters</a> — starting values and combat roles</li>
<li><a href="#equipment">Weapons and Armours</a> — equipment terms and abilities to watch for</li>
<li><a href="#zone-1">Walkthrough</a> — begin with Zanarkand and the Al Bhed Boat</li>
<li><a href="#credits">Credits</a> and <a href="#changelog">Version history</a></li></ol></section>''',
        'challenge': '''<section id="challenge"><h2>About this Challenge</h2>
<p>NSGNSNCNONENNENBB builds on Final Fantasy X’s No Sphere Grid challenge by closing off more of the usual ways to gain power or avoid danger. This guide assumes you have finished the game; story and boss spoilers follow.</p>
<h3>Where it came from</h3>
<p>The rules grew through the FFX challenge community. DarkLocke’s earlier <a href="https://gamefaqs.gamespot.com/ps2/197344-final-fantasy-x/faqs/35097">No Grid / No Summon / No Customize / No Overdrive guide</a> documents the four core restrictions and credits other players’ work. Zzanmato’s later challenge guide brought the wider set of restrictions together and inspired this guide.</p>
<p>The full run has been completed. <a href="https://gamefaqs.gamespot.com/boards/197344-final-fantasy-x/70485371">lpanebianco posted a completion and linked the final fight</a>; later <a href="https://www.youtube.com/watch?v=XSZnIF4P-D4">PrimalLiquid documented a completed run</a>. These are named examples, rather than a complete list of finishers.</p>
<h3>Rules at a glance</h3><dl class="challenge-rules">
<div><dt>NSG · No Sphere Grid</dt><dd>Do not move on the grid or activate nodes.</dd></div>
<div><dt>NS · No Summon</dt><dd>No aeon summons except the four forced uses.</dd></div>
<div><dt>NC · No Customise</dt><dd>Do not customise equipment; fully enhancing Celestial weapons is allowed.</dd></div>
<div><dt>NO · No Overdrives</dt><dd>No Overdrives except Auron’s and Rikku’s forced tutorials.</dd></div>
<div><dt>NE · No Escape</dt><dd>Do not flee battles.</dd></div>
<div><dt>NNE · No No Encounters</dt><dd>Do not equip the No Encounters ability.</dd></div>
<div><dt>NBB · No Blitzball</dt><dd>Do not play Blitzball for rare rewards.</dd></div></dl>
<h3>What to expect</h3>
<p>We will get well acquainted with the Game Over screen. Repeating difficult bosses for a useful equipment drop may also leave us knowing their cutscene dialogue by heart. Saving regularly and checking the conditional turn-based (CTB) order before each action matter far more than they do in a normal run.</p>
<p>With no Sphere Grid growth or customisation, found and purchased equipment, stolen items, party order and careful resource planning do the work. We will capture at least five of every fiend, build supplies for the late game and collect multiple fully enhanced Celestial weapons. Boss attempts and equipment farming can take time; the walkthrough marks the pickups and preparation that keep the run moving.</p></section>''',
        'equipment': '''<section id="equipment"><h2>Weapons and Armours</h2>
<p>Weapons and armour carry auto-abilities rather than inherent attack or defence stats. Because customisation is restricted, the abilities on a shop purchase, chest pickup or enemy drop are the ones we can use. A percentage ability such as Strength +10% or HP +20% changes that character’s corresponding value while equipped.</p>
<h3>Read the ability name</h3><div class="table-wrap"><table><thead><tr><th>Ability family</th><th>What it means</th></tr></thead><tbody>
<tr><td>Elemental Ward / Proof / Eater</td><td>Ward halves damage from that element; Proof prevents it; Eater turns it into healing. Fire Ward and Fireproof, for example, protect against Fire damage at different strengths.</td></tr>
<tr><td>Status Ward / Proof</td><td>A status Ward improves resistance, reducing its chance to land by 50 percentage points. Proof prevents that status. Stoneproof is much safer than Stone Ward when petrification would end a fight.</td></tr>
<tr><td>Touch / Strike</td><td>A Touch weapon has a 50% base chance to inflict its status on a hit; Strike has a 100% base chance. Enemy resistance can reduce either chance, and immunity still wins.</td></tr>
<tr><td>Elemental Strike</td><td>Adds an element to physical attacks. Against a weakness, it can make a basic attack much stronger; against resistance, it may be the wrong weapon.</td></tr>
</tbody></table></div>
<h3>Abilities we will watch for</h3><div class="table-wrap"><table><thead><tr><th>Ability</th><th>Why it matters here</th></tr></thead><tbody>
<tr><td>Initiative / First Strike</td><td>Initiative prevents ambushes and improves pre-emptive odds; First Strike gives its wearer an opening turn, even in an ambush. Sentry and Sonic Steel are important route targets.</td></tr>
<tr><td>Sensor</td><td>Shows an enemy’s HP and elemental weaknesses. Yuna’s early Rod of Wisdom provides it.</td></tr>
<tr><td>Alchemy</td><td>Doubles the healing from recovery items used by its wearer, stretching a limited item supply.</td></tr>
<tr><td>Auto-Med / Auto-Phoenix</td><td>Auto-Med uses an item from your inventory to clear a curable status. Auto-Phoenix uses a Phoenix Down to revive a fallen ally. Both depend on having supplies.</td></tr>
<tr><td>Evade &amp; Counter (E&amp;C)</td><td>Attempts to evade a physical attack and counter it, helping a fragile party survive while dealing damage.</td></tr>
<tr><td>SOS Nul-element</td><td>Grants protection from the named element while the wearer is at critical HP. Check the exact element before a fight.</td></tr>
</tbody></table></div>
<p>We will identify specific gear at the point where it becomes available. Break Damage Limit and Triple Overdrive are not needed for the weapon strategies described here. <a href="https://vorxu.com/final-fantasy-x/auto-abilities">Equipment ability reference</a>.</p></section>'''
    }
    for section_id, replacement in sections.items():
        page, count = re.subn(r'<section id="' + section_id + r'">.*?</section>', lambda _: replacement, page, count=1, flags=re.S)
        if count != 1:
            raise ValueError(f'Missing section: {section_id}')
    page = re.sub(r'(<section id="characters">.*?)(</section>)', r'\1<p>These values are starting references, not fixed damage promises. In each zone, the party and equipment suggestions show who is best placed to attack, heal, steal or absorb a dangerous hit.</p>\2', page, count=1, flags=re.S)
    page = page.replace('<li><a href="#walkthrough">Walkthrough overview</a></li>', '')
    page = page.replace('</style>', '''.contents-list{max-width:72ch;padding-left:1.5rem}.contents-list li{margin:.7rem 0}
    .challenge-rules{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:.7rem;max-width:1000px}
    .challenge-rules>div{border:1px solid var(--line);border-radius:7px;background:#172c3e;padding:.7rem .9rem}
    .challenge-rules dt{color:var(--gold);font-weight:700}.challenge-rules dd{margin:.3rem 0 0}
    </style>''', 1)
    return page
