# D165.IT — District 165 Technology site

Static site (no build step needed to host). Edit `assets/config.js` to change contact info,
office hours, the alert banner, system status, maintenance, fees, AUP link, and ticket delivery.

- Pages: index, status, help, ticket, track, devices, safety
- Embedded in Edlio via iframe; pages report their height to the parent page.
- Tickets: the form opens the user's email app addressed to tickets@marengo165.incidentiq.com.
- `build.py` regenerates the HTML pages from one shared template.

Live at https://tech.marengo165.org (DNS: CNAME tech -> brucker-tech.github.io).
