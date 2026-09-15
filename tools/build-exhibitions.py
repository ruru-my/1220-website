# -*- coding: utf-8 -*-
"""
重新生成全部展览详情页 exhibition-*.html。

展览页不自己保存图和作品说明，而是从对应的作品页里取：
  左栏图片 = 作品页的图
  右栏     = 作品名（一级标题）→ 展览信息 → [展览专属文字] → 细线 → 作品页的英文 / 日文 / credit
所以：改了作品页的图或文字之后，跑一次这个脚本，展览页就同步了。
    python3 tools/build-exhibitions.py

加新展览：在下面 EX 里加一项；如果有展览专属的长文字/链接，
把 HTML 片段放进 tools/fragments/<展览文件名>，并在 fragment 里写上文件名。
"""
import os, re, html
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)

EX = [  # 按 exhibitions.html 清单的顺序（新 → 旧），也是右下角 ← → 的顺序
 dict(file='exhibition-lore.html', work='work-human-star.html', title='Lore of the Stargazers | wenliang.C x 1220',
      meta=['Exhibition: Lore of the Stargazers | wenliang.C x 1220', 'Duration: 2026.09.04–2026.10.12',
            'Venue: BANANAFISH, No. 7, Hongbaoshi Road, Changning District, Shanghai', 'Opening Hours: 10:00–19:00'],
      fragment='exhibition-lore.html'),
 dict(file='exhibition-textopia.html', work='work-minatomachi-01.html', title='Textopia: Dwelling Places of Language',
      meta=['Exhibition: Textopia: Dwelling Places of Language, The Experimental Landscape of Chinese Typography',
            'Date: 2026.7.12—11.01', 'Host: Wallpaper* china edition×文字诗学',
            'Location: shenzhen bay culture square 深圳湾文化広場 Design Materials Library',
            'Address: North Hall L1–L2, Shenzhen Bay Culture Square 深圳湾文化广场北馆 L1-L2',
            'Metro: Line 13, Talent Park Station 人才公园站, Exit B1', 'Admission: Free'],
      fragment='exhibition-textopia.html'),
 dict(file='exhibition-mau-1m.html', work='work-k-alice.html', title='Musashino Art University 1/M gallery',
      meta=['Date: 2025.10', 'Venue: Musashino Art University 1/M gallery', 'City: Tokyo']),
 dict(file='exhibition-mujicom.html', work='work-boxed-ukiyo.html', title='MUJIcom Ichigaya',
      meta=['Date: 2025.07', 'Venue: MUJIcom Ichigaya', 'City: Tokyo']),
 dict(file='exhibition-1m-ichigaya.html', work='work-re-discourse.html', title='1/M Ichigaya',
      meta=['Date: 2025.07', 'Venue: 1/M Ichigaya', 'City: Tokyo']),
 dict(file='exhibition-suwon.html', work='work-boxed-ukiyo.html', title='Visual Studies Exhibition, Suwon',
      meta=['Date: 2025.06', 'Venue: Visual Studies Exhibition', 'City: Suwon, Korea']),
 dict(file='exhibition-nezu-itonami.html', work='work-regional-no1.html', title='Nezu Itonami Neighborhood Art Museum',
      meta=['Date: 2024.10', 'Venue: Nezu Itonami Neighborhood Art Museum', 'City: Tokyo']),
 dict(file='exhibition-kannon-street.html', work='work-discourse.html', title='Kannon Street Shopping District',
      meta=['Date: 2024.10', 'Venue: Kannon Street Shopping District', 'City: Tokyo']),
]

V = re.search(r'style\.css\?v=(\d+)', open('index.html', encoding='utf-8').read()).group(1)
SHELL = '''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:ital,wght@0,400;0,500;0,700;1,400;1,500&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Math&text=%E2%86%90%E2%86%92%E2%87%86%E2%87%84&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css?v=''' + V + '''">
</head>
<body>

<div class="wrap">
  <header data-site-header></header>

  <main id="site-content">
{body}
  </main>
</div>

<footer data-site-footer></footer>
<script src="js/site.js?v=''' + V + '''"></script>
</body>
</html>
'''

def work_parts(fn):
    t = open(fn, encoding='utf-8').read()
    figs = re.search(r'<div class="entry-figs">\n(.*?)\n      </div>', t, re.S).group(1)
    i = t.index('<div class="entry-body">') + len('<div class="entry-body">')
    j = t.index('\n      </div>\n\n    </div>', i)
    body = t[i:j]
    h2 = re.search(r'\s*<h2>.*?</h2>', body, re.S)
    head_end = h2.end()
    sub = re.match(r'\s*<p class="subtitle">.*?</p>', body[head_end:], re.S)
    if sub: head_end += sub.end()
    h2_inner = re.search(r'<h2>(.*?)</h2>', body, re.S).group(1)
    return figs, body[:head_end].strip('\n'), body[head_end:].strip('\n'), h2_inner

for k, ex in enumerate(EX):
    figs, head, rest, work_title = work_parts(ex['work'])
    meta = '\n'.join(f'          <p>{html.escape(x, quote=False)}</p>' for x in ex['meta'])
    frag = ''
    if ex.get('fragment'):
        f = open(os.path.join('tools', 'fragments', ex['fragment']), encoding='utf-8').read().strip('\n')
        frag = '\n        <div class="ex-text">\n' + '\n'.join('  ' + ln if ln else ln for ln in f.split('\n')) + '\n        </div>'
    prev = EX[k - 1]['file']; nxt = EX[(k + 1) % len(EX)]['file']
    body = f'''    <div class="entry-5col">

      <div class="entry-figs">
{figs}
      </div>

      <div class="entry-body">
{head}

        <div class="ex-meta">
{meta}
          <p>Type: <a href="exhibitions.html">Exhibition</a></p>
        </div>

        <div class="ex-meta">
          <p>出展作品 / Works shown</p>
          <p><a href="{ex['work']}">{work_title}</a></p>
        </div>{frag}

        <hr class="ex-sep">

{rest}
      </div>

    </div>

    <div class="entry-turn">
      <div><a href="{prev}" title="前へ">←</a></div>
      <div><a href="{nxt}" title="次へ">→</a></div>
      <div><a href="exhibitions.html" title="一覧へ">⇆</a></div>
    </div>'''
    plain_work = html.unescape(re.sub(r'<[^>]+>', '', work_title))
    open(ex['file'], 'w', encoding='utf-8').write(
        SHELL.format(title=html.escape(f"{ex['title']} — {plain_work}", quote=False), body=body))
    print(f"{ex['file']:32s} ← {ex['work']}")
