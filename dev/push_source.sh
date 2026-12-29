#!/bin/bash
set -e
cd /tmp/rec/repo
git fetch --quiet origin source
git checkout --quiet -B source FETCH_HEAD
rsync -a --exclude .git --delete /workspace/molakhasati/site/ /tmp/rec/repo/
git add -A
git -c user.name="ahmedraafat555" -c user.email="ahmed.raafat.games@gmail.com" commit -q -m "chem 2s chapter 3: periodic table, periodic trends, metals/nonmetals, oxidation numbers, redox"
git log --oneline -1
TOK=$(cat /tmp/ghtoken)
echo "== push source =="
git push "https://x-access-token:$TOK@github.com/ahmedraafat555/ahmedraafat555.github.io.git" HEAD:source 2>&1 | sed 's/ghp_[A-Za-z0-9]*/REDACTED/g' | tail -6
