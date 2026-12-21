const test=require('node:test');
const assert=require('node:assert/strict');
const {estimate}=require('../farming.js');

test('calculates average and confidence targets',()=>{
  const e=estimate(0.05,0.9);
  assert.equal(e.average,20);
  assert.equal(e.required,45);
  assert.equal(estimate(0.05,0.75).required,28);
  assert.equal(estimate(0.05,0.99).required,90);
});
test('uses unrounded reference probabilities',()=>{
  const e=estimate(24/4096,0.9);
  assert.equal(Math.ceil(e.average),171);
  assert.equal(e.required,392);
});
test('handles unavailable and certain outcomes',()=>{
  assert.equal(estimate(0,0.9),null);
  assert.equal(estimate(NaN,0.9),null);
  assert.equal(estimate(0.1,1),null);
  assert.deepEqual(estimate(1,0.9),{average:1,required:1});
});
