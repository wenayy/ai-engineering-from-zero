"""Add a "Words in this lesson" box to every lesson and reference section.

Each box lists, in the order they first appear, every technical term the lesson uses,
with its full form and a short plain-English definition. Terms are repeated in every
lesson that uses them on purpose, so rereading drills the definitions in.

The script is idempotent: it removes boxes it added before and adds fresh ones.
Run from the repository root after editing src/:  python3 scripts/add_word_boxes.py
"""
import glob
import html
import os
import re

SRC = os.environ.get("SRC_DIR", "src")

# (term shown, regex to detect it in the visible text, definition). Regexes ignore case unless they start with (?-i).
TERMS = [
    ("LLM", r"(?-i)\bLLMs?\b", "Large Language Model. A big program trained to predict the next token of text; ChatGPT and Claude are LLMs."),
    ("Token", r"\btokens?\b", "A small piece of text, about ¾ of an English word. Models read, write and charge per token."),
    ("Tokenizer", r"\btokeni[sz]", "The tool that cuts text into tokens."),
    ("Context window", r"context window", "The most tokens a model can see in one request: instructions + history + documents + its answer."),
    ("Prompt", r"\bprompts?\b", "Everything you send the model: instructions, examples and data."),
    ("System prompt", r"system prompt", "Standing instructions sent before the conversation; the model's job description."),
    ("Few-shot", r"few-shot", "Putting a few worked examples (shots) in the prompt so the model copies the pattern."),
    ("Chain of thought", r"chain[- ]of[- ]thought|(?-i:\bCoT\b)", "Letting the model reason step by step before the final answer."),
    ("Temperature", r"\btemperature\b", "A setting for randomness: near 0 = stable, same answer; high = more variety."),
    ("Embedding", r"\bembed(ding|dings|ded)?\b", "A list of numbers that stands for a text's meaning. Similar meaning = nearby numbers."),
    ("Vector", r"\bvectors?\b", "Just a list of numbers. Vector search = search by comparing embeddings."),
    ("Cosine similarity", r"\bcosine\b", "A score from -1 to 1 of how much two embeddings point the same way. Near 1 = same meaning."),
    ("Semantic", r"\bsemantic\b", "About meaning, not exact spelling. Semantic search finds \"car\" when you type \"vehicle\"."),
    ("Lexical", r"\blexical\b", "About the exact words and spelling. Lexical search = keyword search."),
    ("Index", r"\bindex(es|ed|ing)?\b|\bindices\b", "A pre-built lookup structure that makes search fast, like the index at the back of a book."),
    ("Vector database", r"vector (database|store|db|index)", "A store built to find the nearest embeddings to a query quickly."),
    ("Query", r"\bquer(y|ies)\b", "The question or search words sent to a search system."),
    ("BM25", r"(?-i)\bBM25\b", "Best Match 25. Classic keyword search: scores a document higher when it contains the query's rare words, without over-rewarding repeats."),
    ("TF-IDF", r"(?-i)TF-IDF", "Term Frequency × Inverse Document Frequency: a word counts more if it's frequent in this document but rare overall."),
    ("Hybrid search", r"\bhybrid\b", "Run keyword search (BM25) and meaning search (vectors) together, then merge the two lists."),
    ("RRF", r"(?-i)\bRRF\b", "Reciprocal Rank Fusion. Merge ranked lists: each item gets 1 ÷ (60 + its position) points from each list; add them up and sort."),
    ("Rank", r"\branks?\b|\branked\b|\branking\b", "Position in a results list. Rank 1 = the top result."),
    ("Chunk", r"\bchunk(s|ing|ed)?\b", "A small piece cut from a document so search can return just the relevant part."),
    ("Top-k", r"\btop[- ](k|\d+)\b", "The first k results of a search. Top-20 = the 20 best matches."),
    ("Reranker", r"\brerank(er|ers|ing|ed)?\b", "A second, more careful model that re-scores the best search results by reading the question and each result together."),
    ("RAG", r"(?-i)\bRAG\b", "Retrieval-Augmented Generation. Fetch relevant text first, add it to the prompt, then let the model write the answer."),
    ("Retrieval", r"\bretriev(al|e|ed|ing)\b", "Fetching the pieces of text that match a question."),
    ("Contextual Retrieval", r"contextual retrieval", "Anthropic's method: before indexing, add a short note to each chunk saying where it sits in its document."),
    ("Recall", r"\brecall\b", "Of all the right items, how many did the search find? Found-right ÷ all-right."),
    ("Precision", r"\bprecision\b", "Of the items returned, how many are right? Right-returned ÷ all-returned."),
    ("NDCG", r"(?-i)\bNDCG\b", "Normalised Discounted Cumulative Gain: a 0-to-1 score of ranking quality that gives more credit to good results near the top."),
    ("BLEU", r"(?-i)\bBLEU\b", "A 0-to-100 score of how closely a translation matches reference translations word for word."),
    ("Hallucination", r"\bhallucinat", "A fluent, confident answer that isn't supported by facts or the given sources."),
    ("Faithfulness", r"\bfaithful(ness)?\b|\bgrounded(ness)?\b", "Every claim in the answer is backed by the provided sources."),
    ("Fine-tuning", r"fine-tun", "Training an existing model further on your examples to change how it behaves."),
    ("Agent", r"\bagents?\b|\bagentic\b", "An LLM that chooses its own next step in a loop: think, call a tool, read the result, repeat."),
    ("Workflow", r"\bworkflows?\b", "A fixed path of LLM calls and code written in advance; the model doesn't choose the steps."),
    ("Tool call", r"\btool[- ](use|call|calls|calling)\b|function call", "The model asks your code to run a function (search, send, calculate); your code runs it and returns the result."),
    ("MCP", r"(?-i)\bMCP\b", "Model Context Protocol. An open standard for plugging tools and data into AI apps, like USB-C for AI tools."),
    ("Subagent", r"\bsub-?agents?\b|multi-agent", "A helper agent with its own fresh context, started by a lead agent to do one part of a task."),
    ("Context engineering", r"context engineering", "Choosing exactly which tokens the model sees at each step: instructions, tools, history, data."),
    ("Compaction", r"\bcompact(ion|ing|ed)?\b", "Summarising a long conversation so the agent can continue in a fresh, shorter context."),
    ("Eval", r"\bevals?\b|\bevaluation\b", "An automated test that checks AI outputs against expected answers or rules."),
    ("Error analysis", r"error analysis", "Reading real outputs, tagging what went wrong, and counting the failure types."),
    ("LLM-as-judge", r"llm-as-(a-)?judge|\bjudges?\b", "Using an LLM with a scoring rule to grade another model's answers. Check it against human labels first."),
    ("pass@k", r"pass@", "Chance that at least one of k tries succeeds."),
    ("pass^k", r"pass\^", "Chance that all k tries succeed: a measure of consistency."),
    ("Regression", r"\bregressions?\b", "Something that used to work and now doesn't, after a change."),
    ("Trace", r"\btraces?\b|\btracing\b", "A record of one request from start to end: prompts, tool calls, outputs, tokens, time."),
    ("Observability", r"\bobservability\b", "Being able to see what your system is doing from its traces, metrics and logs."),
    ("Latency", r"\blatency\b", "Delay: how long the user waits for a response."),
    ("TTFT", r"(?-i)\bTTFT\b|time to first token", "Time To First Token: the wait before the first word of the answer appears."),
    ("p95", r"(?-i)\bp(50|95|99)\b", "95th percentile: 95% of requests finish within this time. p50 = the middle (typical) request."),
    ("Throughput", r"\bthroughput\b", "How much work gets done per second (tokens or requests)."),
    ("Prompt caching", r"\bcach(e|ed|es|ing)\b", "Reusing the saved work for an identical prompt start (prefix), which makes repeat calls cheaper and faster."),
    ("Prefix", r"\bprefix(es)?\b", "The beginning part of a prompt. Caching only works if the prefix is exactly the same."),
    ("Batch API", r"\bbatch(es|ing|ed)?\b", "Sending many requests to be processed later (within hours) for about 50% off."),
    ("Routing", r"\brout(ing|er|ers)\b|routellm", "Sending each request to the cheapest model that can handle it."),
    ("Guardrail", r"\bguardrails?\b", "A check around the model: on input, on tool permissions, or on output."),
    ("Prompt injection", r"prompt injection|\binjection\b", "Hidden instructions inside content the model reads (a web page, email, file) that it then follows."),
    ("Lethal trifecta", r"lethal trifecta", "Private data + untrusted content + a way to send data out, in one agent: the setup that lets attackers steal data."),
    ("Structured output", r"structured output|(?-i:\bJSON\b)", "Making the model answer in a fixed machine-readable shape, such as JSON that matches a schema."),
    ("Schema", r"\bschemas?\b", "A description of the exact shape data must have (field names and types)."),
    ("API", r"(?-i)\bAPIs?\b", "Application Programming Interface: the way one program asks another program for something."),
    ("Pipeline", r"\bpipelines?\b", "A chain of steps where each step's output feeds the next."),
    ("Baseline", r"\bbaseline\b", "The starting number you compare every change against."),
    ("Ablation", r"\bablation\b", "Removing one part at a time to see how much each part helps."),
    ("A/B test", r"a/b test", "Showing version A to some real users and B to others, then comparing results."),
    ("HyDE", r"(?-i)\bHyDE\b", "Hypothetical Document Embeddings: have the model write a fake answer and search with that instead of the question."),
    ("ELSER", r"(?-i)\bELSER\b", "Elastic Learned Sparse EncodeR: Elastic's own model that expands documents into weighted keywords."),
    ("Orchestrator", r"\borchestrat", "The lead agent or code that splits a task and hands parts to workers."),
    ("RISC", r"(?-i)\bRISC\b", "Reduced Instruction Set Computer. For agents: a few simple tools the model combines itself."),
    ("CISC", r"(?-i)\bCISC\b", "Complex Instruction Set Computer. For agents: many big, special tools."),
    ("Code Mode", r"code mode", "The model writes one small program that calls many tools with loops and if/else, instead of calling tools one at a time."),
    ("Runtime", r"\bruntime\b", "The place where code actually runs; here a sealed sandbox where the agent's program runs safely."),
    ("Memory wall", r"memory wall", "Processors got faster much quicker than memory, so memory became the bottleneck. For agents: the context window is the small, costly layer."),
    ("Locality", r"\blocality\b", "Keeping work close to the data (in place) and reusing recent work (in time)."),
    ("Cache hit rate", r"hit rate", "The share of tokens that reuse saved work instead of being computed again."),
    ("Amdahl's law", r"amdahl", "How much a whole job speeds up when only part of it gets faster: 1 ÷ ((1 − h) + h ÷ s)."),
    ("Decider model", r"decider", "A small, cheap model that answers easy yes/no checks so the big model is called only when needed."),
    ("Harness", r"\bharness\b", "The code around a model that runs the loop, tools, memory and checks."),
    ("KV cache", r"(?-i)\bKV cache", "Key-Value cache: saved attention work for earlier tokens so the model doesn't redo it for each new token."),
]

TAG = re.compile(r"<[^>]+>")
BOX_RE = re.compile(r'<div class="box words" data-auto="words">.*?</div></dl></div>\n?', re.S)


def visible(fragment):
    fragment = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", fragment, flags=re.S)
    return html.unescape(TAG.sub(" ", fragment))


def compile_term(rx):
    flags = 0
    if rx.startswith("(?-i)"):
        rx = rx[5:]
    else:
        flags = re.I
    return re.compile(rx, flags)


COMPILED = [(name, compile_term(rx), d) for name, rx, d in TERMS]


def box(text, title):
    found = []
    for name, rx, d in COMPILED:
        m = rx.search(text)
        if m:
            found.append((m.start(), name, d))
    if not found:
        return ""
    found.sort()
    items = "".join(f"<div><dt>{html.escape(n)}</dt> <dd>= {html.escape(d)}</dd></div>" for _, n, d in found)
    return (f'<div class="box words" data-auto="words"><h4>{html.escape(title)}</h4>'
            f'<dl>{items}</dl></div>\n')


def process(path):
    s = open(path).read()
    s = BOX_RE.sub("", s)
    out, pos, n = [], 0, 0
    # lessons: insert after the word line if present, else after the heading
    for m in re.finditer(r'<article class="lesson[^"]*" id="[^"]+">.*?</article>', s, re.S):
        block = m.group(0)
        anchor = re.search(r'<p class="word">.*?</p>\n?', block, re.S) or re.search(r'<div class="lhead">.*?</div>\n?', block, re.S)
        b = box(visible(block), "Words in this lesson (read them every time)")
        if b and anchor:
            block = block[:anchor.end()] + b + block[anchor.end():]
            n += 1
        out.append(s[pos:m.start()]); out.append(block); pos = m.end()
    out.append(s[pos:])
    s = "".join(out)
    # reference sections: one box after the intro line
    for sid in ("beforeafter", "field", "asked", "experiences"):
        m = re.search(rf'<section class="band[^"]*" id="{sid}">.*?</section>', s, re.S)
        if not m:
            continue
        block = m.group(0)
        intro = re.search(r'<p class="mute">.*?</p>\n?', block, re.S) or re.search(r'<div class="part">.*?</div>\n?', block, re.S)
        b = box(visible(block), "Words used in this section")
        if b and intro:
            block = block[:intro.end()] + b + block[intro.end():]
            s = s[:m.start()] + block + s[m.end():]
            n += 1
    open(path, "w").write(s)
    return n


total = sum(process(p) for p in sorted(glob.glob(os.path.join(SRC, "*.html"))))
print("word boxes:", total)
