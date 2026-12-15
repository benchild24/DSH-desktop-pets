"use strict";

const assert = require("node:assert/strict");
const { it } = require("node:test");
const { createUserTypingDetector, STOP_AFTER_MS } = require("../src/user-typing");

function harness() {
  const h = { t: 0, input: 0, cursor: { x: 0, y: 0 }, events: [] };
  h.det = createUserTypingDetector({
    now: () => h.t,
    readLastInput: () => h.input,
    getCursor: () => ({ ...h.cursor }),
    onStart: () => h.events.push("start"),
    onActive: () => h.events.push("active"),
    onStop: () => h.events.push("stop"),
  });
  h.step = (ms, { key = false, move = false } = {}) => {
    h.t += ms;
    if (key || move) h.input += 1;
    if (move) h.cursor.x += 5;
    h.det._poll();
  };
  h.det._poll();
  return h;
}

it("the second keystroke with a still cursor starts typing, silence stops it", () => {
  const h = harness();
  h.step(50, { key: true });
  assert.deepEqual(h.events, []);
  h.step(50, { key: true });
  assert.deepEqual(h.events, ["start"]);
  h.step(100, { key: true });
  assert.equal(h.events.at(-1), "active");
  h.step(STOP_AFTER_MS + 100);
  assert.equal(h.events.at(-1), "stop");
  assert.equal(h.det.isTyping(), false);
});

it("input that moves the cursor is mouse use, not typing", () => {
  const h = harness();
  for (let i = 0; i < 10; i++) h.step(100, { move: true });
  assert.deepEqual(h.events, []);
});

it("a single click does not start typing", () => {
  const h = harness();
  h.step(100, { key: true });
  h.step(2000);
  h.step(100, { key: true });
  assert.deepEqual(h.events, []);
});
