# -*- coding: utf-8 -*-
"""
生成网页用小图，并让页面改用小图。

  原图   images/<作品文件夹>/<名字>.jpg     （你放图的地方，不直接给网页用）
  小图   images-web/<作品文件夹>/<名字>.jpg （网页实际加载的，自动生成）

规则：卡片 card / 翻转卡片 flip 长边 1400px，其余 2000px；比这小的不放大。
只处理按规则命名的图（<代号>_<两位序号>_<类型>）；原图没变就不重转。
一般不单独跑，用 tools/update-images.sh 一次跑完整个流程。
"""
import os, re, subprocess, sys, glob, unicodedata, urllib.parse
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); os.chdir(ROOT)
SRC, DST = 'images', 'images-web'
nfc = lambda x: unicodedata.normalize('NFC', x)
RULE = re.compile(r'^[a-z0-9-]+_\d{2}_(card|main|detail|install|portrait|flip)\.[A-Za-z0-9]+$')

jobs = []
for root, dirs, files in os.walk(SRC):
    for f in files:
        m = RULE.match(nfc(f))
        if not m: continue
        src = os.path.join(root, f)
        rel = nfc(os.path.relpath(src, SRC))
        dst = os.path.join(DST, os.path.splitext(rel)[0] + '.jpg')
        edge = 1400 if m.group(1) in ('card', 'flip') else 2000
        if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
            jobs.append(f'{src}\t{dst}\t{edge}')
print(f'需要转换 {len(jobs)} 张（其余已是最新）')
if jobs:
    r = subprocess.run(['swift', os.path.join('tools', 'web-image.swift')], input='\n'.join(jobs),
                       text=True, capture_output=True)
    print(r.stdout.strip()); 
    if r.returncode != 0: print(r.stderr[-2000:]); sys.exit(1)

# 页面里的 images/... 改成 images-web/...（小图存在才改）
changed = 0
for fn in glob.glob('*.html'):
    t = open(fn, encoding='utf-8').read()
    def sub(m):
        rel = nfc(urllib.parse.unquote(m.group(1)))
        web = os.path.splitext(rel)[0] + '.jpg'
        if rel.endswith('.svg') or not os.path.exists(os.path.join(DST, web)): return m.group(0)
        return 'src="images-web/' + urllib.parse.quote(web) + '"'
    t2 = re.sub(r'src="images/([^"]+)"', sub, t)
    if t2 != t: open(fn, 'w', encoding='utf-8').write(t2); changed += 1
print(f'页面改用小图：{changed} 个页面')
