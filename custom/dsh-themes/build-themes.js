#!/usr/bin/env node
// Builds the built-in DSH character themes into ../../themes/:
//   dsh-whale  — the chibi whale girl (custom/whale-theme/out/assets)
//   dsh-claude — Claude girl from hunmer/aboutme-pets (pets/claude)
//   dsh-gpt    — GPT dragon girl from hunmer/aboutme-pets (pets/gpt)
// Usage: node build-themes.js <converted-dir with claude/ and gpt/ subfolders>
"use strict";
const fs = require("fs");
const path = require("path");

const repo = path.resolve(__dirname, "..", "..");
const themesDir = path.join(repo, "themes");
const converted = process.argv[2];

// Attribution + CC BY-NC-SA notice that ships inside each theme folder.
function writeNotice(id) {
  const notices = path.join(__dirname, "notices");
  const text = fs.readFileSync(path.join(notices, id + ".md"), "utf8") + fs.readFileSync(path.join(notices, "common.md"), "utf8");
  fs.writeFileSync(path.join(themesDir, id, "LICENSE-assets.md"), text);
}

function writeTheme(id, json, assets) {
  const dir = path.join(themesDir, id);
  fs.rmSync(dir, { recursive: true, force: true });
  fs.mkdirSync(path.join(dir, "assets"), { recursive: true });
  for (const [src, name] of assets) fs.copyFileSync(src, path.join(dir, "assets", name));
  fs.writeFileSync(path.join(dir, "theme.json"), JSON.stringify(json, null, 2) + "\n");
  writeNotice(id);
  console.log(`${id}: ${assets.length} assets`);
}

// ── whale ── (needs custom/whale-theme/out/assets from gen.py; skipped otherwise)
if (fs.existsSync(path.join(repo, "custom", "whale-theme", "out", "assets"))) {
  const json = JSON.parse(fs.readFileSync(path.join(repo, "custom", "whale-theme", "theme.json"), "utf8"));
  json.name = "鲸鱼娘";
  json.author = "DSH";
  const assetDir = path.join(repo, "custom", "whale-theme", "out", "assets");
  const assets = fs.readdirSync(assetDir).filter((f) => f.endsWith(".webp")).map((f) => [path.join(assetDir, f), f]);
  writeTheme("dsh-whale", json, assets);
}

// ── aboutme-pets characters ──
// Frames were cropped to a 480x360 window (x 80..560 of the 640x360 source).
const PETS = {
  claude: {
    id: "dsh-claude", name: "Claude 娘", prefix: "claude",
    box: { x: 110, y: 34, width: 265, height: 290 }, baselineY: 322,
    conducting: "sorting",
  },
  gpt: {
    id: "dsh-gpt", name: "GPT 龙娘", prefix: "gpt",
    box: { x: 112, y: 22, width: 255, height: 315 }, baselineY: 336,
    conducting: "sorting",
  },
};

function petTheme(key, p) {
  const f = (n) => `${p.prefix}-${n}.webp`;
  const hit = { x: p.box.x, y: p.box.y, w: p.box.width, h: p.box.height };
  return {
    schemaVersion: 1,
    name: p.name,
    author: key === "gpt" ? "ZipZipPipe design, CrossPet (lokicorvus) art, aboutme-pets (hunmer) animation" : "CrossPet (lokicorvus) art, aboutme-pets (hunmer) animation",
    version: "1.0.0",
    description: `${p.name}. Art CC BY-NC-SA 4.0, non-commercial; see LICENSE-assets.md.`,
    customization: { petTint: false },
    viewBox: { x: 0, y: 0, width: 480, height: 360 },
    layout: {
      contentBox: p.box,
      centerX: Math.round(p.box.x + p.box.width / 2),
      baselineY: p.baselineY,
      visibleHeightRatio: 0.6,
      baselineBottomRatio: 0.05,
    },
    eyeTracking: { enabled: false, states: [] },
    roamFlipAssets: true,
    sleepSequence: { mode: "direct" },
    states: {
      idle: [f("idle")],
      thinking: [f("thinking")],
      working: [f("working")],
      juggling: [f("juggling")],
      attention: [f("happy")],
      error: [f("error")],
      notification: [f("wave")],
      sweeping: { fallbackTo: "working" },
      carrying: { fallbackTo: "working" },
      sleeping: [f("sleeping")],
      roam: [f("walk")],
      dizzy: [f("dizzy")],
    },
    workingTiers: [
      { minSessions: 3, file: f(p.conducting) },
      { minSessions: 2, file: f("busy") },
      { minSessions: 1, file: f("working") },
    ],
    jugglingTiers: [
      { minSessions: 2, file: f(p.conducting) },
      { minSessions: 1, file: f("juggling") },
    ],
    idleAnimations: [
      { file: f("hum"), duration: 9000 },
      { file: f("lookaround"), duration: 9000 },
      { file: f("stretch"), duration: 9000 },
      { file: f("dance"), duration: 9000 },
      { file: f("yawn"), duration: 9000 },
      { file: f("cube"), duration: 9000 },
      { file: f("eat-token"), duration: 9000 },
      { file: f("cat"), duration: 9000 },
      { file: f("bubbles"), duration: 9000 },
      { file: f("bloom"), duration: 9000 },
      { file: f("startled"), duration: 5000 },
    ],
    displayHintMap: {
      "clawd-working-building.svg": f(p.conducting),
      "clawd-working-typing.svg": f("working"),
      "clawd-headphones-groove.svg": f("juggling"),
      "clawd-working-juggling.svg": f("juggling"),
      "clawd-working-conducting.svg": f(p.conducting),
      "clawd-working-thinking.svg": f("thinking"),
    },
    timings: {
      minDisplay: { attention: 5000, error: 5000, notification: 5000, working: 1000, thinking: 1000, dizzy: 3000 },
      autoReturn: { attention: 5000, error: 5000, notification: 5000, dizzy: 3000 },
      mouseIdleTimeout: 20000,
      mouseSleepTimeout: 60000,
    },
    hitBoxes: { default: hit, sleeping: hit },
    sleepingHitboxFiles: [f("sleeping")],
    reactions: {
      drag: { file: f("drag") },
      clickLeft: { file: f("hop"), duration: 4000 },
      clickRight: { file: f("giggle"), duration: 4000 },
      double: { files: [f("pout")], duration: 4500 },
      pout: { file: f("pout"), duration: 4500 },
      love: { file: f("bloom"), duration: 5000 },
      shy: { file: f("shy"), duration: 4000 },
      userTyping: { file: f("typing-along") },
    },
    miniMode: { supported: false },
  };
}

if (converted) {
  for (const [key, p] of Object.entries(PETS)) {
    const dir = path.join(converted, key);
    const assets = fs.readdirSync(dir).filter((n) => n.endsWith(".webp")).map((n) => [path.join(dir, n), `${p.prefix}-${n}`]);
    writeTheme(p.id, petTheme(key, p), assets);
  }
} else {
  console.log("(no converted dir given: Claude/GPT assets kept; notices refreshed)");
}
for (const id of ["dsh-whale", "dsh-claude", "dsh-gpt"]) if (fs.existsSync(path.join(themesDir, id))) writeNotice(id);
