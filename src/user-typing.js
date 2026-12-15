"use strict";

// src/user-typing.js — notices that the user is typing (Windows only) so the
// pet can type along while it is idle.
//
// Privacy: no keyboard hook and no key state is read. The detector polls
// GetLastInputInfo (the timestamp of the last input of any kind) and the
// cursor position; input that arrives while the cursor stays put is counted
// as keyboard activity. Which keys were pressed is never known.

const POLL_MS = 50;
// Two input changes within START_WINDOW_MS (polled every 50 ms) count as
// typing: the second keystroke starts the animation, while a lone click or
// wheel notch does not.
const START_EVENTS = 2;
const START_WINDOW_MS = 1200;
const STOP_AFTER_MS = 1300;

function loadLastInputReader(koffi) {
  const user32 = koffi.load("user32.dll");
  koffi.struct("ClawdLASTINPUTINFO", { cbSize: "uint32", dwTime: "uint32" });
  const GetLastInputInfo = user32.func(
    "bool __stdcall GetLastInputInfo(_Inout_ ClawdLASTINPUTINFO* plii)"
  );
  return () => {
    const info = { cbSize: 8, dwTime: 0 };
    return GetLastInputInfo(info) ? info.dwTime : null;
  };
}

function createUserTypingDetector(options = {}) {
  const getCursor = options.getCursor;
  const onStart = options.onStart || (() => {});
  const onActive = options.onActive || (() => {});
  const onStop = options.onStop || (() => {});
  const now = options.now || Date.now;
  let readLastInput = options.readLastInput || null;

  if (!readLastInput) {
    if (process.platform !== "win32") return { start() {}, stop() {}, isTyping: () => false };
    try {
      readLastInput = loadLastInputReader(options.koffi || require("koffi"));
    } catch (err) {
      console.warn("DSH: user typing detector unavailable:", err && err.message);
      return { start() {}, stop() {}, isTyping: () => false };
    }
  }

  let timer = null;
  let lastInput = null;
  let lastCursor = null;
  let typing = false;
  let lastKeyAt = 0;
  let recent = [];

  function poll() {
    const t = now();
    let input = null;
    try { input = readLastInput(); } catch { input = null; }
    const cursor = getCursor ? getCursor() : null;
    const cursorMoved = !!(cursor && lastCursor && (cursor.x !== lastCursor.x || cursor.y !== lastCursor.y));
    if (input != null && lastInput != null && input !== lastInput && !cursorMoved) {
      lastKeyAt = t;
      if (typing) {
        onActive();
      } else {
        recent.push(t);
        recent = recent.filter((at) => t - at <= START_WINDOW_MS);
        if (recent.length >= START_EVENTS) {
          typing = true;
          recent = [];
          onStart();
        }
      }
    }
    if (cursorMoved) recent = [];
    if (typing && t - lastKeyAt > STOP_AFTER_MS) {
      typing = false;
      onStop();
    }
    lastInput = input;
    lastCursor = cursor;
  }

  return {
    start() {
      if (!timer) timer = setInterval(poll, POLL_MS);
    },
    stop() {
      if (timer) clearInterval(timer);
      timer = null;
      if (typing) { typing = false; onStop(); }
    },
    isTyping: () => typing,
    _poll: poll,
  };
}

module.exports = { createUserTypingDetector, STOP_AFTER_MS };
