"""Plain-English explainers for the measured before/after results.

Each entry: words (term = plain meaning), what the number measures, why the change worked,
and a memory trick. Used by map/build.py for the concept map and by the guide's results wall.
Numbers come from the sources already cited on the pages; nothing new is added here.
"""

HOW_TO_READ = (
    '<div class="howto"><h3>How to read these results</h3>'
    '<div class="hgrid">'
    '<div><span class="sw m"></span><b>Grey bar = before.</b> The number before the change.</div>'
    '<div><span class="sw g"></span><b>Teal bar = after.</b> The number after the change.</div>'
    '<div><span class="big">+132%</span><b>Big number = how much it changed</b>, as a percent of the before number.</div>'
    '</div>'
    '<p class="calc"><b>Worked example.</b> Multi-step flow: before 19%, after 44%. Change = 44 &minus; 19 = 25. '
    'Divide by the before number: 25 &divide; 19 = 1.32. So the after number is 132% higher: <b>+132%</b>. '
    'Careful: it went up by 25 percentage <i>points</i>, but by 132 <i>percent</i>. Points = simple subtraction; percent = compared with where you started.</p>'
    '<p class="calc"><b>Plus or minus?</b> A <b>+</b> means the number went up; that is good for accuracy, pass rate or agreement. '
    'A <b>&minus;</b> means it went down; that is good for cost, waiting time, tokens and missed results. '
    'So on a minus row, a <b>shorter teal bar is the win</b>. Every row on this chart is a win.</p>'
    '<p class="calc"><b>Why a small percent can be a big deal.</b> 87.15% &rarr; 95.26% is only +9%, because it started high. '
    'Look at the misses instead: 12.85% missed before, 4.74% after, so misses fell by about 63%.</p>'
    '<p class="calc mute">Memory trick: <b>"Grey was, teal is, big number is the jump."</b></p>'
    '</div>'
)

E = {}

E['Contextual retrieval + BM25 + reranking'] = dict(
    words=[('Chunk', 'a small piece cut from a long document'),
           ('Contextual retrieval', 'before saving each chunk, add a line saying where it comes from, like "from Acme\'s Q2 report, revenue part"'),
           ('BM25', 'Best Match 25: classic keyword search that rewards rare, exact words'),
           ('Reranking', 'a second, careful model re-sorts the top results so the best one comes first')],
    measured='How often the right piece was NOT found among the top results. Lower is better.',
    why='Chunks stop losing their meaning when cut out; keyword search catches exact names and codes; the reranker puts the best piece on top.',
    trick='Label it, keyword it, judge it.')

E['Same idea on 9 codebases'] = dict(
    words=[('Codebase', 'all the code files of one software project'),
           ('Pass@10', 'the right piece is somewhere in the top 10 results; "@10" means "within 10"')],
    measured='Share of questions where the correct code piece was in the top 10 results. Higher is better.',
    why='A second, independent team repeated the same recipe (context labels + keyword search + reranking) on code, and it still helped. So it is not a one-time lucky result.',
    trick='Near the top, count the misses: 12.85% missed became 4.74%.')

E['Multi-step flow instead of one prompt'] = dict(
    words=[('Prompt', 'the instructions you send the model'),
           ('Flow', 'a fixed chain of small steps: understand the problem, think of tests, write code, run the tests, fix'),
           ('AlphaCodium', 'a coding system built this way, tested on programming contest problems'),
           ('Pass@5', 'the model gets 5 tries; the problem counts as solved if any of the 5 passes all the hidden tests')],
    measured='Share of contest problems solved within 5 tries. Higher is better.',
    why='Each small step is easier to get right, and running tests between steps catches mistakes before the final answer.',
    trick='Small steps, test each step.')

E['Fine-tuning for Icelandic'] = dict(
    words=[('Fine-tuning', 'extra training of a model on your own examples, so it learns a behaviour or style'),
           ('BLEU', 'BiLingual Evaluation Understudy: a 0 to 100 score of how much the model\'s text matches a human\'s, word by word'),
           ('Few-shot', 'putting a few examples in the prompt')],
    measured='How close the model\'s Icelandic was to a human\'s. Higher is better. Few-shot reached 70 on the way.',
    why='The problem was how to write (behaviour), not missing facts. Training teaches behaviour. Adding retrieved documents (RAG) even dropped it to 83: extra text distracted the model.',
    trick='Missing facts: RAG. Wrong behaviour: fine-tune.')

E['Prompt caching a 100K-token book'] = dict(
    words=[('Prompt caching', 'the provider saves its work on the start of your prompt and reuses it next time'),
           ('100K tokens', 'about 75,000 words, a whole book (1 token is about 3/4 of a word)')],
    measured='Seconds you wait for the answer when asking a second question about the same book. Lower is better. Cost also fell 90%.',
    why='The second call skips re-reading the book, because the start of the prompt (the book) is exactly the same.',
    trick='Read the book once, not every time.')

E['Caching while labelling chunks'] = dict(
    words=[('Labelling chunks', 'the contextual retrieval step: asking a model to write the short "where this comes from" line for every chunk'),
           ('Prefix', 'the start of the prompt; here, the whole document')],
    measured='Dollars spent to label every chunk of the test documents. Lower is better.',
    why='Every request starts with the same full document and only the chunk at the end changes, so the document is cached and paid for once.',
    trick='Same start, pay once.')

E['Code execution with MCP'] = dict(
    words=[('MCP', 'Model Context Protocol: a standard plug that connects AI models to tools and data, like USB for AI tools'),
           ('Code execution', 'the model writes a small program that calls the tools, and the program runs in a safe sandbox'),
           ('Token', 'a small piece of text the model reads and pays for')],
    measured='Tokens the model had to read for Anthropic\'s example task. Lower is better. Exact drop: 98.7%, shown rounded as 99%.',
    why='Tool descriptions are loaded only when needed, and large data is filtered inside the code, so the model reads only the small result.',
    trick='Code carries the boxes; the model reads only the label.')

E['Tool Search Tool'] = dict(
    words=[('Tool', 'a function the model can ask your code to run, like "search the web" or "send an email"'),
           ('Tool Search Tool', 'instead of loading every tool\'s description up front, the model searches for the few it needs'),
           ('Opus 4', 'one of Anthropic\'s Claude models')],
    measured='Accuracy on Anthropic\'s tool-use test: how often the model chose and used the right tool. Higher is better.',
    why='Fewer, more relevant tool descriptions means less confusion. Context also fell from about 77K to about 8.7K tokens.',
    trick='Search the toolbox; don\'t empty it on the table.')

E['Programmatic tool calling'] = dict(
    words=[('Programmatic tool calling', 'the model writes code that calls many tools; only the final answer comes back to the model')],
    measured='Tokens the model read for the task. Lower is better.',
    why='Middle results stay inside the code instead of filling the model\'s context.',
    trick='Middle results stay in the kitchen.')

E['Examples in tool definitions'] = dict(
    words=[('Tool definition', 'the description that tells the model what a tool does and what inputs (parameters) it takes'),
           ('Parameter', 'one input a tool needs, like a date or an email address')],
    measured='Accuracy on Anthropic\'s test of filling tool inputs correctly. Higher is better.',
    why='Real example calls show the model the exact format and how the inputs fit together.',
    trick='Show, don\'t just tell.')

E['Concise tool responses'] = dict(
    words=[('Concise', 'short and to the point'),
           ('Tool response', 'what the tool sends back to the model')],
    measured='Tokens in one tool reply. Lower is better.',
    why='The tool returns only the fields the agent needs (like a name and an ID), not the whole record.',
    trick='Answer the question, not the whole file.')

E['Fixing the judge prompt'] = dict(
    words=[('LLM-as-judge', 'using a model to grade another model\'s answers'),
           ('Judge-human agreement', 'how often the model judge gave the same grade a human expert gave')],
    measured='Share of cases where judge and human agreed. Higher is better.',
    why='The team read every case where the judge and the human disagreed, found the unclear grading rules, and rewrote them.',
    trick='Read the disagreements.')

E['Load late'] = dict(
    words=[('Context window', 'everything the model reads in one request; small and expensive, like a desk'),
           ('Always-loaded tokens', 'text sent on every single call, needed or not')],
    measured='Tokens sent on every call in Perplexity\'s example. Lower is better.',
    why='Skills and details are opened only when needed (a tree: open the folder, then the file), so the desk stays clear.',
    trick='Desk small, cabinet big.')

E[('Background compaction', 'wait')] = dict(
    words=[('Compaction', 'summarising a long history so the agent can keep going in a shorter context'),
           ('Background', 'it runs at the same time, while the agent keeps working')],
    measured='Seconds the agent was stuck waiting for the summary. Lower is better.',
    why='The summary starts early (at 70% of the limit) in the background, so the agent rarely has to stop.',
    trick='Pack your bag before the train arrives.')

E[('Background compaction', 'cost per run')] = dict(
    words=[('Cost per run', 'money spent on one summary, with Claude Opus')],
    measured='Cents per summary. Lower is better.',
    why='The summariser reuses the cached start of the conversation instead of paying to read it all again.',
    trick='Same start, pay once.')

# Rows that appear only on the guide's results wall.
E['Hybrid search with RRF'] = dict(
    words=[('Hybrid search', 'keyword search and meaning search run together'),
           ('RRF', 'Reciprocal Rank Fusion: merge the two lists; each result gets 1 &divide; (60 + its position) points from each list'),
           ('NDCG@10', 'Normalized Discounted Cumulative Gain at 10: a 0 to 1 score for how good the top 10 order is, with more credit for right answers near the top')],
    measured='Quality of the top 10 results, compared with keyword search alone. Higher is better.',
    why='Keyword search finds exact words; meaning search finds similar ideas. Each catches what the other misses.',
    trick='Two nets catch more fish.')
E['Better chunking'] = dict(
    words=[('Chunking', 'how you cut documents into pieces before search'),
           ('Recall', 'the share of the right pieces that search actually found')],
    measured='Difference in recall between the best and worst ways of cutting.',
    why='Focused pieces about one idea get clearer meaning numbers and waste fewer tokens.',
    trick='One piece, one idea.')
E['Answer position in long context'] = dict(
    words=[('Long context', 'a very long prompt with many documents'),
           ('Lost in the middle', 'models notice the start and end of a long prompt best, and miss the middle')],
    measured='Accuracy when the answer document was first versus in the middle. Higher is better.',
    why='Models pay most attention to the beginning and the end.',
    trick='Important things go first or last.')
E['Batch API'] = dict(
    words=[('Batch API', 'send many requests at once that can wait, usually up to 24 hours')],
    measured='Price per request. Lower is better.',
    why='The provider runs your work when its computers are free, so it charges half.',
    trick='Not urgent? Half price.')
E['Model routing (RouteLLM)'] = dict(
    words=[('Routing', 'a small decider sends each question to a cheap or an expensive model'),
           ('MT Bench', 'a test of multi-turn chat questions, graded by a strong model')],
    measured='Cost while keeping 95% of GPT-4\'s quality on MT Bench. Lower is better.',
    why='Most questions are easy; only hard ones need the big model.',
    trick='Small model for small questions.')
E['Multi-agent research'] = dict(
    words=[('Multi-agent', 'a lead agent splits the job and sends helper agents (subagents) to work in parallel')],
    measured='Score on Anthropic\'s internal research test, compared with one agent. Higher is better.',
    why='Each helper searches with a clean, focused context, and together they spend more useful effort.',
    trick='Many hands, clean desks.')
E['Parallel subagents and tool calls'] = dict(
    words=[('Parallel', 'at the same time, side by side, not one after another')],
    measured='Time to finish a research task. Lower is better.',
    why='Work that does not depend on each other is done at once.',
    trick='Cook the rice while the curry boils.')
E['Agent rewrites tool descriptions'] = dict(
    words=[('Tool description', 'the text that tells the model what a tool does')],
    measured='Time later agents needed to finish tasks. Lower is better.',
    why='An agent tested the tools, saw where they confused it, and rewrote the descriptions more clearly, so later agents made fewer wrong calls.',
    trick='Clear labels, fewer mistakes.')

# Guide wall rows that share an explainer with a map row.
E['Contextual embeddings + contextual BM25 + reranking'] = E['Contextual retrieval + BM25 + reranking']
E['Same idea, replicated on code'] = E['Same idea on 9 codebases']
E['Few-shot, then fine-tuning (Icelandic)'] = E['Fine-tuning for Icelandic']
E['Prompt caching a 100k-token book'] = E['Prompt caching a 100K-token book']
E['Caching while contextualizing chunks'] = E['Caching while labelling chunks']
E['Iterating the judge prompt'] = E['Fixing the judge prompt']


def get(change, metric=None):
    return E.get((change, metric)) or E.get(change)


def block(x, tag='div', cls='ex'):
    """Render one explainer as a compact, scannable block."""
    words = ''.join(f'<li><b>{w}</b> = {m}</li>' for w, m in x['words'])
    return (f'<{tag} class="{cls}"><ul class="exw">{words}</ul>'
            f'<p><span>Measures</span>{x["measured"]}</p>'
            f'<p><span>Why it worked</span>{x["why"]}</p>'
            f'<p class="tr"><span>Remember</span>{x["trick"]}</p></{tag}>')
