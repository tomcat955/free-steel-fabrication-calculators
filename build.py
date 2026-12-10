"""Build the GitHub page (index.html + README.md) from the live site's Free Resources hub,
so the list and wording match what is published on tcbmetalworks.com."""
import re, html
from pathlib import Path
SITE = Path('C:/Users/xxhal/tcb-website/tcb-website')
URL = 'https://tcbmetalworks.com/'
s = (SITE / 'resources/index.html').read_text(encoding='utf-8')
i = s.index('id="guides"'); sec = s[i:s.index('</section>', i)]
items = []
for href, kind, name, desc in re.findall(r'<a class="reason reason--link" href="\.\./([^"]+)"[^>]*><span[^>]*>(.*?)</span><b>(.*?)</b><p>(.*?)</p></a>', sec, re.S):
    desc = html.unescape(re.sub(r'<[^>]+>', '', desc))
    desc = re.sub(r'\s*(Open|Read|View|See|Get|Take|Start)\b[^.]*?\u2192\s*$', '', desc).strip().rstrip('\u2192').strip()
    items.append((href, html.unescape(kind), html.unescape(name), desc))
    assert (SITE / href / 'index.html').exists(), href
assert len(items) >= 15, len(items)
order = ['Calculator', 'Chart', 'Charts', 'Guide', 'Plans', '3D Model']
items.sort(key=lambda x: order.index(x[1]) if x[1] in order else 9)
esc = html.escape
TITLE = 'Free Steel Fabrication Calculators, Charts and Guides'
LEAD = ('Free steel fabrication calculators, shop charts and guides from TCB Metal Works, a custom steel fabrication '
        'shop in Racine, Wisconsin. Every tool runs in your browser. No sign-up and no email needed.')
cards = '\n'.join(f'      <a class="card" href="{URL}{h}"><span>{esc(k)}</span><b>{esc(n)}</b><p>{esc(d)}</p></a>' for h, k, n, d in items)
Path('index.html').write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE} | TCB Metal Works</title>
<meta name="description" content="{esc(LEAD)}">
<link rel="canonical" href="https://tomcat955.github.io/free-steel-fabrication-calculators/">
<style>
:root{{--ink:#0B101B;--steel:#233D4C;--ember:#F27E06;--mist:#e2e5e8}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:var(--ink);background:#f6f7f8;line-height:1.5}}
header{{background:var(--ink);color:#fff;padding:3rem 1.25rem 2.5rem}}
.wrap{{max-width:1080px;margin:0 auto}}
header small{{color:var(--ember);font-weight:700;letter-spacing:.08em;text-transform:uppercase}}
h1{{font-size:clamp(1.7rem,4.5vw,2.6rem);line-height:1.15;margin:.5rem 0 1rem}}
header p{{max-width:46rem;color:#cfd6dc;margin:0 0 1.5rem}}
.btn{{display:inline-block;background:var(--ember);color:#111;font-weight:700;padding:.7rem 1.2rem;border-radius:6px;text-decoration:none}}
main{{padding:2rem 1.25rem 3rem}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:1rem}}
.card{{display:block;background:#fff;border:1px solid var(--mist);border-radius:8px;padding:1rem 1.1rem;text-decoration:none;color:inherit}}
.card:hover,.card:focus{{border-color:var(--ember)}}
.card span{{font-size:.72rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--steel)}}
.card b{{display:block;font-size:1.05rem;margin:.2rem 0 .35rem}}
.card p{{margin:0;font-size:.92rem;color:#3d4852}}
h2{{margin:2.5rem 0 .6rem}}
footer{{background:var(--steel);color:#fff;padding:1.5rem 1.25rem;font-size:.92rem}}
footer a,main p a{{color:inherit}}
</style>
</head>
<body>
<header><div class="wrap">
  <small>TCB Metal Works · Racine, Wisconsin</small>
  <h1>{TITLE}</h1>
  <p>{esc(LEAD)}</p>
  <a class="btn" href="{URL}resources/">See all free resources</a>
</div></header>
<main><div class="wrap">
    <div class="grid">
{cards}
    </div>
    <h2>Who makes these</h2>
    <p>TCB Metal Works is a custom steel fabrication shop at 1600 Layard Ave, Racine, Wisconsin. We build zoo and animal
    enclosures, handrails, structural and stainless steel work and production weldments, and we repair shop machinery.
    We made these tools for our own shop and give them away. Need something built?
    <a href="{URL}contact/">Request a quote</a> or call 224-766-9928.</p>
</div></main>
<footer><div class="wrap">TCB Metal Works · 1600 Layard Ave, Racine, WI 53404 · 224-766-9928 · <a href="{URL}">tcbmetalworks.com</a></div></footer>
</body>
</html>
''', encoding='utf-8')
rows = '\n'.join(f'| [{n}]({URL}{h}) | {k} | {d} |' for h, k, n, d in items)
Path('README.md').write_text(f'''# {TITLE}

{LEAD}

| Tool | Type | What it does |
|---|---|---|
{rows}

## Who makes these

[TCB Metal Works]({URL}) is a custom steel fabrication shop at 1600 Layard Ave, Racine, Wisconsin. We build zoo and
animal enclosures, handrails, structural and stainless steel work and production weldments, and we repair shop machinery.
We made these tools for our own shop and give them away.

Need something built? [Request a quote]({URL}contact/) or call 224-766-9928.
''', encoding='utf-8')
print(len(items), 'items'); [print(' ', k, '|', n, '|', d) for h, k, n, d in items]
