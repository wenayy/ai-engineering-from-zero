# Small mechanism diagrams shown in the "See them work" section of the concept map.
# Small "see it work" cards. Each: (concept id, title, body html, caption)
def bars(rows, unit='%', mx=None):
    mx = mx or max(r[1] for r in rows)
    out = '<div class="bars">'
    for lab, v, cls in rows:
        out += f'<div class="br"><span class="bl">{lab}</span><span class="bt"><i class="{cls}" style="width:{v/mx*100:.1f}%"></i></span><b>{v:g}{unit}</b></div>'
    return out + '</div>'
def svg(vb, inner, label):
    return f'<svg viewBox="{vb}" role="img" aria-label="{label}">' + inner + '</svg>'
A = '<defs><marker id="m{n}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#b3bce3"/></marker></defs>'
def box(x,y,w,h,t,c='#2b3b7c',fill='#121d47',cls='t4'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{c}" stroke-width="1.6"/><text x="{x+w/2}" y="{y+h/2+5}" text-anchor="middle" class="{cls}">{t}</text>'
def ar(pts,n):
    return f'<polyline points="{" ".join(f"{a},{b}" for a,b in pts)}" class="ed" marker-end="url(#m{n})"/>'
def lab(x,y,t,an='middle',cls='t3'):
    return f'<text x="{x}" y="{y}" text-anchor="{an}" class="{cls}">{t}</text>'

cards = []
cards.append(('llm','Next-token guessing',
  '<p class="q">\u201cThe capital of India is\u201d \u2192</p>' + bars([('\u201c New\u201d',92,'b'),('\u201c Delhi\u201d',5,'m'),('\u201c Mumbai\u201d',1,'m')]),
  'The model scores every possible next token, picks one, adds it and guesses again. Example scores from the guide.'))
cards.append(('context','Lost in the middle',
  bars([('Answer at the start',75.8,'b'),('Answer in the middle',53.8,'r')]),
  'Same model, same 20 documents. Only the answer\u2019s position changed (GPT-3.5-Turbo, Lost in the Middle paper).'))
n=1; cards.append(('embedding','Search by meaning',
  svg('0 0 320 190', A.format(n=n)+
   ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#4fc1c6"/>' for x,y in [(60,50),(80,72),(52,84)]) + lab(70,32,'refunds, returns') +
   ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#8a9bff"/>' for x,y in [(230,52),(250,76),(212,80)]) + lab(232,34,'shipping') +
   ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#ff8fc8"/>' for x,y in [(240,150),(262,166)]) + lab(250,186,'jobs') +
   '<circle cx="104" cy="112" r="8" fill="#f7e463"/>' + lab(112,140,'\u201cmoney back?\u201d','start','t3 y') +
   ar([(102,106),(84,80)],n),'Texts placed as dots by meaning; the question lands next to the refund texts.'),
  'Each text gets an address in meaning-space. Search returns the nearest neighbours, measured by cosine similarity.'))
cards.append(('rrf','RRF merges two ranked lists',
  '<div class="rrf"><div><h5>BM25</h5><ol><li>Doc C</li><li>Doc A</li><li>Doc D</li></ol></div><div><h5>Vector</h5><ol><li>Doc A</li><li>Doc B</li><li>Doc C</li></ol></div><div class="w"><h5>RRF, k = 60</h5><ol><li>A: 1/62 + 1/61 = <b>.0325</b></li><li>C: 1/61 + 1/63 = <b>.0323</b></li><li>B: 1/62 = .0161</li></ol></div></div>',
  'Scores from the two searches can\u2019t be added, but ranks can. Items found by both lists rise to the top.'))
cards.append(('contextual','Contextual retrieval, step by step',
  bars([('Plain embeddings',5.7,'m'),('+ context notes',3.7,'b'),('+ contextual BM25',2.9,'b'),('+ reranking',1.9,'g')]),
  'How often the right chunk was missing from the top 20, lower is better (Anthropic, Introducing Contextual Retrieval).'))
n=2; cards.append(('rerank','Net wide, judge close',
  svg('0 0 320 170', A.format(n=n)+
   '<polygon points="20,20 300,20 230,70 90,70" fill="#0f3a4a" stroke="#4fc1c6"/>' + lab(160,50,'search: top 150 (fast)','middle','t4') +
   '<polygon points="78,82 242,82 207,122 113,122" fill="#18265a" stroke="#8a9bff"/>' + lab(160,108,'reranker: best 20','middle','t4') +
   box(115,134,90,28,'prompt','#f7e463'),
   'A funnel: 150 results from fast search, 20 kept by the reranker, then into the prompt.'),
  'Cheap search casts a wide net; a careful model reads question and result together. Costs about 100 to 200 ms more.'))
n=3; cards.append(('toolcall','The tool loop',
  svg('0 0 320 170', A.format(n=n)+ box(10,64,80,40,'Your app') + box(130,20,80,40,'LLM','#f7e463') + box(130,110,80,40,'Tool','#4fc1c6') + box(240,64,70,40,'Answer','#ffa94d') +
   ar([(90,74),(130,48)],n) + ar([(160,60),(160,110)],n) + ar([(184,110),(184,60)],n) + ar([(210,40),(270,64)],n) +
   lab(154,88,'call','end') + lab(190,88,'result','start') + lab(250,46,'done','start'),
   'App sends the question to the LLM; the LLM calls a tool, your code runs it and returns the result; the loop repeats until the LLM answers.'),
  'The model only asks. Your code runs the tool and hands back the result, until the model answers instead of calling.'))
cards.append(('workflow','Why simple first: errors multiply',
  bars([('1 step',95,'g'),('5 steps',77.4,'b'),('10 steps',59.9,'o'),('20 steps',35.8,'r')]),
  'Chance a whole task succeeds when each step is 95% right. Fewer, checked steps win; that\u2019s why workflows come before agents.'))
n=4; cards.append(('multiagent','Editor and reporters',
  svg('0 0 320 180', A.format(n=n)+ box(110,12,100,38,'Lead agent','#f7e463') +
   box(10,110,85,38,'Helper 1') + box(117,110,85,38,'Helper 2') + box(224,110,85,38,'Helper 3') +
   ar([(140,50),(52,110)],n) + ar([(160,50),(160,110)],n) + ar([(180,50),(266,110)],n) +
   lab(160,172,'each has its own clean desk'),
   'A lead agent sends three helpers off in parallel; each returns a short summary.'),
  '+90.2% on Anthropic\u2019s research eval, but about 15\u00d7 the tokens of a chat. Worth it only for big, splittable jobs.'))
n=5; cards.append(('compaction','Clear the desk, keep the notes',
  svg('0 0 320 160', A.format(n=n)+
   ''.join(f'<rect x="16" y="{14+i*14}" width="110" height="9" rx="3" fill="#2b3b7c"/>' for i in range(8)) + lab(71,140,'long history') +
   ar([(136,70),(178,70)],n) +
   '<rect x="190" y="30" width="114" height="34" rx="8" fill="#18265a" stroke="#f7e463"/>' + lab(247,52,'short summary','middle','t4') +
   '<rect x="190" y="76" width="114" height="34" rx="8" fill="#18265a" stroke="#4fc1c6"/>' + lab(247,98,'notes file','middle','t4') + lab(247,140,'work goes on'),
   'A long history is squeezed into a short summary plus a notes file.'),
  'When the context fills up, summarise and keep key facts outside the context, so the agent keeps going.'))
cards.append(('passk','pass@k vs pass^k at 75% per try',
  '<div class="two">' + bars([('k = 1',75,'b'),('k = 3',98.4,'g'),('k = 5',99.9,'g')]) + bars([('k = 1',75,'b'),('k = 3',42.2,'o'),('k = 5',23.7,'r')]) + '</div><p class="lg"><span>at least once (pass@k)</span><span>every time (pass^k)</span></p>',
  'The same agent looks great if one try in k must work, and shaky if every try must. Users feel pass^k.'))
n=6; cards.append(('caching','Prompt caching',
  svg('0 0 320 130', A.format(n=n)+
   '<rect x="10" y="20" width="200" height="40" rx="8" fill="#0f3a4a" stroke="#4fc1c6"/>' + lab(110,45,'same start every call (cached)','middle','t4') +
   '<rect x="214" y="20" width="96" height="40" rx="8" fill="#3a3a25" stroke="#f7e463"/>' + lab(262,45,'new question','middle','t4') +
   lab(110,86,'read from cache: faster, cheaper') + lab(262,86,'processed fresh') +
   lab(160,116,'change the start and the cache misses','middle','t3 o'),
   'The stable start of a prompt is cached; only the new end is processed.'),
  '100K-token book: 11.5 s \u2192 2.4 s and about 90% cheaper (Anthropic). Keep instructions first and fixed.'))
n=7; cards.append(('routing','Model routing',
  svg('0 0 320 160', A.format(n=n)+ box(10,60,80,40,'Request') + box(120,60,70,40,'Router','#ffa94d') + box(220,14,90,40,'Small model','#4fc1c6') + box(220,106,90,40,'Big model','#8a9bff') +
   ar([(90,80),(120,80)],n) + ar([(190,72),(220,40)],n) + ar([(190,88),(220,120)],n) + lab(200,44,'easy','end') + lab(200,128,'hard','end'),
   'A router sends easy requests to a small model and hard ones to a big model.'),
  'RouteLLM cut cost by 85% while keeping 95% of GPT-4\u2019s quality on MT Bench (LMSYS).'))
n=8; cards.append(('trifecta','The lethal trifecta',
  svg('0 0 320 170', A.format(n=n)+
   '<rect x="40" y="20" width="240" height="22" rx="8" fill="#3e1d2a" stroke="#e8452c"/>' + lab(160,36,'your agent','middle','t4') +
   '<line x1="70" y1="42" x2="30" y2="150" stroke="#e8452c" stroke-width="5"/><line x1="160" y1="42" x2="160" y2="150" stroke="#e8452c" stroke-width="5"/><line x1="250" y1="42" x2="290" y2="150" stroke="#4fc1c6" stroke-width="5" stroke-dasharray="8 7"/>' +
   lab(8,166,'private data','start') + lab(160,166,'untrusted text') + lab(312,166,'sends data out','end') + lab(262,100,'remove one leg','end','t3 g'),
   'A stool with three legs: private data, untrusted content, and a way to send data out. Removing one leg makes it fall.'),
  'All three together means one hidden instruction can leak your data (Simon Willison). Take away any one leg.'))
n=9; cards.append(('eval','Three levels of evals',
  svg('0 0 320 170', A.format(n=n)+
   '<polygon points="160,10 215,62 105,62" fill="#3e1d2a" stroke="#ff7a62"/>' + lab(160,52,'A/B','middle','t4') +
   '<polygon points="102,68 218,68 262,112 58,112" fill="#18265a" stroke="#8a9bff"/>' + lab(160,96,'human + LLM judge','middle','t4') +
   '<polygon points="54,118 266,118 310,162 10,162" fill="#0f3a4a" stroke="#4fc1c6"/>' + lab(160,146,'code checks on every change','middle','t4'),
   'A pyramid: many cheap code checks at the bottom, graded reviews in the middle, A/B tests with real users at the top.'),
  'Run cheap code checks on every change, graded reviews on a schedule, and A/B tests for big bets (Hamel Husain).'))
cards.append(('memorywall','Load late: the memory wall',
  bars([('Before',36020,'m'),('After',19950,'b')],' tok'),
  'Tokens loaded into every Perplexity session before any work starts. Keep the desk small; open the cabinet only when needed.'))
