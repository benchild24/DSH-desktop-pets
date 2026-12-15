const assert = require("node:assert");
const Module = require("node:module");
const path = require("node:path");
const { describe, it } = require("node:test");

const MENU_MODULE_PATH = require.resolve("../src/menu");

function loadMenuWithElectron(fakeElectron, fakeTaskbar = null, platform = null) {
  delete require.cache[MENU_MODULE_PATH];
  const originalLoad = Module._load;
  const originalPlatform = Object.getOwnPropertyDescriptor(process, "platform");
  if (platform) {
    Object.defineProperty(process, "platform", { ...originalPlatform, value: platform });
  }
  Module._load = function patchedLoad(request, parent, isMain) {
    if (request === "electron") return fakeElectron;
    if (fakeTaskbar && request === "./taskbar") return fakeTaskbar;
    return originalLoad.apply(this, arguments);
  };
  try {
    return require("../src/menu");
  } finally {
    Module._load = originalLoad;
    if (platform) Object.defineProperty(process, "platform", originalPlatform);
  }
}

function fakeElectron() {
  return {
    app: { quit: () => {}, setActivationPolicy: () => {}, dock: { show: () => {}, hide: () => {} } },
    BrowserWindow: function BrowserWindow() {},
    Menu: {
      buildFromTemplate(template) {
        return { template };
      },
    },
    Tray: function Tray() {},
    nativeImage: {
      createFromPath() {
        return {
          resize() { return this; },
          setTemplateImage() {},
        };
      },
    },
    screen: {
      getAllDisplays: () => [{ id: 1, bounds: { x: 0, y: 0, width: 1920, height: 1080 }, workArea: { x: 0, y: 0, width: 1920, height: 1040 } }],
      getCursorScreenPoint: () => ({ x: 0, y: 0 }),
      getDisplayNearestPoint: () => ({ id: 1 }),
    },
  };
}

function buildBaseCtx(overrides = {}) {
  return {
    win: { isDestroyed: () => false },
    sessions: new Map(),
    currentSize: "P:15",
    doNotDisturb: false,
    lang: "en",
    showTray: true,
    showDock: true,
    openAtLogin: false,
    bubbleFollowPet: false,
    hideBubbles: false,
    soundMuted: false,
    menuOpen: false,
    tray: null,
    contextMenuOwner: null,
    contextMenu: null,
    isQuitting: false,
    petHidden: false,
    getMiniMode: () => false,
    getMiniTransitioning: () => false,
    getDisableMiniMode: () => false,
    getActiveThemeCapabilities: () => ({ miniMode: true, petTint: true }),
    openDashboard: () => {},
    openSettingsWindow: () => {},
    togglePetVisibility: () => {},
    bringPetToPrimaryDisplay: () => {},
    enableDoNotDisturb: () => {},
    disableDoNotDisturb: () => {},
    enterMiniViaMenu: () => {},
    exitMiniMode: () => {},
    miniHandleResize: () => false,
    getPetWindowBounds: () => ({ x: 10, y: 20, width: 120, height: 120 }),
    applyPetWindowBounds: () => {},
    getCurrentPixelSize: () => ({ width: 200, height: 200 }),
    isProportionalMode: () => true,
    repositionBubbles: () => {},
    syncHitWin: () => {},
    flushRuntimeStateToPrefs: () => {},
    reapplyMacVisibility: () => {},
    getSettingsWindow: () => null,
    clampToScreenVisual: (x, y) => ({ x, y }),
    ...overrides,
  };
}

describe("DSH character switcher", () => {
  it("lists the characters first, checks the active one and switches on click", () => {
    const initMenu = loadMenuWithElectron(fakeElectron());
    const picked = [];
    const ctx = buildBaseCtx({
      lang: "zh",
      getPetCharacters: () => [
        { id: "dsh-whale", name: "鲸鱼娘" },
        { id: "dsh-claude", name: "Claude 娘" },
        { id: "dsh-gpt", name: "GPT 龙娘" },
      ],
      activeThemeId: "dsh-whale",
      selectPetCharacter: (id) => picked.push(id),
      setPetVisibility: () => {},
    });
    const menu = initMenu(ctx);
    menu.buildContextMenu();
    const first = ctx.contextMenu.template[0];
    assert.strictEqual(first.label, "切换形象");
    assert.deepStrictEqual(first.submenu.map((i) => [i.label, i.checked]), [
      ["鲸鱼娘", true], ["Claude 娘", false], ["GPT 龙娘", false],
    ]);
    first.submenu[0].click();
    first.submenu[2].click();
    assert.deepStrictEqual(picked, ["dsh-gpt"]);
  });

  it("is left out when no character theme is installed", () => {
    const initMenu = loadMenuWithElectron(fakeElectron());
    const ctx = buildBaseCtx({ getPetCharacters: () => [], setPetVisibility: () => {} });
    const menu = initMenu(ctx);
    menu.buildContextMenu();
    assert.ok(!ctx.contextMenu.template.some((i) => i.label === "Character"));
  });
});

describe("DSH size presets", () => {
  it("offers percent presets, checks the current one and resizes on click", () => {
    const initMenu = loadMenuWithElectron(fakeElectron());
    const applied = [];
    const ctx = buildBaseCtx({
      lang: "zh",
      currentSize: "P:7.5",
      getPixelSizeFor: () => ({ width: 300, height: 300 }),
      applyPetWindowBounds: (b) => applied.push(b),
      setPetVisibility: () => {},
    });
    const menu = initMenu(ctx);
    menu.buildContextMenu();
    const size = ctx.contextMenu.template.find((i) => i.label === "大小");
    assert.ok(size, "size submenu present");
    const radios = size.submenu.filter((i) => i.type === "radio");
    assert.deepStrictEqual(radios.map((i) => [i.label, i.checked]), [
      ["15%", false], ["25%", true], ["35%", false], ["50%", false], ["70%", false],
    ]);
    radios[3].click();
    assert.strictEqual(ctx.currentSize, "P:15");
    assert.strictEqual(applied.at(-1).width, 300);
    assert.strictEqual(size.submenu.at(-1).label, "更多大小…");
  });
});
