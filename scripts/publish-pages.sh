#!/usr/bin/env bash
# Run from a GitHub CLI session with admin and Pages write access.
set -euo pipefail
repo=Valery35/voynich-structure-research
api="repos/$repo"
url=https://valery35.github.io/voynich-structure-research/
gh api "$api/contents/docs/index.html?ref=main" --silent
if info=$(gh api "$api/pages" --jq '[.source.branch,.source.path] | join(":")' 2>&1); then
  if [[ "$info" != "main:/docs" ]]; then
    echo "Existing Pages source differs ($info). Check https://github.com/$repo/settings/pages" >&2
    exit 1
  fi
elif [[ "$info" == *"404"* ]]; then
  gh api -X POST "$api/pages" -f 'source[branch]=main' -f 'source[path]=/docs' -f build_type=legacy --silent
else
  echo "$info" >&2
  exit 1
fi
echo "Pages configured. Check https://github.com/$repo/settings/pages"
gh api -X PATCH "$api" -f homepage="$url" -f description='600 years of debugging · Reverse engineering the Voynich manuscript through scribal practice, lossy encoding and digital humanities. EN / RU' --silent
topics=$(gh api "$api/topics" --jq '(.names + ["voynich-manuscript","voynich","digital-humanities","computational-linguistics","cryptanalysis","information-theory","manuscript-studies","reverse-engineering","human-factors","reproducible-research"]) | unique | {names:.}')
gh api -X PUT "$api/topics" --input - --silent <<< "$topics"
echo "Repository metadata updated. Site URL after the first build: $url"
