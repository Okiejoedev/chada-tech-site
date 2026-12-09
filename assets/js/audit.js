/* Chada Tech — free AI audit form (4 steps). Saves to public.audits; the run-audits function audits it and emails the PDF. */
(function () {
  "use strict";
  var form = document.getElementById("audit-form");
  if (!form) return;
  var steps = form.querySelectorAll(".a-step"), cur = 1, started = Date.now();
  var alertBox = form.querySelector(".form-alert");
  var back = form.querySelector("[data-back]"), next = form.querySelector("[data-next]"), submit = form.querySelector("[type=submit]");

  function err(msg) { alertBox.className = "form-alert" + (msg ? " error" : ""); alertBox.textContent = msg || ""; }
  function show(n, noScroll) {
    cur = n;
    steps.forEach(function (s) { s.hidden = Number(s.getAttribute("data-step")) !== n; });
    back.hidden = n === 1; next.hidden = n === steps.length; submit.hidden = n !== steps.length;
    form.querySelector("[data-stepcount]").textContent = "Step " + n + " of " + steps.length;
    form.querySelector(".a-progress i").style.width = (n / steps.length * 100) + "%";
    err("");
    if (!noScroll) form.scrollIntoView({ block: "start", behavior: "smooth" });
  }
  function validate(n) {
    var s = form.querySelector('[data-step="' + n + '"]'), ok = true, first = null;
    function bad(el) { var f = el.closest(".field,.check"); if (f) f.classList.add("invalid"); ok = false; if (!first) first = el; }
    s.querySelectorAll("[required]").forEach(function (el) {
      if (el.type === "checkbox" ? !el.checked : !String(el.value).trim()) bad(el);
    });
    var p = s.querySelector("[name=problems]");
    if (p && p.value.trim().length < 10) bad(p);
    var e = s.querySelector("[name=email]");
    if (e && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e.value.trim())) bad(e);
    var w = s.querySelector("[name=whatsapp]");
    if (w && w.value.trim() && !CT.normPhone(w.value)) bad(w);
    var nm = s.querySelector("[name=full_name]");
    if (nm && nm.value.trim().length < 2) bad(nm);
    if (!ok) { err("Please check the highlighted fields."); if (first) first.focus(); }
    return ok;
  }
  form.querySelectorAll("input,select,textarea").forEach(function (i) {
    i.addEventListener("input", function () { var f = i.closest(".field,.check"); if (f) f.classList.remove("invalid"); });
    i.addEventListener("change", function () { var f = i.closest(".field,.check"); if (f) f.classList.remove("invalid"); });
  });
  // "Pen and paper mostly" clears the other tools, and the other way round
  form.addEventListener("change", function (e) {
    if (e.target.name !== "tools") return;
    var none = form.querySelector('[name=tools][value=none]');
    if (e.target === none && none.checked) form.querySelectorAll("[name=tools]").forEach(function (x) { if (x !== none) x.checked = false; });
    else if (e.target !== none && e.target.checked) none.checked = false;
  });
  next.addEventListener("click", function () { if (validate(cur)) { show(cur + 1); CT.track && CT.track("audit_step", { step: cur }); } });
  back.addEventListener("click", function () { show(cur - 1); });
  // Enter key in a text field moves forward instead of submitting early
  form.addEventListener("keydown", function (e) {
    if (e.key === "Enter" && e.target.tagName === "INPUT" && cur < steps.length) { e.preventDefault(); next.click(); }
  });

  function all(name) { return Array.prototype.map.call(form.querySelectorAll('[name="' + name + '"]:checked'), function (x) { return x.value; }); }
  function val(name) { var el = form.querySelector('[name="' + name + '"]:checked') || form.querySelector('[name="' + name + '"]:not([type=radio]):not([type=checkbox])'); return el ? String(el.value).trim() : ""; }

  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    if (cur !== steps.length || !validate(cur)) return;
    var hp = form.querySelector(".hp input");
    if (hp && hp.value) { location.href = "../thanks/audit/"; return; }
    if (Date.now() - started < 8000) { err("That was quick! Please check your answers and tap the button again."); started = 0; return; }
    var row = {
      business_name: val("business_name").slice(0, 100), industry: val("industry") || null, sells: val("sells").slice(0, 200) || null,
      years: val("years") || null, team_size: val("team_size") || null, channels: all("channels"), tasks: all("tasks"),
      admin_hours: val("admin_hours") || null, tools: all("tools"), ai_use: val("ai_use") || null,
      problems: val("problems").slice(0, 2000), goal: val("goal") || null, wish: val("wish").slice(0, 300) || null,
      full_name: val("full_name").slice(0, 80), email: val("email").toLowerCase(), whatsapp: val("whatsapp") ? CT.normPhone(val("whatsapp")) : null,
      consent_privacy: true, consent_updates: !!form.querySelector("[name=consent_updates]").checked, source: (CT.source || "direct").slice(0, 60)
    };
    submit.disabled = true; var label = submit.textContent; submit.textContent = "Sending…";
    CT.insert("audits", row).then(function () {
      try { sessionStorage.setItem("ct_audit_email", row.email); } catch (e) {}
      CT.track && CT.track("audit_submitted", { industry: row.industry });
      location.href = "../thanks/audit/";
    }).catch(function (e) {
      submit.disabled = false; submit.textContent = label;
      err(e && e.message === "not-configured" ? "The audit isn't switched on yet. Please message us on WhatsApp." : "Something went wrong. Check your data connection and try again.");
    });
  });
  show(1, true);
})();

document.addEventListener("DOMContentLoaded", function () {
  var el = document.querySelector("[data-audit-email]");
  if (!el) return;
  try { var e = sessionStorage.getItem("ct_audit_email"); if (e) el.textContent = e; } catch (x) {}
});
