# Writing the stories

The reader is a developer or AI-curious person scrolling on a phone. Each story is a short
news article, as a good newspaper would print it: the news first, plain words, every claim
sourced. It runs across 2-4 slides, which the reader swipes like pages of one article.

## How a story is laid out (fixed by `assets/build.py`)

| Slide | What's on it |
|---|---|
| First | picture (photo or logo) · title · **lede** (larger) · 1-2 more paragraphs |
| Middle | the article continues: 3-4 paragraphs, no title |
| Last | the last paragraphs, then the **Why it matters** box |
| Every slide | footer: `pip install AI` at left, `<Story> · k / m →` at right |

No tags, kickers, labels, bullets, numbered lists, big-number panels or stat blocks:
numbers stay inside sentences. One `<b>` phrase at most per paragraph, only for the fact a
reader would underline.

## Report the news; don't summarise documents
The commonest failure is text that reads like a summary of what pages said ("Hugging Face
says … It says … The README describes …"). Write as a reporter filing a story (sources: GMU
Writing Center, CJR Language Corner, Poynter and NPR on the nut graf):

- **Lede = action, past tense, ≤ 30 words.** Who did what, and when, with the detail that
  makes it news: "Alibaba released Qwen 4 on Friday, an open model that reads text, images
  and video and holds a million tokens of context." Not "Alibaba has a new model that,
  Hugging Face says, …".
- **Nut graf (the next paragraph):** why this matters now, or the context a reader needs
  (who is involved, what came before).
- **Inverted pyramid:** then facts from most to least important. No essay conclusion: end
  with what happens next (a date, a vote, a release). The "Why it matters" box does the rest.
- **State documented facts directly.** Specs, prices, dates and licences from the maker's
  own release are facts: "It comes under Apache 2.0." Attribute **claims**: performance,
  revenue, motives, accusations ("Cognition said its run-rate…").
- **Attribution: "said", past tense,** once per paragraph per source, after the subject or
  at the end of the sentence ("…, McCormick said."). Never stack "X says … it says …".
  "told" when there's an audience. "According to" equals "said"; use it sparingly.
  No loaded verbs: insisted, admitted, claimed, conceded (unless it literally was one).
  Never "reportedly" or unnamed "experts".
- **Quotes for the strong lines only:** a striking phrase, an accusation, a promise. Paraphrase
  routine facts. Quotes are exact; any word you add goes in [square brackets].
- **Names:** full name and role on first mention ("Sen. Elizabeth Warren"), last name after.
- **Say "unverified" once, as a fact:** "The figures are Cognition's own and have not been
  independently checked." Not a hedge on every sentence.
- **Allegations** stay allegations, with the denial: "Huang denies lying, and no charges have
  been filed."
- **Transitions carry content:** "The catch is memory.", "The inquiry now moves to the
  government.", "Investors are paying for growth." Never "Also," or "In other news".

## Titles: hook, but never a false positive
The title makes the reader want the lede **and** survives a fact-check by the person who
made the thing. ≤ 70 characters, 2-3 lines on the slide, no full stop.

Ways to hook: the surprising number (*A 748B model ran on one gaming GPU. There's a catch*),
the tension (*Senators press Jensen Huang on where Nvidia's chips end up*), the honest gap
(*MiniMax claims a 2.74-trillion-parameter model no one can test yet*).

Never: claim more than the source ("beats GPT" when it beat it on one benchmark), drop the
caveat to make the hook work, state a company's claim as fact, vague teasers ("You won't
believe…", "This changes everything"), superlatives nobody checked, or numbers rounded up
to sound bigger. Use a non-breaking hyphen (`‑`, U+2011) where a split would look wrong.

## Story depth
Every story gets **2-4 slides**, one X post each (4 images per post). Give the whole story,
not a teaser: what happened, how it works or came about, the numbers, the catch, what's next.
- **2 slides:** the news and context; then the detail, the catch and what's next.
- **3 slides:** the news; how it works and the numbers; the catch, availability, what's next.
- **4 slides:** the lead story only (e.g. a hearing: the news; the key exchange; more
  quotes; what happens next).
- Never repeat a fact from an earlier slide. If the source has only enough for 2, write 2.
- A heavy day: drop the weakest story before squeezing a strong one.

What the article must answer: what happened and when; who, and how; the detail a reader
would underline (number, name, quote); the catch (who says so, what isn't proven, what's
missing); what happens next; why it matters (the box). If it can't, read more.

## Fitting the slides
Type sizes are fixed; never change them to fit. The build script only flexes spacing
(tighter down to 0.6, wider up to 1.6). Words are the lever:
- About **90-130 words per later slide**, 3-4 paragraphs of 1-3 sentences. The first slide
  holds the title, a 25-35-word lede and one or two short paragraphs below the picture.
- **Overflow** (red outline): cut a secondary number, a second example or a long list of
  names (keep two), or move the last paragraph to the next slide. Never cut the catch or
  what happens next.
- **Big gap** above the footer: add a real fact from the source (a date, who decided, a
  figure, what it doesn't cover), or move a paragraph back from the next slide. Never padding.
- Read each slide at full size: nothing touching the footer, no one-word last line.

## Why it matters
1-2 sentences, 15-30 words. A consequence, not a compliment: say who gains or loses what.
- ✗ `This is a huge step for open AI.`
- ✓ `Long context and video usually mean a paid API. This one runs on your own hardware.`
When it's unproven, say what would prove it.

## Voice: a senior newspaper editor
- One fact per sentence; sentences of 8-25 words. Read it aloud: if it needs a second breath, split it.
- Active voice, strong verbs: *Senators questioned Huang*; *rose 8%*.
- Concrete over abstract: *14,000 engineers at Citi*, not *major enterprise adoption*.
- Cut words that add nothing: *very, really, actually, basically, in order to, it is worth
  noting that, the fact that, currently, significant, various, a number of*.
- No throat-clearing: never *In a move that…*, *In today's fast-moving AI world…*.
- Easy English; one technical term per slide at most, explained in the same sentence:
  *the KV cache (the model's working memory)*.
- Never restate the title in the text, or the text in "Why it matters".

| ✗ Padded | ✓ Edited |
|---|---|
| It is out now under Apache 2.0, which means that anyone can use it. | It comes under Apache 2.0. |
| The company has announced that it has raised over $3 billion in new funding. | It raised more than $3 billion. |
| This could potentially have significant implications for developers. | (cut, or say the actual consequence) |

## Words
- Plain English: *uses*, not *leverages*; *shows*, not *demonstrates*.
- Never: game-changer, revolutionary, groundbreaking, insane, mind-blowing, unleash,
  supercharge, "the future of", "everything changes", "killer", emoji.
- Numbers exactly as the source states them; keep its units (GiB vs GB).
- No URLs or source names in footers; sources go in the captions.
- Pick British or American spelling per carousel and stick to it.

## Design (fixed in `assets/style.css`)
Paper `#F5F1E8`, ink `#121110`, one colour per category (`cat-*`): the top strip, the rule
over the title, the "AI" in the wordmark, the footer label and the box edge.

| Element | Font | px at 1080 wide |
|---|---|---|
| Title | Fraunces 700 | 58 |
| Lede | Inter 500 | 39 |
| Body | Inter 400, `<b>` 700 | 37 |
| Why it matters | label JetBrains Mono 700 caps 21 / text Inter 600 | 33 |
| Photo credit | Inter 400, on the photo | 17 |
| Footer | JetBrains Mono 700 | 22 |

## Self-check before rendering
- Can you point to the line in `research.md` behind each claim? If not, cut it.
- Would the maker of the thing agree the title is fair?
- Does each story read as one article from lede to "Why it matters"?
