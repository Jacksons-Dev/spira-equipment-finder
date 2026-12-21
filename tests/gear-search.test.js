const test=require('node:test');
const assert=require('node:assert/strict');
require('../gear-names.js');
require('../engine.js');
const data=require('../data/equipment.json');
const engine=SpiraEngine.create(data);

test('names reflect the owner and complete equipment',()=>{
  assert.equal(SpiraGearNames.nameFor(0,'weapon',1,[38]),'Lightning Steel');
  assert.notEqual(SpiraGearNames.nameFor(1,'weapon',1,[38]),'Lightning Steel');
  assert.notEqual(SpiraGearNames.nameFor(0,'weapon',2,[30,38]),'Lightning Steel');
});

test('gear search returns named outcomes and combines with ability filters',()=>{
  const q='gear=lightning+steel&kind=weapon&character=0&killer=0&ability=38';
  const enemies=engine.request('/api/search?'+q);
  assert.ok(enemies.length>0);
  for(const e of enemies){
    const result=engine.request('/api/outcomes/'+e.id+'?'+q);
    assert.ok(result.outcomes.length>0);
    for(const o of result.outcomes){
      assert.equal(o.gear_name,'Lightning Steel');
      assert.equal(o.character,0);
      assert.ok(o.abilities.includes(38));
    }
  }
  assert.equal(engine.request('/api/search?gear=NoSuchGear').length,0);
});

test('ability-only results include names for all outcomes',()=>{
  const q='ability=38';
  const enemies=engine.request('/api/search?'+q);
  assert.ok(enemies.length);
  const result=engine.request('/api/outcomes/'+enemies[0].id+'?'+q);
  assert.ok(result.outcomes.length);
  assert.ok(result.outcomes.every(o=>typeof o.gear_name==='string'&&o.gear_name.length));
});

test('typing an ability filters results before selection',()=>{
  const typed=engine.request('/api/search?abilityText=lightningstrike');
  const selected=engine.request('/api/search?ability=38');
  assert.deepEqual(typed,selected);
  assert.equal(engine.request('/api/search?abilityText=nosuchability').length,0);
  assert.ok(engine.request('/api/search?abilityText=lightning').length>=typed.length);
});
