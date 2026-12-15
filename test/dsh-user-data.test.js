"use strict";

const test = require("node:test");
const assert = require("node:assert");
const fs = require("fs");
const os = require("os");
const path = require("path");
const { migrateLegacyData, setupDshUserData } = require("../src/dsh-user-data");

function tmp() { return fs.mkdtempSync(path.join(os.tmpdir(), "dsh-ud-")); }

test("copies Clawd prefs and user themes once and selects the whale girl", () => {
  const appData = tmp();
  const legacy = path.join(appData, "clawd-on-desk");
  fs.mkdirSync(path.join(legacy, "themes", "mine"), { recursive: true });
  fs.writeFileSync(path.join(legacy, "clawd-prefs.json"), JSON.stringify({ theme: "whale-girl-chibi", gravity: true }));
  fs.writeFileSync(path.join(legacy, "reaction-learner.json"), "{}");
  fs.writeFileSync(path.join(legacy, "themes", "mine", "theme.json"), "{}");
  fs.mkdirSync(path.join(legacy, "Cache"));
  const target = path.join(appData, "DSH-desktop-pets");
  assert.strictEqual(migrateLegacyData(appData, target), true);
  const prefs = JSON.parse(fs.readFileSync(path.join(target, "clawd-prefs.json"), "utf8"));
  assert.strictEqual(prefs.theme, "dsh-whale");
  assert.strictEqual(prefs.gravity, true);
  assert.ok(fs.existsSync(path.join(target, "reaction-learner.json")));
  assert.ok(fs.existsSync(path.join(target, "themes", "mine", "theme.json")));
  assert.ok(!fs.existsSync(path.join(target, "Cache")));
  // Second start: nothing is copied over the DSH settings.
  fs.writeFileSync(path.join(target, "clawd-prefs.json"), JSON.stringify({ theme: "dsh-gpt" }));
  assert.strictEqual(migrateLegacyData(appData, target), false);
  assert.strictEqual(JSON.parse(fs.readFileSync(path.join(target, "clawd-prefs.json"), "utf8")).theme, "dsh-gpt");
});

test("a DSH character already selected is kept", () => {
  const appData = tmp();
  fs.mkdirSync(path.join(appData, "clawd-on-desk"));
  fs.writeFileSync(path.join(appData, "clawd-on-desk", "clawd-prefs.json"), JSON.stringify({ theme: "dsh-claude" }));
  const target = path.join(appData, "DSH-desktop-pets");
  migrateLegacyData(appData, target);
  assert.strictEqual(JSON.parse(fs.readFileSync(path.join(target, "clawd-prefs.json"), "utf8")).theme, "dsh-claude");
});

test("setupDshUserData names the app and points userData at the DSH folder", () => {
  const appData = tmp();
  const calls = {};
  const app = {
    getPath: (k) => (k === "appData" ? appData : null),
    setName: (n) => { calls.name = n; },
    setPath: (k, v) => { calls[k] = v; },
  };
  setupDshUserData(app);
  assert.strictEqual(calls.name, "DSH Desktop Pets");
  assert.strictEqual(calls.userData, path.join(appData, "DSH-desktop-pets"));
});
