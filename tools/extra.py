"""Additional pages: experience, skills, certifications, services, labs, resume, FAQ."""
from html import escape
from build import page, crumbs_html, NAME, EMAIL, PHONE, PHONE_HREF, GITHUB, LINKEDIN


def head_block(title, lead, crumbs):
    return f"""
<div class="wrap">{crumbs_html(crumbs)}</div>
<section class="page-head wrap">
  <h1>{title}</h1>
  <p class="lead">{lead}</p>
</section>
"""


def experience():
    cr = [("Experience", "/experience/")]
    body = head_block("Experience", "Paid work so far: client websites and a marketing role in real estate. Security work is listed under labs and projects.", cr) + """
<section class="section tight">
  <div class="wrap narrow">
    <ol class="log">
      <li>
        <p class="log-meta">freelance &middot; independent clients</p>
        <h2>Web developer</h2>
        <ul>
          <li>Built and customised three Shopify stores: LUSO Pakistan, Aisha Rayan and Wristaura.</li>
          <li>Built two WordPress sites with Elementor: Zakra and Simaya.</li>
          <li>Wrote three custom full-stack apps in PHP and MySQL: Urban Threads, Phone Shop and Hungry Food.</li>
          <li>Gathered requirements from clients, handled revisions and handed stores over ready to run.</li>
        </ul>
        <p><a class="link-arrow" href="/web-development/">See the sites</a></p>
      </li>
      <li>
        <p class="log-meta">6 months &middot; Victory Landmark, real estate</p>
        <h2>Digital Marketing &amp; Social Media Executive</h2>
        <ul>
          <li>Planned and ran Meta Ads campaigns for property listings, with audience targeting in Meta Business Suite.</li>
          <li>Handled daily leads and followed up with buyers.</li>
          <li>Designed posts and visuals for sales, rentals and campaigns in Photoshop, Illustrator and Canva.</li>
          <li>Managed the company Facebook and Instagram accounts.</li>
          <li>Built the company real-estate website with an admin panel.</li>
        </ul>
      </li>
      <li>
        <p class="log-meta">ongoing &middot; authorised labs</p>
        <h2>Security practice</h2>
        <ul>
          <li>Reconnaissance, scanning, enumeration and traffic analysis on Kali Linux.</li>
          <li>Built BruteForceGuard, a detection platform for authentication attacks.</li>
        </ul>
        <p><a class="link-arrow" href="/labs/">Read the lab notes</a></p>
      </li>
    </ol>
    <p><a class="btn btn-primary" href="/resume/">View resume</a></p>
  </div>
</section>
"""
    page("/experience/", f"Experience | {NAME}",
         "Work experience of Lal Hussain: freelance Shopify, WordPress and PHP development, and digital marketing at Victory Landmark.",
         body, cr)


SKILLS = [
    ("Offensive and lab work", ["Reconnaissance and footprinting", "Port scanning and service enumeration",
                                "HTTP/HTTPS interception", "Vulnerability validation", "ARP and DNS spoofing concepts",
                                "Wi-Fi security concepts", "Android security testing"]),
    ("Defensive and SOC", ["Packet capture and traffic analysis", "Authentication log analysis",
                           "Brute-force detection rules", "MITRE ATT&CK mapping", "Security awareness"]),
    ("Security tools", ["Kali Linux", "Nmap", "Wireshark", "Burp Suite", "Metasploit", "OpenVAS", "OWASP ZAP"]),
    ("Networking", ["TCP/IP", "IP addressing", "VPN", "OSPF"]),
    ("Languages", ["HTML5", "CSS3", "JavaScript", "TypeScript", "PHP", "SQL", "Python", "C++"]),
    ("Frameworks and data", ["React", "FastAPI", "Tailwind CSS", "Bootstrap", "MySQL", "PostgreSQL", "Supabase", "Firebase"]),
    ("Platforms", ["Shopify", "WordPress", "Elementor", "Docker", "Nginx", "Netlify", "Vercel", "XAMPP"]),
    ("Workflow", ["Git", "GitHub", "VS Code", "GitHub Copilot", "MS Office"]),
    ("Design and marketing", ["Photoshop", "Illustrator", "Canva", "Meta Ads", "Meta Business Suite"]),
]


def skills():
    cr = [("Skills", "/skills/")]
    groups = "".join(
        f"<section class='skill-group'><h2>{h}</h2><ul class='tags'>{''.join(f'<li>{i}</li>' for i in items)}</ul></section>"
        for h, items in SKILLS)
    body = head_block("Skills", "Grouped by what they are for. Tools I have only read about are not listed.", cr) + f"""
<section class="section tight">
  <div class="wrap skill-grid">{groups}</div>
</section>
<section class="section alt">
  <div class="wrap">
    <h2>Where to see them used</h2>
    <p><a href="/projects/bruteforceguard/">BruteForceGuard</a> uses Python, FastAPI, PostgreSQL, React and Docker. <a href="/projects/city-issues/">City Issues</a> uses React, TypeScript and Supabase. The <a href="/labs/">lab notes</a> cover the security tools.</p>
  </div>
</section>
"""
    page("/skills/", f"Skills | {NAME}",
         "Cybersecurity and web development skills of Lal Hussain: Nmap, Wireshark, Burp Suite, Metasploit, React, PHP, Python, Shopify and more.",
         body, cr)


CERTS = [
    ("Cybersecurity Fundamentals", "Cisco Networking Academy", "Completed", "security"),
    ("Certified Ethical Hacker (CEH) course", "Dawley Institute of Technology", "Completed", "security"),
    ("Cybersecurity Job Simulation", "Deloitte", "Completed", "security"),
    ("Cyber Security & Ethical Hacking", "Dawley Institute of Technology", "Ongoing", "security"),
    ("Software Engineering", "Dawley Institute of Technology", "Completed", "web"),
    ("Advanced Web Development", "Course", "Completed", "web"),
    ("Web Development", "Dawley Institute of Technology", "Ongoing", "web"),
    ("Graphic Design (Professional)", "EVS", "Completed", "other"),
    ("Local & International E-Commerce", "Easy Commerce", "Completed", "other"),
]

EVENTS = [
    ("AWS Community events", "Participant"),
    ("Cloud Native Security Pakistan Hackathon", "Participant"),
    ("Kiro Hackathons", "Participant"),
]


def certifications():
    cr = [("Certifications", "/certifications/")]
    def table(kind):
        rows = "".join(f"<tr><td>{n}</td><td>{p}</td><td><span class='state {s.lower()}'>{s}</span></td></tr>"
                       for n, p, s, k in CERTS if k == kind)
        return f"""<div class="table-wrap"><table>
<thead><tr><th scope="col">Course</th><th scope="col">Provider</th><th scope="col">Status</th></tr></thead>
<tbody>{rows}</tbody></table></div>"""
    ev = "".join(f"<li><strong>{n}</strong><span>{r}</span></li>" for n, r in EVENTS)
    body = head_block("Certifications", "Courses, training and events. Certificates are available on request.", cr) + f"""
<section class="section tight">
  <div class="wrap narrow">
    <h2>Security</h2>
    {table("security")}
    <h2>Development</h2>
    {table("web")}
    <h2>Design and business</h2>
    {table("other")}
    <h2>Hackathons and events</h2>
    <ul class="timeline">{ev}</ul>
    <p><a class="btn btn-primary" href="/contact/">Request a certificate copy</a></p>
  </div>
</section>
"""
    page("/certifications/", f"Certifications & Training | {NAME}",
         "Cisco Cybersecurity Fundamentals, CEH course, Deloitte Cybersecurity Job Simulation, web development and hackathons attended by Lal Hussain.",
         body, cr)


SERVICES = [
    ("Shopify store setup", "Theme customisation, homepage, collections, product pages, navigation, policy pages and handover.",
     ["Mobile-first theme setup", "Product catalogue entry", "Store settings checked before launch"]),
    ("WordPress sites", "Elementor layouts to your brand, essential plugins configured, responsive on every screen.",
     ["Brand-matched layouts", "Plugin setup and updates", "Contact and lead forms"]),
    ("Custom web apps", "Database-backed apps with carts, orders, listings and admin dashboards.",
     ["PHP and MySQL, or React and Supabase", "Admin panel", "Deployed on Netlify or Vercel"]),
    ("Website security check", "A basic review of a site you own: headers, exposed files, outdated plugins and login protection.",
     ["Written permission required", "Plain-language report", "Fix list ordered by risk"]),
]


def services():
    cr = [("Services", "/services/")]
    cards = "".join(
        f"""<article class="card"><h2 class="card-title">{n}</h2><p>{d}</p><ul class="checks">{''.join(f'<li>{i}</li>' for i in items)}</ul></article>"""
        for n, d, items in SERVICES)
    body = head_block("Services", "What I can build or check for you. Every project starts with a short call about scope and budget.", cr) + f"""
<section class="section tight">
  <div class="wrap grid two">{cards}</div>
</section>
<section class="section alt">
  <div class="wrap narrow">
    <h2>How a project runs</h2>
    <ol class="steps">
      <li><strong>Brief.</strong> You tell me what you need. I reply with questions and a scope.</li>
      <li><strong>Build.</strong> I share progress on a preview link so you can comment early.</li>
      <li><strong>Check.</strong> I test on phone and desktop and run the security basics.</li>
      <li><strong>Handover.</strong> You get full access and a short guide to running the site.</li>
    </ol>
    <p><a class="btn btn-primary btn-lg" href="/contact/">Start a project</a></p>
  </div>
</section>
"""
    page("/services/", f"Web Development & Security Services | {NAME}",
         "Shopify store setup, WordPress sites, custom web apps and basic website security checks by Lal Hussain in Lahore, Pakistan.",
         body, cr)


LABS = [
    {
        "slug": "network-recon-nmap",
        "title": "Network reconnaissance with Nmap",
        "tool": "Nmap",
        "tactic": "Discovery",
        "summary": "Find live hosts, open ports and running services on a lab network, from a broad sweep to targeted version checks.",
        "steps": [
            ("Find live hosts", "A ping sweep lists which addresses answer before any port is touched.",
             "nmap -sn 10.0.2.0/24"),
            ("Scan common ports", "A SYN scan of the top 1,000 ports is quick and gives a first map.",
             "sudo nmap -sS 10.0.2.15"),
            ("Scan every port", "Services on odd ports are missed by default scans.",
             "sudo nmap -sS -p- --min-rate 1000 10.0.2.15"),
            ("Identify versions", "Version detection and default scripts on the open ports only.",
             "nmap -sV -sC -p 22,80,445 10.0.2.15 -oN scan.txt"),
        ],
        "learned": ["Start broad, then narrow down, so slow scans run only where they matter.",
                    "Save output with -oN or -oX so results can be compared later.",
                    "Version numbers are leads to check, not proof of a vulnerability."],
        "defend": ["Close or firewall services that do not need to be reachable.",
                   "Alert on one source touching many ports in a short window."],
    },
    {
        "slug": "traffic-analysis-wireshark",
        "title": "Traffic analysis with Wireshark",
        "tool": "Wireshark",
        "tactic": "Collection",
        "summary": "Capture lab traffic and use display filters to separate normal chatter from the packets worth reading.",
        "steps": [
            ("Capture on the right interface", "Pick the lab adapter, not the host's main connection.",
             "sudo wireshark -i eth0 -k"),
            ("Filter by host", "Cut the capture down to one machine.",
             "ip.addr == 10.0.2.15"),
            ("Find cleartext logins", "Plain HTTP form posts show credentials in readable text.",
             'http.request.method == "POST"'),
            ("Spot scans", "Many SYN packets without replies point to port scanning.",
             "tcp.flags.syn == 1 && tcp.flags.ack == 0"),
        ],
        "learned": ["Follow TCP Stream rebuilds a whole conversation from separate packets.",
                    "Statistics then Conversations shows who talks to whom most.",
                    "Anything sent over plain HTTP is readable by anyone on the path."],
        "defend": ["Use HTTPS everywhere, including admin panels.",
                   "Watch for one host sending SYNs to many ports."],
    },
    {
        "slug": "web-interception-burp",
        "title": "Web request interception with Burp Suite",
        "tool": "Burp Suite",
        "tactic": "Web testing",
        "summary": "Put Burp between the browser and a practice app to read and change requests before they reach the server.",
        "steps": [
            ("Proxy the browser", "Point the browser at 127.0.0.1:8080 and install the Burp CA certificate for HTTPS.",
             "Proxy > Intercept > Intercept is on"),
            ("Read a request", "Check headers, cookies and parameters the page never shows.",
             "POST /login HTTP/1.1\nCookie: session=..."),
            ("Change and resend", "Send the request to Repeater and edit one value at a time.",
             "Ctrl+R  (Send to Repeater)"),
            ("Compare responses", "Different lengths or status codes show where input changes behaviour.",
             "Repeater > Send, compare response length"),
        ],
        "learned": ["Client-side checks can be skipped, so the server must validate everything.",
                    "Hidden fields and prices in requests can be edited by the user.",
                    "Cookies without Secure and HttpOnly flags are easier to steal."],
        "defend": ["Validate and authorise every request on the server.",
                   "Set Secure, HttpOnly and SameSite on session cookies."],
    },
    {
        "slug": "vulnerability-scanning",
        "title": "Vulnerability scanning with OpenVAS and OWASP ZAP",
        "tool": "OpenVAS, ZAP",
        "tactic": "Assessment",
        "summary": "Run network and web scanners against lab targets, then check each finding by hand before trusting it.",
        "steps": [
            ("Network scan", "Create a target and a full scan task in OpenVAS.",
             "Scans > Tasks > New Task > Full and fast"),
            ("Web scan", "Spider the practice app, then run ZAP's active scan.",
             "zap.sh -cmd -quickurl http://10.0.2.15 -quickout report.html"),
            ("Sort by risk", "Read high and medium findings first.",
             "Report > filter severity >= Medium"),
            ("Validate", "Reproduce each finding manually with Burp or a browser.",
             "Confirmed / false positive / needs more info"),
        ],
        "learned": ["Scanners report false positives, so every finding needs a manual check.",
                    "A clean scan does not mean the target is secure.",
                    "Active scans send many requests and can break fragile apps."],
        "defend": ["Patch on a schedule and remove software that is not used.",
                   "Scan your own systems before someone else does."],
    },
    {
        "slug": "exploitation-metasploit",
        "title": "Exploitation concepts with Metasploit",
        "tool": "Metasploit",
        "tactic": "Exploitation",
        "summary": "Use msfconsole against a deliberately vulnerable lab machine to understand how a known flaw becomes access.",
        "steps": [
            ("Start and search", "Look up modules for a service found during recon.",
             "msfconsole -q\nsearch type:exploit name:vsftpd"),
            ("Configure", "Pick the module and set the target.",
             "use exploit/unix/ftp/vsftpd_234_backdoor\nset RHOSTS 10.0.2.15"),
            ("Check before running", "Many modules can test without exploiting.",
             "check"),
            ("Run in the lab only", "Exploit, confirm access, then record what made it possible.",
             "run"),
        ],
        "learned": ["Most lab exploits work because software was left unpatched for years.",
                    "Recon decides which module is worth trying.",
                    "Writing down the root cause matters more than getting a shell."],
        "defend": ["Keep services patched and remove ones nobody uses.",
                   "Monitor for unexpected outbound connections from servers."],
    },
]


def lab_card(l):
    return f"""<article class="card">
  <p class="eyebrow">{l['tactic']} &middot; {l['tool']}</p>
  <h2 class="card-title"><a class="stretch" href="/labs/{l['slug']}/">{l['title']}</a></h2>
  <p>{l['summary']}</p>
</article>"""


def labs_index():
    cr = [("Lab notes", "/labs/")]
    body = head_block("Lab notes", "Short write-ups of exercises I run in an isolated lab. Each note covers the steps, what I learned and how to defend against it.", cr) + f"""
<section class="section tight">
  <div class="wrap">
    <p class="note">All targets are machines I own or practice environments built to be attacked. Do not run these commands against systems you do not have written permission to test.</p>
    <div class="grid two">{''.join(lab_card(l) for l in LABS)}</div>
  </div>
</section>
"""
    page("/labs/", f"Security Lab Notes | {NAME}",
         "Cybersecurity lab write-ups: Nmap reconnaissance, Wireshark traffic analysis, Burp Suite interception, OpenVAS and ZAP scanning, Metasploit.",
         body, cr)


def lab_pages():
    for i, l in enumerate(LABS):
        cr = [("Lab notes", "/labs/"), (l["title"], f"/labs/{l['slug']}/")]
        steps = "".join(
            f"<li><h3>{h}</h3><p>{d}</p><pre class='cmd'><code>{escape(c)}</code></pre></li>" for h, d, c in l["steps"])
        learned = "".join(f"<li>{x}</li>" for x in l["learned"])
        defend = "".join(f"<li>{x}</li>" for x in l["defend"])
        prev = LABS[i - 1] if i > 0 else None
        nxt = LABS[i + 1] if i < len(LABS) - 1 else None
        pager = '<nav class="pager" aria-label="Lab notes">'
        pager += f'<a href="/labs/{prev["slug"]}/"><span>Previous</span>{prev["title"]}</a>' if prev else "<span></span>"
        pager += f'<a class="next" href="/labs/{nxt["slug"]}/"><span>Next</span>{nxt["title"]}</a>' if nxt else "<span></span>"
        pager += "</nav>"
        body = f"""
<div class="wrap">{crumbs_html(cr)}</div>
<article>
<header class="page-head wrap">
  <p class="eyebrow">{l['tactic']} &middot; {l['tool']}</p>
  <h1>{l['title']}</h1>
  <p class="lead">{l['summary']}</p>
</header>
<div class="wrap narrow">
  <section class="prose">
    <h2>Steps</h2>
    <ol class="lab-steps">{steps}</ol>
  </section>
  <div class="grid two">
    <section class="panel"><h2>What I learned</h2><ul>{learned}</ul></section>
    <section class="panel"><h2>How to defend</h2><ul>{defend}</ul></section>
  </div>
  <p class="note">Run only against machines you own or are authorised to test.</p>
  {pager}
</div>
</article>
"""
        page(f"/labs/{l['slug']}/", f"{l['title']} | Lab notes | {NAME}",
             l["summary"], body, cr,
             {"@context": "https://schema.org", "@type": "TechArticle", "headline": l["title"],
              "author": {"@type": "Person", "name": NAME}, "description": l["summary"]})


def resume():
    cr = [("Resume", "/resume/")]
    body = f"""
<div class="wrap">{crumbs_html(cr)}</div>
<article class="wrap narrow resume">
  <header class="resume-head">
    <h1>{NAME}</h1>
    <p class="lead">Cybersecurity student &middot; Full-stack web developer &middot; Lahore, Pakistan</p>
    <p class="resume-contact"><a href="mailto:{EMAIL}">{EMAIL}</a> <a href="tel:{PHONE_HREF}">{PHONE}</a> <a href="{LINKEDIN}" rel="me noopener">LinkedIn</a> <a href="{GITHUB}" rel="me noopener">GitHub</a></p>
    <p class="no-print"><button class="btn btn-primary" type="button" data-print>Print or save as PDF</button></p>
  </header>
  <section>
    <h2>Summary</h2>
    <p>BS Cybersecurity student at Superior University with an ADP in Computer Science (CGPA 3.52). Hands-on lab practice in reconnaissance, scanning, traffic analysis and web testing. Delivered five live Shopify and WordPress sites and three custom full-stack apps for clients. Seeking SOC analyst, VAPT or web development roles.</p>
  </section>
  <section>
    <h2>Education</h2>
    <dl class="rlist">
      <dt>BS Cybersecurity</dt><dd>Superior University, 5th semester, in progress</dd>
      <dt>ADP Computer Science</dt><dd>Superior University, CGPA 3.52</dd>
      <dt>Software Engineering, Cyber Security</dt><dd>Dawley Institute of Technology</dd>
    </dl>
  </section>
  <section>
    <h2>Projects</h2>
    <dl class="rlist">
      <dt>BruteForceGuard</dt><dd>Brute-force detection platform with 6 rules, session correlation, risk scoring and MITRE ATT&amp;CK mapping. FastAPI, PostgreSQL, React, Docker. 776 automated tests.</dd>
      <dt>City Issues</dt><dd>Civic issue reporting app with photo upload, map pins and an evidence-based admin workflow. React, TypeScript, Supabase.</dd>
      <dt>DNotifier Security Lens</dt><dd>VS Code extension that finds leaked secrets and risky code locally, with OSV dependency checks.</dd>
    </dl>
  </section>
  <section>
    <h2>Experience</h2>
    <dl class="rlist">
      <dt>Freelance web developer</dt><dd>Shopify: LUSO Pakistan, Aisha Rayan, Wristaura. WordPress: Zakra, Simaya. PHP and MySQL apps: Urban Threads, Phone Shop, Hungry Food.</dd>
      <dt>Digital Marketing &amp; Social Media Executive, Victory Landmark (6 months)</dt><dd>Meta Ads campaigns, lead handling, content design and social media management for a real-estate firm.</dd>
    </dl>
  </section>
  <section>
    <h2>Skills</h2>
    <dl class="rlist">
      <dt>Security</dt><dd>Kali Linux, Nmap, Wireshark, Burp Suite, Metasploit, OpenVAS, OWASP ZAP, TCP/IP, VPN, OSPF</dd>
      <dt>Development</dt><dd>HTML, CSS, JavaScript, TypeScript, PHP, SQL, Python, C++, React, Tailwind CSS, MySQL, Supabase, Firebase</dd>
      <dt>Platforms</dt><dd>Shopify, WordPress, Elementor, Docker, Git, GitHub, Netlify, Vercel</dd>
    </dl>
  </section>
  <section>
    <h2>Certifications</h2>
    <p>Cisco Cybersecurity Fundamentals &middot; CEH course, Dawley Institute &middot; Deloitte Cybersecurity Job Simulation &middot; Graphic Design, EVS &middot; Local &amp; International E-Commerce</p>
  </section>
  <section>
    <h2>Languages</h2>
    <p>Urdu (native), Punjabi (native), English (intermediate)</p>
  </section>
</article>
"""
    page("/resume/", f"Resume | {NAME}",
         "Resume of Lal Hussain: BS Cybersecurity student, ADP Computer Science, VAPT lab practice, full-stack and Shopify development experience.",
         body, cr)


FAQ = [
    ("Are you available for internships or jobs?",
     "Yes. I am looking for SOC analyst, VAPT and web development internships or junior roles, on-site in Lahore or remote."),
    ("Is the security work on this site legal?",
     "Yes. Every exercise ran on machines I own or on practice targets built to be attacked. I do not test systems without written permission."),
    ("Can you test my website?",
     "I can run a basic security check on a site you own, after you give written permission. It covers headers, exposed files, outdated plugins and login protection. It is not a full penetration test."),
    ("Do you build Shopify and WordPress sites?",
     "Yes. I have built five live stores and sites on Shopify and WordPress. See the <a href=\\"/web-development/\\">web development page</a>."),
    ("Where is the code for your projects?",
     "Public code is on <a href=\\"https://github.com/huxynsys\\" rel=\\"noopener\\">GitHub</a>. Client store code belongs to the clients."),
    ("How fast do you reply?",
     "Usually within two days. Email is the fastest route."),
    ("Can I get a PDF of your resume?",
     "Open the <a href=\\"/resume/\\">resume page</a> and use the print button to save it as a PDF."),
]


def faq():
    cr = [("FAQ", "/faq/")]
    items = "".join(f"<details class='qa'><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)
    import re
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}}
        for q, a in FAQ]}
    body = head_block("FAQ", "Answers to what people usually ask before getting in touch.", cr) + f"""
<section class="section tight">
  <div class="wrap narrow">
    {items}
    <p class="note">Question not here? <a href="/contact/">Ask me directly</a>.</p>
  </div>
</section>
"""
    page("/faq/", f"FAQ | {NAME}",
         "Frequently asked questions about hiring Lal Hussain for cybersecurity internships, website security checks and Shopify or WordPress projects.",
         body, cr, ld)
