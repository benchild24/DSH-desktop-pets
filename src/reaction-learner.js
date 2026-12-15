"use strict";

// src/reaction-learner.js — the pet learns which idle behaviours the user
// likes, and picks its expression from how the user has been treating it.
//
// Behaviour choice is a Thompson-sampling bandit: every idle animation is an
// arm with a Beta(likes, dislikes) belief, kept apart for two contexts
// ("busy" = the user typed in the last minute, "calm" otherwise). After a
// behaviour plays, the user's reaction within FEEDBACK_WINDOW_MS is its reward:
//   poke / pet (click reaction)   → like      (+1 to alpha)
//   drag it away                  → dislike   (+1 to beta)
//   throw it (hard landing)       → dislike   (+1.5 to beta)
//   no reaction at all            → weak dislike (+IGNORE_PENALTY to beta)
// Beliefs decay slowly toward the prior so tastes can change.
//
// A separate affection score (-10..10) moves with pokes (+) and drags/throws
// (-) and decides the expression of click reactions: rapid poking makes the
// pet pout, high affection makes it show hearts or get shy.
//
// State is saved to <userData>/reaction-learner.json.

const fs = require("fs");
const path = require("path");

const FEEDBACK_WINDOW_MS = 12_000;
const IGNORE_PENALTY = 0.3;
const DECAY = 0.995;             // applied to an arm's counts each time it is updated
const AFFECTION_MIN = -10;
const AFFECTION_MAX = 10;
const BUSY_WINDOW_MS = 60_000;
const SPAM_WINDOW_MS = 8_000;
const SPAM_POKES = 4;
const SAVE_DEBOUNCE_MS = 2_000;

// ── Beta sampling (Marsaglia–Tsang gamma) ──
function gaussian(random) {
  let u = 0; let v = 0;
  while (u === 0) u = random();
  while (v === 0) v = random();
  return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v);
}
function sampleGamma(shape, random) {
  if (shape < 1) return sampleGamma(shape + 1, random) * Math.pow(random() || 1e-12, 1 / shape);
  const d = shape - 1 / 3; const c = 1 / Math.sqrt(9 * d);
  for (;;) {
    let x; let v;
    do { x = gaussian(random); v = 1 + c * x; } while (v <= 0);
    v = v * v * v;
    const u = random();
    if (u < 1 - 0.0331 * x * x * x * x) return d * v;
    if (Math.log(u) < 0.5 * x * x + d * (1 - v + Math.log(v))) return d * v;
  }
}
function sampleBeta(a, b, random) {
  const x = sampleGamma(a, random); const y = sampleGamma(b, random);
  return x / (x + y);
}

function clamp(v, lo, hi) { return Math.max(lo, Math.min(hi, v)); }

function createReactionLearner(options = {}) {
  const filePath = options.filePath || null;
  const now = options.now || Date.now;
  const random = options.random || Math.random;
  const isBusy = options.isBusy || (() => false);
  const log = options.log || (() => {});

  let data = { version: 1, arms: {}, affection: 0, history: [] };
  if (filePath) {
    try {
      const raw = JSON.parse(fs.readFileSync(filePath, "utf8"));
      if (raw && typeof raw === "object" && raw.arms) data = { ...data, ...raw };
    } catch { /* first run */ }
  }
  let pending = null;           // { file, context, startedAt }
  let pokeTimes = [];
  let saveTimer = null;

  function save() {
    if (!filePath || saveTimer) return;
    saveTimer = setTimeout(() => {
      saveTimer = null;
      try {
        fs.mkdirSync(path.dirname(filePath), { recursive: true });
        fs.writeFileSync(filePath, JSON.stringify(data, null, 2));
      } catch (err) { log("save failed: " + (err && err.message)); }
    }, SAVE_DEBOUNCE_MS);
  }

  function arm(file, context) {
    const key = `${context}:${file}`;
    if (!data.arms[key]) data.arms[key] = { a: 1, b: 1, plays: 0, likes: 0, dislikes: 0 };
    return data.arms[key];
  }

  function reward(kind, amount) {
    if (!pending) return;
    if (now() - pending.startedAt > FEEDBACK_WINDOW_MS) { expire(); return; }
    const s = arm(pending.file, pending.context);
    s.a = 1 + (s.a - 1) * DECAY; s.b = 1 + (s.b - 1) * DECAY;
    if (kind === "like") { s.a += amount; s.likes += 1; } else { s.b += amount; s.dislikes += 1; }
    data.history.push({ at: now(), file: pending.file, context: pending.context, reaction: kind });
    if (data.history.length > 200) data.history.splice(0, data.history.length - 200);
    log(`${pending.file} [${pending.context}] → ${kind}`);
    pending = null;
    save();
  }

  function expire() {
    if (!pending) return;
    if (now() - pending.startedAt <= FEEDBACK_WINDOW_MS) return;
    const s = arm(pending.file, pending.context);
    s.b += IGNORE_PENALTY;
    pending = null;
    save();
  }

  function context() { return isBusy() ? "busy" : "calm"; }

  // pool: [{ svg, duration }] → one entry, chosen by Thompson sampling.
  function pick(pool) {
    expire();
    if (!Array.isArray(pool) || pool.length === 0) return null;
    const ctx = context();
    let best = null; let bestScore = -1;
    for (const entry of pool) {
      if (!entry || !entry.svg) continue;
      const s = arm(entry.svg, ctx);
      const score = sampleBeta(s.a, s.b, random);
      if (score > bestScore) { bestScore = score; best = entry; }
    }
    return best;
  }

  function notePlayed(file) {
    expire();
    const ctx = context();
    arm(file, ctx).plays += 1;
    pending = { file, context: ctx, startedAt: now() };
    save();
  }

  function onPoke() {
    const t = now();
    pokeTimes = pokeTimes.filter((at) => t - at <= SPAM_WINDOW_MS);
    pokeTimes.push(t);
    const spam = pokeTimes.length >= SPAM_POKES;
    data.affection = clamp(data.affection + (spam ? -0.5 : 1), AFFECTION_MIN, AFFECTION_MAX);
    if (!spam) reward("like", 1);
    save();
    return spam;
  }

  function onDrag() {
    data.affection = clamp(data.affection - 0.5, AFFECTION_MIN, AFFECTION_MAX);
    reward("dislike", 1);
    save();
  }

  function onHardLanding() {
    data.affection = clamp(data.affection - 1, AFFECTION_MIN, AFFECTION_MAX);
    reward("dislike", 1.5);
    save();
  }

  // files: { pout, love, shy } (any may be missing). Returns the file to play
  // instead of the theme's default poke reaction, or null to keep it.
  function chooseClickReaction(files, spam) {
    if (!files) return null;
    if (spam && files.pout) return files.pout;
    const aff = data.affection;
    if (aff <= -3 && files.pout && random() < 0.6) return files.pout;
    if (aff >= 6 && files.shy && random() < 0.3) return files.shy;
    if (aff >= 3 && files.love && random() < 0.4) return files.love;
    return null;
  }

  return {
    pick,
    notePlayed,
    onPoke,
    onDrag,
    onHardLanding,
    chooseClickReaction,
    get affection() { return data.affection; },
    _data: () => data,
  };
}

module.exports = { createReactionLearner, sampleBeta, FEEDBACK_WINDOW_MS, BUSY_WINDOW_MS };
