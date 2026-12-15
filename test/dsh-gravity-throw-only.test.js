"use strict";

// DSH: with throwOnly a slow drag-and-release leaves the pet where it was put;
// only a fast fling makes it fall.
const test = require("node:test");
const assert = require("node:assert");
const initGravity = require("../src/gravity");

const WORK_AREA = { x: 0, y: 0, width: 1920, height: 1032 };
const BOTTOM_MARGIN = 10;
const PET = 200;
const FLOOR_Y = WORK_AREA.height - PET + BOTTOM_MARGIN;
const SIDE = Math.round(PET * 0.25);
const MAX_X = WORK_AREA.x + WORK_AREA.width - PET + SIDE;

function makeCtx(y, x = 500) {
  let current = { x, y, width: PET, height: PET };
  const ctx = {
    win: { isDestroyed: () => false },
    dragLocked: false,
    miniTransitioning: false,
    miniMode: false,
    getMiniMode: () => ctx.miniMode,
    getPetWindowBounds: () => ({ ...current }),
    applyPetWindowBounds: (b) => {
      ctx.applied.push({ ...b, t: Date.now() });
      current = { ...b };
    },
    cursor: { x, y },
    moveTo: (nx, ny) => {
      current = { ...current, x: nx, y: ny };
      ctx.cursor = { x: nx, y: ny };
    },
    getEffectiveCurrentPixelSize: () => ({ width: PET, height: PET }),
    getNearestWorkArea: () => WORK_AREA,
    // Same shape as the real rest clamp: 25% side overhang, visible margin at the bottom.
    clampToScreenVisual: (cx, cy, w, h, opts) => {
      ctx.clampOptions = opts;
      const wa = opts.workArea;
      const side = Math.round(w * 0.25);
      return {
        x: Math.max(wa.x - side, Math.min(cx, wa.x + wa.width - w + side)),
        y: Math.max(wa.y, Math.min(cy, wa.y + wa.height - h + BOTTOM_MARGIN)),
      };
    },
    syncHitWin: () => { ctx.hitSyncs += 1; },
    repositionAnchoredSurfaces: () => {},
    releaseReconcileProtection: () => { ctx.releases += 1; },
    applied: [],
    rotations: [],
    rotationTimes: [],
    hitSyncs: 0,
    releases: 0,
  };
  return ctx;
}

// Gravity is off by default (the `gravity` pref), so the tests turn it on.
function makeGravity(ctx, options = {}) {
  return initGravity(ctx, {
    enabled: true,
    getCursorPoint: () => ctx.cursor,
    setRotation: (degrees) => {
      ctx.rotations.push(degrees);
      ctx.rotationTimes.push(Date.now());
    },
    ...options,
  });
}

function drag(t, ctx, gravity, dx, dy, steps = 6) {
  gravity.beginDrag();
  let { x, y } = ctx.getPetWindowBounds();
  for (let i = 0; i < steps; i++) {
    x += dx;
    y += dy;
    ctx.moveTo(x, y);
    gravity.recordDragSample();
    t.mock.timers.tick(16);
  }
}

function gravityOn(ctx) {
  return makeGravity(ctx, { now: () => Date.now(), throwOnly: true, throwMinVelocity: 900 });
}

test("throwOnly: a slow drag released in mid-air stays put", (t) => {
  t.mock.timers.enable({ apis: ["setTimeout", "Date"] });
  const ctx = makeCtx(200);
  const gravity = gravityOn(ctx);
  drag(t, ctx, gravity, 5, 0); // ~310 px/s
  assert.strictEqual(gravity.release(() => assert.fail("should not fall"), true), false);
  assert.strictEqual(gravity.isFalling(), false);
});

test("throwOnly: a medium-speed release under the threshold stays put", (t) => {
  t.mock.timers.enable({ apis: ["setTimeout", "Date"] });
  const ctx = makeCtx(200);
  const gravity = gravityOn(ctx);
  drag(t, ctx, gravity, 12, 0); // ~750 px/s: a throw by default, not here
  assert.strictEqual(gravity.release(() => {}, true), false);
});

test("throwOnly: a fast fling still throws and lands", (t) => {
  t.mock.timers.enable({ apis: ["setTimeout", "Date"] });
  const ctx = makeCtx(200);
  const gravity = gravityOn(ctx);
  drag(t, ctx, gravity, 40, 0); // 2500 px/s
  let end = null;
  assert.strictEqual(gravity.release((landed) => { end = landed; }, true), true);
  for (let ms = 0; !end && ms < 10000; ms += 16) t.mock.timers.tick(16);
  assert.strictEqual(end, true);
});

test("throwOnly: an interrupted drag (not a release) never drops", (t) => {
  t.mock.timers.enable({ apis: ["setTimeout", "Date"] });
  const ctx = makeCtx(200);
  const gravity = gravityOn(ctx);
  drag(t, ctx, gravity, 40, 0);
  assert.strictEqual(gravity.release(() => {}, false), false);
});
