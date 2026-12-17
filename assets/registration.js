/* D165 Registration page: content comes from the "D165 Registration" Google Sheet
   (through the tech@ relay, ?reg=1). The defaults below show if the sheet can't be reached. */
(function () {
  var C = window.D165 || {};
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var safeUrl = function (u) { u = String(u || '').trim(); return /^https?:\/\//i.test(u) ? u : ''; };

  var DEFAULTS = {
    announcements: [{ status: 'Coming soon', title: '2027–2028 returning student registration', details: 'Returning student registration opens in March 2027. Registration fees are due April 1, 2027.' }],
    dates: [
      { date: 'March 2027', title: 'Returning student registration opens', detail: 'Sign in to Family Access', school: '27-28' },
      { date: '4/1/2027', title: 'Registration fees due', detail: '', school: '27-28' }
    ],
    steps: [
      { type: 'Button', label: 'New student enrollment', link: 'https://skyward.iscorp.com/MarengoUnion165ILStuSTS/NewStudentEnrollment/NewGuardianLoginRequest' },
      { type: 'Button', label: 'Returning student registration', link: 'https://skyward.iscorp.com/MarengoUnion165ILStuSTS/Session/Signin?area=Home&controller=Home&action=Index' },
      { type: 'Checklist', label: 'Two proofs of residency', link: '' },
      { type: 'Checklist', label: "A copy of the student's birth certificate", link: '' },
      { type: 'Checklist', label: 'A valid email address', link: 'https://accounts.google.com/signin' }
    ],
    contacts: [
      { name: 'Olivia Leidig', role: 'District Office Assistant · Student Services & Registration', phone: '815-568-8323', email: 'oleidig@marengo165.org' },
      { name: 'Kathy Burns', role: 'Database Specialist · Student Services & Registration', phone: '815-568-8323', email: 'kburns@marengo165.org' }
    ]
  };
  var TONE = { 'open': 'open', 'coming soon': 'soon', 'closed': 'closed' };
  var MON = ['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC'];
  var chip = function (d) {
    d = String(d || '').trim();
    var m = d.match(/^(\d{1,2})\/(\d{1,2})\/(\d{2,4})$/);
    if (m) return [MON[+m[1] - 1] || '', m[2]];
    var w = d.match(/^([A-Za-z]{3})[A-Za-z]*\.?\s+(\d{1,2})(?:,?\s*\d{4})?$/);
    if (w) return [w[1].toUpperCase(), w[2]];
    var y = d.match(/^([A-Za-z]{3})[A-Za-z]*\.?\s+(\d{4})$/);
    if (y) return [y[1].toUpperCase(), y[2]];
    return ['', d || 'TBD'];
  };

  function render(data) {
    var ann = data.announcements || [];
    $('[data-reg-ann]').innerHTML = ann.length ? ann.map(function (a) {
      var t = TONE[String(a.status || '').toLowerCase()] || 'soon';
      return '<div class="reg-ann"><span class="reg-tag ' + t + '">' + esc(a.status || '') + '</span><strong>' + esc(a.title) + '</strong>' + (a.details ? '<span>' + esc(a.details) + '</span>' : '') + '</div>';
    }).join('') : '<div class="reg-ann"><strong>No announcements right now.</strong><span>Check back soon, or contact Student Services below.</span></div>';

    var btns = (data.steps || []).filter(function (s) { return /button/i.test(s.type) && safeUrl(s.link); });
    $('[data-reg-btns]').innerHTML = btns.map(function (b, i) {
      return '<a class="btn ' + (i ? 'btn-outline' : 'btn-green') + '" href="' + esc(safeUrl(b.link)) + '" target="_blank" rel="noopener">' + esc(b.label) + (i ? '' : ' →') + '</a>';
    }).join('');
    var bmap = {}; btns.forEach(function (b) { bmap[b.label.toLowerCase()] = safeUrl(b.link); });
    var newUrl = btns[0] ? safeUrl(btns[0].link) : '#', retUrl = btns[1] ? safeUrl(btns[1].link) : newUrl;
    document.querySelectorAll('[data-reg-new]').forEach(function (a) { a.href = newUrl; });
    document.querySelectorAll('[data-reg-ret]').forEach(function (a) { a.href = retUrl; });

    // Key dates: one card per school year. YEARS always show (empty ones say "posted here");
    // the sheet's "School year" column (e.g. 26-27) decides which card a row goes in.
    var YEARS = ['26-27', '27-28'];
    var norm = function (s) { return String(s || '').trim().replace(/\s+/g, '').replace(/[\u2013\u2014]/g, '-').replace(/^20(\d\d)-(?:20)?(\d\d)$/, '$1-$2'); };
    var groups = {}, order = YEARS.slice();
    (data.dates || []).forEach(function (d) {
      var y = norm(d.school) || YEARS[YEARS.length - 1];
      if (order.indexOf(y) < 0) order.push(y);
      (groups[y] = groups[y] || []).push(d);
    });
    order.sort();
    $('[data-reg-dates-wrap]').innerHTML = order.map(function (y, k) {
      var rows = groups[y] || [];
      return '<section class="card" aria-labelledby="kd' + k + '" style="flex:1 1 440px;min-width:0"><h2 id="kd' + k + '" class="eyebrow" style="margin:0 0 6px">Key Dates ' + esc(y.replace('-', '\u2013')) + ' School Year</h2><ul class="reg-dates">' +
        (rows.length ? rows.map(function (d) {
          var c = chip(d.date);
          return '<li><span class="reg-chip"><small>' + esc(c[0]) + '</small><b>' + esc(c[1]) + '</b></span><span><strong>' + esc(d.title) + '</strong>' + (d.detail ? '<span>' + esc(d.detail) + '</span>' : '') + '</span></li>';
        }).join('') : '<li><span>Dates will be posted here.</span></li>') + '</ul></section>';
    }).join('');

    var checks = (data.steps || []).filter(function (s) { return /check/i.test(s.type); });
    $('[data-reg-checks]').innerHTML = checks.map(function (c) {
      var u = safeUrl(c.link);
      return '<li><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5L20 7"/></svg><span><strong>' + esc(c.label) + '</strong>' +
        (u ? '<span class="sub">Need one? <a href="' + esc(u) + '" target="_blank" rel="noopener">Create a free Google account</a></span>' : (c.link ? '<span class="sub">' + esc(c.link) + '</span>' : '')) + '</span></li>';
    }).join('');

    $('[data-reg-contacts]').innerHTML = (data.contacts || []).map(function (c) {
      var ini = String(c.name || '').split(/\s+/).map(function (w) { return w.charAt(0); }).join('').slice(0, 2).toUpperCase();
      var tel = String(c.phone || '').replace(/[^\d]/g, '');
      return '<div class="card reg-person"><span class="reg-ini" aria-hidden="true">' + esc(ini) + '</span><span><strong>' + esc(c.name) + '</strong><span>' + esc(c.role) + '</span>' +
        (c.phone ? '<a href="tel:+1' + esc(tel) + '">' + esc(c.phone) + '</a>' : '') + (c.email ? '<a href="mailto:' + esc(c.email) + '">' + esc(c.email) + '</a>' : '') + '</span></div>';
    }).join('');
  }

  render(DEFAULTS);
  var ep = (C.tickets || {}).endpoint;
  if (ep && window.fetch) {
    fetch(ep + '?reg=1').then(function (r) { return r.json(); }).then(function (j) {
      if (j && j.ok && Array.isArray(j.announcements)) render({
        announcements: j.announcements || [], dates: j.dates || [],
        steps: (j.steps && j.steps.length) ? j.steps : DEFAULTS.steps,
        contacts: (j.contacts && j.contacts.length) ? j.contacts : DEFAULTS.contacts
      });
    }).catch(function () {});
  }
})();
