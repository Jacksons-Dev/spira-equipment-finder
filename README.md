# Spira Equipment Finder

Find equipment drops in Final Fantasy X HD Remaster. Search for abilities,
compare enemies by zone and inspect complete equipment combinations.

## Find equipment

1. Open the **Equipment search** page.
2. Under **Required abilities**, type an ability name and select its checkbox.
   You can also press Enter after typing an exact name. Spaces are ignored,
   so `lightning strike` finds Lightningstrike.
3. Select more abilities to find equipment containing **all** of them.
4. Use the other filters to narrow results by enemy, equipment type,
   character, total slots or empty slots.
5. Results update automatically. Use the × on a selected ability to remove
   it, **Clear all** to remove all abilities, or **Reset filters** to start over.

## Browse zones and enemies

Results appear in approximate story order. Open a zone to see its matching
enemies. Several zones can stay open for comparison. **Expand visible zones**
opens the current set, and **Collapse all** closes them.

Open an enemy to see its reference-scenario drop percentage and complete
equipment outcomes, including abilities that can appear together. An enemy
may appear in more than one zone. **Location unverified** contains enemies
without a mapped field encounter, which may include scripted or test battles.

## Understand the percentages

- **Per kill** includes the possibility that no equipment drops.
- **Of all drops** is the share of equipment drops represented by that outcome.
- **Selected character** applies the character filter. **Any character** ignores
  that filter while keeping the other equipment requirements.
- **Base drop** is the equipment-drop rate in the reference scenario before
  applying the equipment filters.

The percentages use a defined 4,096-case reference scenario. They are useful
for comparison and can differ from your actual save or battle history. Open
**Probability reference** for more detail.

## Gameplay conditions

Select the party members and killing character that match your situation.
These settings affect who can receive equipment. The global drop override is
an experimental setting whose runtime activation is unresolved.

**Include unverified pool alternatives** shows combinations allowed by the
equipment pools that did not appear in the reference scenario. Their
reachability and probability remain unverified.

## Using a phone

Tap **Filters** to change your search, then **Show results** to return.
Use **Jump to zone** or the page controls to browse zones. Equipment outcomes
are shown as cards, with page controls for longer lists.

## About

Spira Equipment Finder is an unofficial fan research tool. Final Fantasy X and
its game data belong to their respective rights holders. Zone associations
come from encounter tables, and access may depend on story progress.

## Challenge guide

Open `challenge-guide/` from the site navigation. Editable source and rebuild instructions are in `guide-source/README.md`.
