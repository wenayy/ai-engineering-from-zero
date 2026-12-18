"""Generate the "Most asked interview questions" and "Real interview experiences" sections.

Writes src/076-asked.html and src/077-experiences.html. Run from the repository root:
    python3 scripts/build_prep.py
"""
import html
import os

E = html.escape
OUT = os.environ.get("OUT_DIR", "src")

# The eight question collections the ranking counts. A question's score is how many of them list it.
LISTS = [
    ("L1", "AI Engineer Insights, round by round (Nov 2026)", "https://aiengineerinsights.com/blog/ai-engineer-interview-questions/"),
    ("L2", "AI Engineering Insider, 50 RAG questions reported from real loops (Nov 2026)", "https://aiengineeringinsider.substack.com/p/50-rag-interview-questions-reported"),
    ("L3", "LeetCode Discuss, LLM questions a candidate prepared (Sep 2026)", "https://leetcode.com/discuss/post/8539717/llm-interview-questions-i-have-been-prep-qv0z/"),
    ("L4", "Penn Career Services / Aced, 45+ AI engineer questions (Jun 2026)", "https://careerservices.upenn.edu/blog/2026/06/25/45-ai-engineer-interview-questions-answers-2026-guide/"),
    ("L5", "Thousand Miles AI, 10 LLM questions that come up (DEV)", "https://dev.to/thousand_miles_ai/the-llm-interview-cheat-sheet-10-questions-that-actually-come-up-5faa"),
    ("L6", "JobsByCulture, 50+ questions from candidate reports (Jun 2026)", "https://jobsbyculture.com/blog/ai-engineer-interview-questions-2026"),
    ("L7", "Alexey Grigorev, The AI engineering interview process (Sep 2026)", "https://aishippinglabs.com/blog/ai-engineering-interview-process"),
    ("L8", "Rany ElHousieny, an interviewer's questions and follow-ups (Nov 2026)", "https://levelup.gitconnected.com/ai-engineer-interview-questions-what-i-ask-after-the-right-answer-87234e358e4d"),
]

# (topic, question, lists that include it, real loops that reported it, model answer, what they're checking, [(anchor, label)])
QUESTIONS = [
("Your work", "Walk me through an AI project you built.",
 ["L1", "L2", "L6", "L7", "L8"], "Mastercard, LinkedIn, Infineon, Zemoso, Infosys, Distyl, Workday, Sierra",
 "Use four beats. Problem: who had it and why it mattered. Design: the pipeline, and why you chose each part over an alternative. What broke: one real failure and how you found it. Proof: a number before and after (for example, retrieval recall went from 60% to 85% after adding hybrid search).",
 "That you built it yourself and can defend every decision. In almost every reported loop, interviewers dug into the candidate's own projects, often for half the round.",
 [("#whyevals", "Evals"), ("#beforeafter", "Before vs after")]),
("RAG", "RAG or fine-tuning (or just prompting)? When would you use each?",
 ["L1", "L2", "L3", "L4", "L5", "L6", "L7", "L8"], "Mastercard",
 "Start with prompting; it's cheapest and fastest to change. Use RAG (fetch documents and add them to the prompt) when the model lacks knowledge, especially private or changing facts, and you need citations. Fine-tune (train the model further on examples) when you need to change behaviour: a fixed format, tone or narrow skill, or to make a small model act like a big one. They combine: fine-tune for style, RAG for facts.",
 "Whether you diagnose first. Is it a knowledge problem (RAG) or a behaviour problem (fine-tuning)?",
 [("#rag", "Lesson 10: RAG"), ("#t-0", "Fine-tuning and LoRA")]),
("Evals", "How would you evaluate an LLM or RAG system?",
 ["L1", "L2", "L3", "L4", "L5", "L6", "L7", "L8"], "Deloitte, Zemoso, Mastercard, Distyl",
 "Read real outputs first and write down the failure types (error analysis). Build a test set of 20 to 50 real questions with expected answers. Score retrieval and generation separately: retrieval with recall@k (did the right chunk show up in the top k?), generation with faithfulness (is every claim backed by the sources?) and correctness. Use code checks where possible, an LLM judge for fuzzy criteria (checked against human labels), and re-run the set on every change.",
 "That you measure before you fix, and that you know retrieval and generation fail separately.",
 [("#buildevals", "Lesson 17: build evals"), ("#judge", "Lesson 18: LLM judge")]),
("RAG", "Explain how RAG works, end to end.",
 ["L1", "L2", "L4", "L6", "L7", "L8"], "Mastercard, Infineon, Zemoso, Infosys",
 "Offline: split documents into chunks, turn each chunk into an embedding (numbers that stand for meaning), and store them in a vector index, ideally with a keyword (BM25) index too. Online: take the question, search both indexes, merge the lists (for example with RRF), rerank the best ~100 with a more careful model, put the top 5 to 20 chunks in the prompt with an instruction to answer only from them and cite, then generate.",
 "Whether you know where it breaks: bad chunks, missed retrieval, too much noise in the prompt, or the model ignoring the context.",
 [("#rag", "Lesson 10: RAG"), ("#hybrid", "Lesson 6: hybrid and RRF")]),
("LLM basics", "What causes hallucination, and how do you reduce it?",
 ["L1", "L2", "L3", "L5", "L6", "L7"], "Infineon, Microsoft (intern)",
 "Hallucination = a fluent, confident answer that isn't supported by facts. Cause: the model predicts likely text; it doesn't look facts up, and missing or noisy context makes it guess. Reduce it by improving retrieval so the right facts are present, telling it to answer only from the sources and to say \"I don't know\", asking for citations, checking claims against sources, and measuring faithfulness in evals. It can still happen even when the right document was retrieved, so check generation too.",
 "That you treat it as something to measure and lower, not a bug you can fully remove.",
 [("#t-0", "Hallucination term"), ("#rag", "Lesson 10")]),
("Production", "How would you cut cost and latency without hurting quality?",
 ["L1", "L2", "L3", "L4", "L6", "L7"], "Zemoso",
 "Measure first (tokens, cache hits, p95 latency per step). Then: cache the stable start of the prompt (prompt caching), send fewer tokens (trim context, fewer chunks), generate fewer tokens, route easy requests to a smaller model, batch offline work for about 50% off, stream the answer so it feels faster, and run independent steps in parallel. Re-run evals after each change.",
 "That you know where the money and time go, and protect quality with evals while cutting.",
 [("#cost", "Lesson 20: cost and speed")]),
("System design", "Design a chatbot that answers questions over company documents.",
 ["L1", "L2", "L3", "L4", "L6"], "Google (enterprise RAG), Databricks and OpenAI (reported in L2)",
 "Clarify users, data size, freshness and permissions. Ingest: parse, chunk, embed, index with metadata (owner, date, access rights). Query: rewrite the question, hybrid search filtered by the user's permissions (enforced in code, not by the model), rerank, generate with citations. Add evals, tracing, a feedback button, caching and a fallback when nothing relevant is found.",
 "Structure, trade-offs and the production details people forget: permissions, stale data, cost, evaluation.",
 [("#rag", "Lesson 10"), ("#observability", "Lesson 22: observability")]),
("Agents", "What is an AI agent, and how does tool calling work?",
 ["L1", "L3", "L4", "L6", "L7"], "Mastercard, Infosys, American Express",
 "An agent is an LLM that decides its own next step in a loop: think, call a tool, read the result, repeat until done. Tool calling: you give the model each tool's name, description and input format; it replies with a structured request (\"call search with these inputs\"); your code runs it and sends back the result. The model never runs code itself.",
 "That you know the model only asks and your code acts, and that you'd add limits and checks.",
 [("#tools", "Lesson 11: tools"), ("#patterns", "Lesson 12: workflows vs agents")]),
("RAG", "How do you choose a chunking strategy and chunk size?",
 ["L1", "L3", "L6", "L8"], "Mastercard, Zemoso, Infosys",
 "Respect the document's structure (headings, paragraphs, tables), start around 200 to 400 tokens, keep metadata like title and section, then compare two or three settings on a labelled test set with recall@k. Chroma found differences of up to 9% in recall between strategies, so measure rather than guess.",
 "That you test chunking with data instead of copying a default.",
 [("#chunking", "Lesson 7: chunking")]),
("LLM basics", "Explain attention. Why did transformers replace RNNs?",
 ["L1", "L3", "L5", "L6"], "LinkedIn, Microsoft (intern), Zemoso",
 "Attention lets each token look at every other token and decide which ones matter: each token makes a query, compares it with every token's key, and takes a weighted mix of their values. RNNs read one token at a time, so they were slow to train and forgot far-back words. Transformers connect any two tokens directly and process the whole sequence in parallel on GPUs.",
 "Whether you understand the core mechanism, not just the name.",
 [("#t-0", "Transformer and self-attention terms"), ("#llm", "Lesson 1")]),
("RAG", "If the context window is huge, do we still need RAG?",
 ["L1", "L3", "L4", "L6"], "",
 "Usually yes. A full context costs money and time on every call, accuracy drops for facts buried in the middle, and data changes. RAG sends only the relevant pieces. For a small, stable knowledge base (Anthropic says under about 200,000 tokens), putting it all in the prompt with caching can be simpler.",
 "That you think in cost, accuracy and freshness, not in hype.",
 [("#tokens", "Lesson 2: context window")]),
("Agents", "How do you defend against prompt injection?",
 ["L2", "L3", "L6"], "",
 "Prompt injection = hidden instructions inside content the model reads (a web page, email or file) that it then follows. Filters help but can't be perfect, so design for it: give each agent the least access it needs, keep untrusted content away from powerful actions, and require confirmation before sending data out. Avoid the lethal trifecta: private data + untrusted content + a way to send data out, all in one agent.",
 "That you know this is a design problem, not one a classifier fully solves.",
 [("#guardrails", "Lesson 21: guardrails")]),
("LLM basics", "What do temperature and top-p control?",
 ["L4", "L6", "L7"], "",
 "Both control how the next token is picked. Temperature: low (near 0) means almost always the most likely token, so stable output; high means more variety. Top-p: only consider the smallest group of tokens whose chances add up to p. Use low temperature for extraction, classification and code, higher for brainstorming.",
 "That you can tune the model for the task.",
 [("#t-0", "Temperature and top-p term")]),
("Evals", "When can you trust an LLM-as-judge?",
 ["L4", "L6", "L8"], "",
 "Only after checking it against human labels. Label 50 to 100 examples yourself, run the judge, and measure how often it agrees, especially on failures. Watch known biases: it prefers the first answer shown, longer answers, and its own model family. Use simple pass/fail rules, swap answer order, and re-check when you change the judge.",
 "Healthy doubt about scores.",
 [("#judge", "Lesson 18: LLM judge")]),
("Evals", "How do you catch regressions after a prompt change or model swap?",
 ["L4", "L6"], "",
 "A regression = something that used to work and now doesn't. Keep a regression test set of cases that already pass and run it automatically on every prompt or model change, blocking the change if scores drop. Add each new production failure to the set.",
 "That you treat prompts like code with tests.",
 [("#buildevals", "Lesson 17")]),
("Agents", "When should you NOT use an agent?",
 ["L3", "L6"], "",
 "When the steps are known in advance, use a workflow (fixed code path): it's cheaper, faster and easier to test. Errors also pile up in agents: at 95% success per step, 10 steps succeed only about 60% of the time. Use an agent only when the path truly can't be predicted and the task is worth the cost.",
 "Judgment and cost awareness.",
 [("#patterns", "Lesson 12: workflows vs agents")]),
("Agents", "How do you stop an agent from getting stuck in a loop?",
 ["L3", "L6"], "",
 "Set a maximum number of steps and a token or cost budget, detect repeated identical tool calls, return clear error messages the model can act on, and hand off to a human or a fallback when limits are hit. Log every step in a trace so you can see why it looped.",
 "That you've run agents for real.",
 [("#tooldesign", "Lesson 15: tool design"), ("#agentevals", "Lesson 19")]),
("RAG", "BM25 or dense embeddings? Keyword or semantic search?",
 ["L2", "L6"], "Zemoso",
 "BM25 (keyword search) is great for exact words like names, product codes and error numbers. Dense embeddings (meaning search) find matches with different wording. Each misses what the other catches, so production systems run both (hybrid search) and merge with RRF. Elastic measured +18% in ranking quality from RRF hybrid over BM25 alone.",
 "That you know why hybrid wins.",
 [("#bm25", "Lesson 5: BM25"), ("#hybrid", "Lesson 6: hybrid and RRF")]),
("RAG", "What does a reranker do, and what does it cost?",
 ["L2", "L6"], "",
 "A reranker is a second, more careful model that reads the question and each candidate together and gives a relevance score. You fetch about 100 to 150 candidates fast, rerank them, and keep the top 5 to 20. It adds some latency (the Claude cookbook saw about 100 to 200 ms) and cost, and gave Anthropic's biggest single drop in retrieval failures (2.9% to 1.9%).",
 "That you know the two-stage pattern: fast search wide, careful judge close.",
 [("#rerank", "Lesson 9: reranking")]),
("LLM basics", "What is tokenization, and why does it matter?",
 ["L4", "L5"], "Infosys",
 "A tokenizer cuts text into tokens, small pieces of about ¾ of an English word. The model reads tokens, and price and context limits are counted in tokens. Languages like Hindi often need more tokens for the same meaning, so they cost more.",
 "Basics behind cost and limits.",
 [("#tokens", "Lesson 2: tokens")]),
("LLM basics", "What is an embedding?",
 ["L1", "L4"], "Zemoso",
 "An embedding is a list of numbers (for example 1,024 of them) that stands for a text's meaning. Texts with similar meaning get nearby lists, measured with cosine similarity. It powers semantic search, clustering and recommendations. Queries and documents must use the same embedding model.",
 "The basic building block of retrieval.",
 [("#embeddings", "Lesson 4: embeddings")]),
("Production", "How does prompt caching work?",
 ["L2", "L6"], "",
 "The provider saves the processed state of the start of your prompt (the prefix). If the next request starts with exactly the same text, it reuses it, which is cheaper and faster. On Anthropic, reading from cache costs 0.1x the normal input price. So put stable parts (instructions, tools, documents) first and changing parts (the user's question) last.",
 "That you can design prompts for cost.",
 [("#cost", "Lesson 20: caching")]),
("LLM basics", "Full fine-tuning vs LoRA vs QLoRA?",
 ["L3", "L7"], "",
 "Full fine-tuning updates every weight: best control, but heavy on memory and storage. LoRA (Low-Rank Adaptation) freezes the model and trains small add-on matrices, so it's much lighter. QLoRA does LoRA on top of a model stored in 4-bit numbers to save even more memory.",
 "Practical knowledge of training options.",
 [("#t-0", "Fine-tuning and LoRA term")]),
("Agents", "What is MCP, and how do its parts talk?",
 ["L6"], "Mastercard (about 30 minutes on RAG and MCP), Infosys",
 "MCP (Model Context Protocol) is an open standard for connecting AI apps to tools and data. The host is the AI app; inside it, a client connects to each server; a server exposes tools (actions), resources (data) and prompts. One server works with any MCP app, like USB-C for AI tools.",
 "Newer topic that shows up more and more in Indian loops.",
 [("#tools", "Lesson 11: tools and MCP")]),
]

CODING = [
    ("Retry an LLM API call with exponential backoff and timeouts", "L1, L4 (Sierra, reported)"),
    ("Cosine similarity and top-k nearest vectors (often in NumPy)", "L1, L7"),
    ("Split a document into chunks with overlap", "L1"),
    ("Write a small RAG pipeline, or code that calls an LLM", "L2, Zemoso"),
    ("Rate limiter for outbound API requests", "L1"),
    ("Build and validate JSON from a stream of tokens", "L1"),
    ("LRU cache, BST validation, streaming mean, and other DSA mediums", "LinkedIn, Mastercard online test, IBM"),
]

TIERS = [(6, "Asked almost everywhere"), (4, "Very common"), (0, "Common")]


def asked():
    lab = {k: (n, u) for k, n, u in LISTS}
    out = ['<section class="band alt" id="asked"><div class="wrap">',
           '<div class="part"><span class="tag">Interview</span><h2>Most asked interview questions, ranked</h2></div>',
           '<p class="mute">How the ranking works: I read 8 public question collections from 2026 (some built from Glassdoor, LeetCode and 1point3acres reports, some from interviewers). A question\'s score is how many of the 8 list it. "Reported in real loops" names companies where a candidate said it was asked (see the next section). These are self-reports, not official lists, so treat the ranking as a strong hint.</p>']
    qs = sorted(QUESTIONS, key=lambda q: -len(q[2]))
    # project question always first: it's the most reported in real loops
    qs.sort(key=lambda q: 0 if q[0] == "Your work" else 1)
    n = 0
    for floor, name in TIERS:
        eff = lambda q: 8 if q[0] == "Your work" else len(q[2])  # most reported question in real loops
        group = [q for q in qs if eff(q) >= floor and all(eff(q) < f for f, _ in TIERS if f > floor)]
        if not group:
            continue
        out.append(f'<h3 class="tgrp">{E(name)} <small>{"6+ of 8 lists" if floor == 6 else ("4 or 5 of 8 lists" if floor == 4 else "1 to 3 of 8 lists")}</small></h3><div class="qlist">')
        for topic, q, ls, loops, ans, check, links in group:
            n += 1
            meter = "".join(f'<i class="{"on" if i < len(ls) else ""}"></i>' for i in range(8))
            linkhtml = " · ".join(f'<a href="{a}">{E(t)}</a>' for a, t in links)
            loop = f'<p class="qloop"><b>Reported in real loops:</b> {E(loops)}</p>' if loops else ""
            out.append(
                f'<div class="q"><div class="qtop"><span class="qn">{n}</span><span class="qt">{E(topic)}</span>'
                f'<span class="meter" aria-label="Listed in {len(ls)} of 8 collections">{meter}<em>{len(ls)}/8</em></span></div>'
                f'<h4>{E(q)}</h4>'
                f'<p class="qa"><span>Strong short answer</span>{E(ans)}</p>'
                f'<p class="qc"><span>What they\'re really checking</span>{E(check)}</p>'
                f'{loop}<p class="qlink">Learn it: {linkhtml}</p></div>')
        out.append('</div>')
    out.append('<h3 class="tgrp">Coding tasks people report <small>not only LeetCode</small></h3><div class="tw"><table class="stack"><thead><tr><th>Task</th><th>Where it was reported</th></tr></thead><tbody>')
    for t, w in CODING:
        out.append(f'<tr><td data-l="Task">{E(t)}</td><td data-l="Where">{E(w)}</td></tr>')
    out.append('</tbody></table></div>')
    out.append('<p class="src"><b>The 8 collections counted:</b> ' + " · ".join(f'<a href="{u}">{E(nm)}</a>' for _, nm, u in LISTS) + '</p>')
    out.append('</div></section>\n')
    return "\n".join(out)


# (company, role and place, source label, url, date, outcome, rounds [(name, what was asked)], tips)
EXPERIENCES = [
("Mastercard", "AI Engineer (SWE-1), candidate in Pune with about 1.5 years' experience", "LeetCode Discuss", "https://leetcode.com/discuss/post/8539984/mastercard-ai-engineer-interview-experie-u5ak/", "Sep 2026", "Offer reported (16 LPA base + 2 LPA bonus)",
 [("Online test, 60 min", "Two medium DSA problems on HackerRank."),
  ("Round 1: DSA + projects + LLD", "Two DSA problems with complexity follow-ups; deep questions on past projects; LangChain basics, OOP, design patterns."),
  ("Round 2: GenAI deep dive", "About 30 minutes on RAG and MCP: ingestion, chunking, embeddings, vector databases, retrieval, context building, evaluation; MCP host, client and server, tools and resources. Also agents, tool calling, LangChain, Google ADK."),
  ("Round 3: managerial + technical", "Trade-offs and what they'd redesign in projects; teamwork and conflict; RAG, MCP, fine-tuning, LLD and HLD basics."),
  ("HR", "Experience, expectations, salary, joining.")],
 "Striver's A2Z sheet for DSA; learn RAG and MCP internals, not just how to use them; know one agent framework; know your projects deeply, because nearly every round asked about them."),
("LinkedIn", "AI Engineer (IC2), about 4 years' experience", "LeetCode Discuss", "https://leetcode.com/discuss/interview-experience/7421217/", "Not stated", "Rejected",
 [("Phone screen", "Explain the attention mechanism; compute the mean of an infinite data stream (running mean)."),
  ("AI-assisted coding", "Build an LRU cache in an IDE with an AI assistant, then add key validation."),
  ("DSA", "30 minutes on past projects, then validate a binary search tree."),
  ("ML fundamentals", "Retrieval and ranking theory, imbalanced data, model explainability."),
  ("ML system design", "Design a second-pass feed ranker for billions of users. The candidate believes this round decided the rejection."),
  ("Hiring manager", "Product vision, behavioural questions, resume.")],
 "Explain attention clearly (queries, keys, values, scaling); in AI-assisted coding, keep generated code small, explain every line and ask what is being evaluated; match the model to the stage (retrieval vs ranking)."),
("Zemoso", "Gen AI Engineer, Hyderabad", "Taro", "https://www.jointaro.com/interviews/companies/zemoso/experiences/gen-ai-engineer-hyderabad-telangana-april-1-2026-no-offer-positive-d77f19fe/", "Apr 2026", "No offer",
 [("Round 1", "Scenario questions from a fixed paper: explain a RAG pipeline to a junior developer, write code for a RAG pipeline, choose a framework for a recent project, handle a client meeting for an absent manager."),
  ("Round 2, about 1 hour", "Python decorators, lists vs tuples; RAG architecture, chunking, semantic vs keyword search; prompting techniques, evaluating RAG and prompts, score thresholds; transformers, encoder vs decoder, embeddings, whether vector databases can store image embeddings; choosing a model for latency and cost; 1,000 pages of policy PDFs; agents; write code to call an LLM.")],
 "Be ready to explain RAG simply and to code a basic pipeline from scratch; brush up Python basics; expect scenario questions, not only theory."),
("Infineon Technologies", "Gen AI Intern, Bengaluru", "Taro", "https://www.jointaro.com/interviews/companies/infineon-technologies/experiences/gen-ai-intern-bengaluru-karnataka-september-25-2025-no-offer-positive-b2489af3", "Sep 2025", "No offer",
 [("Round 2 (the only one described)", "Informal self-introduction, resume projects and any GenAI or NLP project; \"What is RAG and how can you ensure that it does not hallucinate while using a pre-trained LLM?\"")],
 "No tips given. The round centred on projects plus RAG and hallucination."),
("Infosys", "GenAI Engineer, Bengaluru", "Glassdoor", "https://clear.glassdoor.nl/Interview/Infosys-GenAI-engineer-Interview-Questions-EI_IE7927.0,7_KO8,22.htm", "Dec 2025", "Moved to the managerial round; final result not stated",
 [("HR call", "Details and scheduling."),
  ("Technical", "What an LLM is, tokenization, RAG, the current project, chunking, retrieval, basic MCP, agentic AI, how they keep skills current, whether AI will take jobs."),
  ("Managerial", "Team's work, then 5 to 6 questions including their GenAI project experience.")],
 "No tips given. Basics plus MCP and agents, and a question on staying current."),
("Microsoft", "Applied Science Intern", "Top Tech Transition", "https://experiences.toptechtransition.com/role/ai-engineer", "Oct 2026", "In progress",
 [("Technical", "Explain transformers; how would you deal with LLM hallucinations.")], ""),
("Deloitte", "AI Engineer", "Top Tech Transition", "https://experiences.toptechtransition.com/role/ai-engineer", "Sep 2026", "Rejected",
 [("Recruiter", "Tell me about your experience."), ("Phone screen", "Which LLMs or AI agents you use, and why."), ("Technical", "Methods and metrics for evaluating an LLM.")], ""),
("Google", "AI Infrastructure Engineer", "Top Tech Transition", "https://experiences.toptechtransition.com/role/ai-engineer", "Aug 2026", "Rejected",
 [("Technical", "Design an enterprise-level RAG system.")], ""),
("Distyl", "Applied AI Researcher", "Top Tech Transition", "https://experiences.toptechtransition.com/role/ai-engineer", "Aug 2026", "Rejected",
 [("Recruiter", "Tell me about yourself; deep dive into one project."), ("System design", "Build a compound AI defence system with chained LLM calls, and how to evaluate it when the defence fails.")], ""),
]

AGGREGATES = [
("28 OpenAI and Anthropic experiences, compared", "Blanked (Mustafa)", "https://www.blanked.work/blog/openai-vs-anthropic-interviews", "Aug 2026",
 "15 OpenAI and 13 Anthropic self-reports, mostly from Exponent, LeetCode, Glassdoor and Medium. Anthropic loops clustered at 7 rounds (6 of 11 records); OpenAI ranged from 1 to 8. OpenAI coding appeared in 9 of 14 accounts: multi-part tasks gated by tests, refactoring, follow-ups on retries and failure. Anthropic discussions often turned to safety, misuse and values (6 of 12). The author's advice: algorithm drills alone are a weak strategy; practise how a design fails in production and decisions with no obviously safe answer."),
("What a big-company onsite felt like", "Blind thread", "https://www.teamblind.com/post/failed-openai-and-anthropic-onsite-dfl1zwh1", "2026",
 "An engineer laid off from Meta was rejected by both OpenAI and Anthropic after onsites, with no feedback. Reported only in replies: recent coding tasks are often not LeetCode but \"optimise this function\" or \"extend this working code\"; one reply ranked difficulty Cursor > xAI > Anthropic > Microsoft AI > OpenAI. These are personal opinions."),
("How AI engineer interviews are structured, from data", "Alexey Grigorev, AI Shipping Labs", "https://aishippinglabs.com/blog/ai-engineering-interview-process", "Sep 2026",
 "Of 1,765 AI engineer job posts, about 80 described their process (51 companies). The median process has 4 steps (most 3 to 5). Candidate reports: 3 to 6 rounds over 2 to 6 weeks; an AI/ML deep dive of 45 to 90 minutes on RAG, hallucinations and fine-tuning vs prompting; take-homes of 2 to 3 hours, sometimes multi-day agent builds; DSA still common at easy to medium level. Examples: IBM (75-minute technical + 45-minute live coding), Microsoft (one round where you prompt ChatGPT, one with no AI tools)."),
("What an interviewer asks after your right answer", "Rany ElHousieny, Level Up Coding", "https://levelup.gitconnected.com/ai-engineer-interview-questions-what-i-ask-after-the-right-answer-87234e358e4d", "Nov 2026",
 "Follow-ups go deeper on purpose: does a second LLM call remember the first? What if the fact is one paragraph among 10,000 documents? Why did a search for \"server returns 502\" bring back the 503 runbook? Prompt A scores 4.20 and B 3.40: can I see the per-question scores, and who did the scoring? Strong candidates inspect the chunks and per-row scores before asking for a bigger model, and have run experiments themselves."),
]

PATTERNS = [
    ("Your projects come first.", "Every detailed loop above spent real time on the candidate's own projects: Mastercard in nearly every round, LinkedIn for half of a DSA round, Infineon and Infosys as the main topic."),
    ("RAG is the core topic.", "RAG came up in every Indian GenAI loop here (Mastercard, Zemoso, Infineon, Infosys), and JobsByCulture says 30 to 50% of applied AI technical content is RAG-related (their estimate)."),
    ("Evaluation separates offers from rejections.", "Asked at Deloitte, Zemoso, Distyl and Mastercard; JobsByCulture calls evals the biggest differentiator (their claim)."),
    ("MCP and agents are rising in India.", "Mastercard spent about 30 minutes on RAG and MCP; Infosys asked basic MCP and agentic AI."),
    ("DSA hasn't gone away.", "Mastercard had an online test and DSA in round 1; LinkedIn had LRU cache and BST; the field-guide data says easy to medium DSA is still common."),
    ("Coding is getting practical.", "Retry with backoff, cosine top-k, chunking with overlap, and AI-assisted coding rounds where you must explain every line."),
    ("They push past the first answer.", "Interviewers ask \"why this, not that?\" and \"how do you know it worked?\". A number from your own test beats a textbook line."),
]

PLAN = [
    ("Week 1: your story and RAG from scratch",
     ["Write a 2-minute story for 2 projects: problem, design, what broke, the number that proved it.",
      "Build a tiny RAG with no framework: chunk, embed, cosine top-k, prompt. Then add BM25 and merge with RRF.",
      "Practise saying \"Explain RAG end to end\" out loud in 90 seconds."]),
    ("Week 2: evals and hallucination",
     ["Make a 30-question test set for your RAG; measure recall@5 and faithfulness.",
      "Change one thing (chunk size or reranker) and record before and after numbers for your resume.",
      "Prepare answers for hallucination, LLM-as-judge and regression testing."]),
    ("Week 3: agents and MCP",
     ["Build a small tool-calling agent with a step limit, a cost budget and clear tool errors.",
      "Learn MCP host, client and server, and tools vs resources vs prompts.",
      "Prepare: workflow vs agent, agent loops, prompt injection and the lethal trifecta."]),
    ("Week 4: system design and coding",
     ["Practise 3 designs out loud: RAG chatbot over company docs, support agent with cost control, low-latency assistant.",
      "Code by hand: retry with backoff, rate limiter, LRU cache, cosine top-k, chunk with overlap.",
      "Do one mock where someone asks \"why?\" after every answer."]),
]


def experiences():
    out = ['<section class="band" id="experiences"><div class="wrap">',
           '<div class="part"><span class="tag">Interview</span><h2>Real interview experiences: what people say they were asked</h2></div>',
           '<p class="mute">Each card is one candidate\'s own report from a forum or review site (LeetCode Discuss, Taro, Glassdoor, Blind and others). They are self-reported and can\'t be checked, so read them as "reported", not official. Indian GenAI roles come first because they are closest to campus placements.</p>',
           '<div class="xcards">']
    for co, role, src, url, date, outcome, rounds, tips in EXPERIENCES:
        rl = "".join(f'<li><b>{E(n)}:</b> {E(w)}</li>' for n, w in rounds)
        tp = f'<p class="xtip"><span>Their prep tips</span>{E(tips)}</p>' if tips else ""
        out.append(f'<div class="xcard"><div class="xhead"><h4>{E(co)}</h4><span class="xout">{E(outcome)}</span></div>'
                   f'<p class="xrole">{E(role)} · {E(date)} · reported on <a href="{url}">{E(src)}</a></p>'
                   f'<ol class="xrounds">{rl}</ol>{tp}</div>')
    out.append('</div><h3 class="tgrp">Bigger pictures <small>collections and an interviewer\'s view</small></h3><div class="xcards">')
    for title, who, url, date, body in AGGREGATES:
        out.append(f'<div class="xcard"><div class="xhead"><h4>{E(title)}</h4></div>'
                   f'<p class="xrole"><a href="{url}">{E(who)}</a> · {E(date)}</p><p>{E(body)}</p></div>')
    out.append('</div><h3 class="tgrp">Patterns across all of them</h3><div class="box how"><ol>')
    out += [f'<li><b>{E(a)}</b> {E(b)}</li>' for a, b in PATTERNS]
    out.append('</ol></div><h3 class="tgrp">A 4-week prep plan built from these reports</h3><div class="cards">')
    for wk, items in PLAN:
        li = "".join(f'<li>{E(i)}</li>' for i in items)
        out.append(f'<div class="card"><p class="p">{E(wk)}</p><ul>{li}</ul></div>')
    out.append('</div><div class="box mn" style="margin-top:16px"><h4>Memory trick for the whole plan</h4><p><b>"Story, Search, Score, Steps, Scale."</b> Your project story, RAG search, evals (score), agents (steps), system design (scale). Plus two DSA mediums a day, every day.</p></div>')
    out.append('</div></section>\n')
    return "\n".join(out)


open(os.path.join(OUT, "076-asked.html"), "w").write(asked())
open(os.path.join(OUT, "077-experiences.html"), "w").write(experiences())
print(len(QUESTIONS), "questions,", len(EXPERIENCES), "experiences")
