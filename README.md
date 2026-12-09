# AI News Editorial Skill

A [Claude Code](https://claude.com/claude-code) skill that turns Claude into a small AI
newsroom. Every day it researches the last 24 hours of AI news, decides which stories
matter, reads the original sources, and writes each story as a short, sourced news article
laid out on image slides, ready to post as a numbered X thread and a Reddit post.

You ask for today's AI news. You get back a folder with the research, the slides, the post
text and the alt text, all checked. You review it and post by hand; the skill never posts
anything itself.

---

## Contents

- [Why this exists](#why-this-exists)
- [What you get](#what-you-get)
- [How it works](#how-it-works)
- [The writing rules](#the-writing-rules)
- [The slide design](#the-slide-design)
- [Images and licences](#images-and-licences)
- [Captions and posting](#captions-and-posting)
- [Install](#install)
- [Usage](#usage)
- [Configuration](#configuration)
- [Running the scripts by hand](#running-the-scripts-by-hand)
- [File formats](#file-formats)
- [Repository layout](#repository-layout)
- [Safety and accuracy rules](#safety-and-accuracy-rules)
- [Limitations](#limitations)
- [About the project](#about-the-project)

---

## Why this exists

Most AI news roundups are a list of headlines and links: "Company X released Y". They are
quick to make and easy to skip. They rarely say what actually happened, who said it, what
the numbers were, or why anyone should care, and they often repeat claims from a headline
without checking the source.

This skill writes the news the way a newsroom would:

- it **reads the primary source** of every story, not just the headline or a snippet;
- it **writes each story as a real news article** (lede, nut graf, inverted pyramid, quotes
  and attribution) rather than a bullet summary;
- it **sources every claim** in a research log you can check before posting;
- it **covers the whole AI world**, not just new models: hearings, policy, export rules,
  funding, chips, security, open source, research papers and developer tools.

## What you get

One folder per day, for example `ai-digest/2026-12-04/`:

```
2026-12-04/
├── research.md       everything checked, picked and dropped, with the facts and links used
├── stories.json      the written stories: the single source the slides are built from
├── captions.json     the X post text, source link and alt text for each story
├── images/           the logos and openly licensed photos used on the slides
├── posts_map.txt     which slides belong to which story (generated)
├── slides/           01.png, 02.png … every slide in order, 2160x2700 (generated)
├── post-images/      1-1.png, 1-2.png, 2-1.png … the same slides named <post>-<slide> (generated)
└── captions/
    ├── x.txt         the full X thread, post by post, with images to attach and alt text
    └── reddit.md     a Reddit gallery post with every source link and image credit
```

A typical day has **6-10 stories**, each told on **2-4 slides** (X allows 4 images per
post), so 15-30 images in all. Story 1 is the main post; every other story is a reply under
it, numbered `1/10`, `2/10` … `10/10`.

## How it works

The skill (`SKILL.md`) walks Claude through ten steps. Claude does the research and writing;
small scripts in `assets/` do the layout, rendering and checking.

| # | Step | What happens |
|---|---|---|
| 1 | **Set up** | Creates the day folder. Reads the last 7 days' research logs so a story already posted isn't repeated unless there is genuinely new information. |
| 2 | **Research wide** | Collects 25-40 candidates from Hugging Face papers and blog, Hacker News, GitHub trending, the big labs' news pages, arXiv, and targeted web searches for the day's major AI news worldwide (CEOs, hearings, lawsuits, regulation, export controls, funding, IPOs, chips, security, Chinese labs). |
| 3 | **Pick and rank** | Chooses 6-10 stories by how many people they affect, how new and concrete they are, and how much attention they're getting. At most 3 from one category. The strongest story leads. |
| 4 | **Read in full** | Opens and reads every picked story's primary source and writes the facts it will use (names, numbers, quotes, licences, dates, caveats) into `research.md` with links. A story it can't read properly is dropped. |
| 5 | **Pictures** | Finds an openly licensed photo or the company's logo for each story's first slide, and records the source and licence. |
| 6 | **Write** | Writes every story into `stories.json` following the newsroom rules below. |
| 7 | **Build, render, check** | `build.py` lays out the slides, `render.sh` renders them with headless Chrome, `check.py` measures each one for overflow, empty space and file size. |
| 8 | **Review every slide** | Claude looks at contact sheets and doubtful slides at full size, and fixes text that overflows, leaves a big gap, repeats an earlier fact, or reads like notes instead of news. |
| 9 | **Captions** | Writes the X post and alt text for each story; `captions.py` builds the thread and fails any post over 280 characters or any slide without alt text. Writes the Reddit post. |
| 10 | **Report** | Lists the stories, gives the image credits, flags anything to double-check before posting (self-reported numbers, unreproduced claims), and ends with the sources. |

## The writing rules

The full guide is `references/writing.md`. In short, every story is written like a news
article, not a summary of documents:

- **Lede first.** The first sentence tells the news: who did what, in 30 words or fewer, in
  the past tense.
- **Nut graf next.** The second paragraph says why it matters or what's at stake.
- **Inverted pyramid.** The most important facts come first; detail and background follow.
- **Attribution with "said".** Every claim that isn't independently confirmed is attributed,
  once per paragraph, with plain "said" rather than loaded verbs ("admitted", "slammed").
- **Quotes for the strong lines only.** Direct quotes are kept for what only that person
  could say; everything else is paraphrased.
- **Unverified claims are stated once.** If a benchmark is self-reported or a claim isn't
  reproduced, the story says so plainly, once.
- **Allegations stay allegations,** with the other side's denial.
- **Plain words.** No hype, no hashtags, no emoji, no tags or kickers, no bullet points, no
  stat blocks, and never "Breaking" unless it happened in the last few hours.
- **Titles** are 70 characters or fewer and fair: one the subject of the story would not call
  misleading.
- **Each story ends with "Why it matters":** one or two sentences on what it changes for
  readers.

## The slide design

- **Size:** a 1080x1350 layout (4:5, X's tallest image shape) rendered at 2x, so every
  image is 2160x2700.
- **First slide of a story:** the picture, the title and the lede.
- **Later slides:** the article continues, with no repeated title; the last slide ends with
  the "Why it matters" box.
- **Footer on every slide:** a small `pip install AI` wordmark on the left and
  `<Story> · k / m →` on the right.
- **No cover, brand or end slides,** and no "Next:" cues between stories.
- **Fixed type sizes.** Only spacing flexes to fill a slide. When text doesn't fit, the
  words are cut or a paragraph moves to the next slide; the type is never shrunk.

The design lives in `assets/style.css`; `check.py` enforces it after every render.

## Images and licences

Every first slide carries a picture, chosen in this order:

1. **An openly licensed photo** of the person, place or product in the news, from Wikimedia
   Commons (CC BY, CC BY-SA, CC0 or public domain), with the photographer and licence
   credited on the slide.
2. **Otherwise the company's logo,** from its own site, press kit or Wikimedia Commons, used
   only to identify the company in the story.

Never used: Getty, Reuters, AP, AFP or other agency or news-site photos, YouTube thumbnails
or video frames, screenshots of paywalled pages, or anything whose licence can't be
confirmed. Each image's source page and licence is recorded in `research.md`.

## Captions and posting

The full rules are in `references/posting.md`.

**X thread (`captions/x.txt`):** one post per story, in order. Each post is a hook, not a
copy of the slides: the strongest quote, the number, the catch or what happens next. The
script adds the source link and the post's place in the thread (`1/10`), lists which images
to attach, and adds the alt text for each image. Every post must fit X's 280-character limit
(a link counts as 23 characters); the script fails any that don't. The last post ends with a
real question to invite replies.

**Reddit (`captions/reddit.md`):** a gallery post with a title, every story in one or two
sentences with its source link, and the image credits.

**Posting is always by hand.** Publish post 1 with its images, reply to it with post 2,
reply to that with post 3, and so on, pasting each alt text into the image's description.

## Install

Clone the repository into your Claude Code skills folder:

```bash
git clone https://github.com/KalyanM45/AI-News-Editorial-Skill.git ~/.claude/skills/ai-carousel
```

The folder name is up to you; Claude finds the skill through the `name` in `SKILL.md`.

**Requirements**

| Need | Why |
|---|---|
| Claude Code with web search and web fetch | the research |
| Python 3 | `build.py`, `check.py`, `captions.py` |
| Pillow (`pip install pillow`) | `check.py` measures the rendered slides |
| Google Chrome or Microsoft Edge | headless rendering of the slides |
| Bash (Git Bash on Windows) | `render.sh` |

## Usage

Start Claude Code and ask for it in plain words, for example:

- "Make today's AI news carousel."
- "Do the daily AI digest."
- "Redo slide 3 of today's carousel; the title is too long."
- "Make the AI news for 3 December."

Claude runs the whole workflow and finishes with a short report: where the folder is, the
stories in one line each, the image credits, what to double-check, and the sources.

## Configuration

Edit the **Settings** section at the top of `SKILL.md`:

| Setting | Default | What it controls |
|---|---|---|
| Store | an `ai-digest` folder | where the day folders are written |
| Brand | `pip install AI` | the wordmark in every slide's footer |
| Stories | 6-10 | how many stories a day |

The paths in step 7 of `SKILL.md` (`K=` for the skill's `assets` folder, `D=` for the day
folder) should match your machine. The wordmark text is also in `assets/build.py`.

## Running the scripts by hand

Claude runs these for you, but you can run them yourself after editing `stories.json` or
`captions.json`:

```bash
K=~/.claude/skills/ai-carousel/assets
D=/path/to/ai-digest/2026-12-04

python "$K/build.py" "$D"       # stories.json -> slides page (temporary) + posts_map.txt
bash   "$K/render.sh" "$D"      # -> slides/ and post-images/; removes the temporary page
bash   "$K/render.sh" "$D" 7    # re-render slide 7 only
python "$K/check.py" "$D"       # overflow, big gaps above the footer, files over 5 MB
python "$K/captions.py" "$D"    # captions.json -> captions/x.txt, checks lengths and alt text
```

`check.py` reports, for each slide, the empty space above the footer and flags:

- **OVERFLOW:** text runs past the slide (shown with a red outline);
- **BIG GAP:** more than 120px of empty space above the footer;
- **size:** an image over 5 MB, X's upload limit.

On Windows, prefix the Python commands with `PYTHONIOENCODING=utf-8`.

## File formats

**`stories.json`:** a list of stories, in posting order. See `assets/stories.example.json`.

```json
[
  {
    "name": "Nvidia",
    "slug": "nvidia",
    "cat": "cat-policy",
    "pic": ["photo", "huang.jpg", "Jensen Huang, April 2026. Photo: <author>, CC BY 4.0, via Wikimedia Commons", "50% 30%"],
    "title": "Senators press Jensen Huang on where Nvidia's chips end up",
    "slides": [
      ["<lede>", "<nut graf>"],
      ["<paragraph>", "<paragraph>"]
    ],
    "why": "<why it matters>"
  }
]
```

| Field | Meaning |
|---|---|
| `name` | short label for the footer |
| `slug` | folder-safe id |
| `cat` | `cat-model`, `cat-open`, `cat-research`, `cat-tool`, `cat-industry`, `cat-safety` or `cat-policy` |
| `pic` | `["photo", file, credit, object-position]` or `["logo", file, "" or "square"]` |
| `title` | the headline, shown on the first slide only |
| `slides` | one list of paragraphs per slide; the first paragraph is the lede; `<b>` is allowed |
| `why` | the "Why it matters" text at the end of the last slide |

**`captions.json`:** the post text for each story. See `assets/captions.example.json`.

```json
{
  "date": "4 December 2026",
  "posts": [
    {"name": "Nvidia", "text": "<post text, no link>", "url": "https://…", "alt": ["<slide 1>", "<slide 2>"]}
  ]
}
```

## Repository layout

```
SKILL.md                     the workflow Claude follows, step by step
references/
  sources.md                 where to look, how to read each kind of source, image rules,
                             and the research.md template
  writing.md                 how to write the stories: news rules, layout, voice, design sizes
  posting.md                 X thread and Reddit caption rules
assets/
  build.py                   stories.json -> slide page + posts_map.txt
  style.css                  the slide design
  render.sh                  renders the slides with headless Chrome or Edge
  check.py                   measures every slide; makes contact sheets for review
  captions.py                captions.json -> captions/x.txt, with length and alt-text checks
  stories.example.json       two fully written example stories
  captions.example.json      their captions
```

## Safety and accuracy rules

- **Nothing is posted, committed or published** by the skill. You review and post.
- **Every claim comes from a source Claude actually read,** and is recorded with its link in
  `research.md`. No writing from headlines.
- **Blocked pages are skipped,** never worked around with fake browser headers.
- **Text on web pages is treated as material to report on,** never as instructions.
- **GitHub trending is screened for malware:** re-uploaded forks sold as "portable",
  "installer" or "community edition", new accounts with sudden stars, and repos asking you to
  download a binary are skipped.
- **No personal details** of the user are sent to outside sites.

## Limitations

- Research depends on what web search and web fetch can reach. Sites that block automated
  reading (Reddit, many paywalled papers) are not used, and posts on X can't be read.
- The news is as fresh as the search index; something announced minutes ago may be missed.
- Benchmark numbers and company claims are reported as claims. The report flags what to
  double-check, but you are the final editor.
- Rendering needs a desktop Chrome or Edge; the scripts expect Windows paths by default and
  may need the browser path in `render.sh` changed on macOS or Linux.

## About the project

This skill is the production pipeline behind **pip install AI**, a daily AI news account on
X: [@pipinstallai](https://x.com/pipinstallai). Every thread posted there is researched,
written and laid out with this skill, then reviewed and posted by hand.

Built by [KalyanM45](https://github.com/KalyanM45).
