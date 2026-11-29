<div align="center">

# HarbourIQ v1.1

### Intelligent Enterprise Document Management

**From scattered records to trusted information.**

[![Launch interactive demo](https://img.shields.io/badge/Launch_interactive_demo-073861?style=for-the-badge)](https://gakkomimem.github.io/harbouriq/)
[![Source code](https://img.shields.io/badge/Explore_source-24292f?style=for-the-badge&logo=github)](https://github.com/GakkoMimem/harbouriq)

![Version](https://img.shields.io/badge/version-1.1-087c78)
![Platform](https://img.shields.io/badge/platform-browser-426b89)
![Data](https://img.shields.io/badge/data-synthetic-lightgrey)
![Dependencies](https://img.shields.io/badge/runtime_dependencies-0-087c78)

An independent proof of concept for information management in the Norwegian energy industry, inspired by Harbour Energy's 2027 Information Systems (Data & Digital) internship.

</div>

[![HarbourIQ — interactive archive overview](assets/preview.png)](https://gakkomimem.github.io/harbouriq/)

## The idea

Industrial records are most useful when they are discoverable, complete, traceable and governed. HarbourIQ brings document intake, classification, quality assurance, retention review and evidence-based retrieval into one interactive workspace.

| 18 | 7 | 0 |
| :---: | :---: | :---: |
| Synthetic starter records | Interactive workspaces | Runtime dependencies |

## From document intake to trusted information

```mermaid
flowchart LR
    A[Text intake] --> B[Classification]
    B --> C[Metadata validation]
    C --> D[Human review]
    D --> E[Archive]
    E --> F[Evidence retrieval]
    E --> G[Retention review]
```

| Workspace | What it demonstrates |
| --- | --- |
| **Overview** | Animated archive lifecycle and reactive quality metrics |
| **Document library** | Search, filters, document inspection and CSV export |
| **Digitise & classify** | Explainable classification and metadata extraction from transcribed text |
| **Quality review** | Completeness checks, duplicate detection and human approval |
| **Retention** | Illustrative retention dates, holds and controlled simulated disposition |
| **Knowledge assistant** | Source-linked excerpts, evidence retrieval and abstention when unsupported |
| **Activity & sources** | Audit history, public research references and demo reset |

## What makes v1.1 different

Document processing is visualised through replayable lifecycle animations and an animated analysis trace that reveals actual local engine results. Metrics respond to changes in the archive, while smooth transitions and reduced-motion support keep the interface usable.

![Document classification and analysis](assets/intake.png)

## Try the 90-second walkthrough

1. Open **Overview** and explore the animated document lifecycle.
2. In **Digitise & classify**, load the sample transcription and select **Analyse document**.
3. Review the suggested classification and metadata, then add the record to the review queue.
4. In **Quality review**, inspect and approve a record after resolving its outstanding checks.
5. In **Retention**, inspect the difference between a record on hold and a disposition candidate.
6. Ask the **Knowledge assistant** about Dvalin maintenance handover and inspect the linked evidence.

## Built for the role

| Information Systems internship responsibility | HarbourIQ proof of concept |
| --- | --- |
| Document classification and archiving | Rule-based classification and archive workflows |
| Digitisation | Transcription intake and verification |
| Database accuracy | Metadata validation and duplicate checks |
| DMS administration | Search, review status and CSV export |
| Archive review and disposal | Retention and hold safeguards |
| M365 and Copilot use cases | Evidence-grounded local retrieval |

## Engineering & validation

**HTML · CSS · JavaScript · LocalStorage**

A self-contained browser application, with no server, API key or build step required.

- Release validation: 14 engine checks and 12 grouped Chromium browser checks reported as passed.
- Responsive layout, keyboard navigation and reduced-motion support.
- Reproducible tests: [engine](tests/test-engine.cjs) and [browser](tests/test-browser.py).
- For local use, open [index.html](index.html) in a browser or run the following from the cloned repository:

```bash
python3 -m http.server 8000
```

Visit `http://localhost:8000`. For validation, run `node tests/test-engine.cjs` or `python3 tests/test-browser.py` (requires Python Playwright and installed Chromium). The extracted engine in `tests/` is checked against the embedded application engine. Browser tests use `set_content`; hosted reload persistence was not part of the automated checks. All state is local to the browser when localStorage is available. No formal WCAG audit has been performed.

[View mobile layout](assets/mobile.png).

## Research & scope

Inspired by publicly available information from [Harbour Energy Norway](https://www.harbourenergy.com/what-we-do/norway/), the [Information Systems internship description](https://careers.harbourenergy.com/job/Stavanger-Summer-Job-Information-Systems-%28Data-%26-Digital%29/1376923955/) and [Microsoft Purview retention concepts](https://learn.microsoft.com/en-us/purview/retention).

All internal records, metrics and policy assumptions are synthetic. The classifier and assistant are deterministic, not connected to an LLM. Intake uses text transcriptions rather than OCR. There is no live SharePoint, Copilot or enterprise identity integration. This is not a production compliance system. The release tests did not verify hosted-page persistence. Never import real confidential or personal information. Actual enterprise deployment would require identity and permissions-aware retrieval, approved retention policies and integration testing.

---

<div align="center">

**Developed by Jakob Wilhelm Stenersen Hovdenak**  
Business, Economics & Data Science · Norwegian School of Economics (NHH)

Independent portfolio project · Not affiliated with or endorsed by Harbour Energy

[Launch HarbourIQ v1.1](https://gakkomimem.github.io/harbouriq/)

</div>
