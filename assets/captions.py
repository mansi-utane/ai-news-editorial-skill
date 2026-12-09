"""Write captions/x.txt from <day>/captions.json and check it. Usage: python captions.py <day folder>

captions.json:
  {"date": "4 December 2026",
   "posts": [ {"name": "Nvidia", "text": "<post text, no link>", "url": "<source>",
               "alt": ["<alt text for slide 1>", "<slide 2>", ...]}, ... ]}
Posts are in the same order as stories.json; post 1 is the main post, the rest are replies.
Each post gets its link, then its place in the thread ("1/10") on the last line.
Checks: every post <= 280 characters (a link counts as 23, wide characters as 2) and one
alt text per slide, as listed in posts_map.txt.
"""
import json, os, re, sys

day = sys.argv[1]
C = json.load(open(os.path.join(day, "captions.json"), encoding="utf-8"))
MAP = [l.split() for l in open(os.path.join(day, "posts_map.txt"), encoding="utf-8") if l.strip()]
P = C["posts"]
assert len(P) == len(MAP), f"{len(P)} posts but {len(MAP)} stories in posts_map.txt"

def xlen(s):
    s = re.sub(r"https?://\S+", "x" * 23, s); n = 0
    for ch in s:
        o = ord(ch); n += 1 if (o <= 4351 or 8192 <= o <= 8205 or 8208 <= o <= 8223 or 8242 <= o <= 8247) else 2
    return n

N, blocks, bad = len(P), [], 0
for k, (p, (slug, a, b)) in enumerate(zip(P, MAP), 1):
    m = int(b) - int(a) + 1
    if len(p["alt"]) != m: print(f"{k}/{N} {p['name']}: {len(p['alt'])} alt texts for {m} slides"); bad += 1
    post = f"{p['text'].strip()}\n\n{p['url']}\n\n{k}/{N}"
    L = xlen(post); bad += L > 280
    print(f"{L:3d}{' OVER 280' if L > 280 else ''}  {k}/{N} {p['name']}")
    imgs = ", ".join(f"{k}-{i}.png" for i in range(1, m + 1))
    alts = "\n".join(f"  {k}-{i}: {t}" for i, t in enumerate(p["alt"], 1))
    head = "MAIN POST" if k == 1 else "REPLY"
    blocks.append(f"===== {k}/{N} · {head} · {p['name']} · attach {imgs} =====\n{post}\n\nALT TEXT:\n{alts}\n")
hdr = (f"X THREAD · {C['date']} · every post ≤ 280 characters (a link counts as 23)\n"
       f"Images are in post-images/, named <post>-<slide>. Publish 1/{N}, then reply to it with 2/{N}, "
       f"reply to that with 3/{N}, and so on.\nPaste each ALT TEXT line into that image's description.\n\n")
os.makedirs(os.path.join(day, "captions"), exist_ok=True)
open(os.path.join(day, "captions", "x.txt"), "w", encoding="utf-8").write(hdr + "\n".join(blocks))
print("problems:", bad)
