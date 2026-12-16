/* ==========================================================================
   D165.IT site settings — edit this file to update the site.
   Anything left as null or "" is hidden on the site instead of showing a blank.
   ========================================================================== */
window.D165 = {
  contact: {
    phone: "815-568-8323 ext. 500",
    phoneHref: "tel:+18155688323,500",
    email: "",            // e.g. "tech@marengo165.org" — shown in footer when set
    location: "",         // e.g. "Grant School, Room 101"
    securityEmail: ""     // where "Report phishing" sends; falls back to email
  },

  // Office hours (24h "HH:MM"), Monday–Friday
  hours: { open: "07:00", close: "15:00" },

  // Site-wide alert banner. Set text to "" to hide it.
  alert: { text: "", link: "status.html", linkText: "See status" },

  // System status — update "state" to "ok", "warn" or "down".
  status: {
    updated: "",          // e.g. "2026-12-08T07:30:00-06:00"; blank = not shown
    services: [
      { name: "Internet (district)", note: "All buildings", state: "ok" },
      { name: "Wi-Fi — Locust", note: "Staff & student networks", state: "ok" },
      { name: "Wi-Fi — Grant", note: "Staff & student networks", state: "ok" },
      { name: "Wi-Fi — MCMS", note: "Staff & student networks", state: "ok" },
      { name: "Google Workspace", note: "Email, Drive, Classroom", state: "ok" },
      { name: "Clever", note: "Student app sign-in", state: "ok" },
      { name: "Qmlativ", note: "Student information system", state: "ok" },
      { name: "Printing", note: "All buildings", state: "ok" },
      { name: "Phones & PA", note: "All buildings", state: "ok" }
    ],
    // Optional support numbers, e.g. { label: "Open tickets", value: "23", sub: "all buildings" }
    metrics: [],
    // Upcoming maintenance, e.g. { date: "Dec 20", title: "Network maintenance", detail: "4–8 PM" }
    maintenance: []
  },

  // Chromebook fees (from "Taking Care of Your Chromebook", updated 8/6/25).
  // null = row shows "Contact Tech" and the estimator hides that item.
  fees: { screen: 75, charger: 30, device: 400, warranty: 40, note: "" },

  // Acceptable Use Policy
  aup: { policy: "", url: "assets/docs/D165-AUP-2026-2027.pdf", reviewed: "", year: "2026–2027" },

  // Ticket form delivery. Set endpoint to a URL that accepts a JSON POST
  // (e.g. a Google Apps Script web app that emails the Incident IQ inbox).
  // With no endpoint, the form opens the user's email app addressed to ticketEmail.
  tickets: {
    endpoint: "https://script.google.com/macros/s/AKfycbyE5gC3eTmS7zr6bJoNlxv2sQGFemtCpOdPSG0VNjzkwMoQGAyzZ32OhZ7Lm_cwqs7X/exec",
    ticketEmail: "tickets@marengo165.incidentiq.com",
    portal: "https://marengo165.incidentiq.com/",
    sla: { low: "", normal: "", high: "" }   // e.g. "Within 2 school days"
  },

  // Chromebook warranty enrollment window (form is open only between these dates, Central time).
  // Update each school year. Add ?preview=1 to warranty.html to test the form outside the window.
  warranty: { open: "2027-01-04", close: "2027-01-29", schoolYear: "2026–27" },

  links: {
    warrantyPayment: "https://osp.osmsinc.com/marengo165",   // payment site shown after a warranty enrollment
    resourceRequest: "https://sdpc.a4l.org/new_request.php?districtID=6372",
    approvedApps: "https://insight.lightspeedsystems.app/public-applications/#/b44c769b71ee44faa925d81ceac10595",
    careFlyer: "assets/docs/Taking-Care-of-Your-Chromebook.pdf",
    passwordReset: ""
  }
};
