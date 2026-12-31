# Contributing to Awesome Legal Data

This list collects sources of legal data: places where legislation, court decisions and other legal texts can be obtained, datasets built from them for research, and tools for working with them. It is written for people who work with legal data. It is not a directory of legal information websites or legal-tech products.

Most suggestions we receive are for the submitter's own project. That is fine, but an entry has to meet the criteria below whoever suggests it. Please read them before you open a pull request.

## 1. What belongs in the list

A resource must fall into one of these categories.

1. **Primary legal sources.** Legislation, case law, official gazettes, court dockets, parliamentary materials or treaties. Either the official publisher, or a project that republishes official material with better access (bulk download, API, structured formats, citation links) and aims to be complete for a stated scope such as a court, a jurisdiction or a period.
2. **Research datasets and benchmarks.** Corpora, annotated datasets and benchmarks for legal NLP or empirical legal research, documented in a paper, dataset card or datasheet that describes the sources and the method.
3. **Open-source tools.** Software for obtaining or processing legal texts, such as scrapers for official sources, parsers, citation extractors and models, with a public repository and an open-source licence.
4. **Established commercial databases.** The major legal research databases of a jurisdiction, listed for orientation and marked *(Commercial)*. New commercial products are not added.

## 2. What does not belong

These are declined even if they are openly licensed, have a DOI or cite their sources.

1. **Single-topic rule tables.** Tables, charts or summaries of one legal topic across states or countries ("X laws by state"), and checklists, deadline or fee tables, calculators, templates and guides.
2. **Paid wrappers around free sources.** Paid or metered access to material that is free at the official publisher, for example scraper-marketplace actors and pay-per-result APIs. Suggest the official source instead.
3. **Records that are not legal texts or court records.** Permits, licences, procurement notices, sanctions lists, company registers, industry statistics and market data.
4. **Products rather than data.** AI assistants, chatbots, search and compliance platforms, law-firm and legal-service websites. An API or MCP server does not make something a dataset: the corpus behind it has to meet section 1 on its own.
5. **Unverified machine-written content.** Datasets whose legal content (summaries, classifications, answers) was written by a language model without documented human checking.
6. **Small selections.** A hand-picked sample of decisions or provisions, unless it is a documented benchmark under 1.2.

## 3. Requirements for every entry

1. **Direct link.** The link opens the data, its documentation or the source itself, not a landing or product page. Anything marked *(Open)* is usable without payment; a free API key is acceptable.
2. **Licence.** The licence or terms of use are stated at the source.
3. **Provenance.** The resource says where its content comes from and how it is kept up to date.
4. **Established.** Either it is published by an official body or a research institution, or it has been publicly available for at least three months and shows one independent sign of use: a paper that describes it, or use, citation or contributions by people other than its authors.
5. **Not a duplicate.** It is not already in the list, and it adds something over the official source it draws on.

## 4. Entry format

```markdown
- [Name](https://example.org/) — One neutral sentence on what it contains and in which formats. *(Open, API)*
```

1. One line per resource, added at the end of the section for its jurisdiction. Resources that cover several jurisdictions go under "Global & Multi-Jurisdictional". Tools go under "Tools".
2. One main link. A second link is allowed only to the same resource's paper, code or dataset mirror, written as `[(Paper)](…)`, `[(code)](…)` or `[(HF)](…)`. No links to product pages, pricing or "live" versions.
3. The description is at most 200 characters, says what the resource contains, and avoids promotional wording ("leading", "first", "AI-powered"). Numbers are welcome when they describe coverage.
4. Tags come from the legend at the top of the README: *(Open)*, *(Commercial)*, *(API)*.
5. No tracking parameters and no shortened URLs.
6. The pull request changes only `README.md`.

## 5. Pull requests

1. **One resource per pull request**, and one open pull request per person or organisation at a time. The exception is a pull request that adds the official sources of a jurisdiction that is still missing.
2. **Say how you are connected to the resource.** "I maintain it" and "no affiliation" are both fine. An affiliation that was not disclosed is a reason to close the pull request.
3. **A person must be reachable.** You may use AI tools to prepare a submission, but someone has to answer questions on the pull request.
4. Fixes for broken links, corrections to existing entries and suggestions for resources you are not connected to are especially welcome.

## 6. How review works

Pull requests are reviewed about once a week. An AI agent reads each new pull request, opens the linked resource and posts one comment that compares the submission with this document. The comment is advice for the maintainers. It does not merge, close or label anything. A maintainer makes the decision.

If you think the comment is wrong, reply with evidence such as a link to the licence, the paper or the bulk download. There is no need to ping.

## 7. Removal

Entries are removed when the resource goes offline, moves behind a paywall, stops being maintained, or no longer meets this document. Open an issue or a pull request if you find one.
