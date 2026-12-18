"""Build public/map.html, the visual concept map, from map/data.js and the diagram generators."""
import sys, html, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hero, gallery, explain
data_js = open(os.path.join(HERE, 'data.js')).read()
# measured wins: (change, metric, before, after, before label, after label, lower is better, source)
wins = [
 ('Contextual retrieval + BM25 + reranking','missed chunks',5.7,1.9,'5.7%','1.9%',1,'Anthropic'),
 ('Same idea on 9 codebases','Pass@10',87.15,95.26,'87.15%','95.26%',0,'Claude cookbook'),
 ('Multi-step flow instead of one prompt','Pass@5',19,44,'19%','44%',0,'AlphaCodium via applied-LLMs'),
 ('Fine-tuning for Icelandic','BLEU',62,87,'62','87',0,'OpenAI'),
 ('Prompt caching a 100K-token book','wait',11.5,2.4,'11.5 s','2.4 s',1,'Anthropic'),
 ('Caching while labelling chunks','cost',9.20,2.85,'$9.20','$2.85',1,'Claude cookbook'),
 ('Code execution with MCP','tokens',150000,2000,'150,000','2,000',1,'Anthropic'),
 ('Tool Search Tool','Opus 4 accuracy',49,74,'49%','74%',0,'Anthropic'),
 ('Programmatic tool calling','tokens',43588,27297,'43,588','27,297',1,'Anthropic'),
 ('Examples in tool definitions','accuracy',72,90,'72%','90%',0,'Anthropic'),
 ('Concise tool responses','tokens per reply',206,72,'206','72',1,'Anthropic'),
 ('Fixing the judge prompt','judge-human agreement',68,94,'68%','94%',0,'applied-LLMs'),
 ('Load late','always-loaded tokens',36020,19950,'36,020','19,950',1,'Perplexity'),
 ('Background compaction','wait',39,2.2,'39 s','2.2 s',1,'Perplexity'),
 ('Background compaction','cost per run',42,8,'42\u00a2','8\u00a2',1,'Perplexity'),
]
tiles = [('\u221285%','cost with model routing, at 95% of GPT-4 quality','RouteLLM'),('\u221250%','price with the Batch API','Anthropic'),
         ('+18%','NDCG@10 from hybrid search over BM25','Elastic'),('+90.2%','multi-agent vs single agent, research eval','Anthropic'),
         ('\u221290%','research time with parallel subagents and tool calls','Anthropic'),('\u221240%','task time after an agent rewrote tool descriptions','Anthropic')]
hooks = [
 ('Write a prompt','Role, Rules, Real examples, Return format'),
 ('Cut cost and wait','Cache, Batch, Route, Trim, Stream'),
 ('Build an eval set','Read, tag, count, fix'),
 ('Keep it safe','Check in, limit power, check out'),
 ('Build an agent harness','Small kit, write code, load late, freeze the start, think only when needed'),
 ('Find the right pages','Two nets, rank votes, net wide, judge close'),
]
e = html.escape
def win_rows():
    out = []
    for ch, met, b, a, bl, al, low, src in wins:
        m = max(a, b)
        good = (a < b) if low else (a > b)
        pct = (a - b) / b * 100
        out.append(f'<div class="wr"><div class="wt"><b>{e(ch)}</b><span>{e(met)} \u00b7 {e(src)}</span></div>'
                   f'<div class="wb"><span class="bt"><i class="m" style="width:{b/m*100:.1f}%"></i></span><em>{e(bl)}</em>'
                   f'<span class="bt"><i class="{"g" if good else "r"}" style="width:{a/m*100:.1f}%"></i></span><em class="a">{e(al)}</em></div>'
                   f'<div class="wp">{pct:+.0f}%</div>'
                   f'{explain.block(explain.get(ch, met))}</div>')
    return '\n'.join(out)
def gal():
    out = []
    for cid, t, body, cap in gallery.cards:
        out.append(f'<article class="gc"><h4><button class="cl" data-id="{cid}">{e(t)}</button></h4><div class="gv">{body}</div><p class="small mute">{e(cap)}</p></article>')
    return '\n'.join(out)
tpl = open(os.path.join(HERE, 'page.html')).read()
page = (tpl.replace('%%HERO%%', hero.build()).replace('%%GALLERY%%', gal()).replace('%%WINS%%', win_rows())
        .replace('%%HOWTO%%', explain.HOW_TO_READ).replace('%%TILES%%', ''.join(f'<div class="tile"><b>{e(v)}</b><span>{e(t)}</span><small>{e(s)}</small></div>' for v,t,s in tiles))
        .replace('%%HOOKS%%', ''.join(f'<div class="hk"><span>{e(a)}</span><b>{e(b)}</b></div>' for a,b in hooks))
        .replace('%%DATA%%', data_js))
out = os.path.join(HERE, '..', 'public', 'map.html')
open(out, 'w').write(page)
print(f'Built public/map.html ({len(page)} bytes)')
