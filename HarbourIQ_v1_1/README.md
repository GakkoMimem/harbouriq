# HarbourIQ v1.1

**From scattered records to trusted information.**

An independent, browser-based proof of concept for enterprise document management in the Norwegian energy industry, inspired by Harbour Energy's 2027 Information Systems (Data & Digital) internship. Built by Jakob Wilhelm Stenersen Hovdenak. This is not an official Harbour Energy product or an integration with its internal systems.

![HarbourIQ overview](preview.png)

## Interactive document lifecycle

The original V1 layout, data and engine are preserved. The overview introduces a replayable, 2.8-second illustrated document lifecycle with actual archive and review counts; it does not imply a background processing service. Click a lifecycle station to navigate to the related workspace. The intake form reveals an animated trace of the actual rule matches, extracted metadata and human review handoff. Metrics, charts and drawers use restrained entrance transitions. All motion stops automatically, respects the operating system reduced-motion preference and never delays input or review decisions.

## Try it

[Launch HarbourIQ v1.1](https://gakkomimem.github.io/harbouriq/) once GitHub Pages is enabled.

Open `index.html` in a modern browser. No installation, network connection, credentials, API keys, or build process is required. For reliable local persistence, serve the folder over HTTP (`python3 -m http.server 8000`) and open `http://localhost:8000`. Use Activity & sources → Reset demo data to restore the initial scenario. All document contents and metadata are fictional; never import real confidential or personal information.

### 90-second demonstration

1. Open **Overview**: 18 synthetic records, computed quality score, live review queue, and two illustrative records past retention.
2. Open **Quality review** → **Nova inspection scan**. Assign Operations as owner, confirm transcription verification and choose Save & approve. The review queue and metrics update.
3. Open **Digitise & classify**, load the sample transcription and analyse. Review the detected class, asset, owner and record date; enter an illustrative retention date (e.g. 2036-11-27), add to the queue, verify the transcription and approve.
4. Open **Retention**. Legacy access register is on hold, so disposition is blocked. Legacy purchase reconciliation can be reviewed, approved and explicitly disposed in simulation.
5. Open **Knowledge assistant** and select “Dvalin maintenance handover.” Inspect the supporting excerpts and linked source records. An unsupported query returns no answer rather than invented information.
6. Open **Activity & sources** to see the audit trail. Export filtered metadata as CSV from the library.

## Role alignment

| Internship requirement | Prototype workflow |
|---|---|
| Classification & archiving | Explainable keyword classifier, metadata, archive library |
| Physical-document digitisation | Import or paste text transcriptions and verify manually |
| Database accuracy | Metadata edits, completeness rules, duplicate detection, quality score |
| DMS administration | Search, filters, review status, CSV export, audit trail |
| Archive review & disposal | Illustrative retention dates, holds, approval and confirmation guards |
| M365 & Copilot use cases | Evidence-linked local retrieval and transparent abstention |

## Architecture and quality gates

A portable HTML application with an embedded deterministic JavaScript engine, no external libraries or services. The extracted `engine.js` exists for reproducible unit tests; the test suite verifies that it matches the embedded engine. All state changes are local to the browser (localStorage when available). Light-only interface, responsive navigation, keyboard-accessible controls and modal focus handling. CSV cells are quoted and leading formula markers are neutralized.

- Engine: `node test-engine.cjs` — 14 checks passed, including classification, duplicates, hold/approval safeguards, restricted-record exclusion and abstention.
- Browser: `python3 test-browser.py` — 12 grouped checks passed (including replay, reduced motion and post-approval count updates) using Chromium through Playwright (requires Python Playwright and Chromium installed). Test loads HTML using `set_content`; navigation is blocked in the test environment, so persistence across hosted-page reload and a live GitHub Pages deployment remain unverified. Desktop and mobile rendering inspected; mobile overflow fixed. No uncaught JavaScript errors in the tested flows.
- Accessibility: focus outlines, labels, keyboard escape/tab behavior and responsive layout implemented; no formal WCAG audit performed.

## Public sources and boundaries

- [Harbour Energy — Norway](https://www.harbourenergy.com/what-we-do/norway/): published 2025 Norway production average of 169 kboepd and operated fields Maria, Dvalin, Nova and Vega. These are the only real operating data used in the demo.
- [Harbour Energy — Information Systems (Data & Digital) internship](https://careers.harbourenergy.com/job/Stavanger-Summer-Job-Information-Systems-%28Data-%26-Digital%29/1376923955/): role requirements, checked 29 November 2026.
- [Microsoft Purview — retention concepts](https://learn.microsoft.com/en-us/purview/retention): inspiration for retention and review, not an implementation of actual corporate policies.

The archive, ownership, dates, holds, documents and policy assumptions are synthetic. Quality is an illustrative score: max(0, 100 − 15 × unresolved checks). The classifier uses matched keywords; the assistant uses local retrieval and excerpts, not an LLM. Scan intake accepts transcribed text, not OCR or PDF extraction. No SharePoint, Purview or Copilot integration, real authorization, enterprise audit immutability, compliance certification or permanent deletion. Actual deployment would require enterprise identity, permissions-aware search, DMS connectors, retention policies approved by records/legal teams, ingestion/OCR and integration testing.

## Publish with GitHub Pages

Create a repository named `harbouriq`, upload the files from this folder to its root, and enable Settings → Pages → Deploy from a branch → `main` → `/ (root)`. The portable `index.html` is the entry point. No workflow or dependencies required.
