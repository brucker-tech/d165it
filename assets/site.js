/* D165.IT site behavior. Settings live in config.js. */
(function () {
  var C = window.D165 || {};
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };

  // ---- Embedded in Edlio (iframe): mark page + report height to parent ----
  var embedded = window.self !== window.top;
  if (embedded) {
    document.documentElement.classList.add('embedded');
    var lastH = 0;
    var sendH = function () {
      var h = document.documentElement.scrollHeight;
      if (Math.abs(h - lastH) > 2) { lastH = h; window.parent.postMessage({ d165it: 'height', height: h, page: location.pathname }, '*'); }
    };
    if (window.ResizeObserver) new ResizeObserver(sendH).observe(document.body);
    window.addEventListener('load', function () { sendH(); window.parent.postMessage({ d165it: 'nav', page: location.pathname }, '*'); });
    setInterval(sendH, 1000);
    // Links to other site pages open at top of the parent page
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href]');
      if (a && a.target === '_top') return;
      if (a && /^https?:/.test(a.getAttribute('href')) && a.host !== location.host) a.target = '_blank';
    });
  }

  // ---- Office hours ----
  var mins = function (t) { var p = String(t || '0:0').split(':'); return (+p[0] || 0) * 60 + (+p[1] || 0); };
  var fmt = function (t) { var v = mins(t), h = Math.floor(v / 60), m = v % 60; return ((h % 12) || 12) + (m ? ':' + String(m).padStart(2, '0') : '') + (h < 12 ? ' AM' : ' PM'); };
  var hours = C.hours || {};
  function isOpen() {
    var now = new Date(), d = now.getDay(), n = now.getHours() * 60 + now.getMinutes();
    return d >= 1 && d <= 5 && n >= mins(hours.open) && n < mins(hours.close);
  }
  function paintOffice() {
    var open = isOpen();
    $$('[data-office]').forEach(function (el) {
      el.innerHTML = '<span class="dot' + (open ? '' : ' closed') + '"></span>Tech office ' + (open ? 'open' : 'closed') + ' · M–F ' + fmt(hours.open) + '–' + fmt(hours.close);
    });
    $$('[data-office-note]').forEach(function (el) {
      el.textContent = open ? 'The tech office is open now.' : 'The office is closed right now — we’ll pick this up next school day.';
    });
  }
  paintOffice(); setInterval(paintOffice, 60000);

  // ---- Contact details ----
  var ct = C.contact || {};
  $$('[data-phone]').forEach(function (el) { el.textContent = ct.phone; if (el.tagName === 'A') el.href = ct.phoneHref; });
  $$('[data-email]').forEach(function (el) { if (ct.email) { el.textContent = ct.email; el.href = 'mailto:' + ct.email; } else el.hidden = true; });
  $$('[data-email-wrap]').forEach(function (el) { if (!ct.email) el.hidden = true; });
  $$('[data-location]').forEach(function (el) { if (ct.location) el.textContent = ct.location; else el.hidden = true; });

  // ---- Alert banner ----
  function sessionStorageGet(k) { try { return sessionStorage.getItem(k); } catch (e) { return null; } }
  function sessionStorageSet(k, v) { try { sessionStorage.setItem(k, v); } catch (e) {} }
  var alertEl = $('[data-alert]');
  if (alertEl) $('button', alertEl).addEventListener('click', function () { alertEl.hidden = true; sessionStorageSet('d165-alert', alertEl.dataset.text || ''); });
  function renderAlert(al) {
    if (!alertEl) return;
    al = al || {};
    if (!al.text || sessionStorageGet('d165-alert') === al.text) { alertEl.hidden = true; return; }
    alertEl.dataset.text = al.text;
    alertEl.hidden = false;
    var link = al.link || 'status.html';
    $('p', alertEl).innerHTML = esc(al.text) + ' <a href="' + esc(link) + '" style="color:inherit;font-weight:600">' + esc(al.linkText || 'See status') + '</a>';
  }

  // ---- Status (pill on every page + status page) ----
  function renderStatus(st) {
    st = st || {}; var svcs = st.services || [];
    var issues = svcs.filter(function (s) { return s.state !== 'ok'; });
    var worst = svcs.some(function (s) { return s.state === 'down'; }) ? 'down' : issues.length ? 'warn' : 'ok';
    var overall = issues.length ? issues.length + ' service' + (issues.length > 1 ? 's' : '') + ' with issues' : 'All systems operational';
    $$('[data-status-pill]').forEach(function (el) {
      el.innerHTML = '<span class="dot ' + (worst === 'ok' ? '' : worst) + '"></span>' + overall + ' · view status';
    });
    var sh = $('[data-status-head]');
    if (!sh) return;
    sh.className = 'statushead ' + (worst === 'ok' ? '' : worst);
    $('h1', sh).textContent = issues.length ? overall + ' — we’re on it' : overall;
    $('.dot', sh).className = 'dot ' + (worst === 'ok' ? '' : worst);
    var upd = $('[data-updated]', sh);
    if (st.updated) { upd.hidden = false; upd.textContent = 'Last updated ' + new Date(st.updated).toLocaleString([], { weekday: 'short', month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit' }); }
    else upd.hidden = true;
    var lbl = { ok: 'Operational', warn: 'Degraded', down: 'Outage' };
    $('[data-services]').innerHTML = svcs.map(function (s) {
      var state = lbl[s.state] ? s.state : 'ok';
      return '<div class="row"><span><span class="nm">' + esc(s.name) + '</span><span class="nt">' + esc(s.note || '') + '</span></span><span class="badge ' + (state === 'ok' ? '' : state) + '">' + lbl[state] + '</span></div>';
    }).join('');
    var mt = st.metrics || [], mEl = $('[data-metrics]');
    if (mt.length) { mEl.hidden = false; mEl.querySelector('.grid').innerHTML = mt.map(function (m) { return '<div class="metric"><span class="l">' + esc(m.label) + '</span><span class="v">' + esc(m.value) + '</span><span class="s">' + esc(m.sub || '') + '</span></div>'; }).join(''); }
    else mEl.hidden = true;
    var mn = st.maintenance || [], nEl = $('[data-maint]');
    if (mn.length) nEl.querySelector('.stack').innerHTML = mn.map(function (m) { return '<div class="card mrow"><span class="date">' + esc(m.date) + '</span><span><strong style="color:var(--ink)">' + esc(m.title) + '</strong><span class="nt" style="display:block;font-size:14px;color:var(--ink-4)">' + esc(m.detail || '') + '</span></span></div>'; }).join('');
    else nEl.querySelector('.stack').innerHTML = '<p class="card" style="margin:0;color:var(--ink-3)">No maintenance scheduled right now.</p>';
  }

  // Render saved defaults first, then replace with the live Status sheet via the relay.
  renderAlert(C.alert); renderStatus(C.status);
  var liveUrl = (C.status || {}).liveUrl || ((C.tickets || {}).endpoint ? C.tickets.endpoint + '?status=1' : '');
  if (liveUrl && window.fetch) {
    fetch(liveUrl).then(function (r) { return r.json(); }).then(function (j) {
      if (!j || !j.ok || !j.services || !j.services.length) return;
      var merged = {}; for (var k in (C.status || {})) merged[k] = C.status[k];
      merged.services = j.services; merged.updated = j.updated || '';
      renderStatus(merged);
      renderAlert({ text: j.alert || '', link: 'status.html', linkText: 'See status' });
      if (window.parent !== window) try { window.dispatchEvent(new Event('resize')); } catch (e) {}
    }).catch(function () {});
  }

  // ---- Quick fixes search ----
  var q = $('[data-fix-search]');
  if (q) {
    var none = $('[data-fix-none]');
    q.addEventListener('input', function () {
      var v = q.value.trim().toLowerCase(), shown = 0;
      $$('.fix').forEach(function (f) {
        var hit = !v || f.textContent.toLowerCase().indexOf(v) > -1 || (f.dataset.keys || '').indexOf(v) > -1;
        f.hidden = !hit; if (hit) shown++;
      });
      none.hidden = shown > 0;
      $('q', none).textContent = q.value;
    });
  }
  $$('[data-pw-reset]').forEach(function (el) {
    if (C.links && C.links.passwordReset) { el.href = C.links.passwordReset; } else { el.outerHTML = 'the password reset steps from your building office'; }
  });

  // ---- Fees + estimator ----
  var fees = C.fees || {};
  var money = function (v) { return v == null || v === '' ? null : (typeof v === 'number' ? '$' + v.toFixed(2).replace(/\.00$/, '') : String(v)); };
  $$('[data-fee]').forEach(function (el) { var v = money(fees[el.dataset.fee]); el.textContent = v || 'Contact Tech'; });
  $$('[data-fee-note]').forEach(function (el) { if (fees.note) el.textContent = fees.note; });
  var est = $('[data-estimator]');
  if (est) {
    var part = $('[name=part]', est), cause = $('[name=cause]', est), out = $('[data-est-out]', est), sub = $('[data-est-sub]', est);
    $$('option', part).forEach(function (o) { if (!money(fees[o.value])) o.remove(); });
    if (!part.options.length) { est.hidden = true; }
    var calc = function () {
      if (!part.value) return;
      var p = part.value, w = cause.value, v = money(fees[p]), note = 'Final amount set after our assessment.';
      if (w === 'first' && p !== 'charger') { v = 'Covered'; note = p === 'device' ? 'Uses your one replacement for this school year.' : 'Breaks are covered by the warranty.'; }
      else if (w === 'used' && p === 'screen') { v = 'Covered'; note = 'Breaks are covered by the warranty.'; }
      else if (w !== 'none' && p === 'charger') { note = 'Ask Tech whether your warranty covers chargers.'; }
      out.textContent = v; sub.textContent = note;
    };
    part.addEventListener('change', calc); cause.addEventListener('change', calc); calc();
  }
  $$('[data-care-flyer]').forEach(function (el) { if (C.links && C.links.careFlyer) el.href = C.links.careFlyer; else el.hidden = true; });

  // ---- AUP ----
  var aup = C.aup || {};
  $$('[data-aup-link]').forEach(function (el) { if (aup.url) el.href = aup.url; else el.hidden = true; });
  $$('[data-aup-meta]').forEach(function (el) {
    var bits = []; if (aup.year) bits.push(aup.year + ' school year'); if (aup.policy) bits.push('Board Policy ' + aup.policy); if (aup.reviewed) bits.push('last reviewed ' + aup.reviewed);
    if (bits.length) el.textContent = bits.join(' · '); else el.hidden = true;
  });
  $$('[data-approved-apps]').forEach(function (el) { if (C.links && C.links.approvedApps) el.href = C.links.approvedApps; else el.hidden = true; });
  $$('[data-security-email]').forEach(function (el) {
    var to = ct.securityEmail || ct.email || (C.tickets || {}).ticketEmail;
    if (to) el.href = 'mailto:' + to + '?subject=' + encodeURIComponent('Suspicious email report'); else el.hidden = true;
  });

  // ---- Security tips ----
  var tipEl = $('[data-tip]');
  if (tipEl) {
    var tips = $$('li', $('[data-tips]')).map(function (li) { return li.textContent; }), ti = 0;
    var showTip = function () { tipEl.textContent = tips[ti]; $('[data-tip-num]').textContent = 'Security tip ' + (ti + 1) + ' of ' + tips.length; };
    $('[data-tip-next]').addEventListener('click', function () { ti = (ti + 1) % tips.length; showTip(); }); showTip();
  }

  // ---- Ticket wizard ----
  var form = $('[data-ticket]');
  if (form) {
    var tk = C.tickets || {}, step = 1, data = { cat: 'device', urg: 'normal' };
    var qcat = (location.search.match(/[?&]cat=(\w+)/) || [])[1];
    if (qcat && form.querySelector('[data-cat="' + qcat + '"]')) { data.cat = qcat; if (qcat === 'data') { $('[name=role]', form).value = 'parent'; data.urg = 'low'; } }
    var queues = { device: 'Device repair', damage: 'Device repair', account: 'Accounts & access', wifi: 'Network', print: 'Printing', av: 'Classroom tech', app: 'Software support', software: 'Software approval (SOPPA review)', data: 'Student data privacy', other: 'Help desk' };
    var hints = { device: 'What is it doing (or not doing)? Any error message?', damage: 'When and how did it happen?', account: 'What were you signing in to, and what message did you see?', wifi: 'Which network, and is it just your device or everyone nearby?', print: 'Which printer, and what happens when you print?', av: 'What equipment, and what have you tried?', app: 'Which app or website, and what went wrong?', software: 'What will students do with it, and why this tool? Is there an approved tool that does the same job?', data: 'Anything else we should know about your request (e.g. which information you believe is wrong).', other: 'Tell us what you need.' };
    var urgName = { low: 'Low', normal: 'Normal', high: 'High' };
    var names = ['About you', 'The issue', 'Details'];
    var paint = function () {
      $$('[data-step]', form).forEach(function (s) { s.hidden = +s.dataset.step !== step; });
      $$('.progress span', form).forEach(function (b, i) { b.className = i < step ? 'on' : ''; });
      $('[data-step-label]', form).textContent = 'Step ' + step + ' of 3 · ' + names[step - 1];
      $('[data-back]', form).hidden = step === 1;
      $('[data-next]', form).textContent = step < 3 ? 'Next →' : 'Send to Technology';
      var role = $('[name=role]', form).value;
      $('[data-if=parent]', form).hidden = role !== 'parent';
      $('[data-if=studentid]', form).hidden = role === 'Staff';
      $('[data-if=tag]', form).hidden = !(data.cat === 'device' || data.cat === 'damage');
      $('[data-if=damage]', form).hidden = data.cat !== 'damage';
      $('[data-if=account]', form).hidden = data.cat !== 'account';
      $('[data-if=room]', form).hidden = ['wifi', 'print', 'av'].indexOf(data.cat) < 0;
      $('[data-if=software]', form).hidden = data.cat !== 'software';
      $('[data-if=data]', form).hidden = data.cat !== 'data';
      $$('[data-req-software]', form).forEach(function (i) { i.required = data.cat === 'software'; });
      $$('[data-req-data]', form).forEach(function (i) { i.required = data.cat === 'data'; });
      $$('[data-cat]', form).forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.cat === data.cat); });
      $$('[data-urg]', form).forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.urg === data.urg); });
      $('[name=description]', form).placeholder = hints[data.cat];
      $('[data-queue]').textContent = queues[data.cat];
      var pr = $('[data-prio]'); pr.textContent = urgName[data.urg];
      pr.style.background = { low: '#E3F2E5', normal: '#E6EEF8', high: '#FDE2E2' }[data.urg];
      pr.style.color = { low: '#1F6B2D', normal: '#1E4F8A', high: '#9B1C1C' }[data.urg];
      var sla = (tk.sla || {})[data.urg], slaRow = $('[data-sla-row]');
      slaRow.hidden = !sla; if (sla) $('[data-sla]').textContent = sla;
    };
    $$('[data-cat]', form).forEach(function (b) { b.addEventListener('click', function () { data.cat = b.dataset.cat; paint(); }); });
    $$('[data-urg]', form).forEach(function (b) { b.addEventListener('click', function () { data.urg = b.dataset.urg; paint(); }); });
    $('[name=role]', form).addEventListener('change', paint);
    var desc = $('[name=description]', form);
    desc.addEventListener('input', function () { $('[data-count]', form).textContent = desc.value.length; });
    $('[data-back]', form).addEventListener('click', function () { step--; paint(); form.scrollIntoView({ block: 'start' }); });
    // Email rules: student IDs (digits) @marengo165.org are allowed; any other
    // @marengo165.org address is staff and goes to Incident IQ; every other domain
    // must have a real mail server (MX record), so test@test.com is rejected.
    var emailEl = $('[data-no-staff-email]', form), emailMsg = $('[data-staff-email-msg]', form);
    var IIQ_LINK = ' <a href="' + esc((C.tickets || {}).portal || 'https://marengo165.incidentiq.com/') + '" target="_blank" rel="noopener">Incident IQ</a>';
    var emailErr = function (html) {
      emailEl.setCustomValidity(html ? 'Check your email address.' : '');
      emailMsg.hidden = !html; if (html) emailMsg.innerHTML = html;
      return !html;
    };
    var mxCache = {};
    var hasMailServer = function (domain) {
      if (mxCache[domain] !== undefined) return Promise.resolve(mxCache[domain]);
      return fetch('https://dns.google/resolve?name=' + encodeURIComponent(domain) + '&type=MX')
        .then(function (r) { return r.json(); })
        .then(function (j) {
          var ok = j.Status === 0 && (j.Answer || []).some(function (a) { return a.type === 15 && !/\s\.?$/.test(a.data.trim()) && a.data.trim() !== '0 .'; });
          mxCache[domain] = ok; return ok;
        })
        .catch(function () { return true; });   // lookup unavailable: don't block the person
    };
    var checkEmailSync = function () {
      var v = emailEl.value.trim().toLowerCase(), m = v.match(/^([^\s@]+)@([a-z0-9.-]+\.[a-z]{2,})$/);
      if (!v) return emailErr('');
      if (!m) return emailErr('Enter a full email address, like name@gmail.com.');
      if (m[2] === 'marengo165.org') {
        if (/^\d+$/.test(m[1])) { var role = $('[name=role]', form); if (role.value !== 'Student') { role.value = 'Student'; paint(); } return emailErr(''); }
        return emailErr('District staff emails (@marengo165.org) can\'t be used here. Please submit your ticket in' + IIQ_LINK + '.');
      }
      return emailErr('');
    };
    var checkEmail = function () {
      if (!checkEmailSync()) return Promise.resolve(false);
      var domain = emailEl.value.trim().toLowerCase().split('@')[1];
      if (domain === 'marengo165.org') return Promise.resolve(true);
      return hasMailServer(domain).then(function (ok) {
        return ok ? true : emailErr('We can\'t deliver email to “' + esc(domain) + '”. Please use a real email address so we can reply.');
      });
    };
    if (emailEl) {
      emailEl.addEventListener('input', function () { if (!emailMsg.hidden) checkEmailSync(); });
      emailEl.addEventListener('blur', checkEmail);
    }
    var valid = function () {
      if (step === 1 && emailEl) checkEmailSync();
      var bad = $$('[data-step="' + step + '"] [required]', form).filter(function (i) { return !i.checkValidity(); });
      if (bad.length) { bad[0].reportValidity(); return false; } return true;
    };
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!valid()) return;
      if (step === 1 && emailEl) {
        var nb = $('[data-next]', form); nb.disabled = true;
        checkEmail().then(function (ok) {
          nb.disabled = false;
          if (!ok) { emailEl.focus(); return; }
          step++; paint(); form.scrollIntoView({ block: 'start' });
        });
        return;
      }
      if (step < 3) { step++; paint(); form.scrollIntoView({ block: 'start' }); return; }
      var fd = {}; $$('input,select,textarea', form).forEach(function (i) { if (i.name && i.type !== 'file') fd[i.name] = i.value; });
      fd.category = $('[data-cat="' + data.cat + '"]', form).textContent.trim(); fd.queue = queues[data.cat]; fd.urgency = urgName[data.urg];
      var err = $('[data-error]', form); err.hidden = true;
      var finish = function (ok, extra) {
        if (!ok) { err.hidden = false; err.textContent = 'We couldn’t send that. Please call ' + ct.phone + '.'; return; }
        form.hidden = true; var d = $('[data-done]'); d.hidden = false;
        $('[data-done-queue]', d).textContent = fd.queue;
        if (extra) $('[data-done-msg]', d).textContent = extra;
      };
      fd.dataCertify = $('[name=dataCertify]', form).checked ? 'Yes' : 'No';
      var body = ['Name: ' + fd.name, 'Email: ' + fd.email, 'Role: ' + fd.role, 'Building: ' + fd.building, fd.student ? 'Student: ' + fd.student : '', fd.studentId ? 'Student ID #: ' + fd.studentId : '', 'Category: ' + fd.category, (fd.asset && (data.cat === 'device' || data.cat === 'damage')) ? 'Asset tag: ' + fd.asset : '', (fd.damage && data.cat === 'damage') ? 'What happened: ' + fd.damage : '', (fd.account && data.cat === 'account') ? 'Account: ' + fd.account : '', (fd.room && ['wifi', 'print', 'av'].indexOf(data.cat) > -1) ? 'Room: ' + fd.room : '',
        data.cat === 'software' ? 'App: ' + fd.swName + (fd.swUrl ? ' (' + fd.swUrl + ')' : '') + '\nGrades/subject: ' + fd.swGrades + '\nStudents log in / enter info: ' + fd.swData + '\nCost: ' + fd.swCost : '',
        data.cat === 'data' ? 'Request: ' + fd.dataType + '\nStudent: ' + fd.dataStudent + ' — ' + fd.dataSchool + '\nParent phone: ' + fd.dataPhone + '\nParent address: ' + fd.dataAddress + '\nParent/guardian certification (typed-name signature): ' + (fd.dataCertify === 'Yes' ? 'Yes — ' + fd.name + ', ' + new Date().toLocaleDateString() : 'No') : '', 'Urgency: ' + fd.urgency, '', fd.description].filter(Boolean).join('\n');
      var subject = '[' + fd.urgency + '] ' + fd.category + ' — ' + fd.building;
      var mailHref = tk.ticketEmail ? 'mailto:' + tk.ticketEmail + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body) : '';
      var fail = function () {
        err.hidden = false;
        err.innerHTML = '';
        err.appendChild(document.createTextNode('We couldn’t send that right now. Please call ' + ct.phone + (mailHref ? ', or ' : '.')));
        if (mailHref) { var a = document.createElement('a'); a.href = mailHref; a.textContent = 'send it by email instead'; err.appendChild(a); err.appendChild(document.createTextNode('.')); }
      };
      if (tk.endpoint) {
        var btn = $('[data-next]', form); btn.disabled = true; btn.textContent = 'Sending…';
        fetch(tk.endpoint, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify({ fields: fd, subject: subject, body: body }) })
          .then(function (r) { return r.json(); })
          .then(function (j) { if (j && j.ok) finish(true, 'Your request was sent to the Technology team. You’ll hear back by email.'); else fail(); })
          .catch(fail)
          .then(function () { btn.disabled = false; btn.textContent = 'Send to Technology'; });
      } else if (mailHref) {
        location.href = mailHref;
        finish(true, 'Your email app opened with the ticket filled in — press Send there to finish.');
      } else {
        finish(false);
      }
    });
    $('[data-again]').addEventListener('click', function () { form.reset(); step = 1; data = { cat: 'device', urg: 'normal' }; form.hidden = false; $('[data-done]').hidden = true; $('[data-count]', form).textContent = 0; paint(); });
    paint();
  }
  // ---- Chromebook warranty enrollment ----
  var wf = $('[data-warranty]');
  if (wf) {
    var wEmail = $('[data-w-email]', wf), wMsg = $('[data-w-email-msg]', wf), wErr = $('[data-error]', wf);
    var wThanks = $('[data-w-thanks]'), wBtn = $('[data-submit]', wf);
    $$('[data-pay-link]').forEach(function (a) { a.href = (C.links || {}).warrantyPayment || '#'; });
    // Enrollment window
    var wcfg = C.warranty || {}, today = new Date(), pad = function (n) { return (n < 10 ? '0' : '') + n; };
    var ymd = today.getFullYear() + '-' + pad(today.getMonth() + 1) + '-' + pad(today.getDate());
    var fmt = function (d) { var p = d.split('-'); return new Date(+p[0], +p[1] - 1, +p[2]).toLocaleDateString([], { month: 'long', day: 'numeric', year: 'numeric' }); };
    var preview = /[?&]preview=1/.test(location.search);
    var wClosed = !preview && wcfg.open && wcfg.close && (ymd < wcfg.open || ymd > wcfg.close);
    if (wClosed) {
      var cl = $('[data-w-closed]'); cl.hidden = false;
      var sb = $('[data-submit]', wf); sb.disabled = true; sb.textContent = ymd < wcfg.open ? 'Opens ' + fmt(wcfg.open) : 'Enrollment closed';
      if (ymd < wcfg.open) { $('[data-w-closed-title]').textContent = 'Enrollment opens ' + fmt(wcfg.open); $('[data-w-closed-msg]').textContent = 'You can look over the form below now. Submissions open ' + fmt(wcfg.open) + ' and close ' + fmt(wcfg.close) + '.'; }
      else { $('[data-w-closed-title]').textContent = 'Enrollment is closed'; $('[data-w-closed-msg]').textContent = 'The ' + (wcfg.schoolYear || '') + ' enrollment window ended ' + fmt(wcfg.close) + '. Questions? Call ' + ct.phone + '.'; }
    }
    var wSetEmail = function (msg) { wEmail.setCustomValidity(msg ? 'Check your email address.' : ''); wMsg.hidden = !msg; wMsg.textContent = msg || ''; return !msg; };
    var wCheckEmail = function () {
      var v = wEmail.value.trim().toLowerCase(), m = v.match(/^[^\s@]+@([a-z0-9.-]+\.[a-z]{2,})$/);
      if (!m) return Promise.resolve(wSetEmail('Enter a full email address, like name@gmail.com.'));
      wSetEmail('');
      if (m[1] === 'marengo165.org') return Promise.resolve(true);
      return fetch('https://dns.google/resolve?name=' + encodeURIComponent(m[1]) + '&type=MX').then(function (r) { return r.json(); })
        .then(function (j) {
          var ok = j.Status === 0 && (j.Answer || []).some(function (a) { return a.type === 15 && a.data.trim() !== '0 .'; });
          return ok ? true : wSetEmail('We can’t deliver email to “' + m[1] + '”. Please use a real email address.');
        }).catch(function () { return true; });
    };
    wEmail.addEventListener('input', function () { if (!wMsg.hidden) wSetEmail(''); });
    wEmail.addEventListener('blur', wCheckEmail);
    wf.addEventListener('submit', function (e) {
      e.preventDefault(); wErr.hidden = true;
      if (wClosed) { wErr.hidden = false; wErr.textContent = 'Enrollment is open ' + fmt(wcfg.open) + ' – ' + fmt(wcfg.close) + '. Please come back then to submit.'; return; }
      var bad = $$('[required]', wf).filter(function (i) { return !i.checkValidity(); });
      if (bad.length) { bad[0].reportValidity(); return; }
      wBtn.disabled = true; wBtn.textContent = 'Checking…';
      wCheckEmail().then(function (ok) {
        if (!ok) { wEmail.focus(); return false; }
        var fd = {}; $$('input,select', wf).forEach(function (i) { if (i.name) fd[i.name] = i.type === 'checkbox' ? (i.checked ? 'Yes' : 'No') : i.value.trim(); });
        if (!fd.asset) fd.asset = 'Not provided';
        var tk = C.tickets || {};
        if (!tk.endpoint) throw new Error('no endpoint');
        wBtn.textContent = 'Sending…';
        return fetch(tk.endpoint, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify({ type: 'warranty', fields: fd }) })
          .then(function (r) { return r.json(); })
          .then(function (j) {
            if (!j || !j.ok) throw new Error((j && j.error) || 'failed');
            $('[data-w-student]').textContent = fd.student;
            wThanks.hidden = false; window.scrollTo(0, 0);
            if (window.parent !== window) window.parent.postMessage({ d165it: 'nav', page: location.pathname }, '*');
            $('[data-pay-link]', wThanks).focus();
            return true;
          });
      }).catch(function () {
        wErr.hidden = false;
        wErr.textContent = 'We couldn’t send that right now. Please try again, or call ' + ct.phone + '.';
      }).then(function () { if (!wClosed) { wBtn.disabled = false; wBtn.textContent = 'Submit enrollment'; } });
    });
    $('[data-w-again]').addEventListener('click', function () { wf.reset(); wThanks.hidden = true; window.scrollTo(0, 0); $('[name=student]', wf).focus(); });
  }

  $$('[data-portal]').forEach(function (el) { el.href = (C.tickets || {}).portal || '#'; });
})();
