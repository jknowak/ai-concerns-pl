# ai-concerns-pl

*Co zwykli Polacy piszą i pytają o sztuczną inteligencję — z komentarzy do klastrów tematów i pytań do FAQ.*

A Python pipeline that mines what Polish lay internet users say and ask about AI. The goal is to understand their real concerns and questions so that answers and FAQs can be written for them. Sources: YouTube comments, Reddit (Polish subreddits) and Bluesky (posts tagged Polish). More are planned (see Roadmap).

## Headline findings (current run)

3 sources (60 YouTube videos, 150 Reddit threads from 9 Polish subreddits, ~4.8k Bluesky posts + 133 reply threads) → 43,851 texts → 38,236 kept after cleaning → 17,413 about AI → 36 themes covering 52% of those texts (the rest is clustering noise).

| Topic | Share of clustered texts |
|---|---|
| Jobs / economy | 18.8% |
| Other (quips, wordplay, meta) | 18.0% |
| Everyday use | 14.5% |
| Creativity / art | 13.1% |
| Capabilities / hype | 10.4% |
| Misinformation / deepfakes | 8.0% |
| Regulation / politics | 7.2% |
| AI safety / x-risk | 4.4% |
| Health | 3.7% |
| Big Tech power | 2.0% |

Top 5 themes by size:

1. Loose cynical quips about AI
2. ChatGPT in daily life: useful but unreliable
3. Poland's place in the AI race
4. AI job loss will collapse consumer demand
5. Will AI take our jobs?

Adding Reddit and Bluesky shifted the mix away from the YouTube-only run (where jobs and x-risk were ~30% each): art, everyday use and deepfakes now show up as their own themes. Check the "Sources" column per theme in the report; some themes are mostly one platform.

![Each platform talks about a different side of AI](out/charts/platforms.png)

Full results: [out/report.pdf](out/report.pdf) · [out/report.md](out/report.md) · [out/clusters.csv](out/clusters.csv)

## Pipeline

```mermaid
flowchart LR
  A[collect<br>YouTube · Reddit · Bluesky] --> B[clean<br>anonymise, dedupe,<br>Polish only]
  B --> C[classify<br>Claude Haiku:<br>about AI?]
  C --> D[cluster<br>multilingual embeddings<br>UMAP + HDBSCAN]
  D --> E[label<br>Claude Opus: themes<br>+ inferred questions]
  E --> F[report<br>md / csv / pdf<br>+ charts]
```

## Setup

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install torch --index-url https://download.pytorch.org/whl/cpu   # optional, CPU build
pip install -r requirements.txt
cp .env.example .env    # then fill in YOUTUBE_API_KEY and ANTHROPIC_API_KEY (Reddit and Bluesky need no keys)
```

The PDF stage needs headless Google Chrome (`google-chrome` on PATH).

## Usage

```bash
python run.py all                # everything
python run.py collect            # or one stage: collect | clean | classify | cluster | report | pdf
python run.py collect --source reddit,bluesky   # only some collectors
python run.py classify --yes     # approve a Claude stage whose estimate exceeds the budget
```

Any Claude stage whose estimated cost exceeds `llm.budget_usd` (default $5) aborts unless you pass `--yes`. Raw API responses are cached, so re-runs are cheap.

## Configuration (`config.yaml`)

| Key | Default | Meaning |
|---|---|---|
| `keywords` | 12 Polish queries | YouTube search terms |
| `date_range` | 2024-01-01 → today | Comment date window |
| `sources.youtube.max_videos` | 60 | Videos per run |
| `sources.youtube.max_comment_threads_per_video` | 300 | Top-level threads per video |
| `sources.youtube.max_replies_per_thread` | 50 | Replies per thread |
| `sources.youtube.order` | relevance | `relevance` / `viewCount` / `date` |
| `sources.reddit.subreddits` | Polska, PolskaPolityka, … | Subreddits searched (via Arctic Shift archive) |
| `sources.reddit.keywords` | 7 terms incl. inflected forms | Full-text post search terms |
| `sources.reddit.max_posts` / `min_comments` | 150 / 5 | Most-commented matching posts whose comment trees are pulled |
| `sources.bluesky.keywords` | null (= top-level) | Search terms, `lang=pl` |
| `sources.bluesky.window_days` | 30 | Date-window size (no-login search can't paginate, so ≤100 hits per keyword per window) |
| `sources.bluesky.max_threads` | 150 | Most-replied root posts whose reply threads are pulled |
| `cleaning.min_words` | 5 | Drop shorter texts |
| `cleaning.min_polish_confidence` | 0.5 | Language filter threshold |
| `cleaning.near_dup_threshold` | 0.85 | MinHash Jaccard on word 3-shingles |
| `llm.classifier_model` / `labeler_model` | claude-haiku-5-5 / claude-opus-5-5 | Relevance filter / labelling |
| `llm.budget_usd` | 5.0 | Per-stage cost guard |
| `embedding.model` | paraphrase-multilingual-mpnet-base-v2 | Sentence embeddings |
| `clustering.*` | 15–40 target clusters | UMAP / HDBSCAN settings |
| `report.top_n_questions` | null (= all themes) | How many themes get an expanded section (summary, questions, quotes) |
| `report.quotes_per_cluster` | 4 | Quotes per theme |

## Outputs

- `out/report.md`, `out/report.pdf`: charts, ranked themes, an expanded section per theme (summary, stats, inferred questions, representative quotes with links), caveats
- `out/charts/*.png`: topic shares, topic mix by platform, all themes by size, single-thread concentration
- `out/clusters.csv`: one row per theme
- `data/corpus.sqlite`: anonymised corpus (items, clusters, runs)
- `data/*.log`: per-stage logs

## Data and privacy

The texts are public YouTube comments, Reddit posts/comments (fetched from the [Arctic Shift](https://github.com/ArthurHeitmann/arctic_shift) research archive, since Reddit's own API now requires pre-approved apps) and public Bluesky posts. The repo contains the anonymised corpus (`data/corpus.sqlite`): no author names or channel IDs are stored, and the pipeline strips @handles, e-mail addresses and URLs from text (heuristic regex; open an issue if you spot a leftover handle). The `parent_context` column holds the video title and channel name (public creators), the Reddit post title and subreddit, or the Bluesky root post's link title / opening text. Bluesky item ids are hashed, but Bluesky `url`s necessarily contain the author's DID (that is how bsky.app links work).

Deliberately **not** committed: `data/cache/` (raw API responses, which include author names and IDs), `data/*.npz` (regenerable embeddings), and intermediate files.

Data derived from public comments is shared for research purposes. If you are quoted and want a comment removed, open an issue.

## Costs

About $1.40 of Claude usage and about 600 YouTube API quota units for the 60-video YouTube-only run. Adding Reddit and Bluesky (~31k more texts) cost about $2.40 more ($0.75 Haiku classification + $1.61 Opus labelling). Reddit and Bluesky collection is free but slow (rate limits); everything is cached.

## Limitations

- **Sampling bias.** Videos come from YouTube search for our keywords; this over-represents popular, sensational content and its commenters. Reddit's Polish subreddits skew young, urban and tech-literate; Polish Bluesky is small and skews toward journalists, academics and the liberal left, with many news/marketing accounts. None of it is representative of Poles.
- **Engagement isn't comparable across sources** (likes vs score vs likes); the engagement rank is log-damped, but read it within a source.
- **Per-thread concentration.** Check the "1 thread" column in the report before treating a theme as a general concern.
- **Model judgments.** Relevance (Haiku), clustering (HDBSCAN) and labels (Opus) are model outputs; spot-check quotes against the links.
- **Inferred questions.** They are what the model thinks commenters need to hear, not quotes.

## Roadmap

Wykop (needs API keys), X via xAI, Google Trends, news-site comments (where terms of service allow). Bluesky with an app password would allow deeper (paginated) search.

## License

Code: MIT, see [LICENSE](LICENSE).
