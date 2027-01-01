// SPDX-License-Identifier: Apache-2.0
// Accepted draft of the CV as PDF, on A4. All data is invented.
// Render: typst compile --ignore-system-fonts --font-path <folder with Inter> cv-pdf.typ
#let accent = rgb("#0f766e")
#let ink = rgb("#111827")
#let muted = rgb("#5b6472")
#let rule = rgb("#dfe3e8")
#set page(paper: "a4", margin: (x: 1.7cm, top: 1.4cm, bottom: 1.5cm), footer: context {
  set text(size: 7.5pt, fill: muted)
  grid(columns: (1fr, 1fr, 1fr),
    [Alex Example], align(center)[As of January 2027],
    align(right)[#counter(page).get().first() / #counter(page).final().first()])
})
#set text(font: "Inter", size: 9pt, fill: rgb("#2b3340"), hyphenate: false)
#set par(leading: 0.62em, justify: false)

#let label(content, color: muted, size: 7pt) = text(size: size, weight: "semibold", fill: color, upper(content))
#let section(title) = block(above: 13.5pt, below: 11pt, sticky: true, stack(spacing: 5pt,
  text(size: 12pt, weight: "bold", fill: ink, title), line(length: 20pt, stroke: 1.8pt + accent)))
#let chip(name) = box(height: 14pt, baseline: 4.3pt, stroke: 0.6pt + rule, fill: white, radius: 9pt,
  inset: (x: 6pt, y: 0pt), align(horizon, text(size: 7.6pt, fill: ink, name)))
#let entry(date, title, place, body) = block(breakable: false, above: 0pt, below: 9.6pt,
  grid(columns: (102pt, 1fr), column-gutter: 8pt,
    pad(top: 0.6pt, text(size: 8pt, fill: muted, date)),
    stack(spacing: 5.5pt,
      { text(size: 9.2pt, weight: "semibold", fill: ink, title); text(size: 8.5pt, fill: muted, "  ·  " + place) },
      ..if body != "" { (text(size: 8.5pt, body),) } else { () })))
#let skills(name, strong, more) = block(breakable: false, above: 0pt, below: 0pt, stack(spacing: 7pt,
  label(name, color: accent),
  { set par(leading: 5pt); strong.map(chip).join(h(3.5pt)) },
  text(size: 8pt, fill: muted, "Also: " + more.join(", "))))

#grid(columns: (1fr, auto), align: horizon,
  stack(spacing: 9pt, label("Curriculum vitae", color: accent, size: 7.5pt),
    text(size: 23pt, weight: "bold", fill: ink, "Alex Example"),
    text(size: 11pt, fill: muted, "Cloud engineer, M.Sc. Computer Science")),
  rect(width: 2.9cm, height: 2.9cm, radius: 9pt, fill: rule, align(center + horizon, text(fill: muted, "Portrait"))))
#v(12pt)
#grid(columns: (0.55fr, 1fr, 1fr, 1.1fr), column-gutter: 8pt,
  ..(("Place", [Example City]), ("Email", [alex\@example.com]),
     ("Languages", [German (native) \ English (fluent)]), ("Profiles", [GitHub: alex-example \ LinkedIn: alexexample]))
    .map(((name, value)) => stack(spacing: 5pt, label(name, size: 6.6pt), text(size: 8.6pt, weight: "medium", fill: ink, value))))
#v(10pt)
#line(length: 100%, stroke: 0.7pt + rule)

#section("Experience")
#entry("since March 2026", "Cloud engineer", "Example Ltd · Remote", "Runs clusters for several teams, moves services into them and looks after backups and alerts.")
#entry("Aug 2023 – Feb 2026", "Platform engineer", "Sample Inc · Example City", "Built the delivery of applications and the monitoring of a private cloud.")
#entry("Oct 2021 – July 2023", "Tutor", "Example University", "")

#section("Projects")
#entry("since 2026", "Private cloud for an office", "Example Ltd · Public sector", "Teams run their applications on their own servers and order resources themselves.")
#entry("2025", "Move of a shop", "Sample Inc · Retail", "Two data centers became one cluster, without an outage for customers.")

#section("Education")
#entry("March 2024 – Feb 2026", "M.Sc. Computer Science (part time)", "Example University · Grade 1.6", "Thesis: Comparing ways to roll out software.")
#entry("Sep 2020 – Aug 2023", "B.Sc. Computer Science", "Example University · Grade 1.5", "")

#section("Skills")
#grid(columns: (1fr, 1fr), column-gutter: 22pt, row-gutter: 13pt,
  skills("DevOps and cloud", ("Helm", "Kubernetes", "OpenTofu", "Ansible", "GitHub Actions", "Prometheus"), ("Microservices", "Object storage", "Service mesh")),
  skills("Programming", ("Go", "Python", "TypeScript"), ("Java", "SQL", "Bash")))

#section("Awards and certificates")
#entry("Dec 2025", "Example certificate", "Example Foundation", "")
#entry("Dec 2024", "Award of the university", "Example University", "For the best five percent of a year.")

#section("Volunteering")
#entry("since Dec 2025", "Co-organizer of a meetup", "Example Community", "")
