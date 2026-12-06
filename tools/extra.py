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
