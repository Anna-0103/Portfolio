# Anna Geckeler — AI Portfolio

A Streamlit portfolio with 15 cases from AI in Accounting and Business. An introductory landing section leads directly into the complete project collection. Content is stored separately from the page code so adding projects does not require changing the application.

## Run locally

Use Python 3.12 or 3.13. Open a terminal in **this `portfolio_site` folder**, then run:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

If your installed Python version is 3.12, substitute `-3.12` in the first command. Open the localhost URL printed by Streamlit.

## Publish with GitHub and Streamlit

1. Create a GitHub repository, for example `ai-business-portfolio`.
2. Upload the **contents of `portfolio_site`**, with `app.py` at the repository root. Include the hidden `.streamlit` folder and `.gitignore`. Keep the original assignment folders outside this repository.
3. Sign into [Streamlit Community Cloud](https://share.streamlit.io/) using GitHub.
4. Create an app, choose the repository and branch, and set the entrypoint to `app.py`.
5. In advanced settings, choose Python 3.12 or 3.13. Deploy and copy the resulting `https://…streamlit.app/` URL for the assignment submission.

Future commits to the deployed branch update the website. The portfolio itself needs no API keys: it displays saved results and links to separately hosted apps.

Git command alternative (after creating an empty remote repository):

```powershell
git add .
git commit -m "Build AI course portfolio"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/ai-business-portfolio.git
git push -u origin main
```

The local folder may already have been initialized as a Git repository; otherwise run `git init` first. Do not copy a virtual environment into GitHub.

## Add a project later

1. Copy `templates/new-project` into `projects`, and rename it, for example `projects/my-next-case`.
2. Edit `project.json`. Set `id` to exactly the folder name and give `order` a new number, such as 16.
3. Write the title, summary, category, tools, status and case sections. Add HTTPS live/source links if available. Use one of the four categories below for a consistent collection; a new category will also be discovered automatically. Status appears on detail pages only when it adds information, such as a prototype or repository-only submission.
4. Put reports or images inside that project's `assets` folder. Add each selected output to `artifacts`, using a relative path such as `assets/report.pdf`.
5. Optional: add a first-page PNG preview and specify its path as `preview`. PDFs remain downloadable without a PNG. HTML reports display in a scrolling embedded frame. CSV outputs display up to 100 rows. Excel workbooks are downloads.
6. Run the validation below, preview locally, and commit/push the folder. The app discovers it automatically.

There is deliberately no in-app upload form: GitHub is the permanent content store. Files written into a hosted Streamlit session are not an editing workflow for the repository.

## Edit existing content

Change `projects/<case>/project.json`. Each case's sections contain plain text or Markdown. The landing introduction is in `app.py`.

### Change the colours

Edit **only `.streamlit/config.toml`**. The four colour values there control both Streamlit's widgets and the custom landing section, cards and tags. `theme.py` derives the custom styles from that same configuration; there is no second palette to update.

| Setting | Trial colour | Role |
| --- | --- | --- |
| `textColor` | `#492252` | Vibrant aubergine text and landing-section background |
| `backgroundColor` | `#F7F3ED` | Warm ivory page and landing-section text |
| `secondaryBackgroundColor` | `#FFFCF7` | Light supporting surfaces |
| `primaryColor` | `#A94E2F` | Burnt orange accents and selected controls |

The orange is a darker version of the proposed accent to keep small text and selected controls legible. Use six-digit hex values. After editing, stop and restart Streamlit, then refresh the page so both native widgets and custom styling reload together. Saved reports keep their original designs.

### Project categories

The visible category buttons are Business applications & analytics, Workflows & automation, Research, and Model development. Invoices and Acquisition Valuation are in Workflows & automation. Pokémon uses `Introductory project`: it is included under All projects and search, with a small badge, without creating an extra thematic filter.

The homepage has no sidebar, KPI strip or featured-project section. Every project appears once in the main collection. The old `featured` field in existing content is ignored.

Project links can be shared directly using `?project=student-budget` (substitute another project id). Search and category filters are on the homepage.

## Content and evidence

- Summaries were drafted from supplied hand-ins and should be reviewed by Anna for emphasis and personal voice.
- Links were extracted from PDF annotations. Their availability and current app functionality have not been independently verified.
- Build an LLM has only a repository-link hand-in; architecture, training and results are intentionally not invented.
- Student Budget is presented as a completed application, as confirmed by its author. Its feature summary was checked against the public repository documentation. The original proposal hand-in remains available as background; no end-to-end testing or live Gemini evaluation was performed as part of this portfolio review.
- The Workflows case includes a downloadable Wing Tsun support summary alongside the monthly HTML reports. It explains the two-stage approval process, corrected knowledge base and documented tests, without reproducing email addresses or message identifiers.
- Workflow support email logs, raw research responses and large datasets are not included. The original source packages remain in their original assignment folders.
- PDF previews show only page one. The complete submitted PDF is available via download, including any original course material it contains. Before public publication, review whether you want that complete document public, especially the P-card hand-in which includes third-party teaching material. Replace it with your own summary if necessary.
- Reports are historical outputs. No scripts from the original cases execute in this portfolio.

## Validate

```powershell
py validate_portfolio.py
```

This verifies the catalog, file references, project identifiers, HTTPS links, preview dimensions and the new-project template. It does not test external availability.

If Streamlit is installed, also run the interaction checks:

```powershell
py -m unittest discover -s tests
```

## Structure

| Location | Purpose |
| --- | --- |
| `app.py` | Landing introduction, project collection, filters and detail view |
| `catalog.py` | Catalog loading and file path validation |
| `theme.py` | Custom styling derived from the central Streamlit palette |
| `projects/*/project.json` | Editable project descriptions and selected outputs |
| `projects/*/assets/` | Curated report copies and previews |
| `templates/new-project/` | Copyable template for future additions |
| `.streamlit/config.toml` | Website theme |

