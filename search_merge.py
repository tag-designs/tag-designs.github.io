"""MkDocs hook: make this site's search find the hardware and software sites'
pages too.

Each site's search plugin writes search/search_index.json, the documents the
browser builds its index from. All the sites are served from
tag-designs.github.io, so after the build this hook fetches the other sites'
published files and adds their documents to this site's, each location
rewritten to lead to the other site (hardware/... from the root) and each
page's title prefixed with its site's name.

The developer site's documents add up to 5 MB, too much for every visitor's
first search, so from it only each page's opening text and every section's
title are kept (about 700 KB). The other sites go in whole.

The other sites' documents are as current as their last published build; this
site rebuilds daily (.github/workflows/pages.yml). A file that cannot be read,
or not in the form expected, fails the build rather than leaving the other
sites out unnoticed. Set SEARCH_MERGE=off to build without the network.
"""

import json
import os
import urllib.request
from pathlib import Path

ROOT = "https://tag-designs.github.io/"
# (path under the root, name shown before its pages' titles, page text kept)
SITES = (
    ("hardware/", "Hardware", None),
    ("software/user/", "Software User Guide", None),
    ("software/developer/", "Software Developer", 1000),
)


def _fetch(url):
    try:
        with urllib.request.urlopen(url, timeout=60) as response:
            data = json.load(response)
    except (OSError, ValueError) as e:
        raise RuntimeError(f"search_merge: cannot read {url}: {e}. Set SEARCH_MERGE=off to build without it.") from e
    if not isinstance(data, dict) or not isinstance(data.get("docs"), list):
        raise RuntimeError(f"search_merge: {url} is not a search index of the form expected (a 'docs' list)")
    return data["docs"]


def _documents(path, name, keep):
    out = []
    for doc in _fetch(f"{ROOT}{path}search/search_index.json"):
        if not {"location", "title", "text"} <= set(doc):
            raise RuntimeError(f"search_merge: a document in {path} lacks location, title or text: {doc!r:.200}")
        doc = dict(doc)
        section = "#" in doc["location"]
        doc["location"] = path + doc["location"]
        if not section:
            doc["title"] = f"{name}: {doc['title']}"
        if keep is not None:
            doc["text"] = "" if section else doc["text"][:keep]
        out.append(doc)
    return out


def on_post_build(config, **kwargs):
    if os.environ.get("SEARCH_MERGE") == "off":
        return
    index = Path(config["site_dir"]) / "search" / "search_index.json"
    data = json.loads(index.read_text(encoding="utf-8"))
    for path, name, keep in SITES:
        data["docs"] += _documents(path, name, keep)
    index.write_text(json.dumps(data, separators=(",", ":")), encoding="utf-8")
