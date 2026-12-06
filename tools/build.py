#!/usr/bin/env python3
"""Static page generator. Run from the repo root: python3 tools/build.py"""
import json
from datetime import date
from pathlib import Path

SITE = "https://huxyn.netlify.app"
NAME = "Lal Hussain"
EMAIL = "lalhussain7426@gmail.com"
PHONE_HREF = "+923170544863"
PHONE = "0317-0544863"
GITHUB = "https://github.com/huxynsys"
LINKEDIN = "https://www.linkedin.com/in/lalhussain-sys"

NAV = [
    ("/projects/", "Projects"),
    ("/security/", "Security"),
    ("/web-development/", "Web"),
    ("/experience/", "Experience"),
    ("/about/", "About"),
]

ROOT = Path(__file__).resolve().parent.parent
TODAY = date.today()
YEAR = TODAY.year


def head(title, desc, path, extra_ld=None, crumbs=None):
    url = SITE + path
    ld = [{
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": f"{NAME} Portfolio",
        "url": SITE + "/",
    }]
    if path == "/":
        ld.append({
            "@context": "https://schema.org",
            "@type": "Person",
            "name": NAME,
            "url": SITE + "/",
            "email": EMAIL,
            "jobTitle": "Cybersecurity student and full-stack web developer",
            "address": {"@type": "PostalAddress", "addressLocality": "Lahore", "addressCountry": "PK"},
            "alumniOf": {"@type": "CollegeOrUniversity", "name": "Superior University"},
            "knowsAbout": ["Penetration testing", "Network security", "Web security",
                           "Full-stack web development", "Shopify", "WordPress"],
            "sameAs": [GITHUB, LINKEDIN],
        })
    if crumbs:
        items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}]
        for i, (n, p) in enumerate(crumbs, 2):
            items.append({"@type": "ListItem", "position": i, "name": n, "item": SITE + p})
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})
    if extra_ld:
        ld.append(extra_ld)
    ld_s = "\n".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in ld)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="author" content="{NAME}">
<meta name="theme-color" content="#0a0c0b">
<meta name="color-scheme" content="dark">
<link rel="canonical" href="{url}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{NAME}, cybersecurity student and full-stack web developer">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}/assets/og.png">
<link rel="stylesheet" href="/assets/css/style.css">
{ld_s}
</head>
"""


def header(path):
    links = []
    for href, label in NAV:
        cur = ' aria-current="page"' if path.startswith(href) else ""
        links.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    cta_cur = ' aria-current="page"' if path == "/contact/" else ""
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap bar">
    <a class="brand" href="/" aria-label="{NAME}, home"><span class="brand-mark" aria-hidden="true">lh</span><span>{NAME}</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" data-menu>Menu</button>
    <nav id="nav" class="nav" aria-label="Main">
      <ul>
        {''.join(links)}
      </ul>
      <a class="btn btn-primary nav-cta" href="/contact/"{cta_cur}>Contact</a>
    </nav>
  </div>
</header>
<main id="main">
"""


def footer(path=""):
    return mark_current(f"""</main>
<footer class="site-footer">
  <div class="wrap foot">
    <div class="foot-col">
      <p class="foot-title">{NAME}</p>
      <p>Cybersecurity student and full-stack developer based in Lahore, Pakistan.</p>
    </div>
    <nav class="foot-col" aria-label="Work">
      <p class="foot-title">Work</p>
      <ul>
        <li><a href="/projects/">Projects</a></li>
        <li><a href="/security/">Security</a></li>
        <li><a href="/web-development/">Web development</a></li>
        <li><a href="/services/">Services</a></li>
      </ul>
    </nav>
    <nav class="foot-col" aria-label="Profile">
      <p class="foot-title">Profile</p>
      <ul>
        <li><a href="/experience/">Experience</a></li>
        <li><a href="/skills/">Skills</a></li>
        <li><a href="/certifications/">Certifications</a></li>
        <li><a href="/about/">About</a></li>
        <li><a href="/contact/">Contact</a></li>
      </ul>
    </nav>
    <div class="foot-col">
      <p class="foot-title">Elsewhere</p>
      <ul>
        <li><a href="{GITHUB}" rel="me noopener">GitHub</a></li>
        <li><a href="{LINKEDIN}" rel="me noopener">LinkedIn</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap legal"><p>&copy; {YEAR} {NAME}. Security work described here was done in authorised labs.</p></div>
</footer>
<script src="/assets/js/main.js" defer></script>
</body>
</html>
""", path)


def mark_current(html, path):
    """Mark the footer link for the current page so users see where they are."""
    if not path or path == "/":
        return html
    foot = html.index('<footer')
    target = f'<li><a href="{path}">'
    return html[:foot] + html[foot:].replace(target, f'<li><a href="{path}" aria-current="page">', 1)


def crumbs_html(items):
    out = ['<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li>']
    for i, (n, p) in enumerate(items):
        if i == len(items) - 1:
            out.append(f'<li aria-current="page">{n}</li>')
        else:
            out.append(f'<li><a href="{p}">{n}</a></li>')
    out.append("</ol></nav>")
    return "".join(out)


def write(path, html):
    rel = path.strip("/")
    out = ROOT / rel / "index.html" if rel else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def page(path, title, desc, body, crumbs=None, extra_ld=None):
    write(path, head(title, desc, path, extra_ld, crumbs) + header(path) + body + footer(path))


PROJECTS = [
    {
        "slug": "bruteforceguard",
        "name": "BruteForceGuard",
        "tag": "Detection engineering",
        "line": "Self-hosted brute-force detection with attack-session correlation, risk scoring and MITRE ATT&CK mapping.",
        "stack": "Python 3.12, FastAPI, PostgreSQL 17, React 19, TypeScript, Docker, Nginx",
    },
    {
        "slug": "city-issues",
        "name": "City Issues",
        "tag": "Full-stack web app",
        "line": "Citizens report potholes, garbage and leaks with a photo and map pin. Admins resolve them with evidence.",
        "stack": "React, Vite, TypeScript, Tailwind CSS, Supabase, Leaflet, Vercel",
    },
    {
        "slug": "security-lens",
        "name": "DNotifier Security Lens",
        "tag": "Developer tooling",
        "line": "A VS Code extension that scans a workspace locally for leaked secrets and risky code, then optionally triages with AI.",
        "stack": "TypeScript, VS Code API, OSV API, DNotifier",
    },
]


def project_card(p):
    return f"""<article class="card">
  <p class="eyebrow">{p['tag']}</p>
  <h3><a class="stretch" href="/projects/{p['slug']}/">{p['name']}</a></h3>
  <p>{p['line']}</p>
  <p class="stack">{p['stack']}</p>
</article>"""


def home():
    cards = "".join(project_card(p) for p in PROJECTS)
    body = f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">Lahore, Pakistan &middot; BS Cybersecurity, 5th semester</p>
      <h1>I build web apps and test them the way an attacker would.</h1>
      <p class="lead">I am {NAME}. I ship full-stack and e-commerce sites for clients, and I practise penetration testing, traffic analysis and detection engineering in authorised labs.</p>
      <p class="actions">
        <a class="btn btn-primary btn-lg" href="/projects/">See my projects</a>
        <a class="link-arrow" href="/contact/">Or get in touch</a>
      </p>
    </div>
    <aside class="terminal" aria-label="Terminal sample">
      <p class="term-bar"><span></span><span></span><span></span> lab-01 &middot; kali</p>
<pre><code><span class="p">$</span> nmap -sV -p- 10.10.10.0/24
<span class="m">Discovered open port 22/tcp</span>
<span class="m">Discovered open port 80/tcp</span>
<span class="p">$</span> burpsuite --project lab01
<span class="m">intercept: on</span>
<span class="p">$</span> whoami
<span class="a">student, not a threat</span>
<span class="p">$</span> <span class="cursor" aria-hidden="true"></span></code></pre>
    </aside>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>Selected work</h2>
      <a class="link-arrow" href="/projects/">All projects</a>
    </div>
    <div class="grid three">{cards}</div>
  </div>
</section>

<section class="section alt">
  <div class="wrap split">
    <div>
      <h2>Two tracks, one habit</h2>
      <p>I read every feature twice: once as the person who has to build it, once as the person who wants to break it.</p>
    </div>
    <div class="grid two">
      <article class="card">
        <h3><a class="stretch" href="/security/">Security</a></h3>
        <p>Recon, scanning, traffic analysis, Burp Suite, Metasploit and OpenVAS in controlled labs.</p>
      </article>
      <article class="card">
        <h3><a class="stretch" href="/web-development/">Web development</a></h3>
        <p>Five live Shopify and WordPress stores and three custom-coded full-stack apps.</p>
      </article>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <h2>At a glance</h2>
    <dl class="facts">
      <div><dt>Degree</dt><dd>ADP Computer Science, CGPA 3.52</dd></div>
      <div><dt>Studying</dt><dd>BS Cybersecurity, Superior University</dd></div>
      <div><dt>Client sites</dt><dd>5 stores, 3 custom apps</dd></div>
      <div><dt>Languages</dt><dd>Urdu, Punjabi, English</dd></div>
    </dl>
  </div>
</section>

<section class="section cta-band">
  <div class="wrap">
    <h2>Hiring for a SOC, VAPT or web role?</h2>
    <p>Send a short note. I reply by email.</p>
    <p><a class="btn btn-primary btn-lg" href="/contact/">Contact me</a></p>
  </div>
</section>
"""
    page("/", f"{NAME} | Cybersecurity Student & Full-Stack Web Developer",
         "Portfolio of Lal Hussain, a Lahore-based cybersecurity student and full-stack developer. VAPT labs, detection engineering, Shopify, WordPress and React projects.",
         body)


def projects_index():
    cards = "".join(project_card(p) for p in PROJECTS)
    body = f"""
<div class="wrap">{crumbs_html([("Projects", "/projects/")])}</div>
<section class="page-head wrap">
  <h1>Projects</h1>
  <p class="lead">Three case studies. Each page covers the problem, what I built, and what I would fix next.</p>
</section>
<section class="section tight">
  <div class="wrap grid three">{cards}</div>
</section>
<section class="section alt">
  <div class="wrap">
    <h2>Client sites</h2>
    <p>Store and website builds are listed on the <a href="/web-development/">web development page</a>.</p>
  </div>
</section>
"""
    page("/projects/", f"Projects | {NAME}",
         "Case studies: BruteForceGuard detection platform, City Issues civic reporting app and DNotifier Security Lens VS Code extension.",
         body, [("Projects", "/projects/")])


def case(slug, title, desc, tag, intro, facts, sections, links=""):
    sec = "".join(f"<section class='prose'><h2>{h}</h2>{b}</section>" for h, b in sections)
    fx = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts)
    others = [p for p in PROJECTS if p["slug"] != slug]
    nxt = "".join(project_card(p) for p in others)
    body = f"""
<div class="wrap">{crumbs_html([("Projects", "/projects/"), (title, f"/projects/{slug}/")])}</div>
<article>
<header class="page-head wrap">
  <p class="eyebrow">{tag}</p>
  <h1>{title}</h1>
  <p class="lead">{intro}</p>
  <dl class="facts">{fx}</dl>
</header>
<div class="wrap narrow">{sec}{links}</div>
</article>
<section class="section alt">
  <div class="wrap">
    <h2>More projects</h2>
    <div class="grid two">{nxt}</div>
  </div>
</section>
"""
    page(f"/projects/{slug}/", f"{title} | {NAME}", desc, body,
         [("Projects", "/projects/"), (title, f"/projects/{slug}/")],
         {"@context": "https://schema.org", "@type": "CreativeWork", "name": title,
          "author": {"@type": "Person", "name": NAME}, "description": desc})


def case_pages():
    case("bruteforceguard", "BruteForceGuard",
         "BruteForceGuard is a self-hosted authentication threat detection platform with six detection rules, session correlation, RBAC and MITRE ATT&CK mapping.",
         "Detection engineering",
         "Authentication threat detection and brute-force monitoring. It ingests SSH, RDP and web login events, detects credential abuse, and shows analysts the result.",
         [("Version", "0.5.0, phases 1 to 9"), ("Tests", "564 backend, 212 frontend"), ("Rules", "6 detectors"), ("Hosting", "Self-hosted, no external threat feed")],
         [
             ("The problem", "<p>Failed logins pile up in logs that nobody reads. A single noisy IP is easy to spot. Password spraying, distributed attempts and slow attacks spread across hours are not.</p>"),
             ("How it works", """<p>Collectors for Linux <code>auth.log</code>, the Windows Security log and JSON lines send events to a validated API. A detection engine checks them against six rules. Related alerts are grouped into attack sessions that open, update, auto-close and expire.</p>
<p>Each alert gets a deterministic risk score, a behavioural source reputation from observed history, a local indicator store and a static MITRE ATT&CK mapping. If enrichment fails, detection still runs.</p>"""),
             ("Detection rules", """<div class="table-wrap"><table>
<caption>Default triggers, tunable per service at runtime</caption>
<thead><tr><th scope="col">Rule</th><th scope="col">Trigger</th><th scope="col">MITRE</th><th scope="col">Severity</th></tr></thead>
<tbody>
<tr><td>Single account brute force</td><td>5 or more failures, same IP and user, 300 s</td><td>T1110.001</td><td>High</td></tr>
<tr><td>Password spraying</td><td>5 or more users and 10 or more failures from one IP, 600 s</td><td>T1110.003</td><td>High</td></tr>
<tr><td>Distributed brute force</td><td>3 or more IPs and 10 or more failures on one user, 600 s</td><td>T1110</td><td>High</td></tr>
<tr><td>Failed then success</td><td>3 or more failures before a success, 300 s</td><td>T1110</td><td>Critical</td></tr>
<tr><td>Credential stuffing</td><td>10 or more users and 20 or more failures from one IP, 600 s</td><td>T1110.004</td><td>High</td></tr>
<tr><td>Low and slow</td><td>10 or more failures over 3600 s across 5 or more intervals</td><td>T1110</td><td>Medium</td></tr>
</tbody></table></div>"""),
             ("Security of the tool itself", """<ul>
<li>Roles: admin and analyst, with salted PBKDF2 password hashes.</li>
<li>Session tokens are stored only as SHA-256 hashes and revoked on logout, password change, role change and deactivation.</li>
<li>Every sensitive action goes to a queryable audit log.</li>
<li>Threshold changes use an admin-only, versioned endpoint with optimistic locking.</li>
<li>Production mode rejects wildcard CORS and legacy schema bootstrap.</li>
</ul>"""),
             ("Stack and deployment", "<p>FastAPI, SQLAlchemy 2, Alembic and PostgreSQL 17 on the backend. React 19, TypeScript, Vite, Tailwind CSS 4 and Recharts on the frontend. Docker Compose runs the production stack behind an Nginx reverse proxy that is the only published port.</p>"),
             ("Next", "<p>Notifications and more collectors. Detection rules stay documented as YAML in the repository.</p>"),
         ])
    case("city-issues", "City Issues",
         "City Issues is a React and Supabase app where citizens report neighbourhood problems with a photo and map pin and admins resolve them with evidence.",
         "Full-stack web app",
         "Report it. Track it. Fix it. Citizens file potholes, garbage and water leaks. Administrators filter, prioritise and update reports in one dashboard.",
         [("Stack", "React, Vite, TypeScript"), ("Backend", "Supabase Postgres and Storage"), ("Maps", "Leaflet and OpenStreetMap"), ("Deploy", "Vercel")],
         [
             ("The problem", "<p>Residents rarely know whether a report was seen. Councils get duplicates and photos that say nothing about the fix.</p>"),
             ("What I built", """<ul>
<li>A report form with photo upload, category, description and a map pin. Errors appear next to each field.</li>
<li>A warning for similar open reports nearby. It is advisory, so the citizen can still submit.</li>
<li>A report ID in the form <code>SI-YYYYMMDD-XXXX</code> and a history of every status change.</li>
<li>An admin dashboard that filters by category and status together.</li>
<li>A workflow rule: a report cannot move to In progress without a comment, or to Resolved without a comment and an &ldquo;after&rdquo; photo.</li>
<li>A public map with coloured markers and a legend.</li>
</ul>"""),
             ("Security limits I documented", """<p>This is an MVP and the README says so plainly.</p>
<ul>
<li>The admin passcode is in the browser bundle. It hides screens and does not protect data.</li>
<li>Row Level Security lets anonymous users read and insert, and change only <code>status</code> and <code>updated_at</code>. Anyone who knows the API could change a status.</li>
<li>The image bucket allows anonymous insert only, 5 MB, JPEG, PNG and WebP.</li>
<li>The service-role key never goes in the browser or the repo.</li>
</ul>
<p>The planned fix is Supabase Auth with an admin role, replacing the passcode and the open update policy.</p>"""),
             ("Structure", "<p>Pages, components, hooks and a <code>lib</code> folder for status rules, report numbers and distance. A <code>services</code> folder is the only code that calls Supabase.</p>"),
             ("Roadmap", "<p>Supabase Auth and roles, notifications, AI category suggestion, duplicate merging and analytics.</p>"),
         ])
    case("security-lens", "DNotifier Security Lens",
         "DNotifier Security Lens is a VS Code extension that scans workspaces locally for leaked credentials and risky code, with optional OSV lookups and AI triage.",
         "Developer tooling",
         "Find security issues earlier without uploading source code. A hackathon MVP that checks a workspace locally and sends a limited summary only when you ask.",
         [("Type", "VS Code extension"), ("Platforms", "Windows, macOS, Linux"), ("Requires", "VS Code 1.85, Node 18"), ("Status", "Hackathon MVP")],
         [
             ("What it checks", """<ul>
<li>Private-key material, AWS access-key IDs, GitHub and Slack tokens.</li>
<li>Credential-like values assigned directly in source.</li>
<li><code>eval</code> and <code>new Function</code>.</li>
<li>Disabled TLS certificate verification in common forms.</li>
<li>MD5 and SHA-1 hashing calls.</li>
</ul>
<p>Findings show in the Problems panel with severity, rule ID, location and a fix suggestion.</p>"""),
             ("Privacy by design", """<div class="table-wrap"><table>
<caption>Where each kind of data goes</caption>
<thead><tr><th scope="col">Data</th><th scope="col">Handling</th></tr></thead>
<tbody>
<tr><td>File contents</td><td>Read locally. Never sent.</td></tr>
<tr><td>Detected secret values</td><td>Not kept. Findings are generic.</td></tr>
<tr><td>File paths</td><td>Local only. Left out of the triage summary.</td></tr>
<tr><td>OSV lookups</td><td>Package, ecosystem and exact version, after you allow it.</td></tr>
<tr><td>AI triage</td><td>Counts and at most 40 finding records, after you confirm.</td></tr>
<tr><td>App credentials</td><td>VS Code SecretStorage.</td></tr>
</tbody></table></div>"""),
             ("Limits", """<p>The rules are pattern-based, so they produce false positives and miss issues that need data-flow analysis. The scan skips files over 1 MiB and stops at 5,000 files. A clean scan does not prove a project is secure, and AI output is advisory.</p>"""),
         ])


def security():
    tools = [
        ("Kali Linux", "Daily driver for lab exercises."),
        ("Nmap", "Discovery, port scanning, service enumeration."),
        ("Wireshark", "Packet capture and traffic analysis."),
        ("Burp Suite", "Intercept and inspect HTTP and HTTPS requests."),
        ("Metasploit", "Exploitation concepts in authorised labs."),
        ("OpenVAS", "Vulnerability scanning."),
        ("OWASP ZAP", "Web application scanning."),
    ]
    t = "".join(f"<li><strong>{a}</strong><span>{b}</span></li>" for a, b in tools)
    body = f"""
<div class="wrap">{crumbs_html([("Security", "/security/")])}</div>
<section class="page-head wrap">
  <h1>Security</h1>
  <p class="lead">Hands-on practice in controlled, authorised labs. I am aiming for SOC analyst and VAPT intern roles.</p>
</section>
<section class="section tight">
  <div class="wrap grid two">
    <div>
      <h2>What I practise</h2>
      <ul class="plain">
        <li>Network reconnaissance and footprinting</li>
        <li>Port scanning and service enumeration</li>
        <li>Packet capture and traffic analysis</li>
        <li>HTTP and HTTPS request interception</li>
        <li>ARP and DNS spoofing concepts</li>
        <li>Wi-Fi and Android security testing</li>
        <li>Vulnerability validation</li>
      </ul>
    </div>
    <div>
      <h2>Networking</h2>
      <ul class="plain">
        <li>TCP/IP and IP addressing</li>
        <li>VPN</li>
        <li>OSPF</li>
      </ul>
      <h2>Coursework</h2>
      <ul class="plain">
        <li>Information Assurance</li>
        <li>Information Security</li>
      </ul>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <h2>Toolkit</h2>
    <ul class="tools">{t}</ul>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <h2>Training and certificates</h2>
    <ul class="timeline">
      <li><strong>Cybersecurity Fundamentals</strong><span>Cisco Networking Academy</span></li>
      <li><strong>Certified Ethical Hacker (CEH) course</strong><span>Dawley Institute of Technology</span></li>
      <li><strong>Cybersecurity Job Simulation</strong><span>Deloitte</span></li>
      <li><strong>Cyber Security &amp; Ethical Hacking</strong><span>Dawley Institute of Technology, ongoing</span></li>
    </ul>
    <h2>Events</h2>
    <p>AWS Community events, Cloud Native Security Pakistan Hackathon and Kiro Hackathons.</p>
    <p class="note">Everything above was done on systems I own or have permission to test.</p>
    <p><a class="btn btn-primary" href="/projects/bruteforceguard/">Read the BruteForceGuard case study</a></p>
  </div>
</section>
"""
    page("/security/", f"Cybersecurity Skills & Labs | {NAME}",
         "Cybersecurity portfolio: Nmap, Wireshark, Burp Suite, Metasploit, OpenVAS and OWASP ZAP practice, plus Cisco, CEH and Deloitte training.",
         body, [("Security", "/security/")])


def webdev():
    stores = [
        ("LUSO Pakistan", "Shopify", "Fashion store. Homepage, product pages, collections and mobile-friendly navigation."),
        ("Aisha Rayan", "Shopify", "Clothing store. Products, collections, store content and navigation."),
        ("Wristaura", "Shopify", "Built from scratch. Content and settings configured, then handed to the client."),
        ("Zakra", "WordPress", "Responsive site built with Elementor, laid out to the brand."),
        ("Simaya", "WordPress", "Responsive business and e-commerce site with Elementor and configured plugins."),
    ]
    apps = [
        ("Urban Threads", "Clothing e-commerce site with product management, cart, order processing and a MySQL database.", "HTML, CSS, JavaScript, PHP, MySQL"),
        ("Phone Shop", "Mobile accessories store with product management and a responsive layout.", "Custom-coded, database-backed"),
        ("Hungry Food", "Food-ordering platform with dynamic product listings.", "Custom-coded, database-backed"),
        ("Victory Landmark", "Real-estate website with an admin panel.", "<a href='https://victorylandmark.netlify.app' rel='noopener'>victorylandmark.netlify.app</a>"),
    ]
    s = "".join(f"<li><div><strong>{n}</strong><span class='chip'>{k}</span></div><p>{d}</p></li>" for n, k, d in stores)
    a = "".join(f"<article class='card'><h3>{n}</h3><p>{d}</p><p class='stack'>{k}</p></article>" for n, d, k in apps)
    body = f"""
<div class="wrap">{crumbs_html([("Web development", "/web-development/")])}</div>
<section class="page-head wrap">
  <h1>Web development</h1>
  <p class="lead">Client stores on Shopify and WordPress, and custom apps in PHP, MySQL, React and TypeScript.</p>
</section>
<section class="section tight">
  <div class="wrap">
    <h2>Live stores and sites</h2>
    <ul class="rows">{s}</ul>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <h2>Custom-coded applications</h2>
    <div class="grid two">{a}</div>
    <p>Newer work is in the <a href="/projects/">project case studies</a>. Need a site built? See <a href="/services/">services</a>.</p>
  </div>
</section>
<section class="section">
  <div class="wrap grid three">
    <div><h2>Front end</h2><ul class="plain"><li>HTML5, CSS3, JavaScript, TypeScript</li><li>Responsive, mobile-first layouts</li><li>Bootstrap, Tailwind CSS</li><li>Cross-browser checks</li></ul></div>
    <div><h2>Back end</h2><ul class="plain"><li>PHP, SQL, C++</li><li>MySQL, Supabase, Firebase</li><li>Carts, orders, admin dashboards</li></ul></div>
    <div><h2>Workflow</h2><ul class="plain"><li>VS Code, Git, GitHub</li><li>Docker, XAMPP</li><li>Netlify, Vercel</li><li>Shopify themes, WordPress, Elementor</li></ul></div>
  </div>
</section>
"""
    page("/web-development/", f"Web Development & E-Commerce | {NAME}",
         "Shopify, WordPress and custom full-stack work: LUSO Pakistan, Aisha Rayan, Wristaura, Zakra, Simaya, Urban Threads, Phone Shop and Hungry Food.",
         body, [("Web development", "/web-development/")])


def about():
    body = f"""
<div class="wrap">{crumbs_html([("About", "/about/")])}</div>
<section class="page-head wrap">
  <h1>About</h1>
  <p class="lead">I am a computer science graduate moving into cybersecurity. I started with client websites and marketing, which is why I care about how a system is used as much as how it is secured.</p>
</section>
<section class="section tight">
  <div class="wrap narrow">
    <h2>Education</h2>
    <ul class="timeline">
      <li><strong>BS Cybersecurity</strong><span>Superior University, 5th semester, in progress</span></li>
      <li><strong>Associate Degree in Computer Science</strong><span>Superior University, CGPA 3.52</span></li>
      <li><strong>Software Engineering and Cyber Security</strong><span>Dawley Institute of Technology</span></li>
    </ul>
    <h2>Experience</h2>
    <article class="job">
      <h3>Digital Marketing &amp; Social Media Executive</h3>
      <p class="meta">Victory Landmark, real estate &middot; 6 months</p>
      <ul>
        <li>Planned and ran Meta Ads campaigns for property listings, using Meta Business Suite for targeting.</li>
        <li>Handled daily leads and followed up on buyer inquiries.</li>
        <li>Created content and designs for sales, rentals and campaigns, and managed Facebook and Instagram.</li>
      </ul>
    </article>
    <article class="job">
      <h3>Freelance web developer</h3>
      <p class="meta">Independent clients</p>
      <ul>
        <li>Delivered five live Shopify and WordPress sites and three custom full-stack applications.</li>
        <li>Worked directly with clients on requirements and follow-up.</li>
      </ul>
    </article>
    <p><a class="link-arrow" href="/experience/">Full experience</a></p>
    <h2>Other training</h2>
    <ul class="plain">
      <li>Advanced Web Development</li>
      <li>Graphic Design, EVS</li>
      <li>Local and International E-Commerce, Easy Commerce</li>
    </ul>
    <h2>Design and marketing tools</h2>
    <p>Adobe Photoshop, Adobe Illustrator, Canva, Meta Ads, Meta Business Suite, MS Office.</p>
    <h2>Languages</h2>
    <p>Urdu and Punjabi (native), English (intermediate).</p>
    <h2>Where I am heading</h2>
    <p>Defensive security, secure web solutions, cloud infrastructure and SaaS products.</p>
    <p class="actions"><a class="btn btn-primary" href="/contact/">Contact me</a> <a class="link-arrow" href="/experience/">See experience</a></p>
  </div>
</section>
"""
    page("/about/", f"About {NAME} | Education & Experience",
         "Education, experience and training of Lal Hussain: BS Cybersecurity at Superior University, web development clients and digital marketing.",
         body, [("About", "/about/")])


def contact():
    body = f"""
<div class="wrap">{crumbs_html([("Contact", "/contact/")])}</div>
<section class="page-head wrap">
  <h1>Contact</h1>
  <p class="lead">Email is the quickest way. The form below sends the same message.</p>
</section>
<section class="section tight">
  <div class="wrap split">
    <div>
      <h2>Direct</h2>
      <ul class="contact-list">
        <li><a class="big-link" href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a class="big-link" href="tel:{PHONE_HREF}">{PHONE}</a></li>
        <li><a class="big-link" href="{LINKEDIN}" rel="me noopener">LinkedIn</a></li>
        <li><a class="big-link" href="{GITHUB}" rel="me noopener">GitHub</a></li>
      </ul>
      <p class="note">Based in Lahore, Pakistan. I usually reply within two days.</p>
      <h2>What to include</h2>
      <ul class="checks">
        <li>Hiring: the role, location or remote, and start date.</li>
        <li>Website: your platform, a rough page count and a deadline.</li>
        <li>Security check: the domain and confirmation that you own it.</li>
      </ul>
    </div>
    <form class="form" name="contact" method="POST" action="/contact/thanks/" data-netlify="true" netlify-honeypot="bot-field" novalidate data-form>
      <input type="hidden" name="form-name" value="contact">
      <p class="hidden"><label>Leave this empty <input name="bot-field"></label></p>
      <div class="field">
        <label for="name">Your name</label>
        <input id="name" name="name" type="text" autocomplete="name" required>
        <p class="err" id="name-err" role="alert"></p>
      </div>
      <div class="field">
        <label for="email">Your email</label>
        <input id="email" name="email" type="email" autocomplete="email" required aria-describedby="email-hint">
        <p class="hint" id="email-hint">Only used to reply to you.</p>
        <p class="err" id="email-err" role="alert"></p>
      </div>
      <div class="field">
        <label for="topic">What is this about?</label>
        <select id="topic" name="topic">
          <option>Job or internship</option>
          <option>Website project</option>
          <option>Security question</option>
          <option>Something else</option>
        </select>
      </div>
      <div class="field">
        <label for="message">Message</label>
        <textarea id="message" name="message" rows="6" required minlength="10" aria-describedby="message-hint"></textarea>
        <p class="hint" id="message-hint">A few lines is enough. See &ldquo;What to include&rdquo; for ideas.</p>
        <p class="err" id="message-err" role="alert"></p>
      </div>
      <button class="btn btn-primary btn-lg" type="submit">Send message</button>
      <p class="status" role="status" data-status></p>
    </form>
  </div>
</section>
"""
    page("/contact/", f"Contact {NAME}",
         "Contact Lal Hussain for cybersecurity internships, SOC and VAPT roles, or web development projects. Email, phone, LinkedIn and GitHub.",
         body, [("Contact", "/contact/")])
    thanks = """
<section class="page-head wrap">
  <h1>Message sent</h1>
  <p class="lead">Thank you. I will reply by email, usually within two days.</p>
  <p><a class="btn btn-primary" href="/">Back to home</a> <a class="link-arrow" href="/projects/">See projects</a></p>
</section>
"""
    out = head(f"Message sent | {NAME}", "Your message was sent.", "/contact/thanks/") .replace(
        "<title>", '<meta name="robots" content="noindex">\n<title>', 1)
    write("/contact/thanks/", out + header("/contact/thanks/") + thanks + footer())


def notfound():
    body = """
<section class="page-head wrap">
  <p class="eyebrow">Error 404</p>
  <h1>That page does not exist</h1>
  <p class="lead">The link may be old or mistyped. Pick a page below.</p>
  <ul class="plain">
    <li><a href="/">Home</a></li>
    <li><a href="/projects/">Projects</a></li>
    <li><a href="/security/">Security</a></li>
    <li><a href="/contact/">Contact</a></li>
  </ul>
</section>
"""
    html = head(f"Page not found | {NAME}", "This page does not exist.", "/404.html").replace(
        "<title>", '<meta name="robots" content="noindex">\n<title>', 1)
    (ROOT / "404.html").write_text(html + header("/404.html") + body + footer(), encoding="utf-8")


def seo_files():
    urls = ["/", "/projects/", "/projects/bruteforceguard/", "/projects/city-issues/",
            "/projects/security-lens/", "/security/", "/web-development/", "/about/", "/contact/",
            "/experience/", "/skills/", "/certifications/", "/services/"]
    items = "\n".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY.isoformat()}</lastmod></url>" for u in urls)
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{items}\n</urlset>\n')
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /contact/thanks/\n\nSitemap: {SITE}/sitemap.xml\n")


if __name__ == "__main__":
    import extra
    home(); projects_index(); case_pages(); security(); webdev(); about(); contact(); notfound()
    extra.experience(); extra.skills(); extra.certifications(); extra.services()
    seo_files()
    print("built")
