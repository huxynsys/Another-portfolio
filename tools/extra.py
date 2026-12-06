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
