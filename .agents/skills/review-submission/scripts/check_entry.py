#!/usr/bin/env python3
"""Mechanical checks for a pull request against CONTRIBUTING.md, section 4.

Reads the JSON of GitHub's "list pull request files" endpoint on stdin and
compares the added lines with the README of the default branch.

    gh api "repos/OWNER/REPO/pulls/123/files?per_page=100" \
        | python3 check_entry.py --readme README.md

Prints one finding per line, or "OK". Standard library only. The findings
are input for the reviewer, not a verdict: scope and substance (sections
1 to 3 of CONTRIBUTING.md) cannot be checked mechanically.
"""
import argparse
import json
import re
import sys
from urllib.parse import parse_qsl, urlparse

MAX_DESCRIPTION = 200
ALLOWED_TAGS = {"open", "commercial", "api"}
SECONDARY_LABELS = {"paper", "code", "hf", "data"}
TRACKING = re.compile(r"^(utm_.+|ref|ref_src|fbclid|gclid|mc_cid|mc_eid)$", re.I)
SHORTENERS = {"bit.ly", "t.co", "tinyurl.com", "goo.gl", "rb.gy", "ow.ly", "is.gd", "cutt.ly"}
# Hosts where many unrelated resources live, so a shared host says nothing.
SHARED_HOSTS = {"github.com", "huggingface.co", "doi.org", "zenodo.org", "arxiv.org",
                "gitlab.com", "aclanthology.org", "apify.com", "kaggle.com"}

LINK = re.compile(r"\[([^\]]*)\]\((\S+?)\)")
ENTRY = re.compile(
    r"^- \[(?P<name>[^\]]+)\]\((?P<url>https?://\S+?)\) — (?P<rest>.+)$")
TAGS = re.compile(r"\*\((?P<tags>[^)]*)\)\*")


def host(url):
    return urlparse(url).netloc.lower().removeprefix("www.")


def normalise(url):
    parts = urlparse(url)
    return host(url) + parts.path.rstrip("/").lower()


def check_entry(line, readme_urls, readme_hosts):
    findings = []
    match = ENTRY.match(line)
    if not match:
        findings.append("4: line does not match `- [Name](url) — Description. *(Tags)*`")
    links = LINK.findall(line)
    if not links:
        findings.append("4.2: no Markdown link found")
        return findings

    main_url = links[0][1]
    for label, url in links[1:]:
        if label.strip("()[] ").lower() not in SECONDARY_LABELS:
            findings.append(f"4.2: extra link [{label}]({url}) is not a paper, code or data mirror link")
    for _, url in links:
        if host(url) in SHORTENERS:
            findings.append(f"4.5: shortened URL {url}")
        tracked = [k for k, _ in parse_qsl(urlparse(url).query) if TRACKING.match(k)]
        if tracked:
            findings.append(f"4.5: tracking parameters {tracked} in {url}")

    tags = TAGS.search(line)
    if not tags:
        findings.append("4.4: no tag such as *(Open)* at the end")
    else:
        unknown = [t.strip() for t in tags.group("tags").split(",")
                   if t.strip().lower() not in ALLOWED_TAGS]
        if unknown:
            findings.append(f"4.4: tags not in the legend: {unknown}")

    if match:
        description = TAGS.sub("", match.group("rest"))
        description = LINK.sub(lambda m: m.group(1), description).strip()
        if len(description) > MAX_DESCRIPTION:
            findings.append(f"4.3: description has {len(description)} characters (limit {MAX_DESCRIPTION})")

    if normalise(main_url) in readme_urls:
        findings.append(f"3.5: {main_url} is already in the README")
    elif host(main_url) not in SHARED_HOSTS and host(main_url) in readme_hosts:
        findings.append(f"3.5: the README already has an entry on {host(main_url)}; check for a duplicate")
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--readme", required=True, help="README.md of the default branch")
    args = parser.parse_args()

    with open(args.readme, encoding="utf-8") as handle:
        readme = handle.read()
    urls = [url for _, url in LINK.findall(readme)]
    readme_urls = {normalise(u) for u in urls}
    readme_hosts = {host(u) for u in urls}

    files = json.load(sys.stdin)
    findings = []
    added, removed = [], []
    for item in files:
        if item["filename"] != "README.md":
            findings.append(f"4.6: changes {item['filename']}")
            continue
        for line in (item.get("patch") or "").splitlines():
            if line.startswith("+") and not line.startswith("+++"):
                added.append(line[1:].rstrip())
            elif line.startswith("-") and not line.startswith("---") and line[1:].strip():
                removed.append(line[1:].rstrip())

    entries = [l for l in added if l.lstrip().startswith(("-", "*")) and "](" in l]
    headings = [l for l in added if l.startswith("#")]
    if removed:
        findings.append(f"note: removes or rewrites {len(removed)} existing line(s): {removed[:3]}")
    if headings:
        findings.append(f"note: adds section heading(s): {headings}")
    if not entries:
        findings.append("note: no list entry added; this may be a fix rather than a submission")
    if len(entries) > 1:
        findings.append(f"5.1: adds {len(entries)} entries (one resource per pull request)")
    for entry in entries:
        for finding in check_entry(entry.strip(), readme_urls, readme_hosts):
            findings.append(f"{finding}\n    in: {entry.strip()[:120]}")

    print("\n".join(findings) if findings else "OK")


if __name__ == "__main__":
    main()
