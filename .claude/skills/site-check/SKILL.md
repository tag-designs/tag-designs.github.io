---
name: site-check
description: Build the project site (tag-designs.github.io) strictly and check every relative link, optionally against unpublished run-time tables or board facts, and check document front matter and the index. Run before committing any change to the site.
---

# Build and check the project site

From the root of `tag-designs.github.io`. Put the build outside the source
tree. If the user's own instructions name a place for builds, use it, and
quote paths that contain spaces.

## 1. Build and check links

```sh
mkdocs build --strict -d <site-dir>
python3 check_links.py <site-dir>
```

Both must pass (`AGENTS.md`):

- `--strict` fails on a bad internal link, or a page missing from `nav`.
- `check_links.py` resolves every relative reference in the built site,
  including the raw-HTML ones MkDocs does not check. A raw HTML path resolves
  against the served URL (`use_directory_urls` is on), not the source file.

Ignore any MkDocs 2.0 notice. Setting `NO_MKDOCS_2_WARNING=1` silences it.

## 2. Build against unpublished data

The build reads the run-time tables and board facts over the network. To see
a change before its repository is published, point at the local file:

```sh
ENDURANCE_TABLES=../software/host/docs/src/data/endurance-tables.json \
BOARDS_JSON=../hardware/docs/src/data/boards.json \
  mkdocs build --strict -d <site-dir>
```

A page must not be pushed until the data it reads is published. Use the
`publish` skill for the order.

## 3. Documents and index

```sh
python3 ../software/docs/tools/docs.py --root . index   # after adding, moving or retitling a document
python3 ../software/docs/tools/docs.py --root . check
```

## 4. Look before reporting

For a page whose layout changed, serve it (`mkdocs serve`) and look at it, or
read the built HTML. A clean build does not show that a table or figure looks
right.

Report the number of references checked and broken, and the docs.py result.
