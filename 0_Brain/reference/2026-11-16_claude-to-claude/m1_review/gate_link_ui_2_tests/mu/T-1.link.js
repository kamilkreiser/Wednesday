// Screen 6's short code (lane LINK-UI). Uses app.js's invoke, $, say and failed, as claude.js and
// setup.js do. The words are link.rs's constants (the test lk_words holds them byte for byte). Every
// text reaches the page through say (textContent); the code itself only as the value of the Mac's
// read-only field. Fields and buttons are shown and hidden with `hidden` alone. The page keeps no
// other copy of the code: nothing is stored, nothing is printed.
"use strict";

const LINK_MAC_PC_ANSWERED = "The PC answered. Now compare the check words on both screens.";
const LINK_MAC_PC_FINISHING = "The PC is finishing the link. Wait here.";
const LINK_MAC_PC_DID_NOT_FINISH = "The PC did not finish the link. Look at the PC's screen: if it does not say the Mac answered, end the session here and make a new code.";
const LINK_MAC_FAILED = "The link did not complete. Make a new code.";
const LINK_CODE_LEFT = "Time left for this code: ";
const LINK_PC_LINKING = "Linking: this can take up to 10 minutes while the Mac answers.";
const LINK_PC_MAC_ANSWERED = "The Mac answered. Now compare the check words on both screens.";
const LINK_PC_NOT_LINKED = "Not linked.";
// The wait before "the PC did not finish" (link.rs PC_FINISH_WAIT_S): a placeholder, unmeasured.
const LINK_FINISH_WAIT_MS = 60 * 1000;

// ---- the Mac: one press, then the code's countdown and the status every 2 s
let linkRun = 0;
let linkDeadline = 0;
let linkFinishingSince = null;
// The countdown reached 0 s: the code is cleared and the countdown text stops; nothing else.
let linkExpired = false;
// What the last status that was read said: "waiting", "finishing" (rule (3)) or null (none yet).
let linkLast = null;

// A newer press, a new code or an end of the flow stops every older loop.
function linkStop() {
  linkRun += 1;
}

function linkClearCode() {
  $("code-show").value = "";
  say("code-left", "");
}

function linkLeft() {
  const s = Math.max(0, Math.ceil((linkDeadline - Date.now()) / 1000));
  return Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0");
}

// Rule (4) of a status that was read; and, after 0 s, a status read that fails while the code
// still waited (when every read fails the countdown still ends in this line).
function linkFailed() {
  linkStop();
  linkClearCode();
  say("code-result", LINK_MAC_FAILED);
  $("code-new").hidden = false;
}

async function linkStart() {
  linkStop();
  const run = linkRun;
  $("code-start").hidden = true;
  $("code-new").hidden = true;
  $("local-only").hidden = true;
  linkClearCode();
  say("address-show", "");
  say("code-result", "");
  let v;
  try {
    v = await invoke("cmd_invite_code");
  } catch (e) {
    say("code-result", failed(e));
    $("code-start").hidden = false;
    return;
  }
  if (run !== linkRun) return;
  $("code-show").value = v.code;
  say("code-result", `${v.code}`);
  say("address-show", v.address);
  $("local-only").hidden = !v.local_only;
  linkDeadline = Date.now() + v.expires_in_s * 1000;
  linkFinishingSince = null;
  linkExpired = false;
  linkLast = null;
  say("code-left", LINK_CODE_LEFT + linkLeft());
  setTimeout(() => linkTick(run, 1), 1000);
}

// At 0 s the code is cleared and the countdown stops, and nothing else: no line, no button, and
// the status is still read (the read due at 0 s is made). The failure line comes only from a
// status that was read (rule (4)), or from a read that fails after 0 s while the code waited. A
// link the PC finishes in the code's last seconds therefore still reads as finishing, then
// answered. After a sleep the daemon's own 600 s (its monotonic clock) may outlast the page's
// clock: the page then shows no code, no line and no button, and keeps reading.
async function linkTick(run, n) {
  if (run !== linkRun) return;
  let due = n % 2 === 0;
  if (!linkExpired && Date.now() >= linkDeadline) {
    linkExpired = true;
    linkClearCode();
    due = true;
  } else if (!linkExpired && linkFinishingSince === null) {
    say("code-left", LINK_CODE_LEFT + linkLeft());
  }
  if (due) {
    await linkCheck(run);
    if (run !== linkRun) return;
  }
  setTimeout(() => linkTick(run, n + 1), 1000);
}

// The status read by R6's rules, in this order. Any pairing state but "waiting" reads as "not
// waiting" (views.rs): with a session on record that is rule (3), still forming, never a failure.
async function linkCheck(run) {
  let s;
  try {
    s = await invoke("cmd_status");
  } catch (e) {
    if (run !== linkRun) return;
    // A failed read is not a status. After 0 s, unless rule (3) held at the last read, the code is
    // over: the page ends as at 0 s. Else its line, and reading goes on.
    if (linkExpired && linkLast !== "finishing") linkFailed();
    else say("code-result", failed(e));
    return;
  }
  if (run !== linkRun) return;
  if (s.connected) {
    linkStop();
    linkClearCode();
    $("code-new").hidden = true;
    say("code-result", LINK_MAC_PC_ANSWERED);
    $("verify-start").hidden = false;
    return;
  }
  if (s.invitation_waiting) {
    linkLast = "waiting";
    return;
  }
  if (s.session_live) {
    linkLast = "finishing";
    linkClearCode();
    if (linkFinishingSince === null) linkFinishingSince = Date.now();
    if (Date.now() - linkFinishingSince >= LINK_FINISH_WAIT_MS) {
      say("code-result", LINK_MAC_PC_DID_NOT_FINISH);
      $("code-new").hidden = false;
    } else {
      say("code-result", LINK_MAC_PC_FINISHING);
    }
    return;
  }
  linkFailed();
}

// "Make a new code": End first (it ends a link that is forming, so the button is shown only
// when none can be), then a new code only if End answered. End's `false` is expected here: a
// cancelled code answers it (BACKLOG n-3), and it is not shown.
async function linkNew() {
  linkStop();
  $("code-new").hidden = true;
  linkClearCode();
  say("code-result", "");
  try {
    await invoke("cmd_end");
  } catch (e) {
    say("code-result", failed(e));
    $("code-new").hidden = false;
    return;
  }
  await linkStart();
}

// ---- the PC: the code and the address, read once; the code field cleared at once
async function linkJoin() {
  const box = $("code-entry");
  const code = box.value;
  box.value = "";
  const address = $("address-entry").value;
  if (code.trim() === "") return;
  $("code-link").hidden = true;
  say("code-result", LINK_PC_LINKING);
  let paired = false;
  try {
    paired = await invoke("cmd_join_code", { code, address });
    say("code-result", paired ? LINK_PC_MAC_ANSWERED : LINK_PC_NOT_LINKED);
  } catch (e) {
    say("code-result", failed(e));
  }
  if (paired) $("verify-start").hidden = false;
  else $("code-link").hidden = false;
}

document.addEventListener("DOMContentLoaded", () => {
  $("code-start").addEventListener("click", linkStart);
  $("code-new").addEventListener("click", linkNew);
  $("code-link").addEventListener("click", linkJoin);
});
