# -*- coding: utf-8 -*-
"""
作品页 / 项目页左栏的图 = images-web/<文件夹>/ 里所有 <代号>_NN_main.jpg，按序号排。
文件夹里没有 main 图的页面保持原样（haisha / goshoura / tanaka 现在就是这样）。
dia=log 的翻转卡片顺序是手工定的，不在这里处理。
about 左栏 = images-web/About/about_01_portrait.jpg（有就显示，没有就是灰色方块）。
"""
import os, re, sys, html, urllib.parse, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from webnames import web_folder
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); os.chdir(ROOT)
nfc = lambda x: unicodedata.normalize('NFC', x)
PAGES = {
 'work-boxed-ukiyo.html': ('nezu01', 'NEZU_Boxed Ukiyo'),
 'work-minatomachi-01.html': ('minato01', 'Minatomachi'),
 'work-human-star.html': ('humanstar', 'HUMAN⇄STAR LORE'),
 'work-discourse.html': ('nezu02', 'NEZU_Discourse'),
 'work-regional-no1.html': ('nezu03', 'NEZU_Regional No.1'),
 'work-k-alice.html': ('yamanote', 'YAMANOTE_K_Alice'),
 'work-re-search.html': ('research', 're_search'),
 'work-haisha.html': ('haisha', 'Haisha'),
 'work-tanzaku.html': ('tanzaku', 'tanzaku'),
 'work-re-discourse.html': ('nezu04', 'Re-editing Discourse_ a symposium about the dialogue flow between'),
 'project-nezu.html': ('nezupj', '根津プロジェクト'),
 'project-kaitaisai.html': ('kaitaisai', '解体祭'),
 'project-mau-cafa.html': ('cafamau', 'CAFA × MAU WORKSHOP'),
 'project-tanaka.html': ('tanaka', 'Material and System Tanaka'),
 'project-tsunagaru.html': ('tsunagaru', 'つながる楽しい楽市'),
 'project-edge.html': ('edge', 'Column_EDGE'),
 'project-goshoura.html': ('goshoura', 'Goshoura Art Plan'),
 'project-convivi.html': ('convivi', 'Convivi Lab'),
}
dirs = {nfc(d): d for d in os.listdir('images-web') if os.path.isdir(os.path.join('images-web', d))}
for fn, (code, folder) in PAGES.items():
    wf = web_folder(folder)
    real = dirs.get(nfc(wf))
    if not real: continue
    rx = re.compile(r'^%s_(\d{2})_main\.jpg$' % re.escape(code))
    files = sorted((int(m.group(1)), nfc(f)) for f in os.listdir(os.path.join('images-web', real)) if (m := rx.match(nfc(f))))
    if not files: continue
    t = open(fn, encoding='utf-8').read()
    title = html.escape(html.unescape(re.sub(r'<[^>]+>', '', re.search(r'<h2>(.*?)</h2>', t, re.S).group(1))).strip())
    figs = '\n'.join(f'        <a href="#" title="{title} 図版 {i:02d}"><img src="images-web/{urllib.parse.quote(wf + "/" + f)}" alt="{title} 図版 {i:02d}"></a>'
                     for i, (n, f) in enumerate(files, 1))
    t2 = re.sub(r'(<div class="entry-figs">\n).*?(\n      </div>)', lambda m: m.group(1) + figs + m.group(2), t, count=1, flags=re.S)
    if t2 != t: open(fn, 'w', encoding='utf-8').write(t2)
    print(f'{fn:28s} {len(files):2d} 张')

# ---- about 左栏：images-web/About/about_01_portrait.jpg 存在就换掉灰色方块 ----
p = os.path.join('images-web', 'About', 'about_01_portrait.jpg')
if os.path.exists(p):
    t = open('about.html', encoding='utf-8').read()
    img = '<a class="about-fig" href="#" title="1220"><img src="images-web/About/about_01_portrait.jpg" alt="1220 (LuM; YangH)"></a>'
    t2 = re.sub(r'<span class="about-fig about-fig-empty"[^>]*></span>|<a class="about-fig"[^>]*><img [^>]*></a>', img, t, count=1)
    if t2 != t: open('about.html', 'w', encoding='utf-8').write(t2)
    print('about.html                    左栏图片')
