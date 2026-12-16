"""Build the portfolio site's HTML from one set of templates.

Run from the repository root:  python3 tools/build.py

It writes index.html, projects/*.html, 404.html and sitemap.xml. The written
HTML is committed, so GitHub Pages serves plain files with no build step.
Each project's long-form text lives in content/projects/<slug>.html.
"""
import hashlib
from datetime import date
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE_URL = "https://nicholas-bi.github.io/portfolio-site/"
# Changes whenever the stylesheet changes, so browsers never use a stale cached copy.
CSS_VERSION = hashlib.sha256((ROOT / "css" / "site.css").read_bytes()).hexdigest()[:8]
NAME = "Nicholas Kimber"
ROLE = "Systems Analyst · Power BI Developer"
EMAIL = "nicholasscottkimber@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/nicholas-kimber-12b73a276"
GITHUB = "https://github.com/Nicholas-BI"

# ---------------------------------------------------------------- projects --
# Order here is the order on the home page and in the next/previous links.
PROJECTS = [
    dict(
        slug="erp-crm-pipeline",
        kind="code",
        title="ERP and CRM reconciliation pipeline",
        card="Loads ERP and CRM extracts, matches customers and deals across both, flags every mismatch and publishes sales, reconciliation and commission tables.",
        tags=["Python", "SQL", "DuckDB", "Parquet"],
        desc="A working pipeline that reconciles ERP and CRM data and publishes sales, reconciliation and commission tables, with tested data-quality rules.",
        lede="A small, working pipeline that pulls sales data out of an ERP and a CRM, finds where the two disagree, and builds reporting that sales and finance can trust.",
        tools="Python, SQL, DuckDB, Parquet, pytest",
        role="Sole designer and developer",
        status="Code and sample data complete",
        repo="erp-crm-reconciliation-pipeline",
        glance=[("16", "data-quality rules"), ("34", "automated tests"), ("10 of 10", "planted defect types caught exactly"), ("~1 s", "for a full run")],
        shots=[("pipeline-dq-report", "Data-quality report produced by the pipeline", "The data-quality report the pipeline writes after each run.")],
        run="python -m pip install -r requirements.txt\nmake all   # generate data, run the pipeline, run the 34 tests",
    ),
    dict(
        slug="powerbi-report",
        kind="code",
        title="Power BI sales and commission report",
        card="A star-schema model with 52 documented DAX measures, two row-level security roles and four report pages, saved as PBIP so every part can be reviewed in Git.",
        tags=["Power BI", "DAX", "RLS", "PBIP"],
        desc="A complete Power BI project in PBIP format: star-schema semantic model, 52 documented DAX measures, row-level security and a four-page report.",
        lede="A complete Power BI project for a made-up industrial distributor, saved in Power BI's text-based PBIP format so every part of it can be reviewed in Git: a star-schema model, 52 documented DAX measures, row-level security and a four-page report.",
        tools="Power BI, DAX, Power Query, TMDL, PBIR, Python, DuckDB",
        role="Sole designer and developer",
        status="Model and report complete",
        repo="ridgeline-sales-powerbi",
        glance=[("52", "documented DAX measures"), ("2", "row-level security roles"), ("4", "report pages"), ("2", "fact tables, 4 shared dimensions")],
        shots=[
            ("powerbi-overview", "Executive overview page of the Power BI report", "Executive overview"),
            ("powerbi-trends", "Trends and margin page of the Power BI report", "Trends and margin"),
            ("powerbi-customers", "Customers page of the Power BI report", "Customers"),
            ("powerbi-commission", "Rep commission page of the Power BI report", "Rep commission"),
        ],
        run="git clone https://github.com/Nicholas-BI/ridgeline-sales-powerbi\ncd ridgeline-sales-powerbi\n.\\scripts\\Set-DataFolder.ps1   # point the model at data\\ (Desktop closed)\n# then open RidgelineSales.pbip in Power BI Desktop and press Refresh",
    ),
    dict(
        slug="hubspot-audit",
        kind="code",
        title="HubSpot CRM data quality audit",
        card="A read-only tool that runs 23 checks on a HubSpot portal, from duplicates to stale deals and departed owners, and writes a scored report with a fix for every problem.",
        tags=["HubSpot", "Python", "REST APIs"],
        desc="A read-only audit tool that runs 23 data-quality checks on a HubSpot portal and writes a scored report with a fix for every problem.",
        lede="A read-only audit tool that pulls contacts, companies, deals, owners and pipelines from HubSpot, runs 23 data-quality checks, and writes a scored report with a fix for every problem it finds.",
        tools="Python (standard library), HubSpot v3 API, pytest",
        role="Sole designer and developer",
        status="Code and sample data complete",
        repo="hubspot-crm-data-quality-audit",
        glance=[("23", "data-quality checks"), ("115 of 115", "planted problems found"), ("46", "automated tests"), ("0", "runtime dependencies")],
        shots=[("hubspot-audit-report", "Scored HubSpot data-quality audit report", "The scored audit report, with a fix for every finding.")],
        run="python -m hubspot_audit        # audit the mock portal, write output/\npython -m pytest               # 46 tests\n\n# a real portal, with a read-only private app token\nexport HUBSPOT_ACCESS_TOKEN=...\npython -m hubspot_audit --live --portal-id 1234567 --out live-output",
    ),
    dict(
        slug="epicor-toolkit",
        kind="code",
        title="Epicor Kinetic reporting toolkit",
        card="Pulls manufacturing data from a Kinetic-style REST API into DuckDB and builds five plant reports: on-time delivery, job cost, WIP aging, inventory turns and labor efficiency.",
        tags=["Epicor Kinetic", "OData", "Python", "DuckDB"],
        desc="A Python toolkit that pulls manufacturing data from an Epicor Kinetic-style REST API into DuckDB and builds five plant reports.",
        lede="A working Python toolkit that pulls manufacturing data out of an Epicor Kinetic-style REST API, lands it in DuckDB, and builds the five reports a plant manager asks for first, ending in a one-page report that says where to look.",
        tools="Python, requests, DuckDB, SQL, OData, pytest",
        role="Sole designer and developer",
        status="Code and sample data complete",
        repo="epicor-kinetic-reporting-toolkit",
        glance=[("14", "API sources extracted"), ("5", "plant reports"), ("5", "guard checks before publish"), ("40", "automated tests")],
        shots=[("epicor-plant-report", "Plant report built from the Epicor toolkit warehouse", "The self-contained plant report the demo writes.")],
        run="pip install -r requirements.txt\nmake all                         # tests, then the demo\npython -m epicor_toolkit demo    # mock API, extract, warehouse, reports",
    ),
    dict(
        slug="integration-rebuild",
        kind="case",
        title="Replacing a faulty ERP/CRM integration",
        card="Found that a generic third-party connector had never matched sales coordinators correctly, then replaced it with a purpose-built data platform.",
        metric=("~$10K", "a year in vendor costs removed"),
        tags=["Epicor", "HubSpot", "Python", "SQL"],
        desc="Case study: diagnosing a generic third-party ERP to CRM integration and replacing it with a purpose-built data platform.",
        lede="A third-party connector between the ERP and the CRM had been mismatching records from the start. It was replaced with a purpose-built data platform, removing about $10K a year in vendor costs.",
        tools="Epicor Kinetic, HubSpot, Python, SQL, DuckDB, Parquet, Power BI",
        role="Systems analyst: diagnosis, design, build and support",
        status="In production at current employer",
        glance=[("~$10K", "a year in vendor costs removed"), ("1", "validated platform feeding Power BI")],
    ),
    dict(
        slug="backlog-reduction",
        kind="case",
        title="Cutting late backlog by 26%",
        card="Process improvements with the production team, plus clearer prioritization of late work, cut late backlog in one year.",
        metric=("26%", "less late backlog, year over year"),
        tags=["Kaizen", "Lean", "Six Sigma"],
        desc="Case study: reducing late backlog 26% year over year in manufacturing through process improvements and clearer prioritization.",
        lede="Late backlog fell 26% year over year in a manufacturing operation, through process improvements with the production team and clearer prioritization of late work.",
        tools="Kaizen, Lean, Six Sigma",
        role="Production coordinator",
        status="Completed, Luxium Solutions, 2022 to 2023",
        glance=[("26%", "less late backlog, year over year")],
    ),
]

# ------------------------------------------------------------------ pieces --
def head(title, desc, prefix, path, og_type="website"):
    url = SITE_URL + path
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="author" content="{NAME}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}img/social-card.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#00704a">
<link rel="icon" href="{prefix}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600&display=swap">
<link rel="stylesheet" href="{prefix}css/site.css?v={CSS_VERSION}">
"""


def header(prefix, home=False):
    base = "" if home else f"{prefix}index.html"
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap">
    <a class="brand" href="{prefix}index.html"><span class="mark" aria-hidden="true">NK</span><span class="name">{NAME}</span></a>
    <nav aria-label="Main">
      <ul>
        <li><a href="{base}#projects">Projects</a></li>
        <li><a href="{base}#about">About</a></li>
        <li><a href="{base}#experience">Experience</a></li>
        <li><a href="{base}#contact">Contact</a></li>
        <li><a class="nav-cta" href="{prefix}resume.pdf">Resume</a></li>
      </ul>
    </nav>
  </div>
</header>
"""


ICON_MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18v14H3z" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="m3 6 9 7 9-7" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'
ICON_IN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.06c.53-1 1.83-2.06 3.77-2.06 4.03 0 4.77 2.65 4.77 6.1V21h-4v-5.1c0-1.22-.02-2.78-1.7-2.78-1.7 0-1.96 1.33-1.96 2.7V21h-4z"/></svg>'
ICON_GH = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.6-3.37-1.34-3.37-1.34-.46-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.6.07-.6 1 .07 1.53 1.03 1.53 1.03.9 1.52 2.34 1.08 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.56-1.11-4.56-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.6 9.6 0 0 1 5 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.68-4.57 4.93.36.31.68.92.68 1.85v2.74c0 .27.18.58.69.48A10 10 0 0 0 12 2Z"/></svg>'
ICON_DOC = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 2h9l5 5v15H6z" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M14 2v6h6M9 13h8M9 17h8" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'


def footer(prefix):
    year = date.today().year
    return f"""<footer>
  <div class="wrap">
    <div>
      <strong>{NAME}</strong>
      <span>{ROLE} · Greater Cleveland, OH</span>
    </div>
    <ul class="foot-links">
      <li><a href="mailto:{EMAIL}">Email</a></li>
      <li><a href="{LINKEDIN}">LinkedIn</a></li>
      <li><a href="{GITHUB}">GitHub</a></li>
      <li><a href="{prefix}resume.pdf">Resume</a></li>
    </ul>
    <p class="fine">All project data on this site is fictional or described in general terms. © {year} {NAME}.</p>
  </div>
</footer>

</body>
</html>
"""


def tags(items, cls="tags"):
    return f'<ul class="{cls}" aria-label="Tools">' + "".join(f"<li>{escape(t)}</li>" for t in items) + "</ul>"


def picture(stem, alt, prefix, card=False, eager=False):
    suffix = "-card" if card else ""
    w, h = (960, 600) if card else (1600, 1000)
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img src="{prefix}img/web/{stem}{suffix}.webp" alt="{escape(alt)}" '
            f'width="{w}" height="{h}" decoding="async" {load}>')


# -------------------------------------------------------------------- home --
def project_card(p):
    href = f"projects/{p['slug']}.html"
    if p["kind"] == "code":
        stem, alt, _ = p["shots"][0]
        visual = f'<div class="thumb">{picture(stem, alt, "", card=True)}</div>'
        label = "Code and sample data" if p["slug"] != "powerbi-report" else "Model and report"
    else:
        n, l = p["metric"]
        visual = f'<div class="thumb metric"><span class="n">{n}</span><span class="l">{l}</span></div>'
        label = "Case study from work"
    return f"""      <article class="card">
        {visual}
        <div class="card-body">
          <p class="status">{label}</p>
          <h3><a href="{href}">{escape(p['title'])}</a></h3>
          <p>{escape(p['card'])}</p>
          {tags(p['tags'])}
        </div>
      </article>
"""


def build_index():
    code = [p for p in PROJECTS if p["kind"] == "code"]
    cases = [p for p in PROJECTS if p["kind"] == "case"]
    desc = "Systems analyst and Power BI developer. ERP and CRM data integration, data quality and reporting people trust, built on 15 years in manufacturing."
    person = f"""<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Person","name":"{NAME}","jobTitle":"Systems Analyst","url":"{SITE_URL}","email":"mailto:{EMAIL}","address":{{"@type":"PostalAddress","addressRegion":"OH","addressCountry":"US"}},"sameAs":["{LINKEDIN}","{GITHUB}"],"knowsAbout":["Power BI","DAX","SQL","Python","Epicor Kinetic","HubSpot","Data quality","ERP and CRM integration"]}}
</script>
"""
    html = head(f"{NAME} · Systems analyst and Power BI developer", desc, "", "") + person + "</head>\n<body>\n\n" + header("", home=True)
    html += f"""
<main id="main">
<section class="hero">
  <div class="wrap">
    <div class="hero-text">
      <p class="eyebrow"><span class="dot" aria-hidden="true"></span>Open to hybrid and remote roles</p>
      <h1>Turning messy ERP and CRM data into reporting people trust.</h1>
      <p class="lede">Systems analyst and Power BI developer in Greater Cleveland, building data platforms, integrations and reports for manufacturing and distribution. Fifteen years in manufacturing came first, from the shop floor to production coordination, so the people who use these reports are familiar faces.</p>
      <div class="cta">
        <a class="btn primary" href="#projects">See the projects</a>
        <a class="btn ghost" href="resume.pdf">{ICON_DOC}Resume (PDF)</a>
      </div>
      <ul class="social" aria-label="Elsewhere">
        <li><a href="{LINKEDIN}">{ICON_IN}<span>LinkedIn</span></a></li>
        <li><a href="{GITHUB}">{ICON_GH}<span>GitHub</span></a></li>
        <li><a href="mailto:{EMAIL}">{ICON_MAIL}<span>Email</span></a></li>
      </ul>
    </div>

    <svg class="flow" viewBox="0 0 560 380" role="img" aria-labelledby="flowTitle">
      <title id="flowTitle">ERP and CRM data flow into a pipeline that cleans, matches and checks it, then into trusted reports</title>
      <defs>
        <marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
          <path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/>
        </marker>
      </defs>
      <rect class="box" x="10" y="50" width="160" height="84" rx="10"/>
      <text class="t" x="28" y="86">ERP</text>
      <text class="ts" x="28" y="110">orders, invoices, parts</text>
      <rect class="box" x="10" y="246" width="160" height="84" rx="10"/>
      <text class="t" x="28" y="282">CRM</text>
      <text class="ts" x="28" y="306">companies, deals</text>
      <path class="arr" d="M170,92 C190,92 190,130 204,130" marker-end="url(#ah)"/>
      <path class="arr" d="M170,288 C190,288 190,250 204,250" marker-end="url(#ah)"/>
      <rect class="core" x="210" y="60" width="150" height="260" rx="12"/>
      <text class="tw" x="228" y="98">Pipeline</text>
      <text class="tws" x="228" y="136">1  stage as text</text>
      <text class="tws" x="228" y="162">2  clean and type</text>
      <text class="tws" x="228" y="188">3  match records</text>
      <text class="tws" x="228" y="214">4  build marts</text>
      <text class="tws" x="228" y="240">5  run checks</text>
      <text class="tws" x="228" y="296">stops if totals</text>
      <text class="tws" x="228" y="312">don't tie out</text>
      <path class="arr" d="M360,190 L394,190" marker-end="url(#ah)"/>
      <rect class="box" x="400" y="40" width="150" height="300" rx="10"/>
      <text class="t" x="418" y="76">Reports</text>
      <text class="ts" x="418" y="98">sales, commission</text>
      <circle class="flag" cx="424" cy="132" r="5"/>
      <text class="ts" x="436" y="137">cleanup list</text>
      <rect class="bar bar2" x="420" y="250" width="18" height="60" rx="2"/>
      <rect class="bar" x="444" y="220" width="18" height="90" rx="2"/>
      <rect class="bar bar2" x="468" y="235" width="18" height="75" rx="2"/>
      <rect class="bar" x="492" y="190" width="18" height="120" rx="2"/>
      <rect class="bar" x="516" y="170" width="18" height="140" rx="2"/>
    </svg>
  </div>
</section>

<section class="band" aria-label="Highlights">
  <div class="wrap">
    <ul class="stats">
      <li><span class="n">15 yrs</span><span class="l">in manufacturing operations before moving into systems</span></li>
      <li><span class="n">~$10K</span><span class="l">a year in vendor costs removed by rebuilding an ERP/CRM integration</span></li>
      <li><span class="n">~$35K</span><span class="l">a year in reporting services retired after a Power BI rebuild</span></li>
      <li><span class="n">26%</span><span class="l">less late backlog, year over year, as a production coordinator</span></li>
    </ul>
  </div>
</section>

<section class="block" id="projects" aria-labelledby="projects-h">
  <div class="wrap">
    <div class="section-head">
      <p class="kicker">Portfolio</p>
      <h2 id="projects-h">Projects with code you can run</h2>
      <p class="intro">Each one is rebuilt on made-up data, with tests that prove it finds what it should. No employer or customer data appears here.</p>
    </div>
    <div class="grid">
{''.join(project_card(p) for p in code)}    </div>

    <div class="section-head sub">
      <h2>Case studies from work</h2>
      <p class="intro">Real results, described in general terms with no company data.</p>
    </div>
    <div class="grid two">
{''.join(project_card(p) for p in cases)}    </div>
  </div>
</section>

<section class="block alt" id="about" aria-labelledby="about-h">
  <div class="wrap about">
    <div>
      <p class="kicker">About</p>
      <h2 id="about-h">From the shop floor to the data behind it</h2>
      <p>Started as a CNC operator, grew into coordinating a 20-person operations team, then worked as a production coordinator on process improvement and cross-department projects before building the reports those teams needed. Now a systems analyst who owns the data platform connecting the company's ERP and CRM, builds and maintains its Power BI reporting, and serves as HubSpot Super Admin.</p>
      <p>Outside work: designed and built a complete turn-based RPG in Godot as a solo developer, playable from new game to credits.</p>
    </div>
    <ol class="principles" aria-label="How the work gets done">
      <li><strong>Find where systems disagree.</strong> Reconcile the ERP and the CRM record by record, so nobody has to wonder which number is right.</li>
      <li><strong>Fix problems at the source.</strong> A cleanup list with an owner for every row beats a report that quietly patches bad data.</li>
      <li><strong>Stop bad numbers early.</strong> Checks that halt a publish when totals don't tie out, before anyone sees a wrong figure.</li>
    </ol>
  </div>
</section>

<section class="block" id="skills" aria-labelledby="skills-h">
  <div class="wrap">
    <p class="kicker">Toolkit</p>
    <h2 id="skills-h">Skills and certifications</h2>
    <div class="skills">
      <div>
        <h3>Business intelligence</h3>
        {tags(["Power BI", "DAX", "Power Query", "Semantic and dimensional modeling", "Row-level security", "Gateways and scheduled refresh"])}
      </div>
      <div>
        <h3>Data and automation</h3>
        {tags(["SQL", "Python", "DuckDB", "Parquet", "ETL / ELT", "REST APIs", "Git and GitHub"])}
      </div>
      <div>
        <h3>Enterprise systems</h3>
        {tags(["Epicor Kinetic", "Application Studio", "BAQ / OData", "HubSpot CRM (Super Admin)", "SAP", "QAD"])}
      </div>
      <div>
        <h3>Process improvement</h3>
        {tags(["Lean", "Six Sigma", "Kaizen", "Cross-department projects"])}
      </div>
    </div>
    <div class="certs" id="certifications">
      <div class="cert"><strong>Microsoft Certified: Power BI Data Analyst Associate</strong><span>PL-300 · 2025</span></div>
      <div class="cert"><strong>Six Sigma Green Belt</strong><span>2022</span></div>
      <div class="cert"><strong>Lean Practitioner</strong><span>2023</span></div>
    </div>
  </div>
</section>

<section class="block alt" id="experience" aria-labelledby="exp-h">
  <div class="wrap">
    <p class="kicker">Career</p>
    <h2 id="exp-h">Experience</h2>
    <ol class="timeline">
      <li><div class="when">Jul 2025 to now</div><div class="what"><strong>Systems Analyst</strong><span>Kaufman Container, Cleveland, OH. Data platform, ERP/CRM integration, Power BI reporting, HubSpot administration.</span></div></li>
      <li><div class="when">Jun 2023 to Jul 2025</div><div class="what"><strong>Senior Production Coordinator</strong><span>Kaufman Container. Small and medium production projects, some alone and some leading a group, with sales, warehouse, art and other departments, plus the first Power BI reports for operations.</span></div></li>
      <li><div class="when">Mar 2022 to Apr 2023</div><div class="what"><strong>Production Coordinator</strong><span>Luxium Solutions (formerly Saint-Gobain), Hiram, OH. Late backlog down 26% year over year.</span></div></li>
      <li><div class="when">Jun 2011 to Sep 2021</div><div class="what"><strong>Team Coordinator and Primary Operator</strong><span>Swagelok Company, Solon, OH. From CNC operator to coordinating a 20-person team.</span></div></li>
    </ol>
  </div>
</section>

<section class="contact-band" id="contact" aria-labelledby="contact-h">
  <div class="wrap">
    <div>
      <h2 id="contact-h">Let's talk</h2>
      <p>Open to hybrid or remote roles in systems analysis, business intelligence and ERP/CRM data.</p>
    </div>
    <div class="contact">
      <a class="btn light" href="mailto:{EMAIL}">{ICON_MAIL}{EMAIL}</a>
      <a class="btn outline-light" href="{LINKEDIN}">{ICON_IN}LinkedIn</a>
      <a class="btn outline-light" href="resume.pdf">{ICON_DOC}Resume (PDF)</a>
    </div>
  </div>
</section>
</main>

"""
    html += footer("")
    (ROOT / "index.html").write_text(html)


# ---------------------------------------------------------------- projects --
def build_project(i, p):
    prefix = "../"
    body = (ROOT / "content" / "projects" / f"{p['slug']}.html").read_text().rstrip()
    html = head(f"{p['title']} · {NAME}", p["desc"], prefix, f"projects/{p['slug']}.html", "article")
    html += "</head>\n<body>\n\n" + header(prefix)

    actions = ""
    if p.get("repo"):
        actions = f"""
    <div class="cta">
      <a class="btn primary" href="{GITHUB}/{p['repo']}">{ICON_GH}View the code on GitHub</a>
    </div>"""

    glance = "".join(f'<li><span class="n">{escape(n)}</span><span class="l">{escape(l)}</span></li>' for n, l in p["glance"])

    shots = ""
    if p.get("shots"):
        figs = []
        for j, (stem, alt, cap) in enumerate(p["shots"]):
            figs.append(f"""      <figure class="shot">
        <a href="{prefix}img/{stem}.png" aria-label="Open full-size image: {escape(cap)}">{picture(stem, alt, prefix, eager=(j == 0))}</a>
        <figcaption>{escape(cap)}</figcaption>
      </figure>""")
        cls = "shots grid-shots" if len(figs) > 1 else "shots"
        shots = f'    <div class="{cls}">\n' + "\n".join(figs) + "\n    </div>\n"

    code = ""
    if p.get("repo"):
        code = f"""
    <h2>Code</h2>
    <p>Repository: <a href="{GITHUB}/{p['repo']}">{p['repo']} on GitHub</a></p>
    <pre><code>{escape(p['run'], quote=False)}</code></pre>"""

    prev_p = PROJECTS[i - 1] if i > 0 else None
    next_p = PROJECTS[i + 1] if i + 1 < len(PROJECTS) else None
    pager = '<nav class="pager" aria-label="More projects">'
    pager += (f'<a class="prev" href="{prev_p["slug"]}.html"><span>Previous</span>{escape(prev_p["title"])}</a>' if prev_p else "<span></span>")
    pager += (f'<a class="next" href="{next_p["slug"]}.html"><span>Next</span>{escape(next_p["title"])}</a>' if next_p else '<a class="next" href="../index.html#projects"><span>Back to</span>All projects</a>')
    pager += "</nav>"

    html += f"""
<main id="main">
<section class="phead">
  <div class="wrap">
    <a class="crumb" href="../index.html#projects">&larr; All projects</a>
    <p class="kicker">{'Case study from work' if p['kind'] == 'case' else 'Project'}</p>
    <h1>{escape(p['title'])}</h1>
    <p class="intro">{escape(p['lede'])}</p>
    <dl class="facts">
      <div><dt>Tools</dt><dd>{escape(p['tools'])}</dd></div>
      <div><dt>Role</dt><dd>{escape(p['role'])}</dd></div>
      <div><dt>Status</dt><dd>{escape(p['status'])}</dd></div>
    </dl>{actions}
  </div>
</section>

<section class="glance" aria-label="At a glance">
  <div class="wrap"><ul>{glance}</ul></div>
</section>

<article class="case">
  <div class="wrap">
{shots}{body}
{code}
    {pager}
  </div>
</article>
</main>

"""
    html += footer(prefix)
    (ROOT / "projects" / f"{p['slug']}.html").write_text(html)


def build_404():
    html = head(f"Page not found · {NAME}", "This page doesn't exist.", "/portfolio-site/", "404.html")
    html += '<meta name="robots" content="noindex">\n</head>\n<body>\n\n' + header("/portfolio-site/")
    html += """
<main id="main">
<section class="hero notfound">
  <div class="wrap">
    <div>
      <p class="kicker">404</p>
      <h1>This page doesn't tie out.</h1>
      <p class="lede">The link may be old or mistyped. Everything on the site is one click from the home page.</p>
      <div class="cta"><a class="btn primary" href="/portfolio-site/">Go to the home page</a><a class="btn ghost" href="/portfolio-site/#projects">See the projects</a></div>
    </div>
  </div>
</section>
</main>

"""
    html += footer("/portfolio-site/")
    (ROOT / "404.html").write_text(html)


def build_sitemap():
    urls = [SITE_URL] + [f"{SITE_URL}projects/{p['slug']}.html" for p in PROJECTS] + [f"{SITE_URL}resume.pdf"]
    today = date.today().isoformat()
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    xml += "".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls)
    xml += "</urlset>\n"
    (ROOT / "sitemap.xml").write_text(xml)


if __name__ == "__main__":
    build_index()
    for i, p in enumerate(PROJECTS):
        build_project(i, p)
    build_404()
    build_sitemap()
    print("built index, %d project pages, 404 and sitemap" % len(PROJECTS))
