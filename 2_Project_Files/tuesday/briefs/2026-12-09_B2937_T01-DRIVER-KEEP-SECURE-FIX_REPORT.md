# B2937 report: T01 driver, 'Keep your account secure' walked in add mode
Written 2026-12-09 19:55:17 AEDT by agent B2937 (Tuesday s518). No add or prove run; no network; no message; env file not written (OXPD_TEST2_TOTP_SECRET line count after: 0).

## FOUND
- add2.out: approval (number 69) went through, then `loginPass()` matched `BLOCK_RE` (v2 line 219) on a sign-in-host page (login.microsoftonline.com or login.live.com: `loginPass` reads only those) and threw a Stop. The matched text was lower-case "keep your account secure", which suggests a line like "Let's keep your account secure" (the interrupt page in front of the mysignins registration wizard). It was NOT "More information required": that phrase comes first in a classic interrupt page and would have been the match. The live page's labels are UNMEASURED: there is no screenshot of it.
- v2 `onSecurityInfo()` (line 297) also threw on the same phrase on mysignins.
- A bug that was already there, fixed because the new path depends on it: `waitFor()` returned `true`, never its condition's value. So in the code-entry loop `res === "ok"` / `res === "bad"` never fired. A refused code was never retried (the loop broke out). An accepted code was still caught by the fallback branch. `waitFor` now returns the value. Prove-mode callers use it as a boolean, so they are unaffected.
- To flag, not changed: `HARD_STOP` is 20:30 today (v2 line 29, stamp S4). Any add run started after 20:30 stops at once with a HardStop. A re-run tonight must start well before that, or Tuesday re-stamps the time.

## CHOICE: walk the wizard (not "Skip for now")
I chose to walk the wizard and never click Skip. If the registration is skipped, Microsoft shows it again at the next sign-in. That next sign-in is the prove run, where the page must stay a STOP. So skipping would make Step 5 stop. Skip may also not be offered at all (no grace days left).

## HOW (driver v3, add mode only)
- `BLOCK_RE` is split into `BLOCK_OTHER_RE` (every old word except the phrase: always a STOP, every mode, unchanged) and `KEEP_RE` ("Keep your account secure", case-insensitive). A pure function `pageGate(text, mode, wizDone)` decides:
  - any other block word on the page: stop.
  - the phrase alone: wizard if mode is add and the walk is not finished.
  - otherwise: stop.
  Prove mode therefore STOPs on the phrase, as before.
- `loginPass`: when `pageGate` says stop, it throws as before. On a wizard page it STOPs if the same page also shows an approval, deny, no-answer, password or username prompt (ambiguous). Otherwise it leaves the page to the walk.
- `onSecurityInfo`: "More information required" is still a STOP. The phrase returns false in add mode until the walk ends, then it is a STOP again. In prove mode it is a STOP, as in v2.
- New `landing()` (add only) returns "wizard" or "si" (security-info).
- If security-info is reached directly, `WIZ_DONE` is set at once. A later wizard page then STOPs, which is v2 behaviour.
- The wizard path, in order:
  1. Masked screenshot `keep_secure`, taken before any QR page.
  2. On a sign-in host, click button `^Next$` and wait for mysignins showing the phrase. Otherwise hold, then STOP.
  3. NOSHOT window ON.
  4. Click "I want to use a different authenticator app" if it is showing. Otherwise click `^I want to set up a different method$`, pick the `^Authenticator app$` (or `^Microsoft Authenticator$`) option, then `^Confirm$`, then the different-app link.
  5. From there the path is the existing Step 3 code, unchanged: Next, "Can't scan image?", the secret read with the same regex and checks, Step 4 `appendSecret` (same function), reload, Rule 5 vectors, Next, code via `freshCode` (8 s rule).
  6. The code counts as accepted only when the code box is gone AND the page shows `WIZ_OK_RE` (successfully registered/set up, "Success!"). It is never judged by method counts, because the wizard page itself says "Authenticator app".
  7. To finish, click `^Next$` (once) or `^Done$` only on a mysignins page that shows those success words. After Done the page must leave, then `WIZ_DONE` is set, so any further wizard page is a STOP.
  8. Then security-info must be reached. If it is not, STOP. The STOP text says the secret is stored but the method is not confirmed.
  9. The listing check is the same as v2, with before-counts taken as 0 (there is no security-info list to read before the method is added).
- Anything that matches no named label goes to `hold()`. That means a seat command or a STOP after 10 min; the driver never guesses a click.
- Rules unchanged: the allow-list (top-level hosts and sub-request suffixes), Rule 3 (no logging of secrets; NOSHOT from before the QR page until the method is listed), Rule 4 loader, Rule 5 frozen functions and vectors, Rule 6 clock check, env writes only through `appendSecret`.

## TESTED
- v2 kept: `_quarantine/t01_driver_v2_195231.mjs` (cp -p; same sha as v2).
- The edit was made in a scratch copy, then copied into the run folder as `t01_driver.mjs.tmp-b2937` and renamed over `t01_driver.mjs`.
- Node refused `--check` on the `.tmp-b2937` name: it does not know that extension. I ran `--check` on the scratch copy before the copy and on the installed file after the rename; both passed, and `cmp` shows the installed file and the scratch copy are the same bytes.
- `node t01_driver.mjs selftest`: PASS, rc 0 (`selftest5_b2937.out`).
- 9 new gate cases: add accepts the phrase, including the lower-case "Let's keep..." form. These STOP: prove mode, a second wizard page after the walk, the phrase beside "More information required", "security defaults" or "Conditional Access". The v2 union still matches the phrase, and a plain page passes.
- Planted control, gate (prove mode accepted as the wizard): refused, control FIRED.
- Mutation proof that the planted control bites: in a scratchpad copy with the `mode === "add"` condition removed, selftest printed "prove mode STOPs ...: wizard (want stop)" and "planted control ... ACCEPTED (control DID NOT FIRE)", then **SELFTEST FAIL**, rc 1.
- All older checks are unchanged and pass: RFC vectors, TOTP control, allow-list, env counts (TOTP line 0), append checks, b32, the secret filter.

## NOT TESTED
- The live wizard's real labels and flow are **UNMEASURED until a run**. Every label below is a guess the driver matches exactly, never clicks loosely, and turns into a hold/STOP on a miss:
  - the interrupt's "Next"
  - "I want to set up a different method", "Confirm" and the chooser's options
  - the code box placeholder (/code/i)
  - the success words
  - "Done"
- No browser was launched. `add` and `prove` were not run (the product owner must be at his phone).
- `waitFor`'s new return value is tested only by `node --check` and reading the code, not by a live run.

## sha256
- old (v2): `95efe46e28d265e9e54441b92d35db7b064d4e84f7f0be9e6100b2d78dec2dc4` (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s513/t01/_quarantine/t01_driver_v2_195231.mjs`)
- new (v3): `c8f03065988ef4367c2b87e6504ec907a993bca14d9babc7771a7cee8da07018` (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s513/t01/t01_driver.mjs`)

## diff -u old new
```diff
--- /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s513/t01/_quarantine/t01_driver_v2_195231.mjs	2026-12-09 19:06:22
+++ /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s513/t01/t01_driver.mjs	2026-12-09 19:54:32
@@ -138,7 +138,25 @@
   log(`b32 decode spaced test secret ${decOk ? "ok" : "FAILED"}; '1' refused ${badRefused ? "yes (control FIRED)" : "NO"}`);
   const secretLikeOk = secretLike("abcd efgh ijkl mnop") && secretLike("Secret key: JBSWY3DPEHPK3PXP") && !secretLike("I want to use a different authenticator app") && !secretLike("Add sign-in method");
   log(`hold-list secret filter ${secretLikeOk ? "ok" : "FAILED"}`);
-  const pass = v.ok && v.fired && allow && nPw === 1 && nSec === 0 && loaderOk && appendOk && !tampered.ok && decOk && badRefused && secretLikeOk;
+  // B2937: the "Keep your account secure" gate (synthetic page texts; the live wizard's labels are UNMEASURED)
+  const KS = "Keep your account secure\nYour organization requires you to set up the following methods of proving who you are.\nMicrosoft Authenticator\nI want to use a different authenticator app\nNext";
+  const gateCases = [
+    ["add mode accepts 'Keep your account secure' as the wizard", pageGate(KS, "add", false), "wizard"],
+    ["add mode accepts the lower-case interrupt line \"Let's keep your account secure\"", pageGate("Let's keep your account secure\nNext", "add", false), "wizard"],
+    ["prove mode STOPs on 'Keep your account secure'", pageGate(KS, "prove", false), "stop"],
+    ["add mode STOPs on a second wizard page (after the walk)", pageGate(KS, "add", true), "stop"],
+    ["add mode STOPs on 'More information required' beside it", pageGate("More information required\nYour organization needs more information to keep your account secure", "add", false), "stop"],
+    ["add mode STOPs on 'security defaults' beside it", pageGate("Your organization uses security defaults. Keep your account secure", "add", false), "stop"],
+    ["add mode STOPs on 'Conditional Access'", pageGate("Conditional Access policy", "add", false), "stop"],
+    ["v2 union BLOCK_RE still matches the phrase", BLOCK_RE.test(KS) ? { stop: "x" } : null, "stop"],
+    ["plain page passes", pageGate("Security info\nAdd sign-in method", "add", false), null]];
+  let gateOk = true;
+  const kindOf = (g) => g ? (g.wizard ? "wizard" : "stop") : null;
+  for (const [name, g, want] of gateCases) { const got = kindOf(g); gateOk &&= got === want; log(`gate: ${name}: ${got || "none"} (want ${want || "none"})`); }
+  // planted control that must FAIL: claim prove mode walks the wizard; the check must refuse it
+  const planted = kindOf(pageGate(KS, "prove", false)) === "wizard";
+  log(`gate planted control (prove mode as wizard): ${planted ? "ACCEPTED (control DID NOT FIRE)" : "refused (control FIRED)"}`);
+  const pass = v.ok && v.fired && allow && nPw === 1 && nSec === 0 && loaderOk && appendOk && !tampered.ok && decOk && badRefused && secretLikeOk && gateOk && !planted;
   log(`SELFTEST ${pass ? "PASS" : "FAIL"}`);
   return pass;
 }
@@ -216,7 +234,22 @@
 }
 
 // ---- sign-in pages (Rule 2 hosts only) ----
-const BLOCK_RE = /security defaults|has been blocked|been blocked|is blocked|Conditional Access|can't get there from here|More information required|need(s)? more information|Help us protect your account|Action Required|update your password|password has expired|Keep your account secure/i;
+// B2937: BLOCK_RE split in two. Every word but "Keep your account secure" is a STOP in every mode, as before.
+// "Keep your account secure" (the MFA registration wizard) is walked in add mode ONLY, once, and only when
+// no other block word is on the same page; in prove mode, or after the wizard is done, it stays a STOP.
+const BLOCK_OTHER_RE = /security defaults|has been blocked|been blocked|is blocked|Conditional Access|can't get there from here|More information required|need(s)? more information|Help us protect your account|Action Required|update your password|password has expired/i;
+const KEEP_RE = /Keep your account secure/i;
+const BLOCK_RE = new RegExp(BLOCK_OTHER_RE.source + "|" + KEEP_RE.source, "i"); // the v2 union, for reference and the selftest
+let WIZ = false; // true while add mode takes the wizard path
+let WIZ_DONE = false; // set once the wizard is left (or security-info was reached directly): a later wizard page is a STOP
+function pageGate(t, mode, wizDone){
+  const o = t.match(BLOCK_OTHER_RE); if (o) return { stop: o[0] };
+  const k = t.match(KEEP_RE); if (!k) return null;
+  if (mode === "add" && !wizDone) return { wizard: k[0] };
+  return { stop: k[0] };
+}
+// Wizard pages after the code: only these words let the driver click Next / Done (else hold, never guess).
+const WIZ_OK_RE = /successfully registered|successfully set up|registered successfully|Success!|You have successfully set up your security info/i;
 const DENY_RE = /request (was )?denied|you denied|denied (the|this) request|Sign-in request denied/i;
 const NOHEAR_RE = /didn.t hear from you|request timed out|didn.t receive a response/i;
 const APPROVE_RE = /Approve sign.in request|Open your Authenticator app|Enter the number shown/i;
@@ -232,7 +265,15 @@
   for (const p of livePages()) {
     const h = hostOf(p.url()); if (!LOGIN_HOSTS.has(h)) continue;
     const t = await bodyText(p);
-    const bm = t.match(BLOCK_RE); if (bm) throw new Stop(`sign-in page shows a block or extra-information page ("${bm[0]}")`);
+    const g = pageGate(t, MODE, WIZ_DONE);
+    if (g && g.stop) throw new Stop(`sign-in page shows a block or extra-information page ("${g.stop}")`);
+    if (g && g.wizard) {
+      // add mode: the "Keep your account secure" interrupt is left to the wizard walk, unless the page also asks for a password,
+      // a username or an approval (ambiguous: STOP)
+      if (APPROVE_RE.test(t) || DENY_RE.test(t) || NOHEAR_RE.test(t) || await vis(p.locator('input[name="passwd"], input[name="loginfmt"]'))) throw new Stop(`sign-in page shows "${g.wizard}" together with a sign-in prompt (ambiguous)`);
+      if (approvalOn) { approvalOn = false; log("approval page gone (wizard page)"); }
+      continue;
+    }
     if (DENY_RE.test(t)) { log(`denied pattern matched ("${t.match(DENY_RE)[0]}")`); await shot("denied_page"); throw new Stop("approval request denied"); }
     if (NOHEAR_RE.test(t)) { log(`no-answer pattern matched ("${t.match(NOHEAR_RE)[0]}")`); await shot("no_answer_page"); throw new Stop("no approval: the page says it did not hear back"); }
     if (PWERR_RE.test(t) || await vis(p.locator("#passwordError"))) throw new Stop("the page refused the password");
@@ -286,7 +327,7 @@
   for (;;) {
     check();
     if (await loginPass()) { if (!approvalOn) deadline = Math.max(deadline, Date.now() + 60000); else deadline = Math.max(deadline, approvalSince + 5 * 60 * 1000 + 5000); continue; }
-    if (await cond()) return true;
+    const v = await cond(); if (v) return v; // B2937: the value itself (was `true`, so "ok"/"bad" never reached the caller)
     if (Date.now() > deadline) return false;
     await sleep(700);
   }
@@ -294,9 +335,22 @@
 async function onSecurityInfo(){
   const p = livePages().find(q => hostOf(q.url()) === "mysignins.microsoft.com"); if (!p) return false;
   const t = await bodyText(p);
-  if (/More information required|Keep your account secure/i.test(t)) throw new Stop("mysignins shows an extra-information page");
+  if (/More information required/i.test(t)) throw new Stop("mysignins shows an extra-information page");
+  if (KEEP_RE.test(t)) { if (MODE === "add" && !WIZ_DONE) return false; throw new Stop("mysignins shows an extra-information page"); } // add: landing() routes it to the wizard
   return /Security info/i.test(t) && await vis(p.getByRole("button", { name: /Add sign-in method/i }).or(p.getByRole("link", { name: /Add sign-in method/i })));
 }
+// add mode: where did the sign-in land? "si" (security-info), "wizard" (a "Keep your account secure" page on a Rule 2 host), or false
+async function landing(){
+  if (MODE === "add" && !WIZ_DONE) {
+    for (const p of livePages()) {
+      if (!TOP.has(hostOf(p.url()))) continue;
+      const g = pageGate(await bodyText(p), MODE, WIZ_DONE);
+      if (g && g.stop) throw new Stop(`page shows a block or extra-information page ("${g.stop}")`);
+      if (g && g.wizard) return "wizard";
+    }
+  }
+  return (await onSecurityInfo()) ? "si" : false;
+}
 async function methodCounts(){
   const p = livePages().find(q => hostOf(q.url()) === "mysignins.microsoft.com"); const t = p ? await bodyText(p) : "";
   return { msauth: (t.match(/Microsoft Authenticator/g) || []).length, totp: (t.match(/Time-based one-time password|\bTOTP\b/gi) || []).length, app: (t.match(/^\s*Authenticator app\s*$/gim) || []).length };
@@ -379,11 +433,54 @@
   try {
     STEP = "open security-info"; await cur().goto(START_URL, { timeout: 60000 }).catch(() => log("first navigation did not settle (continuing to watch)"));
     await shot("start");
-    const ok = await waitFor("sign-in", onSecurityInfo, 120000);
-    if (!ok) { await hold("sign-in-landing"); if (!(await onSecurityInfo())) throw new Stop("security-info page not reached"); }
+    let where = await waitFor("sign-in", landing, 120000);
+    if (!where) { await hold("sign-in-landing"); where = await landing(); if (!where) throw new Stop("security-info page not reached"); }
+    const diff = [p => p.getByRole("link", { name: /different authenticator app/i }), p => p.getByRole("button", { name: /different authenticator app/i }), p => p.getByText(/I want to use a different authenticator app/i)];
+    let before;
+    if (where === "wizard") {
+      // B2937: "Keep your account secure" (MFA registration wizard), add mode only: walked as the add path, the same method as Step 3.
+      // Chosen over "Skip for now": a skipped wizard comes back at the next sign-in, where prove mode STOPs on it.
+      WIZ = true;
+      log(`landed on a "Keep your account secure" page (prompts so far ${promptCount}): walking it as the add path`);
+      status("WORKING: Step 3 'Keep your account secure' wizard met after sign-in; walking it as the add path (add mode)");
+      await shot("keep_secure"); // masked; no QR page has been opened yet
+      before = { msauth: 0, totp: 0, app: 0 };
+      log("wizard path: no security-info list before the method; before-counts taken as 0 (env secret-line count was 0 at start)");
+      // 1. an interrupt page on a sign-in host: its Next opens the wizard on mysignins
+      if (LOGIN_HOSTS.has(hostOf(cur().url()))) {
+        await act("wizard: Next (interrupt page)", [p => p.getByRole("button", { name: /^Next$/ })]);
+        const there = await waitFor("wizard: open on mysignins", async () => hostOf(cur().url()) === "mysignins.microsoft.com" && KEEP_RE.test(await bodyText(cur())), 60000);
+        if (!there) { await hold("wizard: open on mysignins"); if (!(hostOf(cur().url()) === "mysignins.microsoft.com" && KEEP_RE.test(await bodyText(cur())))) throw new Stop("the wizard did not open on mysignins"); }
+      }
+      // The QR code encodes the secret: no screenshot from here until the method is listed.
+      NOSHOT = true; log("no-screenshot window ON (wizard, before any QR page)");
+      // 2. the different-app link, or "I want to set up a different method" -> Authenticator app -> Confirm -> the link
+      const otherM = (p) => p.getByRole("link", { name: /^I want to set up a different method$/i }).or(p.getByRole("button", { name: /^I want to set up a different method$/i }));
+      const first = await waitFor("wizard: first step", async () => (await vis(cur().getByText(/I want to use a different authenticator app/i))) ? "diff" : (await vis(otherM(cur()))) ? "other" : false, 30000);
+      log(`wizard first step: ${first || "no named label"}`);
+      if (first === "other") {
+        await act("wizard: I want to set up a different method", [otherM]);
+        const dd = cur().locator('[role=dialog] select, [role=dialog] [role=combobox]');
+        const ddSeen = await waitFor("wizard: method chooser", async () => vis(dd), 20000);
+        if (!ddSeen) await hold("wizard: method chooser");
+        else {
+          const tag = await dd.first().evaluate(e => e.tagName.toLowerCase()).catch(() => "");
+          if (tag === "select") {
+            const labels = await dd.first().locator("option").allInnerTexts();
+            const lab = labels.find(l => /^\s*Authenticator app\s*$/i.test(l)) || labels.find(l => /^\s*Microsoft Authenticator\s*$/i.test(l));
+            if (!lab) await hold("wizard: method chooser (no Authenticator app option)"); else { await dd.first().selectOption({ label: lab.trim() }); log("ACT wizard: choose method (select)"); }
+          } else { await dd.first().click(); await sleep(800); await act("wizard: choose method (dropdown option)", [p => p.getByRole("option", { name: /^Authenticator app$/i }), p => p.getByRole("option", { name: /^Microsoft Authenticator$/i })]); }
+          await act("wizard: Confirm", [p => p.getByRole("button", { name: /^Confirm$/ })]);
+        }
+        const d2 = await waitFor("wizard: different-app link", async () => vis(cur().getByText(/I want to use a different authenticator app/i)), 30000);
+        if (!d2) await hold("wizard: different-app link");
+      } else if (!first) await hold("wizard: first step (no named label)");
+      status("WORKING: Step 3 add the method in the wizard (no-screenshot window on)");
+    } else {
+    WIZ_DONE = true; // security-info reached directly: a later "Keep your account secure" page stays a STOP, as in v2
     log(`landed on security-info (prompts so far ${promptCount})`);
     await shot("security_info");
-    const before = await methodCounts(); log(`methods before: Microsoft Authenticator mentions ${before.msauth}, TOTP mentions ${before.totp}, 'Authenticator app' lines ${before.app}`);
+    before = await methodCounts(); log(`methods before: Microsoft Authenticator mentions ${before.msauth}, TOTP mentions ${before.totp}, 'Authenticator app' lines ${before.app}`);
     await act("add sign-in method", [p => p.getByRole("button", { name: /Add sign-in method/i }), p => p.getByRole("link", { name: /Add sign-in method/i })]);
     await shot("add_dialog");
     // choose the method: a list button/option, or a dropdown then Add
@@ -405,8 +502,8 @@
     // The QR code encodes the secret: no screenshot from here until the method is listed.
     NOSHOT = true; log("no-screenshot window ON (before any QR page)");
     status("WORKING: Step 3 add the method (no-screenshot window on)");
+    } // end security-info branch; both paths go on from the different-app link
     STEP = "different authenticator app";
-    const diff = [p => p.getByRole("link", { name: /different authenticator app/i }), p => p.getByRole("button", { name: /different authenticator app/i }), p => p.getByText(/I want to use a different authenticator app/i)];
     await act("I want to use a different authenticator app", diff, 30000);
     // the old page (with its own Next) must be gone before any Next is clicked
     const linkGone = await waitFor("leave get-the-app page", async () => !(await vis(cur().getByText(/I want to use a different authenticator app/i))), 15000);
@@ -484,12 +581,19 @@
         const q = cur(); const t = await bodyText(q);
         if (CODE_BAD_RE.test(t)) return "bad";
         const boxOn = await vis(box);
+        if (WIZ) return (!boxOn && WIZ_OK_RE.test(t)) ? "ok" : false; // wizard: its own success words, never the counts (its page says "Authenticator app")
         const dlg = await vis(q.getByRole("dialog"));
         const m = await methodCounts();
         return (!boxOn && !dlg && (m.totp > before.totp || m.app > before.app)) ? "ok" : false;
       }, 60000);
       if (res === "ok") accepted = true;
       else if (res === "bad") { log(`page refused code attempt ${attempt}; next try waits for the next 30 s window`); const t0 = Date.now() / 1000; await sleep((30 - (t0 % 30) + 0.5) * 1000); }
+      else if (WIZ) {
+        const boxOn = await vis(box); const okText = WIZ_OK_RE.test(await bodyText(cur()));
+        log(`wizard wait after code ended: code box visible ${boxOn}, success words ${okText}`);
+        if (!boxOn && okText) accepted = true;
+        break;
+      }
       else {
         const m = await methodCounts(); const boxOn = await vis(box); const dlg = await vis(cur().getByRole("dialog"));
         log(`listed wait ended: code box visible ${boxOn}, dialog visible ${dlg}, counts rose ${m.totp > before.totp || m.app > before.app}`);
@@ -497,6 +601,35 @@
         break;
       }
     }
+    if (WIZ) {
+      // finish the wizard: Next / Done only on a mysignins page that shows the success words; anything else: hold (never guess)
+      if (!accepted) throw new Stop("the wizard did not accept the code (no success words); secret is stored, method not confirmed");
+      log("wizard accepted the code");
+      let reached = false, nexts = 0;
+      for (let i = 0; i < 6 && !reached; i++) {
+        const st = await waitFor("wizard: finish", async () => {
+          if (await onSecurityInfo()) return "si";
+          const q = cur(); if (hostOf(q.url()) !== "mysignins.microsoft.com") return false;
+          const t = await bodyText(q); if (!WIZ_OK_RE.test(t)) return false;
+          if (await vis(q.getByRole("button", { name: /^Done$/ }))) return "done";
+          if (await vis(q.getByRole("button", { name: /^Next$/ }))) return "next";
+          return false;
+        }, 60000);
+        log(`wizard finish state: ${st || "none"}`);
+        if (st === "si") reached = true;
+        else if (st === "done") {
+          await act("wizard: Done", [p => p.getByRole("button", { name: /^Done$/ })]);
+          const left = await waitFor("wizard: leave", async () => !WIZ_OK_RE.test(await bodyText(cur())), 30000);
+          WIZ_DONE = true; log("wizard left: a later 'Keep your account secure' page is a STOP");
+          if (!left) await hold("wizard: Done did not leave the page");
+        }
+        else if (st === "next" && nexts === 0) { nexts++; await act("wizard: Next (after registered)", [p => p.getByRole("button", { name: /^Next$/ })]); }
+        else await hold("wizard: finish (no named label)");
+      }
+      WIZ_DONE = true;
+      if (!reached) throw new Stop("security-info page not reached after the wizard; secret is stored, method not confirmed");
+      log("landed on security-info after the wizard");
+    }
     const after = await methodCounts();
     log(`methods after: Microsoft Authenticator mentions ${after.msauth}, TOTP mentions ${after.totp}, 'Authenticator app' lines ${after.app}`);
     listed = accepted && after.msauth >= 1 && (after.totp > before.totp || after.app > before.app);
```

## selftest output tail (selftest5_b2937.out)
```
19:54:35 b32 decode spaced test secret ok; '1' refused yes (control FIRED)
19:54:35 hold-list secret filter ok
19:54:35 gate: add mode accepts 'Keep your account secure' as the wizard: wizard (want wizard)
19:54:35 gate: add mode accepts the lower-case interrupt line "Let's keep your account secure": wizard (want wizard)
19:54:35 gate: prove mode STOPs on 'Keep your account secure': stop (want stop)
19:54:35 gate: add mode STOPs on a second wizard page (after the walk): stop (want stop)
19:54:35 gate: add mode STOPs on 'More information required' beside it: stop (want stop)
19:54:35 gate: add mode STOPs on 'security defaults' beside it: stop (want stop)
19:54:35 gate: add mode STOPs on 'Conditional Access': stop (want stop)
19:54:35 gate: v2 union BLOCK_RE still matches the phrase: stop (want stop)
19:54:35 gate: plain page passes: none (want none)
19:54:35 gate planted control (prove mode as wizard): refused (control FIRED)
19:54:35 SELFTEST PASS
19:54:35 driver exit 0
```

B2937: DONE
