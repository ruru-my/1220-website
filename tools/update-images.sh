#!/bin/sh
# 往 images/ 里加了图、或换了图之后，跑这一条就行：
#   sh tools/update-images.sh
set -e
cd "$(dirname "$0")/.."
echo "① 生成网页用小图";        python3 tools/make-web-images.py
echo "② 详情页接上 main 图";     python3 tools/wire-detail-images.py
echo "③ 展览页同步作品页";       python3 tools/build-exhibitions.py
echo "④ 重建图片命名表";         python3 tools/image-table.py
V=$(date +%s); sed -i '' "s|?v=[0-9]*|?v=$V|g" *.html
echo "完成。缓存版本 v=$V，刷新浏览器即可。"
