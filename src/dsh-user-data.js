"use strict";

// DSH Desktop Pets keeps its data in %APPDATA%\DSH-desktop-pets (or the
// platform's appData equivalent). On the first start it brings over the
// settings of an earlier Clawd on Desk install (top-level JSON files and user
// themes) and points the theme at the default character, the whale girl.

const fs = require("fs");
const path = require("path");

const DSH_APP_NAME = "DSH Desktop Pets";
const DSH_DATA_DIR = "DSH-desktop-pets";
const LEGACY_DATA_DIRS = ["clawd-on-desk", "Clawd on Desk"];
const DSH_DEFAULT_THEME = "dsh-whale";
const DSH_THEME_IDS = ["dsh-whale", "dsh-claude", "dsh-gpt"];
const PREFS_FILE = "clawd-prefs.json";

function migrateLegacyData(appData, target, { log = () => {} } = {}) {
  if (fs.existsSync(path.join(target, PREFS_FILE))) return false;
  for (const name of LEGACY_DATA_DIRS) {
    const legacy = path.join(appData, name);
    if (!fs.existsSync(path.join(legacy, PREFS_FILE))) continue;
    fs.mkdirSync(target, { recursive: true });
    for (const entry of fs.readdirSync(legacy, { withFileTypes: true })) {
      if (entry.isFile() && entry.name.endsWith(".json")) {
        fs.copyFileSync(path.join(legacy, entry.name), path.join(target, entry.name));
      }
    }
    const themes = path.join(legacy, "themes");
    if (fs.existsSync(themes)) fs.cpSync(themes, path.join(target, "themes"), { recursive: true });
    try {
      const prefsPath = path.join(target, PREFS_FILE);
      const prefs = JSON.parse(fs.readFileSync(prefsPath, "utf8"));
      if (!DSH_THEME_IDS.includes(prefs.theme)) {
        prefs.theme = DSH_DEFAULT_THEME;
        if (prefs.themeVariant && typeof prefs.themeVariant === "object") delete prefs.themeVariant[DSH_DEFAULT_THEME];
        fs.writeFileSync(prefsPath, JSON.stringify(prefs, null, 2));
      }
    } catch (err) {
      log(`DSH: could not update migrated prefs: ${err && err.message}`);
    }
    log(`DSH: migrated settings from ${legacy}`);
    return true;
  }
  return false;
}

function setupDshUserData(app, options = {}) {
  const appData = app.getPath("appData");
  const target = path.join(appData, DSH_DATA_DIR);
  try {
    migrateLegacyData(appData, target, options);
  } catch (err) {
    (options.log || console.warn)(`DSH: settings migration failed: ${err && err.message}`);
  }
  app.setName(DSH_APP_NAME);
  app.setPath("userData", target);
  return target;
}

module.exports = {
  DSH_APP_NAME,
  DSH_DATA_DIR,
  DSH_DEFAULT_THEME,
  DSH_THEME_IDS,
  migrateLegacyData,
  setupDshUserData,
};
