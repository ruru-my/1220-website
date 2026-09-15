# -*- coding: utf-8 -*-
"""
生成网页用小图，并让页面改用小图。

  原图   images/<作品文件夹>/<名字>.jpg     （你放图的地方，不直接给网页用）
  小图   images-web/<作品文件夹>/<名字>.jpg （网页实际加载的，自动生成）

规则：卡片 card / 翻转卡片 flip 长边 1400px，其余 2000px；比这小的不放大。
只处理按规则命名的图（<代号>_<两位序号>_<类型>）；原图没变就不重转。
一般不单独跑，用 tools/update-images.sh 一次跑完整个流程。
"""
import os, re, subprocess, sys, glob, shutil, unicodedata, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from webnames import WEB_NAME, web_rel
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); os.chdir(ROOT)
# 原图可以放在多个地方：网站文件夹里的 images/（新图放这里），
# 以及已经挪出去存档的原图文件夹。按顺序都会扫描。
SOURCES = [
    'images',
    '/Users/lumy/Documents/1220/1220website documents/web images archive',
]
DST = 'images-web'
nfc = lambda x: unicodedata.normalize('NFC', x)
RULE = re.compile(r'^[a-z0-9-]+_\d{2}_(card|main|detail|install|portrait|flip)\.[A-Za-z0-9]+$')

jobs = []
for SRC in SOURCES:
  if not os.path.isdir(SRC):
    print('（原图位置不存在，跳过）', SRC); continue
  for root, dirs, files in os.walk(SRC):
    for f in files:
        m = RULE.match(nfc(f))
        if not m: continue
        src = os.path.join(root, f)
        rel = nfc(os.path.relpath(src, SRC))
        dst = os.path.join(DST, os.path.splitext(web_rel(rel))[0] + '.jpg')
        edge = 1400 if m.group(1) in ('card', 'flip') else 2000
        if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
            jobs.append(f'{src}\t{dst}\t{edge}')
print(f'需要转换 {len(jobs)} 张（其余已是最新）')
if jobs:
    r = subprocess.run(['swift', os.path.join('tools', 'web-image.swift')], input='\n'.join(jobs),
                       text=True, capture_output=True)
    print(r.stdout.strip()); 
    if r.returncode != 0: print(r.stderr[-2000:]); sys.exit(1)

# 页面里的 images/... 改成 images-web/...；images-web 里旧文件夹名也换成新名（小图存在才改）
changed = 0
for fn in glob.glob('*.html'):
    t = open(fn, encoding='utf-8').read()
    def sub(m):
        prefix, rel = m.group(1), nfc(urllib.parse.unquote(m.group(2)))
        if rel.endswith('.svg'): return m.group(0)
        web = web_rel(os.path.splitext(rel)[0] + '.jpg') if prefix == 'images' else web_rel(rel)
        if not os.path.exists(os.path.join(DST, web)): return m.group(0)
        return 'src="images-web/' + urllib.parse.quote(web) + '"'
    t2 = re.sub(r'src="(images|images-web)/([^"]+)"', sub, t)
    if t2 != t: open(fn, 'w', encoding='utf-8').write(t2); changed += 1
print(f'页面改用小图：{changed} 个页面')

# 清掉 images-web 里已改名的旧文件夹（自动生成的，里面的图已在新文件夹）
# 安全检查（2026-09-16 踩过）：新文件夹里必须已经有旧文件夹里的每一张图，才允许删旧的。
# 当时原图已被挪去存档、新图没生成出来，旧文件夹却被删了，导致 19 张小图丢失。
for d in os.listdir(DST):
    if nfc(d) in WEB_NAME and os.path.isdir(os.path.join(DST, d)):
        old_dir, new_dir = os.path.join(DST, d), os.path.join(DST, WEB_NAME[nfc(d)])
        old_files = {nfc(f) for f in os.listdir(old_dir) if f.endswith('.jpg')}
        new_files = {nfc(f) for f in os.listdir(new_dir)} if os.path.isdir(new_dir) else set()
        missing = sorted(old_files - new_files)
        if missing:
            print('⚠ 不删旧文件夹', nfc(d), '：新文件夹还缺', len(missing), '张（原图是不是不在 SOURCES 里？）')
            continue
        shutil.rmtree(old_dir); print('删掉旧的小图文件夹:', nfc(d), '→ 已改名为', WEB_NAME[nfc(d)])
