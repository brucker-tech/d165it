#!/usr/bin/env python3
"""Builds the D165.IT pages from one shared template. Run: python3 build.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import hashlib
def _v(rel):
    # Short content hash so browsers fetch the new file as soon as it changes.
    with open(os.path.join(HERE, rel), 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()[:8]
V_CSS, V_CFG, V_JS, V_REG = _v('assets/site.css'), _v('assets/config.js'), _v('assets/site.js'), _v('assets/registration.js')

NAV = [('home', 'Home', 'index.html'), ('status', 'Status', 'status.html'), ('help', 'Quick fixes', 'help.html'),
       ('track', 'Track a ticket', 'track.html'), ('devices', 'Devices & fees', 'devices.html'), ('recovery', 'Device recovery', 'recovery.html'), ('safety', 'Safety & policies', 'safety.html')]

def icon(d):
    return f'<svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'

def page(key, title, desc, body):
    cur = ' aria-current="page"'
    links = ''.join(f'<a href="{h}"{cur if k == key else ""}>{l}</a>' for k, l, h in NAV)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · D165.IT — District 165 Technology</title>
<meta name="description" content="{desc}">
<link rel="icon" href="assets/district-logo.png">
<link rel="stylesheet" href="assets/site.css?v={V_CSS}">
<script src="assets/config.js?v={V_CFG}"></script>
<script src="assets/site.js?v={V_JS}" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap"><strong>MARENGO UNION ELEMENTARY CSD #165</strong><span class="office" data-office></span></div></div>
<header class="nav"><div class="wrap">
  <a class="brand" href="index.html" aria-label="D165.IT home"><img src="assets/d165-it-logo-reverse.png" alt="D165.IT" width="77" height="36"></a>
  <nav class="navlinks" aria-label="Technology">{links}</nav>
  <a class="btn btn-mint navcta" href="ticket.html">Submit a ticket</a>
</div></header>
<div class="alert" data-alert hidden role="region" aria-label="Alert"><div class="wrap"><p></p><button type="button" aria-label="Dismiss alert">×</button></div></div>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
  <div style="display:flex;flex-direction:column;gap:4px">
    <strong style="color:#fff">D165 Technology Department</strong>
    <span data-location></span>
    <span><a data-phone href="#"></a><span data-email-wrap> · <a data-email href="#"></a></span></span>
  </div>
  <nav aria-label="Footer"><a href="index.html">Home</a><a href="status.html">Status</a><a href="ticket.html">Submit a ticket</a><a href="devices.html">Device fees</a><a href="recovery.html">Found a device?</a><a href="safety.html">Acceptable use</a></nav>
</div></footer>
</body>
</html>
'''

HOME = f'''
<section class="hero"><div class="wrap">
  <img src="assets/d165-it-logo-reverse.png" alt="D165.IT — District 165 Technology" width="440" height="206" style="width:440px;max-width:86%">
  <h1>The team behind every device, network, and login in District 165</h1>
  <p>We keep technology safe, reliable, and ready for learning — so students can focus on school and staff can focus on teaching.</p>
  <a class="pill" href="status.html" data-status-pill></a>
</div></section>

<section class="wrap tiles" aria-label="What do you need?">
  <div class="grid" style="--min:300px">
    <a class="tile primary" href="ticket.html"><span class="ic">{icon('<path d="M12 5v14M5 12h14"/>')}</span><span class="tt">Submit a ticket</span><span class="td">Something broken or not working? Tell us here.</span></a>
    <a class="tile" href="status.html"><span class="ic" style="color:var(--green)">{icon('<path d="M3 12h4l3-8 4 16 3-8h4"/>')}</span><span class="tt">System status</span><span class="td">Is it just me? Check status for every building.</span></a>
    <a class="tile" href="help.html"><span class="ic" style="color:var(--green)">{icon('<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6V14M12 17h.01"/>')}</span><span class="tt">Quick fixes</span><span class="td">Passwords, Wi-Fi, charging, printing — fix it in minutes.</span></a>
    <a class="tile" href="track.html"><span class="ic" style="color:var(--green)">{icon('<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>')}</span><span class="tt">Track a ticket</span><span class="td">See where your request is and add details.</span></a>
    <a class="tile" href="warranty.html"><span class="ic" style="color:var(--green)">{icon('<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>')}</span><span class="tt">Chromebook warranty</span><span class="td">2026–27 enrollment open through Jan 29.</span></a>
    <a class="tile" href="devices.html"><span class="ic" style="color:var(--green)">{icon('<rect x="4" y="5" width="16" height="11" rx="1.5"/><path d="M2 19h20"/>')}</span><span class="tt">Devices &amp; fees</span><span class="td">Chromebook care, loaners, and repair costs.</span></a>
    <a class="tile" href="safety.html"><span class="ic" style="color:var(--green)">{icon('<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/>')}</span><span class="tt">Safety &amp; policies</span><span class="td">Acceptable use, what we monitor, reporting phishing with CyberNut.</span></a>
  </div>
</section>

<section class="wrap" style="padding-top:64px"><div class="split">
  <div><p class="eyebrow">Who we are</p><h2 style="font-size:clamp(26px,3.2vw,32px)">A small team with a district-wide mission</h2></div>
  <p>The D165 Technology Department empowers students, staff, and our community through reliable, innovative technology. We maintain a secure, efficient network and a safe digital environment that prepares students to be responsible, skilled digital citizens — building a foundation where every student is ready to succeed in a digital world.</p>
</div></section>

<section class="wrap" style="padding-top:48px">
  <h2 class="eyebrow">Who we serve</h2>
  <div class="grid" style="--min:250px">
    <div class="card"><h3>Students, PK–8</h3><p>Chromebooks, class apps, and safe, filtered internet at Locust, Grant, and MCMS.</p></div>
    <div class="card"><h3>Teachers &amp; staff</h3><p>Laptops, displays, accounts, and the systems behind instruction.</p></div>
    <div class="card"><h3>Families</h3><p>Help with student accounts and devices, and clear answers on fees and use.</p></div>
    <div class="card"><h3>District operations</h3><p>Network, phones, and building safety systems on every campus.</p></div>
  </div>
</section>

<section class="wrap" style="padding:48px 20px 72px">
  <h2 class="eyebrow">What we do</h2>
  <div class="grid" style="--min:320px">
    <div class="card"><h3>Devices &amp; 1:1 Chromebooks</h3><p>Setup, repair, loaners, and recycling for every student and staff device.</p></div>
    <div class="card"><h3>Network &amp; Wi-Fi</h3><p>Wired and wireless networks and internet in every building.</p></div>
    <div class="card"><h3>Cybersecurity</h3><p>Layered protection for district systems, accounts, and data.</p></div>
    <div class="card"><h3>Accounts &amp; access</h3><p>Google Workspace, single sign-on, and access to district systems.</p></div>
    <div class="card"><h3>Student data privacy</h3><p>Every app reviewed and covered by a SOPPA data privacy agreement.</p></div>
    <div class="card"><h3>Classroom &amp; building systems</h3><p>Displays, printing, PA and phones, and security cameras.</p></div>
  </div>
</section>
'''

STATUS = '''
<div class="page"><div class="wrap mid">
  <div class="statushead" data-status-head><span class="dot"></span><div><h1>Checking…</h1><span data-updated style="font-size:14px;color:var(--ink-3)"></span></div></div>
  <section aria-labelledby="svc"><h2 id="svc" class="eyebrow">Services</h2><div class="list" data-services></div></section>
  <section data-metrics aria-labelledby="met"><h2 id="met" class="eyebrow">Support at a glance</h2><div class="grid" style="--min:200px"></div></section>
  <section data-maint aria-labelledby="mt"><h2 id="mt" class="eyebrow">Upcoming maintenance</h2><div class="stack" style="display:flex;flex-direction:column;gap:10px"></div></section>
  <div class="banner dark"><p>Everything shows green but something still isn't working for you?</p><a class="btn btn-mint" href="ticket.html">Submit a ticket</a></div>
</div></div>
'''

FIXES = [
  ('password login account locked google', 'I forgot my password', '<p style="margin:0">Students: ask your teacher — they can reset it in class.<br>Staff: use <a data-pw-reset href="#">the password reset page</a>, or call us at ext. 500.</p>'),
  ('chromebook power charge battery dead', "My Chromebook won't turn on or charge", '<ol><li>Plug in the charger for 15 minutes and check that the light comes on.</li><li>Hold Refresh + Power for 10 seconds.</li><li>Still dead? <a href="ticket.html">Submit a ticket</a> with the asset tag.</li></ol>'),
  ('wifi wireless internet network connect', "I can't connect to Wi-Fi", '<ol><li>Turn Wi-Fi off and back on.</li><li>Forget the network and reconnect.</li><li>Check <a href="status.html">System status</a> — if your building shows an issue, we are already on it.</li></ol>'),
  ('print printer printing release', 'My print job won’t come out', '<ol><li>Make sure you picked the right printer.</li><li>Sign in at the printer to release your job.</li><li>Check <a href="status.html">System status</a> for printing issues before submitting a ticket.</li></ol>'),
  ('clever app login sso badge', 'Clever or a class app won’t load', '<ol><li>Sign out of Chrome and sign back in with your district account.</li><li>Try your Clever badge or QR code if your teacher gave you one.</li><li>Ask your teacher if the whole class is affected.</li></ol>'),
  ('projector display tv sound audio hdmi screen', 'The classroom display or sound isn’t working', '<ol><li>Check the display is on and set to the right input.</li><li>Reseat the HDMI or USB-C cable.</li><li><a href="ticket.html">Submit a ticket</a> with your room number.</li></ol>'),
]
HELP = '''
<div class="page"><div class="wrap narrow">
  <div><h1>Quick fixes</h1><p class="lede">Most common problems can be solved in a couple of minutes. Try these before submitting a ticket.</p></div>
  <label class="field">Search for your problem<input class="input" type="search" data-fix-search placeholder="e.g. password, wifi, charge, print" autocomplete="off"></label>
  <p data-fix-none hidden style="margin:0;color:var(--ink-3)">No quick fix matches “<q></q>”. <a href="ticket.html">Submit a ticket</a> and we'll take a look.</p>
  <div style="display:flex;flex-direction:column;gap:10px">
''' + ''.join(f'    <details class="fix" data-keys="{k}"{" open" if i == 0 else ""}><summary>{t}</summary><div class="body">{b}</div></details>\n' for i, (k, t, b) in enumerate(FIXES)) + '''  </div>
  <div class="banner green"><div style="flex:1 1 260px"><h2 style="color:#fff;font-size:20px">Still stuck?</h2><p style="color:#E3F4E5;margin-top:4px">Send it to the Technology team and we'll take it from here.</p></div><a class="btn btn-white" href="ticket.html">Submit a ticket</a></div>
  <section aria-labelledby="how">
    <h2 id="how" style="font-size:22px;margin-bottom:14px">What happens after you submit</h2>
    <ol class="steps grid" style="--min:180px">
      <li class="card"><strong>1 · Received</strong><span>You get an email confirming your ticket.</span></li>
      <li class="card"><strong>2 · Triaged</strong><span>Classroom and building outages go first.</span></li>
      <li class="card"><strong>3 · Assigned</strong><span>A tech reaches out or visits your room.</span></li>
      <li class="card"><strong>4 · Resolved</strong><span>Reply to the email if it's not fixed.</span></li>
    </ol>
  </section>
</div></div>
'''

CATS = [('device', 'Chromebook / laptop'), ('damage', 'Damaged or lost device'), ('account', 'Account or password'), ('wifi', 'Wi-Fi / internet'),
        ('print', 'Printing'), ('av', 'Display / audio'), ('app', 'Problem with software or an app'),
        ('data', 'Student data request (parent/guardian)'), ('other', 'Something else')]
TICKET = '''
<div class="page"><div class="wrap" style="max-width:1100px"><div class="layout">
  <div class="main card" style="padding:clamp(20px,4vw,36px);display:flex;flex-direction:column;gap:24px">
    <div><h1 style="font-size:clamp(26px,4vw,34px)">Submit a ticket</h1><p class="lede" style="font-size:16px">For parents, guardians, and students. Three quick steps, and your request goes straight to our ticket system.</p></div>
    <div role="note" style="display:flex;flex-wrap:wrap;gap:12px 20px;align-items:center;justify-content:space-between;background:#E6EEF8;border:1px solid #B9CDE6;border-radius:12px;padding:16px 18px"><p style="margin:0;flex:1 1 280px;color:#1E3A5F"><strong>District staff:</strong> please don't use this form. Sign in to Incident IQ with your @marengo165.org Google account to submit and track your tickets.</p><a class="btn" href="https://marengo165.incidentiq.com/" target="_blank" rel="noopener" style="background:#1E4F8A;color:#fff">Staff ticket portal →</a></div>
    <form data-ticket novalidate style="display:flex;flex-direction:column;gap:20px">
      <div style="display:flex;flex-direction:column;gap:8px"><div class="progress" aria-hidden="true"><span></span><span></span><span></span></div><span data-step-label aria-live="polite" style="font-size:13px;font-weight:600;color:var(--ink-4)"></span></div>
      <div data-step="1" class="formgrid">
        <label class="field">Your name<input class="input" name="name" required autocomplete="name"></label>
        <label class="field">Email<input class="input" name="email" type="email" required autocomplete="email" placeholder="name@gmail.com" data-no-staff-email><span class="hint" data-staff-email-msg hidden role="alert" style="font-weight:400;font-size:14px;color:#9B1C1C">District staff emails (@marengo165.org) can't be used here. Please submit your ticket in <a href="https://marengo165.incidentiq.com/" target="_blank" rel="noopener">Incident IQ</a>.</span></label>
        <label class="field">I am a<select class="input" name="role"><option value="parent">Parent / guardian</option><option value="Student">Student</option></select></label>
        <label class="field">Building<select class="input" name="building"><option>Locust</option><option>Grant</option><option>MCMS</option><option>District Office</option></select></label>
        <label class="field" data-if="parent" hidden>Student's name and grade<input class="input" name="student" placeholder="e.g. Jordan Smith, 4th grade"></label>
        <label class="field" data-if="studentid" hidden>Student ID #<input class="input" name="studentId" inputmode="numeric" placeholder="Student ID number"></label>
      </div>
      <div data-step="2" hidden style="display:flex;flex-direction:column;gap:16px">
        <fieldset><legend>What's this about?</legend><div class="chips">''' + ''.join(f'<button type="button" class="chip" data-cat="{k}" aria-pressed="false">{l}</button>' for k, l in CATS) + '''</div></fieldset>
        <div class="formgrid">
          <label class="field" data-if="tag">Device asset tag<input class="input" name="asset" placeholder="Sticker on the bottom of the device"></label>
          <label class="field" data-if="damage" hidden>What happened?<select class="input" name="damage"><option>Dropped / cracked screen</option><option>Liquid spill</option><option>Keys or trackpad damaged</option><option>Lost</option><option>Stolen (police report needed)</option></select></label>
          <label class="field" data-if="account" hidden>Which account?<select class="input" name="account"><option>Google / district email</option><option>Clever</option><option>Qmlativ</option><option>Other system</option></select></label>
          <label class="field" data-if="room" hidden>Room or location<input class="input" name="room" placeholder="e.g. Room 112, library, gym"></label>
        </div>
        <div data-if="software" hidden style="display:flex;flex-direction:column;gap:16px">
          <p style="margin:0;padding:14px 16px;border-radius:12px;background:var(--green-lt);font-size:14px;color:var(--ink-2)">New apps and websites go through student data privacy (SOPPA) review and the district approval chain before anyone uses them with students. Please don't create student accounts until it's approved.</p>
          <div class="formgrid">
            <label class="field">App or website name<input class="input" name="swName" data-req-software></label>
            <label class="field">Link to the product<input class="input" name="swUrl" type="url" placeholder="https://"></label>
            <label class="field">Grade(s) and subject<input class="input" name="swGrades" placeholder="e.g. 3rd grade math"></label>
            <label class="field">Will students log in or enter information?<select class="input" name="swData"><option>Yes</option><option>No — teacher use only</option><option>Not sure</option></select></label>
            <label class="field">Cost<select class="input" name="swCost"><option>Free</option><option>Paid — needs a purchase</option><option>Free trial / freemium</option><option>Not sure</option></select></label>
          </div>
        </div>
        <div data-if="data" hidden style="display:flex;flex-direction:column;gap:16px">
          <p style="margin:0;padding:14px 16px;border-radius:12px;background:var(--green-lt);font-size:14px;color:var(--ink-2)">Under Illinois SOPPA you may inspect, review, request a copy of, or ask us to correct your child's covered information held by the district, its vendors, or ISBE. We respond within 45 days. We'll contact you to verify your identity and relationship to the student before releasing anything.</p>
          <div class="formgrid">
            <label class="field">What would you like?<select class="input" name="dataType"><option>Inspect and review my child's information</option><option>Electronic copy (free)</option><option>Paper copy (up to $0.35/page)</option><option>Correct information that is wrong</option></select></label>
            <label class="field">Student's full name<input class="input" name="dataStudent" data-req-data></label>
            <label class="field">Student's school<select class="input" name="dataSchool"><option>Locust</option><option>Grant</option><option>MCMS</option></select></label>
            <label class="field">Parent/guardian phone<input class="input" name="dataPhone" type="tel" autocomplete="tel" data-req-data></label>
            <label class="field" style="grid-column:1/-1">Parent/guardian mailing address<input class="input" name="dataAddress" autocomplete="street-address" data-req-data></label>
          </div>
          <label style="display:flex;gap:10px;align-items:flex-start;font-size:14px;color:var(--ink-2)"><input type="checkbox" name="dataCertify" value="Yes" data-req-data style="width:20px;height:20px;margin-top:2px;flex:none">I certify that I am this student's parent or legal guardian. Typing my name on this form serves as my signature, dated today.</label>
        </div>
      </div>
      <div data-step="3" hidden style="display:flex;flex-direction:column;gap:16px">
        <fieldset><legend>How urgent is it?</legend><div class="chips" style="grid-template-columns:repeat(auto-fit,minmax(min(180px,100%),1fr))">
          <button type="button" class="chip u-low" data-urg="low" aria-pressed="false">Low<small>When you can</small></button>
          <button type="button" class="chip u-normal" data-urg="normal" aria-pressed="false">Normal<small>Affecting my work</small></button>
          <button type="button" class="chip u-high" data-urg="high" aria-pressed="false">High<small>A class or building can't work</small></button>
        </div></fieldset>
        <label class="field">Describe the issue<textarea class="input" name="description" rows="5" required maxlength="1000"></textarea><span style="font-weight:400;font-size:13px;color:var(--ink-4);text-align:right"><span data-count>0</span> / 1000</span></label>
      </div>
      <input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0">
      <p class="error" data-error hidden role="alert"></p>
      <div style="display:flex;flex-wrap:wrap;gap:10px"><button type="button" class="btn btn-outline" data-back hidden>← Back</button><button type="submit" class="btn btn-green" data-next style="margin-left:auto">Next →</button></div>
    </form>
    <div class="done" data-done hidden role="status">
      <h2 style="color:var(--green-dk);font-size:24px">Ticket sent</h2>
      <p data-done-msg style="margin:10px 0">It's in the <strong data-done-queue></strong> queue. You'll get an email confirmation from the Technology team.</p>
      <div style="display:flex;flex-wrap:wrap;gap:10px"><a class="btn btn-green" href="track.html">Track my tickets</a><button type="button" class="btn btn-outline" data-again>Submit another</button></div>
    </div>
  </div>
  <aside aria-label="Where your ticket goes">
    <div class="routing">
      <p class="k">WHERE THIS GOES</p>
      <p>Team: <strong data-queue></strong></p>
      <p>Priority: <span class="prio" data-prio></span></p>
      <p data-sla-row hidden>Target first response: <strong data-sla></strong></p>
      <p data-office-note style="font-size:13px;color:#93A1AD;margin:0"></p>
    </div>
    <div class="card" style="display:flex;flex-direction:column;gap:8px">
      <strong style="color:var(--ink)">Before you submit</strong>
      <a href="status.html" style="font-weight:600">Check system status →</a>
      <a href="help.html" style="font-weight:600">Try a quick fix →</a>
      <p style="margin:4px 0 0;font-size:14px;color:var(--ink-4)">Whole classroom or building down? Call <a data-phone href="#"></a>.</p>
    </div>
  </aside>
</div></div></div>
'''

TRACK = '''
<div class="page"><div class="wrap" style="max-width:760px">
  <div><h1>Track a ticket</h1><p class="lede">Your tickets live in Incident IQ. Sign in with your district Google account to see every request, its status, and the technician's notes.</p></div>
  <a class="btn btn-green" data-portal href="#" style="align-self:flex-start">Open my tickets in Incident IQ</a>
  <section class="card" aria-labelledby="st">
    <h2 id="st" style="font-size:20px;margin-bottom:16px">What each status means</h2>
    <ol class="steps" style="display:flex;flex-direction:column;gap:16px">
      <li><strong>Received</strong><span>We have your request and sent you a confirmation email.</span></li>
      <li><strong>Assigned</strong><span>A technician owns it and will reach out or visit.</span></li>
      <li><strong>In progress</strong><span>We're working on it — parts or a loaner may be involved.</span></li>
      <li><strong>Resolved</strong><span>Fixed. Reply to the email within a few days if it isn't.</span></li>
    </ol>
  </section>
  <p style="margin:0;color:var(--ink-3)">Parents and students without a district login: reply to your confirmation email or call <a data-phone href="#"></a>.</p>
</div></div>
'''

DEVICES = '''
<div class="page"><div class="wrap mid">
  <div><h1>Devices &amp; fees</h1><p class="lede">Chromebooks are district property loaned to students for learning. Take care of yours — and consider the optional yearly warranty that covers breaks.</p></div>
  <section aria-labelledby="flow"><h2 id="flow" class="eyebrow">If a device is damaged or lost</h2>
    <ol class="steps grid" style="--min:210px">
      <li class="card"><strong>1 · Report it</strong><span>Tell a teacher or <a href="ticket.html?cat=damage">submit a ticket</a> — include the issue and student ID #. Stolen? See <a href="recovery.html">device recovery</a>.</span></li>
      <li class="card"><strong>2 · Get a loaner</strong><span>Learning continues on a loaner while we look at the device.</span></li>
      <li class="card"><strong>3 · We assess it</strong><span>Tech determines the repair and any fee from the schedule below.</span></li>
      <li class="card"><strong>4 · Repair &amp; return</strong><span>Families are told about any fee, then devices are swapped back.</span></li>
    </ol>
  </section>
  <div style="display:flex;flex-wrap:wrap;gap:20px;align-items:flex-start">
    <section class="card" aria-labelledby="fees" style="flex:1 1 380px;display:flex;flex-direction:column;gap:14px"><h2 id="fees" class="eyebrow" style="margin:0">Charges without warranty</h2>
      <table class="fees"><tbody>
        <tr><td>Broken screen</td><td data-fee="screen"></td></tr>
        <tr><td>Lost or broken charger</td><td data-fee="charger"></td></tr>
        <tr><td>Full replacement</td><td data-fee="device"></td></tr>
      </tbody></table>
      <div style="background:var(--green-lt);border-radius:12px;padding:16px 18px">
        <strong style="color:var(--green-dk)">Optional warranty — <span data-fee="warranty"></span> per student</strong>
        <p style="margin:6px 0 10px;font-size:15px;color:var(--ink-2)">Covers accidental damage, lost or stolen devices, and <strong>one</strong> laptop replacement. 2026–27 enrollment open through January 29, 2027.</p><a class="btn btn-green" href="warranty.html#enroll">Enroll in the warranty →</a>
      </div>
      <p data-fee-note style="margin:0;font-size:14px;color:var(--ink-4)">Questions or payment plans: call the Technology office.</p>
    </section>
    <section class="est" data-estimator aria-labelledby="est" style="flex:1 1 380px"><h2 id="est" class="eyebrow" style="color:var(--mint);margin:0">Fee estimator</h2>
      <label class="field">What happened?<select class="input" name="part"><option value="screen">Broken screen</option><option value="charger">Lost or broken charger</option><option value="device">Lost or destroyed Chromebook</option></select></label>
      <label class="field">Do you have the warranty this year?<select class="input" name="cause"><option value="none">No warranty</option><option value="first">Yes — first claim this year</option><option value="used">Yes — already used our one replacement</option></select></label>
      <div class="out" role="status"><span style="font-size:13px;color:#B9C4CD">Estimated cost</span><span class="amt" data-est-out></span><span data-est-sub style="font-size:13px;color:#B9C4CD">Final amount set after our assessment.</span></div>
    </section>
  </div>
  <section aria-labelledby="care"><div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:8px;margin-bottom:12px"><h2 id="care" class="eyebrow" style="margin:0">Taking care of your Chromebook</h2><a data-care-flyer href="#" style="font-weight:600;font-size:15px">Download the care flyer (PDF)</a></div>
    <div class="grid" style="--min:220px">
      <div class="card"><h3>Keep it safe</h3><p>Handle with care, keep it in the provided case, never leave it on the ground, and lock it (Search + L) when you step away.</p></div>
      <div class="card"><h3>Keep it clean</h3><p>No food or drink. Wipe with a soft, dry cloth — no liquids or sprays.</p></div>
      <div class="card"><h3>Charge it properly</h3><p>Charge nightly with the school-issued charger. Don't twist or yank the cord.</p></div>
      <div class="card"><h3>Avoid damage</h3><p>Don't close it on paper or pencils, don't slam it shut, and don't eat or drink next to it.</p></div>
    </div>
  </section>
</div></div>
'''

SAFETY = '''
<div class="page"><div class="wrap mid">
  <div><h1>Safety &amp; policies</h1><p class="lede">How we keep students, staff, and district data safe — and what we expect from everyone who uses district technology.</p></div>
  <section class="card" aria-labelledby="aup" style="padding:clamp(20px,4vw,32px);display:flex;flex-direction:column;gap:16px">
    <h2 id="aup" class="eyebrow" style="margin:0">Acceptable use — the short version</h2>
    <p style="margin:0;color:#3D4852">Every student's family signs the Acceptable Use Policy each year — it's required on file for every child, at every grade. Students agree to:</p>
    <ul style="margin:0;padding-left:20px;display:flex;flex-direction:column;gap:10px">
      <li>Never cyberbully, harass, or stalk others, and always use respectful language.</li>
      <li>Follow their teacher's rules for going online and use the internet safely.</li>
      <li>Never damage or alter a device, or add, remove, or change software.</li>
      <li>Never share personal information — theirs or anyone else's — online.</li>
      <li>Not buy anything, gamble, or accept free offers on the internet.</li>
      <li>Tell a teacher about anything that makes them uncomfortable, and never meet someone they "met" online.</li>
    </ul>
    <div class="grid" style="--min:260px">
      <div style="background:var(--bg);border-radius:12px;padding:16px"><h3 style="font-size:16px;margin-bottom:4px">Web filter safety</h3><p style="margin:0;font-size:14px;color:var(--ink-3)">The district monitors and filters web traffic for all users. No filter is perfect, so families also set internet safety standards at home.</p></div>
      <div style="background:var(--bg);border-radius:12px;padding:16px"><h3 style="font-size:16px;margin-bottom:4px">Google accounts</h3><p style="margin:0;font-size:14px;color:var(--ink-3)">Every student gets a Google account for Classroom and Drive. Grades 4–8 also get Gmail, limited to internal marengo165.org addresses for safety.</p></div>
    </div>
    <div style="display:flex;flex-wrap:wrap;gap:12px;align-items:center"><a class="btn btn-green" data-aup-link href="#">Download the 2026–2027 AUP form (PDF)</a><span data-aup-meta style="font-size:14px;color:var(--ink-4)"></span></div>
  </section>
  <section aria-labelledby="mon"><h2 id="mon" class="eyebrow">What we monitor</h2>
    <div class="grid" style="--min:280px">
      <div class="card"><h3>Network health</h3><p>Uptime, Wi-Fi coverage, and internet performance in every building.</p></div>
      <div class="card"><h3>Web content filtering</h3><p>Filtering on district devices, at school and at home, as required by CIPA.</p></div>
      <div class="card"><h3>Device security</h3><p>Threat protection, updates, and management on district devices.</p></div>
      <div class="card"><h3>Account security</h3><p>Unusual sign-ins, phishing, and compromised accounts.</p></div>
      <div class="card"><h3>Apps &amp; student data</h3><p>Which apps are in use and whether a privacy agreement covers each one.</p></div>
      <div class="card"><h3>Building safety systems</h3><p>Cameras, PA, and phones that support emergency response.</p></div>
    </div>
  </section>
  <div style="display:flex;flex-wrap:wrap;gap:20px;align-items:stretch">
    <section class="banner rust col" aria-labelledby="ph" style="flex:1 1 340px"><h2 id="ph" style="color:#fff;font-size:22px">Got a suspicious email?</h2><p style="color:#FBE3DC">Don't click links, open attachments, or reply. <strong style="color:#fff">Please don't forward it to Tech.</strong></p><ol style="color:#FBE3DC;margin:0;padding-left:20px;line-height:1.6"><li><strong style="color:#fff">Staff:</strong> open the email in Gmail and click the <strong style="color:#fff">CyberNut squirrel icon</strong> to report it. CyberNut removes it and alerts Tech.</li><li><strong style="color:#fff">Students:</strong> tell your teacher and don't open it.</li><li>Already clicked a link or entered your password? <a href="ticket.html?cat=account" style="color:#fff;text-decoration:underline">Submit an account ticket</a> or call us right away.</li></ol></section>
    <section class="banner dark col" aria-live="polite" style="flex:1 1 340px"><h2 data-tip-num style="color:var(--mint);font-size:13px;letter-spacing:.1em;text-transform:uppercase;font-family:Inter,sans-serif"></h2><p data-tip style="font-size:17px"></p><button type="button" class="btn btn-outline" data-tip-next style="background:transparent;color:#fff;border-color:#4C5D6C">Next tip →</button>
      <ul data-tips hidden><li>Real district messages never ask for your password. If an email asks you to "verify" your account, report it.</li><li>Lock your Chromebook (Search + L) whenever you step away from it.</li><li>Check the sender's address, not just the name. Look-alike domains are a common trick.</li><li>Use a different password for your district account than for anything personal.</li><li>Not sure about a link? Hover over it to see where it really goes before you click.</li></ul></section>
  </div>
  <section class="card" aria-labelledby="priv" style="display:flex;flex-direction:column;gap:14px">
    <h2 id="priv" class="eyebrow" style="margin:0">Student data privacy (SOPPA)</h2>
    <p style="margin:0;color:#3D4852">Every app or website used with students is reviewed before use. We only approve tools whose vendors sign a student data privacy agreement, as Illinois SOPPA requires.</p>
    <ol class="steps grid" style="--min:180px">
      <li class="card" style="background:var(--bg);border:0"><strong>1 · Request</strong><span>Staff submit a software request in Incident IQ.</span></li>
      <li class="card" style="background:var(--bg);border:0"><strong>2 · Review</strong><span>We check for a signed privacy agreement.</span></li>
      <li class="card" style="background:var(--bg);border:0"><strong>3 · Decide</strong><span>Approved, or we suggest an approved alternative.</span></li>
      <li class="card" style="background:var(--bg);border:0"><strong>4 · Roll out</strong><span>Added to devices and listed on our public app list.</span></li>
    </ol>
    <div style="background:var(--green-lt);border-radius:12px;padding:18px;display:flex;flex-wrap:wrap;gap:12px 20px;align-items:center;justify-content:space-between"><p style="margin:0;flex:1 1 300px;color:var(--ink-2)"><strong>See every app we use and its privacy status.</strong> Our public app list shows each approved tool and whether a data privacy agreement is in place.</p><a class="btn btn-green" data-approved-apps href="#">View approved apps</a></div>
    <a href="https://marengo165.incidentiq.com/" target="_blank" rel="noopener" style="font-weight:600;font-size:15px">Staff: request new software in Incident IQ →</a>
  </section>
  <section class="card" aria-labelledby="rights" style="display:flex;flex-direction:column;gap:14px">
    <h2 id="rights" class="eyebrow" style="margin:0">Parent &amp; guardian data rights</h2>
    <p style="margin:0;color:#3D4852">Under the Illinois Student Online Personal Protection Act (SOPPA), you have the right to inspect, review, and correct your child's covered information maintained by the school, its vendors (operators), and the Illinois State Board of Education.</p>
    <ul style="margin:0;padding-left:20px;display:flex;flex-direction:column;gap:8px;font-size:15px">
      <li>We provide a copy within <strong>45 days</strong> of your request. Electronic copies are free; paper copies cost no more than $0.35 per page, and no one is denied a copy because they can't pay.</li>
      <li>We'll verify your identity and relationship to the student before releasing information.</li>
      <li>One request per student per state fiscal quarter.</li>
      <li>If a data breach affects your child, we notify families within 30 days (60 days when a vendor is responsible).</li>
    </ul>
    <div><a class="btn btn-green" href="ticket.html?cat=data">Submit a student data request</a></div>
  </section>
</div></div>
'''

RECOVERY = '''
<div class="page"><div class="wrap mid">
  <div style="background:var(--rust);color:#fff;border-radius:var(--radius);padding:clamp(20px,4vw,32px);display:flex;flex-direction:column;gap:8px">
    <p class="eyebrow" style="color:#FBE3DC;margin:0">Device recovery &amp; reporting</p>
    <h1 style="color:#fff">This device has been reported lost or stolen</h1>
    <p style="margin:0;color:#FBE3DC;font-size:17px">You're seeing this page because a District 165 device was flagged as lost, misplaced, or stolen. Please help us protect student and staff data by following the steps below.</p>
  </div>

  <section aria-labelledby="found"><h2 id="found" style="font-size:24px;margin-bottom:6px">If you found this device</h2>
    <p style="margin:0 0 16px;color:var(--ink-3)">Thank you for helping protect our district's technology. Please return it using one of these options:</p>
    <div class="grid" style="--min:260px">
      <div class="card"><h3>1 · Any school office</h3><p>Bring it to the main office at Locust, Grant, or MCMS. Staff will verify the device and handle the return.</p></div>
      <div class="card"><h3>2 · District Office</h3><p>Marengo Union Elementary CSD #165<br>816 E. Grant Hwy, Marengo, IL 60152<br><a href="tel:+18155688323">(815) 568-8323</a></p></div>
      <div class="card"><h3>3 · We'll pick it up</h3><p>Can't drop it off? Email <a href="mailto:tickets@marengo165.incidentiq.com?subject=Found%20device%20pickup">tickets@marengo165.incidentiq.com</a> or call the District Office and ask for Technology — Device Recovery.</p></div>
    </div>
  </section>

  <section class="card" aria-labelledby="stolen" style="display:flex;flex-direction:column;gap:12px">
    <h2 id="stolen" style="font-size:22px">If you're the assigned user and it was stolen</h2>
    <ol style="margin:0;padding-left:20px;display:flex;flex-direction:column;gap:8px">
      <li>Report the theft to local law enforcement.</li>
      <li>Give them the device's serial number or asset tag.</li>
      <li>Notify the Technology Department right away so we can secure the device.</li>
    </ol>
    <div><a class="btn btn-green" href="ticket.html?cat=damage">Report a lost or stolen device</a></div>
  </section>

  <section class="banner dark col" aria-labelledby="notice">
    <h2 id="notice" style="color:#fff;font-size:20px">Important notice</h2>
    <ul style="margin:0;padding-left:20px;display:flex;flex-direction:column;gap:8px;color:#D5DCE2">
      <li>This device may be remotely locked, disabled, or wiped to protect student and staff information.</li>
      <li>Attempts to access district accounts or bypass security controls are logged and monitored.</li>
      <li>Unauthorized possession or tampering may be subject to district policy and applicable laws.</li>
    </ul>
  </section>
</div></div>
'''


WARRANTY = f'''
<div role="alert" style="background:#9B1C1C;color:#fff"><div class="wrap" style="max-width:1100px;padding:14px 20px;font-weight:800;font-size:clamp(15px,2.2vw,18px);line-height:1.45;text-align:center">2026–27 warranty enrollment is open now through January 29, 2027 only. This page is updated each school year for that year's coverage.</div></div>
<div class="page"><div class="wrap" style="max-width:1100px"><div class="layout">
  <div class="main" style="display:flex;flex-direction:column;gap:20px">
  <div class="card" style="padding:clamp(20px,4vw,36px);display:flex;flex-direction:column;gap:20px">
    <div>
      <p class="eyebrow" style="margin:0 0 6px">2026–27 school year</p>
      <h1 style="font-size:clamp(26px,4vw,36px)">Chromebook Warranty Program</h1>
      <p class="lede" style="font-size:17px;margin-top:8px">For <strong><span data-fee="warranty"></span></strong>, your student's Chromebook is covered from <strong>January 4 to June 4, 2027</strong> (the end of the school year). The warranty must be renewed each school year.</p>
    </div>
    <div style="border:2px solid #9B1C1C;background:#FDE2E2;border-radius:12px;padding:14px 18px;color:#7A1616;font-size:16px"><strong style="font-size:17px">Important: the warranty is not applied until payment is received.</strong><br>After you submit this form, you'll be sent to the payment site to finish your order.</div>
    <div class="grid" style="--min:190px">
      <div class="card" style="background:var(--bg);border:0"><h3>Accidental damage</h3><p>Accidental breaks or damage during the coverage period.</p></div>
      <div class="card" style="background:var(--bg);border:0"><h3>Lost or stolen</h3><p>A lost or stolen Chromebook is replaced under the warranty.</p></div>
      <div class="card" style="background:var(--bg);border:0"><h3>One replacement</h3><p>Includes one laptop replacement per school year.</p></div>
    </div>
    <p style="margin:0;padding:12px 16px;background:#FFF8E1;border-radius:10px;color:#5C4400;font-size:15px"><strong>Before you enroll:</strong> the Chromebook must be in good working condition. Damage that already exists isn't covered. Already enrolled at the start of the year? You're covered — no need to sign up again.</p>

    <div data-w-closed hidden style="border:1px solid var(--line);border-radius:12px;padding:20px;background:var(--bg)"><h2 style="font-size:20px;margin:0 0 6px" data-w-closed-title></h2><p style="margin:0;color:var(--ink-3)" data-w-closed-msg></p></div>

    <form id="enroll" data-warranty novalidate style="scroll-margin-top:20px;display:flex;flex-direction:column;gap:18px">
      <h2 style="font-size:20px;margin:0">Enrollment form</h2>
      <div class="formgrid">
        <label class="field">Student's full name<input class="input" name="student" required autocomplete="off"></label>
        <label class="field">Student ID number<input class="input" name="studentId" required inputmode="numeric" pattern="[0-9]+" title="Numbers only"></label>
        <label class="field">Grade<select class="input" name="grade" required><option value="">Choose a grade</option><option>Pre-K</option><option>Kindergarten</option><option>1st</option><option>2nd</option><option>3rd</option><option>4th</option><option>5th</option><option>6th</option><option>7th</option><option>8th</option></select></label>
        <label class="field">Chromebook asset number <span style="font-weight:400;color:var(--ink-4)">(optional)</span><input class="input" name="asset" autocomplete="off"><span style="font-weight:400;font-size:13px;color:var(--ink-4)">On the white label on the bottom of the Chromebook. Leave blank if you don't know it.</span></label>
        <label class="field">Parent/guardian name<input class="input" name="name" required autocomplete="name"></label>
        <label class="field">Parent/guardian email<input class="input" name="email" type="email" required autocomplete="email" placeholder="name@gmail.com" data-w-email><span class="hint" data-w-email-msg hidden role="alert" style="font-weight:400;font-size:14px;color:#9B1C1C"></span></label>
      </div>
      <label style="display:flex;gap:10px;align-items:flex-start;font-size:14px;color:var(--ink-2)"><input type="checkbox" name="agree" value="Yes" required style="width:20px;height:20px;margin-top:2px;flex:none"><span>I understand the <span data-fee="warranty"></span> fee is paid on the district payment site after I submit this form, the warranty isn't applied until payment is received, and my student's Chromebook is in good condition with no existing damage.</span></label>
      <input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0">
      <p class="error" data-error hidden role="alert"></p>
      <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap"><span style="font-size:14px;color:var(--ink-4)">More than one student? Submit a separate form for each.</span><button class="btn btn-green" type="submit" data-submit>Submit enrollment</button></div>
    </form>
  </div>

  <section class="card" aria-labelledby="wfaq" style="padding:clamp(20px,4vw,32px);display:flex;flex-direction:column;gap:6px">
    <h2 id="wfaq" style="font-size:22px;margin:0 0 8px">Frequently asked questions</h2>
    <details class="faq"><summary>Why is there a second enrollment window?</summary><p>Vendor changes at the start of the year delayed this second enrollment window. We're seeing more broken devices and repair costs keep rising. This year alone, more than 20 families have been charged the full $400 replacement fee, and we want every family to have an affordable alternative.</p></details>
    <details class="faq"><summary>I signed up for the warranty at the beginning of the year. Do I need to do this again?</summary><p>No. If you enrolled and paid at the start of the 2026–27 school year, your student is already covered.</p></details>
    <details class="faq"><summary>When does coverage start and end?</summary><p>Coverage runs from January 4 to June 4, 2027 (the end of the school year). It begins once your payment is received, or January 4, whichever is later. The warranty must be renewed each school year.</p></details>
    <details class="faq"><summary>What does the warranty cover?</summary><p>Accidental damage, a lost or stolen Chromebook, and one laptop replacement per school year.</p></details>
    <details class="faq"><summary>My student's Chromebook is already damaged. Can I enroll it?</summary><p>Not for that damage. The Chromebook must be in good condition when you enroll; damage that already exists isn't covered and the warranty won't be applied to it.</p></details>
    <details class="faq"><summary>My student received a replacement Chromebook because the old one couldn't be repaired. Can I warranty the replacement?</summary><p>Yes. The replacement device can be enrolled in the warranty.</p></details>
    <details class="faq"><summary>The screen is broken but can be repaired. Can I still enroll?</summary><p>Yes, once the repair is paid for and the Chromebook is restored to good condition, you can enroll that device.</p></details>
    <details class="faq"><summary>I don't know the Chromebook's asset number.</summary><p>That's fine — it's optional. We'll match the device using your student's name and ID.</p></details>
    <details class="faq"><summary>How do I pay?</summary><p>After you submit the form, select <strong>Continue to payment</strong> to finish on the district payment site. The warranty is not applied until payment is received.</p></details>
    <details class="faq"><summary>What happens if I don't enroll?</summary><p>Families pay the standard charges: <span data-fee="screen"></span> for a broken screen, <span data-fee="charger"></span> for a lost or broken charger, and <span data-fee="device"></span> for a full replacement.</p></details>
  </section>
  </div>
  <aside aria-label="Warranty details" style="display:flex;flex-direction:column;gap:16px">
    <div class="card" style="display:flex;flex-direction:column;gap:8px"><h2 class="eyebrow" style="margin:0">At a glance</h2>
      <p style="margin:0;font-size:15px"><strong>Cost:</strong> <span data-fee="warranty"></span> per student</p>
      <p style="margin:0;font-size:15px"><strong>Enroll:</strong> now – Jan 29, 2027</p>
      <p style="margin:0;font-size:15px"><strong>Covered:</strong> Jan 4 – Jun 4, 2027</p>
      <p style="margin:0;font-size:15px"><strong>Starts:</strong> when payment is received</p></div>
    <div class="card" style="display:flex;flex-direction:column;gap:10px"><h2 class="eyebrow" style="margin:0">Charges without warranty</h2>
      <table class="fees"><tbody><tr><td>Broken screen</td><td data-fee="screen"></td></tr><tr><td>Lost or broken charger</td><td data-fee="charger"></td></tr><tr><td>Full replacement</td><td data-fee="device"></td></tr></tbody></table>
      <a href="devices.html" style="font-weight:600;font-size:15px">Device care and fees →</a></div>
    <div class="card"><p style="margin:0;font-size:15px;color:var(--ink-3)">Questions? Call <a data-phone href="#"></a>.</p></div>
  </aside>
</div></div></div>
<div data-w-thanks hidden style="position:fixed;inset:0;z-index:50;background:rgba(17,24,39,.55);display:flex;justify-content:center;align-items:flex-start;padding:40px 16px">
  <div role="dialog" aria-modal="true" aria-labelledby="wt" class="card" style="max-width:480px;width:100%;padding:28px;display:flex;flex-direction:column;gap:14px;text-align:center">
    <h2 id="wt" style="color:var(--green-dk);font-size:26px;margin:0">Thank you!</h2>
    <p style="margin:0;font-size:16px;color:var(--ink-2)">Your warranty form for <strong data-w-student></strong> was received. <strong>Please continue to the payment site to complete your order.</strong></p>
    <p style="margin:0;font-size:15px;color:#9B1C1C;font-weight:700">The warranty is not applied until payment is received.</p>
    <a class="btn btn-green" data-pay-link href="#" target="_blank" rel="noopener" style="font-size:17px">Continue to payment →</a>
    <button type="button" class="btn btn-outline" data-w-again>Enroll another student</button>
  </div>
</div>
'''

REG_PAGE = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Student Registration · Marengo Union Elementary CSD #165</title>
<meta name="description" content="Register your student for Marengo Union Elementary CSD #165: new students, kindergarten and returning students.">
<link rel="icon" href="assets/district-logo.png">
<link rel="stylesheet" href="assets/site.css?v={V_CSS}">
<script src="assets/config.js?v={V_CFG}"></script>
<script src="assets/site.js?v={V_JS}" defer></script>
<script src="assets/registration.js?v={V_REG}" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap"><strong>MARENGO UNION ELEMENTARY CSD #165</strong><span>Student Services &amp; Registration · (815) 568-8323</span></div></div>
<header class="reg-head"><div class="wrap"><img src="assets/district-logo.png" alt="" width="36" height="36" style="border-radius:50%;background:#fff"><span class="t">District 165 <span>Registration</span></span></div></header>
<main id="main"><div class="page"><div class="wrap" style="max-width:1180px;display:flex;flex-direction:column;gap:26px">

  <section class="reg-top" aria-labelledby="regh">
    <div class="card reg-hero" style="padding:clamp(22px,4vw,34px)">
      <p class="eyebrow" style="margin:0">Student registration</p>
      <h1 id="regh">Register your student for District 165</h1>
      <p class="lede" style="margin:0;font-size:17px">New to the district, starting kindergarten, or coming back next year? Start here. Registration is completed online in Skyward Family Access.</p>
      <div class="reg-btns" data-reg-btns></div>
    </div>
    <aside class="reg-side" aria-label="Announcements" data-reg-ann></aside>
  </section>

  <section aria-labelledby="who" style="display:flex;flex-direction:column;gap:12px">
    <h2 id="who" class="eyebrow" style="margin:0">Which one are you?</h2>
    <div class="grid" style="--min:280px">
      <div class="card" style="display:flex;flex-direction:column;gap:8px"><h3 style="margin:0">New to District 165</h3><p style="margin:0">Request a Family Access account, then complete the New Student Enrollment form.</p><a data-reg-new href="#" target="_blank" rel="noopener" style="margin-top:auto;font-weight:700">Start new student enrollment →</a></div>
      <div class="card" style="display:flex;flex-direction:column;gap:8px"><h3 style="margin:0">Starting kindergarten</h3><p style="margin:0">Enrolling a child for kindergarten for the first time? Start with New Student Enrollment.</p><a data-reg-new href="#" target="_blank" rel="noopener" style="margin-top:auto;font-weight:700">Kindergarten registration →</a></div>
      <div class="card" style="display:flex;flex-direction:column;gap:8px"><h3 style="margin:0">Returning student</h3><p style="margin:0">Already have an account? Sign in to Family Access and complete annual registration when it opens.</p><a data-reg-ret href="#" target="_blank" rel="noopener" style="margin-top:auto;font-weight:700">Sign in to Family Access →</a></div>
    </div>
  </section>

  <div style="display:flex;flex-wrap:wrap;gap:20px;align-items:flex-start" data-reg-dates-wrap>
    <section class="card" aria-labelledby="kd1" style="flex:1 1 440px;min-width:0"><h2 id="kd1" class="eyebrow" style="margin:0 0 6px">Key Dates 26–27 School Year</h2><ul class="reg-dates"><li><span>Dates will be posted here.</span></li></ul></section>
    <section class="card" aria-labelledby="kd2" style="flex:1 1 440px;min-width:0"><h2 id="kd2" class="eyebrow" style="margin:0 0 6px">Key Dates 27–28 School Year</h2><ul class="reg-dates"><li><span>Dates will be posted here.</span></li></ul></section>
  </div>

  <section class="card" aria-labelledby="wb" style="display:flex;flex-direction:column;gap:12px"><h2 id="wb" class="eyebrow" style="margin:0">What you'll need (new students)</h2><ul class="reg-checks" data-reg-checks></ul>
    <p style="margin:0;background:var(--bg);border-radius:10px;padding:12px 14px;font-size:15px"><strong>How it works:</strong> request an account by completing the required fields, sign in to the secure New Student Enrollment system, then complete the form and upload your documents.</p></section>

  <section aria-labelledby="hp" style="display:flex;flex-direction:column;gap:12px">
    <h2 id="hp" class="eyebrow" style="margin:0">Questions? We're here to help</h2>
    <div class="grid" style="--min:280px"><div style="display:contents" data-reg-contacts></div>
      <div class="reg-office"><strong>District Office</strong><span>816 E. Grant Hwy., Marengo, IL 60152</span><span>Phone (815) 568-8323 · Fax (815) 568-8367</span></div></div>
  </section>
</div></div></main>
</body>
</html>
"""

PAGES = [('index.html', 'home', 'Home', 'District 165 Technology — who we are, what we do, and how to get help.', HOME),
         ('status.html', 'status', 'System status', 'Status of District 165 technology services.', STATUS),
         ('help.html', 'help', 'Quick fixes', 'Fixes for common technology problems.', HELP),
         ('ticket.html', 'ticket', 'Submit a ticket', 'Send a support request to D165 Technology.', TICKET),
         ('track.html', 'track', 'Track a ticket', 'Check the status of your technology support tickets.', TRACK),
         ('devices.html', 'devices', 'Devices & fees', 'Chromebook care, loaners, and repair fees.', DEVICES),
         ('warranty.html', 'devices', 'Chromebook warranty', 'Enroll your student in the District 165 Chromebook Warranty Program.', WARRANTY),
         ('recovery.html', 'recovery', 'Device recovery & reporting', 'Found a District 165 device, or need to report one lost or stolen.', RECOVERY),
         ('safety.html', 'safety', 'Safety & policies', 'Acceptable use, monitoring, phishing, and student data privacy.', SAFETY)]

for fn, key, title, desc, body in PAGES:
    with open(os.path.join(HERE, fn), 'w') as f:
        f.write(page(key, title, desc, body))
with open(os.path.join(HERE, 'registration.html'), 'w') as f:
    f.write(REG_PAGE)
print('built', len(PAGES) + 1, 'pages')
