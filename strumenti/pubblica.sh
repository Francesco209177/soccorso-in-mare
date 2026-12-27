#!/bin/bash
# pubblica.sh [CARTELLA_SITO] : mette il sito del gioco sul ramo gh-pages del deposito GitHub, quello che GitHub Pages mostra.
# Prima: bash strumenti/controlla.sh, le prove, python3 strumenti/sito.py e node strumenti/vero.cjs eli.
# I sorgenti stanno sul ramo main e si caricano a parte con: git push origin main
# Mai nel deposito del gioco di pesca. FIRMA="righe in fondo alla nota" se serve una firma nel salvataggio.
set -e
cd "$(dirname "$0")/.."
SITO=$(cd "${1:-sito}" && pwd)
[ -f "$SITO/index.html" ] || { echo "manca $SITO/index.html: prima python3 strumenti/sito.py"; exit 1; }
URL=$(git remote get-url origin)
case "$URL" in *peschereccio*) echo "origin e' il deposito del gioco di pesca: li' non si carica niente"; exit 1;; esac
NOTA="Sito: $(git log -1 --format=%s)"
T=$(mktemp -d)
trap 'git worktree remove --force "$T" 2>/dev/null || true; rm -rf "${T:?}"' EXIT
if git fetch -q origin gh-pages 2>/dev/null; then git worktree add -q -B gh-pages "$T" FETCH_HEAD
else git worktree add -q --detach "$T"; git -C "$T" checkout -q --orphan gh-pages; fi
find "$T" -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
cp -a "$SITO"/. "$T"/
git -C "$T" add -A
if git -C "$T" diff --cached --quiet; then echo "il sito su GitHub e' gia' uguale"; exit 0; fi
git -C "$T" commit -q -m "$NOTA" ${FIRMA:+-m "$FIRMA"}
git -C "$T" push -q origin gh-pages
echo "sito caricato sul ramo gh-pages ($(git -C "$T" log -1 --format=%h), $(git -C "$T" ls-files | wc -l) file)"
