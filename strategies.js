/* Original summaries of Zzanmato's challenge advice. Formation matches are by enemy composition. */
const stealStrategies=[
["Zu",2185,"Blind Zu, reduce its attack power, slow and poison it. Defend around Sonic Boom; steal while Poison works."],
["Iron Giant",1648,"Power Break and Slow the Giant. Keep Rikku healed and defending before its attack; prepare for Reaper on the fourth turn."],
["2*Buer|Iron Giant",1648,"Clear the Buers with a Grenade or take an initial steal. Power Break and Slow the Giant, then heal and defend while stealing."],
["2*Larva",1659,"Steal from one Larva, then remove that one. Use lightning protection while stealing from the remaining Larva."],
["Qactuar",1666,"Take a quick steal with Rikku. Revive if she falls, and finish the encounter before the fiend flees."],
["2*Qactuar",1666,"Reduce the number of Qactuars with an elemental item first. Steal briefly and be ready to revive Rikku."],
["Gold Element|Aerouge",1672,"Remove other threats and use lightning protection. Keep the active party healthy while Rikku steals."],
["Gold Element|Larva",3333,"Silence the enemies to control their magic. Steal from the target while maintaining Silence."],
["Larva|2*Aerouge",3367,"Use SOS Nulshock protection where available. Remove the Aerouges, Silence the Larva and steal."],
["Gold Element|Buer|Aerouge",1380,"Control the Buer first. Lightning protection reduces the threat from the other two; isolate the desired target before stealing."],
["Melusine|Kusariqqu|Aerouge",1366,"Prioritize Kusariqqu or use a Grenade to isolate it. Its Lightning Breath is dangerous; keep Auron ready and switch Rikku out between turns."],
["Kusariqqu",1678,"Clear accompanying enemies first. Switch Rikku in for a steal, then out before Kusariqqu acts. Keep Auron healthy."],
["Gold Element|Buer|Melusine",3406,"Remove the companions with a Grenade or elemental items. Silence the Gold Element before stealing Electro Marbles."],
["Chimera",1733,"Steal while the Chimera is alive. Keep two other characters healthy enough for Aqua Breath; slowing it helps."],
["Xiphos|2*Wasp",1715,"Remove or disable Xiphos first. The Wasps are safer steal targets; heal Rikku and cure Poison when necessary."],
["Iguion|Murussu|Blue Element",1721,"Use Grenades to remove the physical attackers. Steal Fish Scales from the remaining Blue Element and revive allies as needed."],
["2*Blue Element|Wasp",1721,"Silence the Blue Elements promptly. Keep Silence active while stealing and remove enemies if the party becomes unsafe."],
["Iguion|Murussu|Wasp",1553,"Prioritize Iguion with a Grenade and Wakka. Finish the Wasp with Blizzard if needed; Auron can handle Murussu."],
["Mafdet|Snow Wolf|Ice Flan",2006,"Use Grenades on the physical enemies, then Silence the Flan before finishing it."],
["Evil Eye|Snow Wolf|Ice Flan",2035,"Grenade the Eye. For Sleeping Powder, heal and blind the Wolf while keeping the Flan Silenced; for Arctic Wind, remove the Wolf first."],
["Mafdet|2*Evil Eye",2015,"Use Grenades to clear the Eyes and finish the Mafdet. Avoid lingering in this group."],
["2*Evil Eye|Guado Guardian",1980,"Prioritize the Eyes and use the guide’s offensive items to clear the group. Avoid prolonged steals here."],
["Mafdet|Ice Flan|Guado Guardian",1985,"Control the faster threats first. Silence the Flan and finish the remaining enemies before lingering."],
["2*Snow Wolf|Guado Guardian",1992,"Prioritize removing the Wolves and avoid extended exposure to the Guardian."],
["Zu|",2185,"Blind, Power Break, Slow and Poison Zu. Defend before Sonic Boom and steal while it is controlled."],
["Sand Worm",2254,"Poison and put the Worm to sleep. Reapply Sleep immediately when it wakes while stealing Shadow Gems."],
["Sand Wolf|Alcyone|Mushussu",2232,"Grenade the group, use Fire on Alcyone and remove Mushussu. Blind the Wolf before stealing Sleeping Powders."],
["2*Alcyone|Sand Wolf",2241,"Clear the Alcyones with a Grenade and Fire, then blind the Wolf. Steal while it is blinded."],
["3*Sand Wolf|Chest",2202,"Use Grenades to control the Wolves. The guide treats chest stealing as optional."],
["2*Alcyone|Mushussu",2205,"Use Grenades to weaken the group and finish Mushussu with Auron if it survives."],
["2*Mech Guard",2173,"Switch in Rikku and steal from each Guard before finishing the battle."],
["2*Mech Guard|Mech Gunner",2176,"Steal from one Guard and the Gunner, then take the remaining Guard on Rikku’s next turn."],
["Phlegyas|2*Remora",2520,"Blind the group, remove the Remoras with Petrify and put Phlegyas to sleep before stealing. Maelstrom and Sonic Wave are dangerous."],
["2*Octopus",2527,"Blind both with a Smoke Bomb, steal and finish with Petrify when ready."],
["2*Phlegyas",2531,"Put both to sleep before stealing. Blind and use a Grenade to finish when ready."],
["2*Remora|2*Sahagin",2535,"Use a Smoke Bomb to remove the Sahagin and blind the Remoras. Steal briefly, then petrify the Remoras."],
["2*Sahagin|Octopus",2540,"Use a Smoke Bomb to clear the Sahagin and control the Octopus. Steal before petrifying it."],
["2*YAT-99|YKT-63",2605,"Use a Shadow Gem and Water Gem on YKT-63. The guide warns that ranged YAT attacks are lethal; prioritize reaching close combat."],
["YAT-99|2*YKT-63",2614,"Very risky. Use Shadow and Water Gems to remove the YKTs while leaving the YAT alive to avoid Eject. Follow with another Water Gem if needed."],
["YKT-63|2*Flamethrower Monk",2625,"Sleep the Monks and blind the YKT. Keep a Monk alive until the YKT is removed to avoid Eject; use single-target items."],
["2*Coeurl",2864,"Sleep the Coeurls and use Poison Fangs if needed. The guide advises against farming Mana Springs here."],
["Coeurl|2*Mech Scouter",2870,"Steal from each Scouter, reviving when necessary. Control or remove the Coeurl once the machines are dealt with."],
["2*Chimera Brain",2876,"The guide favors a Petrify Grenade for this dangerous pair. Avoid prolonged exposure."],
["2*Nebiros|Skoll|Mech Scouter",2880,"Put the beasts to sleep, steal from the Scouter, then use the sleeping window for Dream Powder steals from Skoll."],
["Skoll|Flame Flan|Mech Scouter",2885,"Sleep the beasts, steal from the Scouter, then collect from Skoll and the Flan. Silence the Flan when it wakes."],
["2*Anacondaur",2890,"Use sleep and Poison Fangs to control both. Steal Petrify Grenades while avoiding Sonic Tail."],
["Nebiros|Shred|Flame Flan",2912,"Silence the Flan and blind or remove Shred. Keep Rikku healthy against the fast Nebiros, then steal Poison Fangs."],
["Ogre|2*Skoll",2904,"Sleep the group and steal from Skoll. Use a Grenade to finish the Skolls and a touch weapon on Ogre."],
["Malboro",3000,"The guide warns about Bad Breath when repeatedly targeted. Plan a quick finish and track its action timing."],
["3*Thorn",3506,"Put the Thorns to sleep and steal Silence Grenades during the safe window."],
["Nidhogg|2*Dark Element",3515,"Sleep Nidhogg and Silence the Dark Elements first. Remove the Elements, then steal Gold Hourglasses from Nidhogg."],
["Imp|Epaaj|Mech Hunter",3522,"Silence the group and steal from the Gunner. Revive as needed and remove Epaaj with a Farplane Shadow."],
["Mech Leader|2*Mech Defender",3600,"Switch in Rikku and steal from the Leader and Defenders in turn."],
["2*Grat|Grenade",3604,"Sleep the Grats and blind the Grenade. Poison the Grenade and monitor its HP before finishing."],
["2*Grat|Bashura",3612,"Sleep the Grats and poison Bashura. Work on the targets while their status effects hold."],
["2*Grenade|Imp",3617,"Blind the Grenades and remove the Imp quickly with Water. Reapply Darkness if it wears off."],
["Bandersnatch|Nidhogg|Mech Leader",3626,"Sleep both beasts, steal from the Leader and then handle Bandersnatch and Nidhogg individually."],
["Behemoth",3764,"Sleep and poison Behemoth, then steal Ethers while Poison reduces its HP. Zombie plus Phoenix Down is another finishing option."],
["Dark Flan",3770,"Steal Star Curtains while managing Flare and Drain. Silence or use a Candle of Life to end the threat."],
["Grendel|Ahriman",3779,"A Petrify Grenade is the guide’s quick solution. Sleep and Poison are alternatives when preserving the targets."],
["YAT-97|2*Fallen Monk",3881,"Use Phoenix Downs on the undead Monks, then finish the YAT with a Fire Gem."],
["YKT-11|2*Fallen Monk",3886,"Sleep the Monks and blind the YKT. Use single-target elemental items on YKT, then steal Candle of Life from the Monks."],
["Defender Z",3894,"Blind Defender Z and use a Candle of Life. Steal Lunar Curtains while Doom takes effect; revive allies if needed."],
["2*Fallen Monk|Fallen Monk",3912,"Sleep the Monks and steal Candle of Life. Phoenix Downs finish the undead when ready."]

["Dinonix|Yellow Element|Killer Bee",512,"Watch for Petrify from Dinonix. Remove the Bee with Wakka, finish Dinonix with Tidus and Kimahri, then have Lulu handle the Element."],
["Dinonix|Killer Bee",518,"Focus Tidus and Kimahri on Dinonix while Wakka handles the Bee."],
["Dinonix|Yellow Element",521,"Use Tidus and Kimahri on Dinonix; let Lulu remove the Element."],
["2*Floating Eye|Bomb",683,"Have Wakka try to poison an Eye and use Thunder to finish it. Revive promptly if confusion or the Bomb causes trouble."],
["Mi’ihen Fang|Floating Eye|White Element",690,"Remove the Fang quickly with Tidus and Wakka. Use Fire and Lancet on the Element; heal or revive as needed."],
["Bomb",697,"Use repeated Blizzard on the Bomb and heal Lulu if necessary."],
["3*Bomb",700,"Use SOS Nulblaze if available. Focus one Bomb at a time and watch for Self-Destruct."],
["2*Bomb|Dual Horn",705,"Blind the Dual Horn immediately. Poison it and defend before its next unblinded attack; SOS Nulblaze helps against the Bombs."],
["Mi’ihen Fang|White Element|Raldo",714,"Combine Tidus and Lancet on the Fang, use Auron on Raldo, and Fire plus Lancet on the Element."],
["Mi’ihen Fang|Floating Eye|Raldo",719,"Control the Eye with Wakka and Lulu. Have Auron remove Raldo and Tidus finish the Fang with Lancet support."],
["Floating Eye|White Element|Raldo",725,"Wakka and Lulu handle the Eye, Auron takes Raldo, and Fire plus Lancet removes the Element."],
["2*Bomb|Thunder Flan",808,"Focus the Flan with Water, attacks and Lancet before finishing the Bombs. Keep Auron ready to absorb a bad turn."],
["Thunder Flan|Floating Eye|Vouivre",815,"Use Wakka’s lightning weapon on the Eye, Water on the Flan and Auron on Vouivre."],
["2*Dual Horn|Vouivre",821,"Blind both Dual Horns with Wakka while Auron removes Vouivre. Poison the Horns and defend as needed."],
["Vouivre|Thunder Flan|Ipiria",828,"Prioritize the fast Ipiria. Use Water on the Flan and Auron on Vouivre."],
["Vouivre|Ipiria|Floating Eye",833,"Tidus handles Ipiria, Wakka uses a lightning weapon on the Eye, and Auron removes Vouivre."],
["Garuda",890,"Blind Garuda with Wakka, reduce its attack power and poison it while healing as needed."],
["Lamashtu|Red Element|Gandarewa",899,"Remove the non-casters quickly and use Tidus against the fire casters."],
["Raptor|Red Element|Gandarewa",899,"Remove the non-casters quickly and use Tidus against the fire casters."],
["Raptor|Red Element|Funguar",899,"Remove the non-casters quickly and use Tidus against the fire casters."],
["Funguar|Red Element|Gandarewa",899,"Remove the non-casters quickly and use Tidus against the fire casters."],
["2*Funguar|Garuda",909,"Leave the Funguars alone initially. Blind and poison Garuda, healing and defending until it falls. Pollen makes early attacks on the Funguars risky."],
["Ochu|Garm",1125,"Remove Garm with Wakka and Tidus first. Heal after Poison Claw and try to petrify Ochu."],
["Ochu|2*Bite Bug",1129,"Use Blizzard on one Bite Bug and Lancet plus Wakka on the other. Try to petrify Ochu and heal when needed."],
["Bunyip|Garm|Bite Bug",1133,"Use Blizzard on Bite Bug, Auron and Kimahri on Bunyip, then Tidus and Wakka on Garm."],
["2*Gandarewa|Funguar",1137,"Use Water and Wakka to remove a Gandarewa. Keep fire protection or healing available against Funguar."],
["Bite Bug",1278,"The guide favors stealing from Bite Bugs alongside a treasure chest. Weaken the Bug carefully with Lancet before stealing."],
["Basilisk|Funguar|Funguar",1294,"This group is risky. Clear the other fiends before stealing from Funguar; its Pollen can punish attempts. Keep fire protection ready."],
["2*Exoray|Ahriman",4654,"The guide uses Sleep and Poison to control the Exorays for capture. Keep the status effects active and monitor HP."],
["2*Gemini",4668,"Use Sleep and Poison, then remove Poison before it finishes the targets. Lower their HP carefully for capture."],
["Adamantoise",4657,"Sleep and poison Adamantoise. Reapply Sleep when needed, cure Poison before it kills the target, then reduce HP carefully."],
["3*Ahriman",4664,"The guide favors a Petrify Grenade to end this group quickly."],
["2*Exoray|Ahriman",4654,"Use Sleep and Poison to control the Exorays for capture."],

];
function stealSignature(names){
  const counts=new Map();
  for(let n of names){n=n.trim().toLowerCase().replace(/[’']/g,"'");counts.set(n,(counts.get(n)||0)+1)}
  return [...counts].sort(([a],[b])=>a.localeCompare(b)).map(([n,c])=>(c>1?c+'*':'')+n).join('|');
}
const stealStrategyIndex=new Map(stealStrategies.filter(Boolean).map(([key,line,summary])=>{
  let names=key.split('|').filter(Boolean).flatMap(s=>{let m=s.match(/^(\d+)\*(.*)$/);return m?Array(Number(m[1])).fill(m[2]):[s]});
  return [stealSignature(names),{line,summary}];
}));

// Related advice is explicitly labelled with its original party.
function relatedStealStrategy(enemy,members){
  const target=stealSignature([enemy]), current=stealSignature(members).split('|');
  let best=null, score=-1;
  for(const [signature,plan] of stealStrategyIndex){
    const parts=signature.split('|');
    const contains=parts.some(p=>p===target||p.replace(/^\d+\*/,'')===target);
    if(!contains)continue;
    const overlap=parts.filter(p=>current.includes(p)).length;
    if(overlap>score){score=overlap;best={...plan,party:parts.join(' + ')}}
  }
  return best;
}
