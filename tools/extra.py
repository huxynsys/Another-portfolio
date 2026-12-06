"""Additional pages: experience, skills, certifications, services, labs, resume, FAQ."""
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
