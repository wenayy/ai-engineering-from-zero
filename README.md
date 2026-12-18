# AI Engineering from Zero

A beginner-friendly, first-principles field guide to building production AI systems: retrieval and RAG, hybrid search, agents, evaluations, cost and latency. Every idea starts from the plain meaning of the word, then the exact technical meaning, an analogy and a memory trick, and every claim links to the original source.

**Live site:** https://ai-engineering-from-zero.pages.dev

The whole guide is a single static page with no framework, no build step at runtime and no tracking.

## What's inside

| Section | What it covers |
| --- | --- |
| **Foundations** | How an LLM works, tokens and the context window, prompting techniques |
| **Search and RAG** | Embeddings, BM25, hybrid search with Reciprocal Rank Fusion, chunking, Contextual Retrieval, reranking, agentic search |
| **Agents** | Tool use and MCP, workflows vs agents, multi-agent systems, context engineering, tool design |
| **Evals** | Error analysis, criteria drift, LLM-as-judge and its biases, pass@k vs pass^k |
| **Production** | Prompt caching (with a live cost calculator), batching, model routing, latency, guardrails, observability, and Perplexity's intelligence architecture |
| **Before vs after** | Every measured improvement from the sources in one table |
| **Lessons from the field** | Real problems teams hit and how they fixed them |
| **Interview terms** | 53 terms, each with the word's meaning, the exact definition, a memory trick and likely interview questions with short answers |
| **Most asked questions** | 24 interview questions ranked by how many of eight public collections include them, each with a model answer, what the interviewer is checking and a link to the lesson |
| **Real interview experiences** | Nine self-reported interview loops and four aggregate studies, with recurring patterns and a four-week prep plan |
| **Concept map** (`map.html`) | Every core concept on one visual page: a diagram of one request moving through a production AI system, 66 clickable concepts with meanings, memory hooks and links, 16 small mechanism diagrams and the measured before/after results |
| **Glossary, reading plan, courses, sources** | A 4-week reading order, the free courses the labs publish, and every source grouped |

In numbers: 23 lessons, 12 original diagrams, 13 before/after bar charts, 43 glossary entries, 53 interview terms, 24 ranked interview questions and 9 interview experiences. Every lesson opens with a box that defines each term it uses, so definitions repeat on every read.

## Project structure

```
src/                 Page sections, assembled in file-name order
  01-head.html         Document head, styles, hero and navigation
  02-foundations.html  Lessons 1-3
  03-search.html       Lessons 4-10
  04-agents.html       Lessons 11-15
  05-evals.html        Lessons 16-19
  06-production.html   Lessons 20-23
  07-wall.html         Before/after results and field lessons
  075-interview.html   Interview terms (generated, see below)
  076-asked.html       Most asked interview questions (generated)
  077-experiences.html Real interview experiences (generated)
  08-end.html          Glossary, reading plan, courses, sources, scripts
map/                 The visual concept map (public/map.html)
  data.js              The 66 concepts: meaning, memory hook, key number, links
  hero.py              Draws the request-flow diagram
  gallery.py           Draws the small mechanism diagrams
  page.html            Page template, styles and script
  build.py             Builds public/map.html
scripts/
  build.sh             Concatenates src/ into public/index.html
  build_terms.py       Generates src/075-interview.html from structured term data
  build_prep.py        Generates src/076-asked.html and src/077-experiences.html
  add_word_boxes.py    Inserts the per-lesson definition boxes into src/ (idempotent)
public/
  index.html           The built site (committed, so hosting needs no build step)
  map.html             The built concept map
  _headers             Security and caching headers for Cloudflare Pages
```

## Working on it locally

```sh
# Regenerate the interview terms section after editing scripts/build_terms.py
python3 scripts/build_terms.py

# Regenerate the interview questions and experiences sections
python3 scripts/build_prep.py

# Rebuild the concept map after editing anything in map/
python3 map/build.py

# Refresh the definition boxes after editing any lesson
python3 scripts/add_word_boxes.py

# Rebuild the page
sh scripts/build.sh

# Preview at http://localhost:8000
python3 -m http.server 8000 --directory public
```

Edit the files in `src/` (or the term data in `scripts/build_terms.py`), rebuild, and commit both the source and `public/index.html`.

## Deploying to Cloudflare Pages

The site is plain static files, served from `public/` by Cloudflare Pages at https://ai-engineering-from-zero.pages.dev.

To deploy a new version after rebuilding:

```sh
npx wrangler pages deploy public --project-name ai-engineering-from-zero
```

## Sources and credits

The content is an explanation and synthesis of public engineering writing from Anthropic, OpenAI, Perplexity and practitioners such as Hamel Husain, Eugene Yan, Jason Liu, Chip Huyen, Simon Willison and the authors of *What We Learned from a Year of Building with LLMs*. Every section links to the original posts, and the full list is in the **Sources** section of the page. Figures and quotes belong to their authors. All diagrams and charts in this guide are original drawings; no images were copied from the sources.
