"""Build resume.pdf. Run: python3 tools/resume.py (needs reportlab)."""
import sys
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem, HRFlowable
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch

out = sys.argv[1] if len(sys.argv) > 1 else str(Path(__file__).resolve().parent.parent / "resume.pdf")
ink = colors.HexColor("#1a1f2b"); accent = colors.HexColor("#00704a")
base = ParagraphStyle("b", fontName="Helvetica", fontSize=9.6, leading=12.6, textColor=ink)
name = ParagraphStyle("n", parent=base, fontName="Helvetica-Bold", fontSize=20, leading=24)
contact = ParagraphStyle("c", parent=base, fontSize=8.8, leading=12)
headline = ParagraphStyle("h", parent=base, fontName="Helvetica-Bold", fontSize=10.5, leading=14, textColor=accent, spaceBefore=4)
sec = ParagraphStyle("s", parent=base, fontName="Helvetica-Bold", fontSize=10, leading=13, textColor=accent, spaceBefore=9, spaceAfter=2)
org = ParagraphStyle("o", parent=base, spaceBefore=5)
role = ParagraphStyle("r", parent=base, spaceBefore=2)

def bullets(items):
    return ListFlowable([ListItem(Paragraph(t, base), leftIndent=12, value="•") for t in items],
                        bulletType="bullet", start="•", leftIndent=12, bulletFontSize=8, spaceBefore=1)

def section(t):
    return [Paragraph(t, sec), HRFlowable(width="100%", thickness=0.6, color=accent, spaceBefore=0, spaceAfter=3)]

li = "https://www.linkedin.com/in/nicholas-kimber-12b73a276"
site = "https://nicholas-bi.github.io/portfolio-site/"
story = [
  Paragraph("NICHOLAS KIMBER", name),
  Paragraph('Greater Cleveland, OH · <a href="mailto:NicholasScottKimber@gmail.com" color="#00704a">NicholasScottKimber@gmail.com</a>'
            f'<br/><a href="{li}" color="#00704a">linkedin.com/in/nicholas-kimber-12b73a276</a>'
            f' · <a href="{site}" color="#00704a">nicholas-bi.github.io/portfolio-site</a>', contact),
  Paragraph("Systems Analyst · Power BI Developer · ERP and CRM Data Integration", headline),
  Spacer(1, 3),
  Paragraph("PL-300-certified systems analyst and Power BI developer with 3+ years of BI development and 15 years in "
            "manufacturing operations. Builds trusted reporting, data models and ERP/CRM integrations that automate "
            "business processes, and knows the people who use them from having been one.", base),
]
story += section("TECHNICAL SKILLS")
story.append(bullets([
  "<b>Business intelligence:</b> Power BI, DAX, Power Query, semantic and dimensional modeling, row-level security, gateways, scheduled refresh",
  "<b>Data and automation:</b> SQL, Python, DuckDB, Parquet, ETL/ELT, REST APIs, Git/GitHub",
  "<b>Enterprise systems:</b> Epicor Kinetic, Application Studio, BAQ/OData, HubSpot CRM (Super Admin), SAP, QAD",
  "<b>Process improvement:</b> Lean Practitioner, Six Sigma Green Belt, kaizen events, cross-department projects",
]))
story += section("PROFESSIONAL EXPERIENCE")
story += [Paragraph("<b>Kaufman Container</b> · Cleveland, OH", org),
          Paragraph("<i>Systems Analyst</i> · Jul 2025 to present", role),
          bullets([
  "Built and maintain an automated data platform integrating Epicor and HubSpot through Python, SQL, DuckDB and Parquet; validated datasets feed Power BI and recurring business reporting.",
  "Replaced a faulty third-party ERP/CRM integration, fixing data-mapping and sync issues and eliminating about $10K in annual vendor costs.",
  "Rebuilt third-party reporting in Power BI with shared semantic models, scheduled refresh and row-level security, supporting retirement of a service costing about $35K a year.",
  "Automated monthly commissionable gross-profit reporting for outside sales compensation, with reconciliation and business-rule controls for accuracy and auditability.",
  "Developed data-quality checks and historical ERP snapshots to investigate discrepancies and recover lost customer-address data; automated more Finance and Operations reporting.",
  "Serve as HubSpot Super Admin; support Epicor Kinetic customization conversion in Application Studio with controlled, verified processes for ERP data changes.",
          ]),
          Paragraph("<i>Senior Production Coordinator</i> · Jun 2023 to Jul 2025", role),
          bullets([
  "Took on small and medium production-related projects, some alone and some leading a group, working with sales, warehouse, art and other departments.",
  "Developed Power BI reports used by internal teams to analyze production performance and support operational decisions.",
          ]),
          Paragraph("<b>Luxium Solutions</b> (formerly Saint-Gobain) · Hiram, OH", org),
          Paragraph("<i>Production Coordinator</i> · Mar 2022 to Apr 2023", role),
          bullets(["Reduced late backlog 26% year over year through process improvements with the production team and clearer prioritization of late work."]),
          Paragraph("<b>Swagelok Company</b> · Solon, OH", org),
          Paragraph("<i>Team Coordinator / Primary Operator</i> · Jun 2011 to Sep 2021", role),
          bullets(["Progressed from CNC operator to coordinating a 20-person operations team, including training and resolving complex production problems."]),
]
story += section("CERTIFICATIONS")
story.append(bullets(["Microsoft Certified: Power BI Data Analyst Associate (PL-300), 2025",
                      "Lean Practitioner, 2023 · Six Sigma Green Belt, 2022"]))
story += section("INDEPENDENT PROJECT")
story.append(bullets(["Designed and built a complete turn-based RPG in Godot as a solo developer, using AI-assisted development; playable from new game to credits."]))

doc = SimpleDocTemplate(out, pagesize=letter, leftMargin=0.6*inch, rightMargin=0.6*inch, topMargin=0.5*inch, bottomMargin=0.5*inch,
                        title="Nicholas Kimber, Resume", author="Nicholas Kimber", subject="Resume", creator="", producer="")
doc.build(story)
