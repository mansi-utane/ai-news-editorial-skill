#!/usr/bin/env bash
# Render the slides that build.py wrote to <day>/carousel.html, with headless Chrome (Edge as fallback):
#   slides/NN.png         every slide at 2160x2700 (the 1080x1350 layout at 2x)
#   post-images/K-N.png   the same slides named <post>-<slide> for posting (from posts_map.txt)
# carousel.html is temporary: it is deleted when rendering finishes. Run build.py before every render.
# Usage: bash render.sh <day folder> [slide number]   (a slide number re-renders just that slide)
DAY="${1:?day folder}"; ONLY="$2"
[ -f "$DAY/carousel.html" ] || { echo "no carousel.html: run build.py first"; exit 1; }
CH="/c/Program Files/Google/Chrome/Application/chrome.exe"
[ -x "$CH" ] || CH="/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
N=$(grep -c '^<section class="slide' "$DAY/carousel.html")
mkdir -p "$DAY/slides" "$DAY/post-images"
shot() {
  "$CH" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=2 \
    --window-size=1080,1350 --virtual-time-budget=8000 \
    --screenshot="$DAY/slides/$(printf %02d "$1").png" "file:///$DAY/carousel.html#s$1" 2>/dev/null
}
name_posts() {  # copy slides/NN.png to post-images/<post>-<slide>.png
  rm -f "$DAY"/post-images/*.png; k=0
  while read -r slug a b; do
    [ -z "$slug" ] && continue; k=$((k+1)); n=0
    for s in $(seq "$a" "$b"); do n=$((n+1)); cp "$DAY/slides/$(printf %02d "$s").png" "$DAY/post-images/$k-$n.png"; done
  done < <(tr -d '\r' < "$DAY/posts_map.txt")
}
if [ -n "$ONLY" ]; then
  shot "$ONLY"
else
  rm -f "$DAY"/slides/*.png
  for n in $(seq 1 "$N"); do shot "$n"; done
fi
name_posts
rm -f "$DAY/carousel.html" "$DAY/carousel.pdf"
echo "rendered ${ONLY:-$N} slide(s) into slides/ and post-images/"
