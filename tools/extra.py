"""Additional pages: experience, skills, certifications, services."""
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
    body = head_block("Experience", "Paid work so far: client websites and a marketing role in real estate. Security work is listed under projects.", cr) + """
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
        <p><a class="link-arrow" href="/security/">See security skills</a></p>
      </li>
    </ol>
    <p><a class="btn btn-primary" href="/contact/">Get in touch</a></p>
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
    <p><a href="/projects/bruteforceguard/">BruteForceGuard</a> uses Python, FastAPI, PostgreSQL, React and Docker. <a href="/projects/city-issues/">City Issues</a> uses React, TypeScript and Supabase. The <a href="/security/">security page</a> covers the tools.</p>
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
    ("Advanced Web Development", "Not specified", "Completed", "web"),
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

