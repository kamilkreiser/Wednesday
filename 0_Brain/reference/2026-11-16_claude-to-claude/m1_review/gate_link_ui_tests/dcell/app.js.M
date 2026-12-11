// The CoAgent app's page (lane APP-SHELL). Static, no bundler, no network. Every text from the
// app reaches the document through textContent only. The page calls only the app's own
// commands; it builds no request to CoAgent's program itself.
"use strict";

const invoke = (name, args) => window.__TAURI__.core.invoke(name, args);
const $ = (id) => document.getElementById(id);
const say = (id, text) => { $(id).textContent = text; };
const failed = (e) => (typeof e === "string" ? e : "Something went wrong");

// ---- which view: the wizard, the end-session confirm, the seal's note, or the Activity window
function view() {
  const h = location.hash;
  $("wizard").hidden = !(h === "" || h === "#");
  $("end-confirm").hidden = h !== "#end-session";
  $("seal-note").hidden = !(h === "#filed" || h === "#not-filed");
  $("activity").hidden = h !== "#activity";
  if (h === "#filed") say("seal-result", "Filed away (placeholder)");
  if (h === "#not-filed") say("seal-result", "Not filed: no live session, or CoAgent's program refused (placeholder)");
  if (h === "#activity") startActivity();
}

// ---- the wizard's seven screens, Back / Next only
let screen = 1;
function show(n) {
  screen = Math.min(7, Math.max(1, n));
  for (const s of document.querySelectorAll(".screen")) {
    s.hidden = Number(s.dataset.screen) !== screen;
  }
  $("back").disabled = screen === 1;
  $("next").disabled = screen === 7;
  if (screen === 6) refreshProgram();
}

// The Mac's side or the PC's side of screen 6 (placeholder rule: the PC is the Windows build).
function sides() {
  const pc = navigator.userAgent.includes("Windows");
  for (const d of document.querySelectorAll(".side")) {
    d.hidden = (d.dataset.side === "pc") !== pc;
  }
}

async function refreshProgram() {
  try {
    const s = await invoke("cmd_status");
    say("program", s.connected ? "Linked (placeholder)" : "CoAgent's program is running (placeholder)");
    return s;
  } catch (e) {
    say("program", failed(e));
    return null;
  }
}

async function makeInvite() {
  say("link-result", "");
  try {
    $("invite-line").value = await invoke("cmd_invite");
  } catch (e) {
    say("link-result", failed(e));
  }
}

async function copyInvite() {
  const t = $("invite-line");
  t.select();
  try {
    await navigator.clipboard.writeText(t.value);
    say("link-result", "Copied (placeholder)");
  } catch (_) {
    say("link-result", "Select the line and copy it (placeholder)");
  }
}

async function useInvite() {
  const box = $("join-line");
  const blob = box.value.trim();
  // The box is cleared at once; the page's own copy of the text cannot be wiped (README).
  box.value = "";
  if (blob === "") return;
  say("link-result", "Linking (placeholder)");
  try {
    const paired = await invoke("cmd_join", { blob });
    say("link-result", paired ? "Linked (placeholder)" : "Not linked (placeholder)");
  } catch (e) {
    say("link-result", failed(e));
  }
}

// ---- the three-word check
let shownWords = null;
async function verifyStart() {
  shownWords = null;
  say("words", "");
  $("words-match").disabled = true;
  $("words-differ").disabled = true;
  try {
    await invoke("cmd_verify_start");
  } catch (e) {
    say("link-result", failed(e));
    return;
  }
  // The words arrive in the status once the other side pressed too (window: 120 s).
  for (let i = 0; i < 120; i++) {
    const s = await refreshProgram();
    if (s && s.words) {
      shownWords = s.words;
      say("words", s.words.join("  "));
      $("words-match").disabled = false;
      $("words-differ").disabled = false;
      return;
    }
    await new Promise((r) => setTimeout(r, 1000));
  }
  say("link-result", "No words arrived (placeholder)");
}

async function verifyConfirm(matched) {
  if (!shownWords) return;
  $("words-match").disabled = true;
  $("words-differ").disabled = true;
  try {
    const [verified, hardStop] = await invoke("cmd_verify_confirm", { words: shownWords, matched });
    say("link-result", verified ? "Checked (placeholder)" : hardStop ? "Stopped: the words differ (placeholder)" : "Not checked (placeholder)");
  } catch (e) {
    say("link-result", failed(e));
  }
  shownWords = null;
}

// ---- end session (after a confirm)
async function endSession() {
  try {
    const ended = await invoke("cmd_end");
    say("end-result", ended ? "Session ended (placeholder)" : "There was no session (placeholder)");
  } catch (e) {
    say("end-result", failed(e));
  }
}

// ---- the Activity window. The rule is views.rs's activity_view (coagentd watch's own rule, with
// the daemon's own texts): the page keeps the cursor it is given and sends it back, appends the
// rows it gets with textContent, and waits as long as it is told (asking only while visible).
// It never clears the list and reads nothing else of the answer.
let polling = false;
function startActivity() {
  if (polling) return;
  polling = true;
  let cursor = { after: 0, start: null, shown: 0 };
  const top = $("activity-top");
  const list = $("activity-rows");
  const line = (parent, tag, text) => {
    const el = document.createElement(tag);
    el.textContent = text;
    parent.appendChild(el);
  };
  const tick = async () => {
    let wait = 500;
    if (document.visibilityState === "visible") {
      try {
        const v = await invoke("cmd_activity", { cursor });
        top.replaceChildren();
        for (const t of v.top) line(top, "p", t);
        for (const r of v.rows) line(list, "li", r);
        cursor = v.cursor;
        wait = v.wait_ms;
      } catch (e) {
        top.replaceChildren();
        line(top, "p", failed(e));
      }
    }
    setTimeout(tick, wait);
  };
  tick();
}

document.addEventListener("DOMContentLoaded", () => {
  $("back").addEventListener("click", () => show(screen - 1));
  $("next").addEventListener("click", () => show(screen + 1));
  $("make-invite").addEventListener("click", makeInvite);
  $("copy-invite").addEventListener("click", copyInvite);
  $("use-invite").addEventListener("click", useInvite);
  $("verify-start").addEventListener("click", verifyStart);
  $("words-match").addEventListener("click", () => verifyConfirm(true));
  $("words-differ").addEventListener("click", () => verifyConfirm(false));
  $("end-yes").addEventListener("click", endSession);
  $("end-no").addEventListener("click", () => { location.hash = ""; });
  $("seal-close").addEventListener("click", () => { location.hash = ""; });
  window.addEventListener("hashchange", view);
  sides();
  show(1);
  view();
});
