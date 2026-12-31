/* AI Fur Good static demo. No network calls except fetching local data.json/model.json.
   Fresh-input scoring replicates the exported sklearn pipeline exactly:
   median-impute -> standardize -> multinomial logistic (coef/intercept in model.json). */
(function () {
  "use strict";
  var WAIT_LABEL = {0: "same-day (assumed 0.5d)", 1: "~4d", 2: "~19d", 3: "~60d", 4: "~120d"};

  fetch("data.json").then(function (r) { return r.json(); }).then(function (doc) {
    var box = document.getElementById("pets");
    box.innerHTML = "";
    doc.pets.forEach(function (p) {
      var card = document.createElement("article");
      card.className = "card";
      card.innerHTML = "<strong></strong><br>Type code: " + p.type_code +
        "<br>Age: " + p.age_months + " mo<br>Gender code: " + p.gender_code +
        "<br>Color code: " + p.color1_code + "<br>Photos listed: " + p.photo_amt +
        "<br>Predicted wait class: " + p.predicted_class + " (" + WAIT_LABEL[p.predicted_class] + ")" +
        "<br>Confidence: " + Math.round(p.confidence * 100) + "%" +
        "<br><strong>Funding goal: $" + p.funding_goal_usd.toFixed(2) + "</strong>";
      card.querySelector("strong").textContent = p.display_id;
      var btn = document.createElement("button");
      btn.type = "button";
      btn.textContent = "Sponsor (simulated)";
      btn.addEventListener("click", function () {
        var panel = document.getElementById("checkout");
        document.getElementById("checkout-text").textContent =
          "Sponsoring " + p.display_id + " — goal $" + p.funding_goal_usd.toFixed(2) +
          " (assumed) — SIMULATED, no payment taken.";
        panel.hidden = false;
        panel.scrollIntoView({behavior: "smooth"});
      });
      card.appendChild(btn);
      box.appendChild(card);
    });
  }).catch(function () {
    document.getElementById("pets").textContent = "Could not load data.json — serve this folder over http (e.g. python3 -m http.server), not file://.";
  });

  document.getElementById("checkout-close").addEventListener("click", function () {
    document.getElementById("checkout").hidden = true;
  });

  var modelPromise = fetch("model.json").then(function (r) { return r.json(); });

  document.getElementById("fresh-form").addEventListener("submit", function (ev) {
    ev.preventDefault();
    var fd = new FormData(ev.target);
    var desc = String(fd.get("description") || "");
    var name = String(fd.get("petName") || "");
    var values = {
      Type: num(fd.get("Type")), Age: num(fd.get("Age")), Gender: num(fd.get("Gender")),
      Color1: num(fd.get("Color1")), Fee: num(fd.get("Fee")), PhotoAmt: num(fd.get("PhotoAmt")),
      DescCharLen: desc.length,
      DescWordCount: desc.trim() === "" ? 0 : desc.trim().split(/\s+/).length,
      DescExclaim: (desc.match(/!/g) || []).length,
      HasName: name.trim() === "" ? 0 : 1,
      NameLen: name.length
    };
    modelPromise.then(function (model) {
      var scores = model.classes.map(function (cls, ci) {
        var s = model.intercept[ci];
        model.features.forEach(function (f, fi) {
          var v = values.hasOwnProperty(f) ? values[f] : model.medians[f];
          if (v === null || v === undefined || isNaN(v)) v = model.medians[f];
          var z = (v - model.scaler_mean[fi]) / model.scaler_scale[fi];
          s += model.coef[ci][fi] * z;
        });
        return {cls: cls, score: s};
      });
      scores.sort(function (a, b) { return b.score - a.score; });
      var best = scores[0];
      var exps = scores.map(function (s) { return Math.exp(s.score - best.score); });
      var conf = 1 / exps.reduce(function (a, b) { return a + b; }, 0);
      document.getElementById("fresh-result").textContent =
        "Preview prediction: class " + best.cls + " (" + WAIT_LABEL[best.cls] + "), confidence " +
        Math.round(conf * 100) + "%. Preview model only — full HGB model in notebook.";
    }).catch(function () {
      document.getElementById("fresh-result").textContent = "model.json unavailable — serve over http.";
    });
  });

  function num(v) { var n = parseFloat(v); return isNaN(n) ? null : n; }

  var FLAGS = ["Subject Focus", "Eyes", "Face", "Near", "Action", "Accessory",
               "Group", "Collage", "Human", "Occlusion", "Info", "Blur"];
  var flagBox = document.getElementById("flags");
  FLAGS.forEach(function (f) {
    var label = document.createElement("label");
    var cb = document.createElement("input");
    cb.type = "checkbox"; cb.value = f;
    cb.addEventListener("change", updateFlags);
    label.appendChild(cb);
    label.appendChild(document.createTextNode(" " + f));
    flagBox.appendChild(label);
  });
  function updateFlags() {
    var checked = Array.prototype.slice.call(flagBox.querySelectorAll("input:checked")).map(function (c) { return c.value; });
    var missing = FLAGS.filter(function (f) { return checked.indexOf(f) === -1; });
    document.getElementById("flags-result").textContent = checked.length === 0
      ? "Tick flags to see missing prompts."
      : "Present: " + checked.join(", ") + ". Consider adding: " + missing.join(", ") +
        ". (Checklist advice only — Phase 3 found no predictive appeal model.)";
  }
})();
