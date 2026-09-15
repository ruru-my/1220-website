# 1220website — 项目上下文

> 这个文件会被**每个新开的 Claude Code 窗口自动读取**。
> 想让新窗口继承上下文，就把决定写在这里。

## 这是什么

艺术家组合 **1220 (LuM; YangH)** 的作品集网站。
纯静态 HTML + CSS + 一点 JS，无框架、无编译。

- 成员：LU MENGYAO（京都芸術大学 情報デザイン学科 講師）/ YANG HSIN-YI（武蔵野美術大学 RCSC 客員研究員）
- 主题：`WHAT MAKES A PLACE A PLACE`，通过「文体」探讨场所
- 现行站（迁移来源）：https://no1220and1220.wixstudio.com/1220

## 设计参照

- 结构 / 排版层级：https://www.sulki-min.com/wp/
- 顶部信息栏形态：https://studiodpi.work/
- 首页卡片网格：https://workbyworks.studio/works
- **文字排版（字间距 / 对齐 / 设置结构）：https://misawa.ndc.co.jp/profile/**

## 排版铁律（不要打破）

全站文字只由 `css/style.css` 开头的这几个变量控制。
**不要在个别元素上单独写 font-size / letter-spacing**，要改就改变量。

```css
--fs:       16px;     /* 唯一字号 */
--lh:       24px;     /* 行高 = 字号 × 1.5，写整数 */
--ls:       0.045em;  /* 字间距 */
--fw:       500;      /* 正文字重 */
--fw-bold:  700;      /* 标题字重 */
--fs-small: 12px;     /* 唯一例外：view all→ */
--measure:  1152px;   /* 正文行长上限 */
```

1. **一个字号 16px，行高写死 24px。** 标题不放大，只靠加粗、空行、细线分层。
   **不要用小数行高**（1.4 → 22.4px）：小数会逐行累积出亚像素误差，四栏之间的行会错开。
2. **正文 500，所有标题 700。** 页头站名和四个栏标题全部 700。字体加载 400;500;700。
   例外：`view all→` 用 `.more-link`，12px，行高仍 24px（才能和别栏对齐）。
3. **`font-feature-settings: "palt"`** —— 日文比例字距。让「」（）、。不再留半角空洞，
   是日文排版最关键的一步。对西文无影响，全局开。
4. **`line-break: strict`** —— 日文禁则处理，、。」不会跑到行首。
5. **一律左对齐**（`text-align: left`），从不两端对齐。
6. 间距：文字之间用 24px（一个空行）的倍数；结构间距用 12 / 24 / 48 / 72。
   顶栏栏间距 `--info-gap: clamp(12px, 1.25vw, 24px)`，MacBook 15" 上约 18.9px ≈ 4mm。
7. 背景纯白 `#ffffff`，正文纯黑。
8. 字体栈：Noto Sans（西文）→ Hiragino（中日文）→ **Noto Sans Math（只含箭头）** → 苹方 → Helvetica。
   **箭头 `←` `→` `⇆` `⇄` 的来源**（2026-09-15 实测）：Google Fonts 的 Noto Sans 和 Helvetica 都没有这几个字形。
   Mac / iOS 上由 Hiragino Sans 显示；Windows / 安卓没有 Hiragino，
   所以每页 `<head>` 都加载了 `Noto Sans Math` 的子集（`&text=` 只含这 4 个字，不到 1KB）兜底。
   **新页面必须带上这行 link**；以后要用新的特殊符号，也要把它加进 `text=` 参数。
9. **任何屏幕宽度都不能出现横向滚动或元素溢出。**
   改完布局必须在 1920 / 1440 / 1280 / 1024 / 768 / 375 下验证。
   注意：改字间距会让文字变宽，可能改变顶栏分栏，改完要重测。

## 顶栏四栏的悬停色

| 栏 | 色 |
|---|---|
| ABOUT 1220 | 不变色 |
| SELECTED ARTWORKS | `#ff92f7` |
| SELECTED RESEARCH&PROJECTS | `#62cc97` |
| PUBLICATION | `#6174ff` |

顶栏每栏的结构：`标题 → 空一行 → 内容各行（行间不空）→ 空一行 → view all→`

**注意 CSS 优先级**：`.info-col p` 会压过 `.info-title` / `.info-more`，
所以后两者必须写成 `.info-col .info-title` / `.info-col .info-more`。

改色在 `css/style.css` 的 `.info-col-xxx { --hover: … }`。

## 导航

页头是一条导航栏，全部粗体（`--fw-bold`），内容写在 `js/site.js` 顶部的常量里：

```
1220 (LuM; YangH)   exhibitions   dia=log   instagram   researchmap : yang / lu
```

- `1220 (LuM; YangH)` → 首页
- `exhibitions` → exhibitions.html
- `dia=log` → dia-log.html（碎片想法的记录，不放在 artwork 里）
- `instagram` → 外链
- `yang` / `lu` → 各自的 researchmap，带下划线（`.u`）

导航栏悬停色 `#e2b6ff`。
- ≥1420px：导航项落在第 3–4 栏宽度里等间距分布，左边缘对齐 SELECTED RESEARCH&PROJECTS
- 1001–1419px：改占第 2–4 栏并靠右，保持单行（第 3–4 栏太窄会折成两行）
- 手机：允许换行，不溢出
ABOUT 栏里原来的 ins / research map 已移到导航栏，那边只留 email。
**首页 ABOUT 栏整块是一个链接**（`.about-link`）：点简介或 email 的任意一行都进 about.html，文字不变色。

**导航栏固定在顶部**（`position: sticky`，白底），页面怎么滚都看得到。
因为导航栏多了 12px 下边距，`#site-content` 上边距是 108px、`.info-columns` 是 84px，视觉距离不变。
页内锚点加了 `scroll-margin-top`，跳转时不会被导航栏盖住。

**所有二级、三级页面右下角固定 `← → ⇆` 三个按钮**（`.entry-turn`，`position: fixed`）：
| 页面 | ← / → 在哪些页之间循环 | ⇆ 去哪 |
|---|---|---|
| 二级页 | about → artworks → planning → exhibitions → publication → dia-log | 首页 |
| 作品页 | 和首页 ARTWORK 卡片同顺序 | artworks.html |
| 项目页 | 和首页 PROJECT 卡片同顺序 | planning.html |
| 展览页 | 和 exhibitions.html 清单同顺序 | exhibitions.html |
| research-paper | — | publication.html |
页脚只剩左边 `© 2026 1220 (LuM; YangH)`（原来右边链到 about 的 ● 已删除）。
页脚下边距 = `var(--pad)`，和固定按钮的 `bottom: var(--pad)`、同样 24px 行高一致，
所以**滚到页面最底时，右下角 ← → ⇆ 和左边 © 行底边对齐**。

页面之间怎么走：固定导航栏 / 首页四栏 / 右下角 `← → ⇆` / 页脚 © 链回首页。

`js/site.js` 负责页头 + 页脚两块。

## 首页卡片网格（学自 workbyworks.studio/works）

参照站的卡片配方：
```css
.work-item          { margin-bottom: 3 行; }
.work-item .thumb   { width:100%; aspect-ratio:1/1; object-fit:cover; }  /* 正方形 */
.work-item .title   { font-weight:700; margin-top:0.5行; margin-bottom:1行; }
.work-item .meta    { grid-template-columns: 33.3333% 66.6667%; }        /* 标签 / 值 */
```
卡片结构：`正方形缩略图 → 粗体标题 → 标签1/3 + 值2/3 的 meta 表`。
**没有任何动效**（参照站的滚动淡入不要）。

本站改成**合计两栏**：左 ARTWORK、右 PROJECT，中间一条 1px 竖线（从第一张图顶边开始）。
**任何宽度都保持两栏**，手机上也不堆叠。

**两栏必须放在同一个 grid 里（`.pair-cards`），不能做成两个独立的列。**
独立的两列会因为某张卡片标题多一行而逐渐错位（右栏整体越往下越低）。
现在的做法：
- 左栏卡片 `class="work-item col-a"`，右栏 `col-p`；DOM 里先写完左栏再写右栏
- `.pair-cards{ grid-auto-flow: row dense }` —— 右栏卡片从顶部重新配对
- 每张卡片 `grid-row: span 3; grid-template-rows: subgrid` —— 图 / 标题 / meta 三行跨栏共享行高
- 标题 `ARTWORK / PROJECT` 在 `.pair-heads`，和卡片用同一套列，所以 PROJECT 标题左边缘 = 下面图片左边缘
- 竖线是 `.pair-cards.has-divider` 在内容框中线画的背景线，内容框从图片顶边开始
实测 1440 下 8 组卡片的图顶 / 标题顶 / meta 顶左右差值全部为 0。

meta 字段：ARTWORK 用 `Form / Place / Year`，PROJECT 用 `Role / Place / Year`。
`artworks.html` / `planning.html`（view all 页）用同一个 `.pair-cards`，按行自动排。

`.thumb` 和 `.title` 是 `<span>`，**必须写 `display:block`**，
否则行内元素上 `aspect-ratio` 不生效，缩略图不是正方形。

## 作品 / 项目详情页

`.entry-5col`：整幅 5 栏，左 3 栏图片（竖图横图都铺满这 3 栏宽），右 2 栏文字。
文字顺序固定：**英文 `.lang-en` → 日文 `.lang-ja` → 小字 `.credit`**。
- 标题下的正式全名放 `.subtitle`
- 长文分节：大节 `h3.sec`（上空两行），小节 `h4.sub`（上空一行）
- credit 是两列 grid（标签 / 值）；项目页写 CL / Organizer、Date / Period、Role、Place 等
- 作品页 `Exhibited at` 里的展览名会自动链到对应展览页

## dia=log（`dia-log.html`）

独立项目。首页 ARTWORK 的 Dialog 卡片和导航栏 `dia=log` **都指向这一页**（原 `work-dialog.html` 已并入并删除）。
- 顶部：作品说明，不分栏，宽度 = 下方三栏网格的前两栏；英文 → 日文 → 小字 credit
- 下方：三栏正方形翻转卡片（≤620px 两栏），**卡片下不放说明文字**
- 点击 / Enter / 空格 翻到背面显示这一则的说明，再点翻回（`js/site.js` 里的事件委托）
- 翻转用 CSS 3D：`perspective` + `preserve-3d` + `backface-visibility: hidden`，
  `-webkit-` 前缀全部写上，正面也显式 `rotateY(0deg)`（iOS Safari 需要）；
  正方形用 `::before{padding-top:100%}` 撑高，兼容面比 `aspect-ratio` 广；
  系统开启「减少动态效果」时改为淡入淡出
- 现在 8 张卡片（顺序固定）：
  1. `dialog_01_card.jpg`（和首页卡片同一张）→ 背面 `dia=log (2024.3~)`
  2. `dialog_01_flip.jpg` → `1. 看人家艺术家都这么做 / Comming soon <dia=log>`
  3–8. `dialog_02 / 03 / 05 / 06 / 07 / 08_flip.jpg` → 各自的 dia=log 对话（没有 04）
- 背面第一行加粗，空行分段；文字超出正方形时背面可以滚动

## about.html：三栏

参照 Wix 旧站 about 页的内容，按现在的排版重排。
| 左栏 | 中栏 | 右栏 |
|---|---|---|
| 图片（`about_01_portrait`）→ 1220 英文 → 日文 → credit（email / ins） | YANG HSIN-YI：英文职位 + 简介 → 日文职位 + 简介 → credit（ins / researchmap） | LU MENGYAO：同左 |
每栏复用 `.entry-body` 的样式（所以 `.about-3col .entry-body{grid-column:auto}` 必须保留，否则会跑到第 4 栏）。
≤900px 叠成一栏。**手机版规则必须写在 `.about-3col` 基础规则之后**，写在前面会被覆盖（2026-09-15 踩过）。
旧站英文里的 `Deisgn` `Sciene` 已改成 `Design` `Science`。

## 清单表（exhibitions / research paper）

整行可点的做法：`<tr>` 里**每个 `<td>` 各放一个铺满的 `<a>`**（`display:block` + padding），
所以点这一行任意位置都能跳转，不只是文字上。

悬停时**文字保持黑色，整行底色变 `#e2b6ff`**：
```css
.list-table tbody tr:hover td{ background-color: var(--row-hover, #e2b6ff); }
.list-table tbody tr:hover td > a{ color: var(--fg); background-color: transparent; }
```
窄屏（≤900px）表格塌成一条条的块，不横滚。

## 展览详情页（三级页）

现在共 8 场，清单按日期倒序，**最新两场**：
- `exhibition-lore.html` — Lore of the Stargazers | wenliang.C x 1220（2026.09，BANANAFISH 上海），全文 + wenliang.C / 1220 介绍 + 外链
- `exhibition-textopia.html` — Textopia: Dwelling Places of Language（2026.07，深圳湾文化广场），展示信息 + 两个外链
正文里的小标题用 `h3`，外部链接放在 `<p class="links">`（带下划线，长网址会自动折行）。
作品页 credit 里的这两个展览名也链到了对应展览页。

**展览页不单独维护图和作品说明，而是由 `tools/build-exhibitions.py` 从对应作品页生成**（2026-09-15 起）：
- 版式和作品页一样（`.entry-5col`，左 3 栏图 / 右 2 栏文字）
- 一级标题 = **作品名**（不是展览名）
- 右栏顺序：作品名 → 展览信息 `.ex-meta`（Date / Venue / City / Type）→ 出展作品链接
  → 展览专属文字 `.ex-text`（只有 Lore、Textopia 有，存在 `tools/fragments/`）→ 细线 `.ex-sep` → 作品页的英文 / 日文 / credit
- 展览 ↔ 作品对应写在脚本的 `EX` 里：lore→human-star、textopia→minatomachi、mau-1m→k-alice、mujicom→boxed-ukiyo、
  1m-ichigaya→re-discourse、suwon→boxed-ukiyo、nezu-itonami→regional-no1、kannon-street→discourse
- **改了作品页的图或文字之后必须跑一次**：`python3 tools/build-exhibitions.py`，否则展览页还是旧的
- 旧的 `.split-entry` 左右对半版式已不再用于展览页

## 内容架构

四类实体，互相引用，不是树状目录：

```
作品 Work ←─展示于─→ 展览 Exhibition
   ↑                     ↑
   │产出                 │记录
项目 Project ──发表──→ 论文 Paper
```

三个入口指向同一批内容：图墙（视觉）/ SELECTED ARTWORKS（清单）/ SELECTED RESEARCH&PROJECTS（脉络）。

## 文件结构

- `index.html` — 首页：顶栏四栏 + ARTWORK / PROJECT 两栏卡片
- `tools/image-table.py` — 扫描页面生成 `IMAGE-NAMING.md`
- `tools/build-exhibitions.py` — 从作品页生成展览页；`tools/fragments/` 存展览专属文字
- `artworks.html` — 全部作品，双列卡片（顶栏 `view all→` 进这里）
- `planning.html` — 全部项目，双列卡片
- `work-*.html` — 作品详情
- `planning.html` / `project-*.html` — 项目
- `exhibitions.html` / `exhibition-*.html` — 展览
- `publication.html` — Publication 一览（三条入口）
- `research-paper.html` — 论文表 11 篇，含真实要旨（Year / Title / Authors / Publication / 要旨）
- `about.html` — 成员与组合简介
- `category.html` / `work.html` / `text.html` — 空白模板，加页面时复制

## 图片的组织方式

**原图和网页用图分开放（2026-09-15 起）**：
- `images/<作品文件夹>/` —— 用户放**新原图**的地方。网页**不直接**加载这里的图
- **旧原图已存档到** `/Users/lumy/Documents/1220/1220website documents/web images archive/`（2026-09-15 用户挪走的）。
  `tools/make-web-images.py` 顶部的 `SOURCES` 会同时扫描 `images/` 和这个存档文件夹；存档挪了位置要改这里
- `images-web/<作品文件夹>/` —— **网页实际加载的小图**，由脚本自动生成，不要手动改
  卡片 card / 翻转卡片 flip 长边 1400px，其余 2000px（比这小的不放大）；
  统一铺白底（透明 PNG 不会变黑）、转 sRGB、JPEG 质量 80
- 转换用 macOS 自带 ImageIO（`tools/web-image.swift`），能读 JPEG / PNG / AVIF / CMYK，**读不了 PDF**

**加图 / 换图后只跑这一条**：
```bash
sh tools/update-images.sh
```
它依次做：① 生成小图 `make-web-images.py`（同时把页面里 `images/…` 改成 `images-web/…`）
→ ② 详情页按小图文件夹里的 `_main` 重接 `wire-detail-images.py`
→ ③ 展览页同步 `build-exhibitions.py` → ④ 命名表 `image-table.py` → ⑤ 更新缓存版本号。
dia=log 翻转卡片的顺序是手工定的，不在自动流程里。


用户按作品名建了子文件夹放原图，例如 `images/NEZU_Boxed Ukiyo/`。
**保持这个结构**，页面里用百分号编码的路径直接引用：

```html
<img src="images/NEZU_Boxed%20Ukiyo/nezu01_01_card.jpg" alt="…">
```

文件夹名里有空格、`×`、`⇄` 都可以，但 src 必须百分号编码。
命名规则和**全站每一页的图位表**见 `IMAGE-NAMING.md`。
这张表由 **`tools/image-table.py`** 扫描页面自动生成——加图、增删图位、新增页面之后跑一次：
```bash
python3 tools/image-table.py
```
新增页面时要在脚本里的 `PAGES` 加一行（页面、项目代号、图片文件夹、显示名）。
about 左栏的图是 `images/About/about_01_portrait.jpg`，流水线会自动转成小图并接进 about.html
（2026-09-16：用户曾把它直接放进 `images-web/` 根目录，about.html 又还是灰色方块，所以不显示；已挪回 `images/About/`）。
**不要往 `images-web/` 里直接放图**，那是自动生成的。展览页不单独放图。

**上传 GitHub 注意**：本地文件夹不是 git 仓库，用户是网页上传。
网页要显示图，必须上传 `images-web/`（`images/` 原图不用传）；GitHub Pages 区分大小写，
文件夹名、文件名、扩展名大小写要和页面里完全一致（例如 `About` ≠ `about`，`.jpg` ≠ `.JPG`）。
本地改了图或页面后，要把改动的 html、`images-web/` 里对应的图重新上传。

**`images-web/` 的文件夹名和 `images/` 不完全一样**（2026-09-16）：
macOS 把「プ」「が」这类浊音假名拆成两个字符存（NFD），网页里写的是合成的一个字符（NFC）。
Mac 本地两种都能打开，GitHub Pages 会当成不同名字 → 404。
所以含浊音的文件夹在 `images-web/` 里用纯英文名，映射写在 **`tools/webnames.py`**：
| `images/`（原图，不改） | `images-web/`（网页用） |
|---|---|
| `根津プロジェクト` | `nezu-project` |
| `つながる楽しい楽市` | `tsunagaru-rakuichi` |
以后新建含浊音 / 半浊音假名的原图文件夹，要在 `webnames.py` 里加一行，再跑 `sh tools/update-images.sh`。
`解体祭`、`HUMAN⇄STAR LORE`、`CAFA × MAU WORKSHOP` 不受影响（没有可拆开的字符）。
**作品 / 项目详情页的图 = 文件夹里所有 `<代号>_NN_main.jpg`，按序号排**；序号跳号没关系（按实际文件排）。
加了新的 main 图之后，要重新接进页面（再跑 build-exhibitions 同步展览页），然后跑 image-table。
`_of the Shitamachi_ & _sonomono museum_` 文件夹用户说不用管，命名表里已忽略。

**图片格式注意（2026-09-15 扫描发现）**：
- 很多文件扩展名是 `.jpg`，实际是 **PNG 或 AVIF**（根津项目的 main 图全是 AVIF）。浏览器会按内容识别，能显示；
  但 AVIF 在 iOS 15 及更早的 Safari 上不显示。
- `yamanote_10_main.jpg` 实际是 **132MB 的 CMYK PDF**，浏览器无法显示，**已从 K_Alice 页拿掉**，等用户导出成 JPG 再加回。
  以后接图前先用 `file` 命令确认真实格式。
- **原图普遍很大**（单张最大 36.8MB，dialog 的 PNG 是 9000×11250），上线前需要另存网页用的小图，原图保留。
- 灰色占位 svg 文件已被用户从 `images/` 删除。haisha / tanaka / goshoura 详情页现在只有卡片图一张；
  about 左栏是 CSS 画的灰色方块 `.about-fig-empty`，放了 `about_01_portrait.jpg` 再换回 `<img>`。
  空白模板 `category.html` / `work.html` / `text.html` 里仍引用已删除的 svg（不可达，不影响网站）。
- `js/site.js` — 页头 / 菜单 / 页脚，**全站共用一份，改这里全站生效**
- `css/style.css` — 全部样式，可调变量在文件开头
- `serve.py` — 本地预览服务器（带 no-cache）
- `IMAGE-NAMING.md` — 图片命名规则和改名对照表

## GitHub 上传用的副本（2026-09-16 发现）

- 本地开发文件夹：`/Users/lumy/Documents/1220/1220website`（在这里改）
- **上传 GitHub 用的是另一份副本**：`/Users/lumy/Documents/1220/1220-website-github`
  - git 仓库，远端 `https://github.com/ruru-my/1220-website.git`，首次提交 `1st commit20260915`
  - 是 09-15 21:48 从开发文件夹复制过去的，**之后开发文件夹的修改不会自动进去**
- GitHub 上 about 图不显示的原因：副本里 `about.html` 还是灰色方块，
  且 `about_01_portrait.jpg` 被放在 `images-web/` 根目录（页面没引用）
- 副本 `images-web/` 里仍是 `根津プロジェクト` `つながる楽しい楽市`（NFD 编码），上 GitHub 可能 404
- **同步副本 / git 提交 / 推送都要先问用户**（推送 = 公开发布）

## 本地预览

```bash
python3 serve.py
```

http://localhost:5173

## 缓存注意

`css/style.css` 和 `js/site.js` 的链接后面带 `?v=时间戳`。
**每次改完 CSS 或 JS 都必须更新所有 html 里的 `?v=` 数字**——忘了的话用户看到的是旧样式，
会以为布局坏了（2026-09-10 首页两栏就因此"消失"过一次）。
一条命令搞定：

```bash
cd /Users/lumy/Documents/1220/1220website && V=$(date +%s) && sed -i '' "s|?v=[0-9]*|?v=$V|g" *.html && echo "已更新到 v=$V"
```

## 待办

- [x] 首页 18 张卡片图**全部换成真图**
- [ ] 详情页图位仍是灰色占位图（展览页展示风景、作品页主图/细部）
- [ ] email 现在写成 `no.1220and1220[at]gmail.com`（防爬虫），是纯文本不可点
- [x] 作品页 10 个、项目页 8 个、dia=log 说明：真实文字已全部放入（2026-09-10）
- [ ] 首页卡片 meta 还空着 2 格：Minatomachi / HUMAN⇄STAR 的 Year
- Dialog 卡片：Year = `2024.3~`，Form 行已删；tanzaku 卡片 Form 行已删（首页和 artworks.html 都改了）
- [x] Tanaka 卡片 Year = `2023.11-2024.1`（用户已确认）
- Tanaka 项目页 credit 的 Support 下面加了 Link → https://transwhite.cn/EXHIBITION
- [x] dia=log 翻转卡片：8 张图 + 背面文字已放入
- [x] 详情页图（2026-09-15）：9 个作品页、6 个项目页已接上文件夹里的 main 图；haisha / goshoura / tanaka 保持现状
- [x] `artwork.html` 已删除
- [ ] 序号跳号待确认：`convivi` 缺 01、03；`nezupj` 缺 05；`dialog` flip 缺 04
- [x] `yamanote_10_main.jpg` 用户已换成 PNG，已接回 K_Alice 页
- [x] 网页用小图已生成（`images-web/`），全站改用小图
- [ ] 已删除：`field.html`、`work-keelung-tibet.html`、`project-amakusa.html`（Keelung / AMAKUSA 暂不放）
- [ ] 提案未做：地点索引 places.html、年表、文体索引、colophon
