# Generates the "life of one request" diagram for the concept map.
# Builds the "life of one request" SVG. Nodes: (id or None, x, y, w, h, title, sub, group)
G = {'f':'#8a9bff','s':'#4fc1c6','a':'#f7e463','e':'#ff7a62','p':'#ffa94d','h':'#ff8fc8','n':'#b3bce3'}
nodes = [
 (None,20,30,130,64,'Your question','someone asks','n'),
 ('guardrails',190,30,140,64,'Input guardrail','block bad input','p'),
 ('routing',370,30,140,64,'Model router','small or big model?','p'),
 ('semcache',550,30,140,64,'Answer cache','seen this before?','p'),
 ('guardrails',880,30,150,64,'Output guardrail','check before sending','p'),
 ('streaming',1060,30,120,64,'Answer','word by word','p'),
 ('queryrewrite',20,190,130,56,'Query rewrite','ask it better','s'),
 ('bm25',190,150,140,56,'BM25 search','exact rare words','s'),
 ('embedding',190,230,140,56,'Vector search','same meaning','s'),
 ('rrf',370,190,140,56,'RRF merge','1 \u00f7 (60 + rank)','s'),
 ('rerank',550,190,140,56,'Reranker','150 \u2192 best 20','s'),
 (None,20,340,110,52,'Documents','your files','n'),
 ('chunking',150,340,120,52,'Chunking','one card, one idea','s'),
 ('contextual',290,340,150,52,'Contextualize','label each chunk','s'),
 ('vectordb',460,340,150,52,'Embed + index','vectors and BM25','s'),
 ('llm',950,175,140,75,'LLM','guess the next token','f'),
 ('toolcall',930,300,120,60,'Tools via MCP','search, code, APIs','a'),
 ('multiagent',1065,300,105,60,'Subagents','own clean desk','a'),
 ('trace',990,460,140,64,'Trace','every step logged','e'),
 ('erroranalysis',340,460,170,64,'Error analysis','read, tag, count, fix','e'),
]
desk = [('sysprompt','System prompt'),('fewshot','Examples'),('rag','Retrieved chunks'),('tooldesign','Tool definitions'),('compaction','Notes and memory')]
evals = [('eval','Code checks'),('judge','LLM-as-judge'),('passk','pass^k')]
# edges: (points, label, label_x, label_y, anchor)
edges = [
 ([(150,62),(190,62)],None),([(330,62),(370,62)],None),([(510,62),(550,62)],None),
 ([(620,30),(620,14),(1120,14),(1120,30)],('hit: reuse the saved answer',870,10,'middle')),
 ([(1030,62),(1060,62)],None),
 ([(85,94),(85,190)],('question',91,172,'start')),
 ([(150,206),(170,206),(170,178),(190,178)],None),([(150,230),(170,230),(170,258),(190,258)],None),
 ([(330,178),(350,178),(350,206),(370,206)],None),([(330,258),(350,258),(350,230),(370,230)],None),
 ([(510,218),(550,218)],None),
 ([(690,218),(730,218)],None),
 ([(620,94),(620,115),(815,115),(815,130)],('miss',626,110,'start')),
 ([(130,366),(150,366)],None),([(270,366),(290,366)],None),([(440,366),(460,366)],None),
 ([(535,340),(535,312),(260,312),(260,286)],('fills the indexes',398,306,'middle')),
 ([(900,212),(950,212)],None),
 ([(980,250),(980,300)],('tool call',974,280,'end')),
 ([(1010,300),(1010,250)],('result',1016,280,'start')),
 ([(1075,250),(1110,300)],None),
 ([(1000,175),(1000,94)],('draft answer',1006,140,'start')),
 ([(1180,62),(1192,62),(1192,492),(1130,492)],('log every run',1184,440,'end')),
 ([(990,492),(950,492)],None),
 ([(560,492),(510,492)],None),
 ([(340,492),(75,492),(75,392)],('data flywheel: fixes flow back',85,512,'start')),
]
def esc(s): return s.replace('&','&amp;').replace('<','&lt;')
def node(n):
    i,x,y,w,h,t,s,g = n
    c = G[g]
    attrs = f' class="nd" data-id="{i}" tabindex="0" role="button" aria-label="{esc(t)}: open its meaning"' if i else ' class="nd off"'
    ty = y + h/2 - (4 if s else -5)
    return (f'<g{attrs}><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#121d47" stroke="{c}" stroke-width="2"/>'
            f'<text x="{x+w/2}" y="{ty:.0f}" text-anchor="middle" class="t1">{esc(t)}</text>'
            + (f'<text x="{x+w/2}" y="{ty+17:.0f}" text-anchor="middle" class="t2">{esc(s)}</text>' if s else '') + '</g>')
def edge(e):
    pts,lab = e
    p = ' '.join(f'{a},{b}' for a,b in pts)
    out = f'<polyline points="{p}" class="ed" marker-end="url(#ah)"/>'
    if lab:
        t,lx,ly,an = lab
        out += f'<text x="{lx}" y="{ly}" text-anchor="{an}" class="t3">{esc(t)}</text>'
    return out
def build():
    o = ['<svg id="flow" viewBox="0 0 1200 540" role="img" aria-label="How one question moves through a production AI system: guardrails, router, cache, hybrid retrieval, the context window, the LLM and its tool loop, then traces and evals that feed fixes back.">',
         '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#b3bce3"/></marker></defs>']
    # lane labels
    o.append('<text x="190" y="140" class="ln">Search: finding the right pages</text>')
    o.append('<text x="20" y="332" class="ln">Before any question: indexing</text>')
    o.append('<text x="560" y="446" class="ln">After the answer: learn and improve</text>')
    # agent loop dashed box
    o.append('<g class="nd" data-id="agent" tabindex="0" role="button" aria-label="Agent loop: open its meaning"><rect x="920" y="150" width="258" height="236" rx="14" fill="none" stroke="#f7e463" stroke-dasharray="6 5" stroke-width="1.5"/><text x="1049" y="380" text-anchor="middle" class="t3 y">agent loop: act, observe, repeat</text></g>')
    for e in edges: o.append(edge(e))
    # desk
    o.append('<g class="nd" data-id="context" tabindex="0" role="button" aria-label="Context window: open its meaning"><rect x="730" y="130" width="170" height="250" rx="12" fill="#18265a" stroke="#8a9bff" stroke-width="2"/><text x="815" y="152" text-anchor="middle" class="t1">The desk</text><text x="815" y="167" text-anchor="middle" class="t2">context window</text></g>')
    y = 178
    for i,t in desk:
        o.append(f'<g class="nd" data-id="{i}" tabindex="0" role="button" aria-label="{t}: open its meaning"><rect x="742" y="{y}" width="146" height="28" rx="7" fill="#121d47" stroke="#2b3b7c"/><text x="815" y="{y+18}" text-anchor="middle" class="t4">{t}</text></g>')
        y += 33
    o.append(f'<g class="nd" data-id="caching" tabindex="0" role="button" aria-label="Prompt caching: open its meaning"><text x="815" y="{y+12}" text-anchor="middle" class="t3 o">frozen start = prompt cache</text></g>')
    # evals container
    o.append('<g class="nd" data-id="eval" tabindex="0" role="button" aria-label="Evals: open their meaning"><rect x="560" y="455" width="390" height="74" rx="12" fill="#18265a" stroke="#ff7a62" stroke-width="2"/><text x="575" y="474" class="t1">Evals</text></g>')
    x = 575
    for i,t in evals:
        o.append(f'<g class="nd" data-id="{i}" tabindex="0" role="button" aria-label="{t}: open its meaning"><rect x="{x}" y="484" width="115" height="34" rx="8" fill="#121d47" stroke="#2b3b7c"/><text x="{x+57.5}" y="506" text-anchor="middle" class="t4">{t}</text></g>')
        x += 125
    for n in nodes: o.append(node(n))
    o.append('</svg>')
    return '\n'.join(o)
if __name__ == '__main__':
    print(build())
