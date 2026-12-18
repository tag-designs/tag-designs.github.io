#!/bin/sh
# Set up the parent folder that holds the tag designs repositories.
#
# Run from anywhere: it works on the folder that contains this repository.
#   - Clones any of the public sibling repositories that are missing.
#   - Links CLAUDE.md and AGENTS.md in the parent folder to hub/AGENTS.md, so
#     every agent session started in the parent folder or in any repository
#     below it reads the project map.
#   - Links each skill in hub/skills/ into the sibling repositories'
#     .claude/skills/, so a session started in any repository can use the
#     skills that span repositories. Claude Code looks for project skills only
#     up to the repository root, so a link in the parent folder would not be
#     seen. The links are listed in each repository's .git/info/exclude, not
#     committed: a repository cloned on its own has no hub to point at. This
#     repository links them itself, in its committed .claude/skills/.
#
# It never replaces a real file: if the parent already has a CLAUDE.md or
# AGENTS.md that is not a link, it says so and leaves it alone.

set -eu

hub_dir=$(cd "$(dirname "$0")" && pwd)
repo_dir=$(dirname "$hub_dir")
repo_name=$(basename "$repo_dir")
parent=$(dirname "$repo_dir")

for sibling in software hardware; do
    if [ -d "$parent/$sibling" ]; then
        echo "found   $parent/$sibling"
    else
        echo "cloning $sibling into $parent/$sibling"
        git clone "git@github.com:tag-designs/$sibling.git" "$parent/$sibling"
    fi
done

# The private data repository is not cloned automatically.
[ -d "$parent/data" ] || echo "note    $parent/data (private, tag-data) is not cloned"

for name in CLAUDE.md AGENTS.md; do
    target="$repo_name/hub/AGENTS.md"
    link="$parent/$name"
    if [ -L "$link" ]; then
        ln -sfn "$target" "$link"
        echo "linked  $link -> $target"
    elif [ -e "$link" ]; then
        echo "skipped $link: a real file is there; move it aside and run again" >&2
    else
        ln -s "$target" "$link"
        echo "linked  $link -> $target"
    fi
done

for sibling in software hardware; do
    skills="$parent/$sibling/.claude/skills"
    exclude="$parent/$sibling/.git/info/exclude"
    mkdir -p "$skills"
    for skill_dir in "$hub_dir"/skills/*/; do
        name=$(basename "$skill_dir")
        target="../../../$repo_name/hub/skills/$name"
        link="$skills/$name"
        if [ -L "$link" ]; then
            ln -sfn "$target" "$link"
        elif [ -e "$link" ]; then
            echo "skipped $link: a real skill is there" >&2
            continue
        else
            ln -s "$target" "$link"
        fi
        echo "linked  $link -> $target"
        if [ -f "$exclude" ] && ! grep -qxF "/.claude/skills/$name" "$exclude"; then
            echo "/.claude/skills/$name" >> "$exclude"
        fi
    done
done
