# -*- coding: utf-8 -*-
"""
重新生成 IMAGE-NAMING.md（全站图片命名表）。

什么时候跑：往 images/ 里加了图、页面增删了图位、新增了页面之后。
怎么跑：    python3 tools/image-table.py
新增页面时：在下面 PAGES 里加一行（页面文件, 项目代号, 图片文件夹, 显示名）。
"""
import re, os, html, urllib.parse, collections, datetime, unicodedata
nfc = lambda x: unicodedata.normalize('NFC', x).strip()
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
read = lambda f: open(f, encoding='utf-8').read()
strip = lambda s: html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s))).strip()

PAGES = [
 ('首页 / 一览', [
   ('index.html', '—', '—', '首页'),
   ('artworks.html', '—', '—', 'Artworks 一览（view all）'),
   ('planning.html', '—', '—', 'Research & Projects 一览（view all）'),
 ]),
 ('ABOUT', [('about.html', 'about', 'About', 'about & contact')]),
 ('作品页 ARTWORK', [
   ('work-boxed-ukiyo.html', 'nezu01', 'NEZU_Boxed Ukiyo', 'NEZU_Boxed Ukiyo (as Column)'),
   ('work-minatomachi-01.html', 'minato01', 'Minatomachi', 'Minatomachi_“Wait Here When the Red Light Is On”（as Poem）'),
   ('work-human-star.html', 'humanstar', 'HUMAN⇄STAR LORE', 'HUMAN⇄STAR_観星 Lore of the Stargazers（as Lore）'),
   ('work-discourse.html', 'nezu02', 'NEZU_Discourse', 'NEZU_Discourse (as Nonfiction Literature)'),
   ('work-regional-no1.html', 'nezu03', 'NEZU_Regional No.1', 'NEZU_Regional No.1 (as Ethnography)'),
   ('work-k-alice.html', 'yamanote', 'YAMANOTE_K_Alice', 'YAMANOTE_Plan: K_Alice (as Novel)'),
   ('work-re-search.html', 'research', 're_search', 're_search'),
   ('work-haisha.html', 'haisha', 'Haisha', 'HAISHA (as script)'),
   ('work-tanzaku.html', 'tanzaku', 'tanzaku', 'tanzaku'),
   ('work-re-discourse.html', 'nezu04', 'Re-editing Discourse_ a symposium about the dialogue flow between', 'Re-Discourse: 寄せ集め1号'),
 ]),
 ('dia=log', [('dia-log.html', 'dialog', 'Dialog', 'dia=log')]),
 ('项目页 PROJECT', [
   ('project-nezu.html', 'nezupj', '根津プロジェクト', '根津プロジェクト：営みの美術館'),
   ('project-kaitaisai.html', 'kaitaisai', '解体祭', '解体祭'),
   ('project-mau-cafa.html', 'cafamau', 'CAFA × MAU WORKSHOP', 'CAFA×MAU WORKSHOP 都市における知覚と体験'),
   ('project-tanaka.html', 'tanaka', 'Material and System Tanaka', 'Material and System: Tanaka Yoshihisa'),
   ('project-tsunagaru.html', 'tsunagaru', 'つながる楽しい楽市', 'DNP・武蔵美・良品計画「つながる楽しい楽市」'),
   ('project-edge.html', 'edge', 'Column_EDGE', 'Column_Japanese Creative Studio Visit Series: EDGE'),
   ('project-goshoura.html', 'goshoura', 'Goshoura Art Plan', 'Goshoura Art Plan'),
   ('project-convivi.html', 'convivi', 'Convivi Lab', 'Convivi Lab Visual Identity & Posters'),
 ]),
 ('展览页 EXHIBITIONS', [
   ('exhibition-lore.html', 'ex-lore', '—', 'Lore of the Stargazers | wenliang.C x 1220'),
   ('exhibition-textopia.html', 'ex-textopia', '—', 'Textopia: Dwelling Places of Language'),
   ('exhibition-mau-1m.html', 'ex-mau1m', '—', 'Musashino Art University 1/M gallery'),
   ('exhibition-mujicom.html', 'ex-mujicom', '—', 'MUJIcom Ichigaya'),
   ('exhibition-1m-ichigaya.html', 'ex-1m', '—', '1/M Ichigaya'),
   ('exhibition-suwon.html', 'ex-suwon', '—', 'Visual Studies Exhibition, Suwon'),
   ('exhibition-nezu-itonami.html', 'ex-itonami', '—', 'Nezu Itonami Neighborhood Art Museum'),
   ('exhibition-kannon-street.html', 'ex-kannon', '—', 'Kannon Street Shopping District'),
 ]),
]
RULE = re.compile(r'^([a-z0-9-]+)_(\d{2})_(card|main|detail|install|portrait|flip)\.(jpe?g|png|webp)$')

def slots(fn):
    t = read(fn); out = []
    for m in re.finditer(r'<img src="([^"]+)"', t):
        before = t[:m.start()]
        src = urllib.parse.unquote(m.group(1))
        if before.rfind('class="work-item') > before.rfind('</a>'): kind = 'card'
        elif before.rfind('flip-front') > before.rfind('</span>'): kind = 'flip'
        elif before.rfind('class="about-fig"') > before.rfind('</a>'): kind = 'portrait'
        elif 'split-figs' in before and before.rfind('split-figs') > before.rfind('split-text'): kind = 'install'
        else: kind = 'main'
        out.append((kind, src))
    return out

def status(src, kind, code, fn=''):
    name = os.path.basename(src)
    if src.endswith('.svg'): return '⬜ 占位'
    if fn.startswith('exhibition-'): return '↪ 沿用作品页'
    m0 = RULE.match(name)
    if kind == 'flip' and m0 and m0.group(1) == code and m0.group(3) == 'card': return '✅ 已就位'
    m = RULE.match(name)
    if m and m.group(3) == kind and m.group(1) == code: return '✅ 已就位'
    if m and m.group(3) == 'card' and kind != 'card': return '↺ 暂借卡片图'
    return '△ 原图未改名'

L = []; w = L.append
w('# 图片命名表 —— 全站每一页\n')
w(f'> {datetime.date.today()} 由 `tools/image-table.py` 从当前页面自动扫描生成。加图或改页面后重新跑一次：`python3 tools/image-table.py`\n')
w('## 命名规则\n')
w('```\n<项目代号>_<两位序号>_<类型>.jpg\n```\n')
w('| 类型 | 用在哪 | 形状 |\n|---|---|---|')
w('| `card` | 首页 / 一览页卡片 | **正方形**（会被裁成正方形） |')
w('| `main` | 作品 / 项目详情页左侧三栏的图 | 竖横都可，宽度固定铺满三栏 |')
w('| `install` | 展览页左侧的展示风景 | 竖横都可 |')
w('| `portrait` | about 页左栏 | 竖横都可 |')
w('| `flip` | dia=log 翻转卡片正面 | **正方形** |')
w('\n**状态**：✅ 已就位　↺ 暂借卡片图（能用；想换专门的图就按表命名）　△ 用的是还没改名的原图　⬜ 灰色占位　↪ 展览页沿用作品页的图\n')
w('**放在哪**：`images/<文件夹>/<文件名>`。文件夹沿用现在按作品建的那些；about 放 `images/About/`（要新建）。**展览页不单独放图**，自动沿用对应作品页的图和文字。\n')
w('**想加更多图**：详情页图位不限数量，按序号往后排（`_04_main.jpg`、`_05_main.jpg`…）放进文件夹，告诉我一声就加进页面。\n')
w('---\n')

totals = collections.Counter()
for group, pages in PAGES:
    w(f'## {group}\n')
    for fn, code, folder, name in pages:
        if not os.path.exists(fn): continue
        ss = slots(fn)
        w(f'### {name}\n')
        w(f'`{fn}`' + (f'　·　文件夹 `images/{folder}/`' if folder != '—' else '') + '\n')
        if not ss:
            w('（这一页没有图片）\n'); continue
        if fn in ('index.html', 'artworks.html', 'planning.html'):
            w('| # | 卡片 | 状态 | 文件 |\n|---|---|---|---|')
            titles = [strip(x) for x in re.findall(r'<span class="title">(.*?)</span>\s*<span class="meta">', read(fn), re.S)]
            for i, ((kind, src), ti) in enumerate(zip(ss, titles), 1):
                st = '⬜ 占位' if src.endswith('.svg') else ('✅ 已就位' if RULE.match(os.path.basename(src)) else '△ 原图未改名')
                w(f'| {i} | {ti} | {st} | `{src}` |'); totals[st] += 1
            if fn != 'index.html': w('\n和首页是**同一批文件**，不用另外准备。')
            w(''); continue
        used = collections.defaultdict(set)
        for kind, src in ss:
            m = RULE.match(os.path.basename(src))
            if m and m.group(1) == code and m.group(3) == kind: used[kind].add(int(m.group(2)))
        w('| 图位 | 状态 | 现在是 | 命名成 |\n|---|---|---|---|')
        for i, (kind, src) in enumerate(ss, 1):
            st = status(src, kind, code, fn)
            if st == '↪ 沿用作品页':
                target = '改对应作品页的图，再跑 tools/build-exhibitions.py'
            elif st == '✅ 已就位':
                target = os.path.basename(src)
            else:
                n = 1
                while n in used[kind]: n += 1
                used[kind].add(n); target = f'{code}_{n:02d}_{kind}.jpg'
            label = '展示风景' if fn.startswith('exhibition-') else {'main': '图', 'install': '展示风景', 'portrait': '图', 'flip': '卡片'}[kind]
            w(f'| {label} {i:02d} | {st} | `{os.path.basename(src)}` | `{target}` |')
            totals[st] += 1
        w('')
    w('---\n')

# macOS 文件名是 NFD（浊音拆开存），脚本里写的是 NFC，比较前统一，否则「プ」「が」会对不上
assigned = {nfc(folder) for _, pages in PAGES for _, _, folder, _ in pages}
IGNORE = {nfc('_of the Shitamachi_ & _sonomono museum_')}   # 用户说不用管
extra = sorted(d for d in os.listdir('images') if os.path.isdir(os.path.join('images', d)) and nfc(d) not in assigned and nfc(d) not in IGNORE)
if extra:
    w('## 还没对应到页面的文件夹\n')
    w('| 文件夹 | 文件数 |\n|---|---|')
    for d in extra:
        n = sum(1 for f in os.listdir(os.path.join('images', d)) if not f.startswith('.'))
        w(f'| `{nfc(d)}` | {n} |')
    w('\n告诉我这些要放进哪一页。\n')
    w('---\n')
w('## 合计\n')
w('| 状态 | 图位数 |\n|---|---|')
for k in ['✅ 已就位', '↺ 暂借卡片图', '△ 原图未改名', '⬜ 占位', '↪ 沿用作品页']:
    w(f'| {k} | {totals[k]} |')
open('IMAGE-NAMING.md', 'w', encoding='utf-8').write('\n'.join(L))
print('IMAGE-NAMING.md 已生成：', dict(totals))
