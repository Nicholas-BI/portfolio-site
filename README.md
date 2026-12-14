# Portfolio site

Personal portfolio for Nicholas Kimber: systems analyst and Power BI developer.

Plain HTML and CSS with no build step. Open `index.html` in a browser to see it.

## Layout

```
index.html                 home: headline, projects, about, skills, certifications, experience, contact
projects/*.html            one page per project
css/site.css               all styles (light and dark mode)
.nojekyll                  tells GitHub Pages to serve the files as they are
```

## Before you publish

Search for every placeholder and replace or remove it:

```bash
grep -rn "TODO" --include=*.html .
```

Each placeholder shows on the page as a yellow `TODO` label so none slip through.

- Contact: email, LinkedIn link, and a resume PDF (save it as `resume.pdf` and link it).
- Screenshots for each code project (pipeline, HubSpot audit, Epicor toolkit, Power BI). For Power BI, refresh it in Power BI Desktop first and check the numbers against `docs/expected-values.md` in that repo.
- Make each project repository public, or remove its link: `erp-crm-reconciliation-pipeline`, `hubspot-crm-data-quality-audit`, `epicor-kinetic-reporting-toolkit`, `ridgeline-sales-powerbi`.
- Integration case study: a few sentences in general terms, and check the five steps.
- Backlog case study: what caused late orders and the changes you made.

Keep employer data out: no screenshots of company systems, no customer, vendor or product names, and no figures beyond what's already on the resume.

## Publish on GitHub Pages

1. Make this repository public (Settings > General > Danger Zone > Change visibility). GitHub Pages on a free account needs a public repository.
2. Settings > Pages > Build and deployment: Source "Deploy from a branch", branch `main`, folder `/ (root)`. Save.
3. The site appears at `https://<your-username>.github.io/<repository-name>/` within a minute or two.

To use a shorter address, name the repository `<your-username>.github.io`.
