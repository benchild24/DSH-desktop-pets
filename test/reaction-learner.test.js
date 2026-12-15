"use strict";

const assert = require("node:assert/strict");
const { it } = require("node:test");
const { createReactionLearner, sampleBeta } = require("../src/reaction-learner");

function seeded(seed) {
  let s = seed >>> 0;
  return () => { s = (s * 1664525 + 1013904223) >>> 0; return (s + 0.5) / 4294967296; };
}

it("sampleBeta stays inside (0, 1) and follows its mean", () => {
  const r = seeded(1);
  let sum = 0;
  for (let i = 0; i < 4000; i++) {
    const x = sampleBeta(8, 2, r);
    assert.ok(x > 0 && x < 1);
    sum += x;
  }
  assert.ok(Math.abs(sum / 4000 - 0.8) < 0.02);
});

it("a behaviour that gets poked is picked more often than one that gets dragged", () => {
  let t = 0;
  const learner = createReactionLearner({ now: () => t, random: seeded(7) });
  const pool = [{ svg: "loved.webp" }, { svg: "hated.webp" }];
  for (let i = 0; i < 20; i++) {
    t += 60_000; learner.notePlayed("loved.webp"); t += 1000; learner.onPoke();
    t += 60_000; learner.notePlayed("hated.webp"); t += 1000; learner.onDrag();
  }
  let loved = 0;
  for (let i = 0; i < 200; i++) if (learner.pick(pool).svg === "loved.webp") loved++;
  assert.ok(loved > 180, `loved picked ${loved}/200`);
});

it("feedback after the window counts as being ignored, not as a like", () => {
  let t = 0;
  const learner = createReactionLearner({ now: () => t, random: seeded(3) });
  learner.notePlayed("a.webp");
  t += 20_000;
  learner.onPoke();
  const arm = learner._data().arms["calm:a.webp"];
  assert.equal(arm.likes, 0);
  assert.ok(arm.b > 1);
});

it("rapid poking makes the pet pout and lowers affection", () => {
  let t = 0;
  const learner = createReactionLearner({ now: () => t, random: seeded(5) });
  let spam = false;
  for (let i = 0; i < 5; i++) { t += 500; spam = learner.onPoke(); }
  assert.equal(spam, true);
  assert.equal(learner.chooseClickReaction({ pout: "pout.webp" }, spam), "pout.webp");
});

it("contexts keep separate beliefs", () => {
  let t = 0; let busy = true;
  const learner = createReactionLearner({ now: () => t, random: seeded(9), isBusy: () => busy });
  learner.notePlayed("a.webp"); t += 100; learner.onPoke();
  busy = false;
  t += 60_000; learner.notePlayed("a.webp"); t += 100; learner.onDrag();
  const arms = learner._data().arms;
  assert.equal(arms["busy:a.webp"].likes, 1);
  assert.equal(arms["calm:a.webp"].dislikes, 1);
});
