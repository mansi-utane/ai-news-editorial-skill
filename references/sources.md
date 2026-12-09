# Where to look

Use WebSearch and WebFetch for pages. For JSON APIs, `curl -s` into `<day>/raw/`
and read what you need (use `head -c` or `grep` on big files rather than reading
everything). If a site refuses automated reading, move on.

## Every day

| Source | How | What it gives |
|---|---|---|
| Hugging Face Daily Papers | WebFetch `https://huggingface.co/papers` or `curl -s "https://huggingface.co/api/daily_papers?limit=25"` | the papers the community upvoted today |
| Hacker News | `curl -s "https://hn.algolia.com/api/v1/search?tags=story&numericFilters=created_at_i>$(date -d '36 hours ago' +%s),points>60&hitsPerPage=80&attributesToRetrieve=title,url,points,num_comments,objectID"` | what developers are talking about; keep the AI stories |
| GitHub trending | WebFetch `https://github.com/trending?since=daily` | new open-source projects (apply the malware rule in SKILL.md) |
| Hugging Face blog | WebFetch `https://huggingface.co/blog` | open model launches, often with full technical detail |
| Lab news pages | WebFetch `https://openai.com/news/`, `https://www.anthropic.com/news`, `https://blog.google/technology/ai/`, `https://deepmind.google/discover/blog/`, `https://ai.meta.com/blog/`, `https://mistral.ai/news` | releases and research from the big labs |
| Web search | WebSearch `AI model release <month day year>`, `open-source LLM released this week`, `AI research paper <date>` | anything the feeds missed, e.g. Chinese labs (Qwen, DeepSeek, MiniMax, Moonshot, Zhipu) |
| arXiv | WebFetch `https://arxiv.org/list/cs.AI/new` (also cs.CL, cs.LG, cs.CV) | only if Daily Papers is thin; arXiv alone has no popularity signal |

Reddit (r/LocalLLaMA, r/MachineLearning) blocks automated reading; don't rely on it.

## Big AI news, worldwide (every day, never skip)
The feeds above are builder-focused and miss the stories most people hear about. Run these
WebSearches for the day (and the day before, for US-evening news):

- `AI news <month day year>` and `artificial intelligence Reuters <month day year>`
- `<Nvidia|OpenAI|Anthropic|Google|Meta|Microsoft|Apple|Amazon|xAI> CEO <month day year>`
- `AI regulation OR policy OR export controls <month day year>` (US, EU, UK, China, India)
- `AI funding round valuation <month day year>` and `AI IPO OR stock <month day year>`
- `AI chips China <month day year>`, `AI cybersecurity warning <month day year>`
- Chinese labs and companies: `DeepSeek OR Qwen OR MiniMax OR Moonshot OR Zhipu <month day year>`

Daily digests are good for a cross-check of what you might have missed (e.g. dailyai.report,
aienews.org archive pages), but read the original report before using any story.
Good primary or first-hand sources: company press releases and blogs, CNBC, Reuters,
Bloomberg (often syndicated, e.g. via The Star), the Financial Times, official agency
statements. For hearings and lawsuits, state allegations as allegations and include the
denial.

## Reading a picked story

- Lab or HF blog post: WebFetch the post, ask for every number, model size,
  licence, availability date and caveat.
- Paper: read the arXiv abstract page (`https://arxiv.org/abs/<id>`); open the
  HTML version (`https://arxiv.org/html/<id>`) for numbers the abstract lacks.
- GitHub repo: read the README (`https://raw.githubusercontent.com/<owner>/<repo>/main/README.md`).
  Check whether weights or code are actually released, or only "coming soon".
- News article about a release: find and read the primary source it cites.

## Images
Every first slide carries a picture. Use, in this order:
1. **A licensed photo** of the person, place or product in the news, from Wikimedia
   Commons with a free licence (CC BY, CC BY-SA, CC0 or public domain). Open the file page,
   check the licence and author, and download at least 1600px wide. The credit goes in the
   `pic` caption in `stories.json`: "<what it shows>. Photo: <author>, <licence>, via
   Wikimedia Commons". Use it only to identify who or what is in the news.
2. **Otherwise the company's logo** (SVG preferred) from its own site, press kit or
   Wikimedia Commons, to identify the company in the story.

Never use Getty, Reuters, AP, AFP or other agency or news-site photos, YouTube thumbnails or
video frames, screenshots of paywalled pages, or anything whose licence you can't confirm.
Record each image's source page and licence in `research.md`.

## research.md template

```markdown
# Research log: YYYY-MM-DD

Sources checked: …

## Picked (primary source read in full)

| # | Story | Category | Source | Signal |
|---|---|---|---|---|
| 1 | … | New model | https://… | 480 HN points |

### 1. <Story>
- Fact, with the number exactly as the source gives it
- Fact …
- Caveat: self-reported / not yet released / not reproduced

## Images
| File | Shows | Source page | Licence / author |
|---|---|---|---|

## Considered, not picked
- <Title> (<signal>): one-line reason

## Facts to double-check before posting
- …
```
