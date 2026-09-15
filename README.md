# 1220website — 骨架说明

## 文件都是干什么的

```
1220website/
├── index.html              首页：左边 1220 信息栏 + 右边作品图墙
│
├── artwork.html            Art work 一覧
├── work-boxed-ukiyo.html   ┐
├── work-discourse.html     │
├── work-re-discourse.html  ├ 作品詳細ページ（5 件）
├── work-regional-no1.html  │
├── work-k-alice.html       ┘
│
├── planning.html           R B Planning 一覧
├── project-nezu.html       企画ページ（Overview / Research / … / Outcomes）
├── field.html              Field / re_search（Under Construction）
├── publication.html        論文表（Year / Title / Authors / Publication / Abstract）
├── about.html              about & contact
│
├── category.html           ← 空白テンプレート（一覧ページを増やすとき複製）
├── work.html               ← 空白テンプレート（作品ページを増やすとき複製）
├── text.html               ← 空白テンプレート（文章ページを増やすとき複製）
│
├── css/style.css           見た目。色・余白は先頭の変数に
├── js/site.js              ヘッダー + メニュー + フッター（全ページ共通）
├── images/                 画像。今はグレーの占位図
└── README.md               このファイル
```

没有框架、没有编译步骤。改完文件，浏览器刷新就看到。

## 现在哪些是真的、哪些是占位

**真的**（照着现行 Wix 站搬过来的）

- 导航结构：Art work / R B Planning / Field / Publication / about & contact
- 5 件作品的标题，含 `(as Column)` `(as Novel)` 这类文体标记
- 每件作品的 `Info / Created in / Photo / Exhibited at` 明细
- 11 篇论文的 Year / Title / Authors / Publication
- 两位成员的姓名、头衔、所属、ins、researchmap
- email、展览履历、版权行

**占位**（等你填）

- 所有正文段落（作品说明、项目各节、成员简介、论文摘要）
- 首页那句标语
- 全部图片

## 还没做的

现行站里这几项在导航里留了位置，但页面还没做，链接指向 `#`：
Haisha、Guangzhou、Keelung_Tibet(invite)、Ichigaya Rakuichi、
Cafa_workshop、Goshoura Art Plan。
要做的时候复制 `work.html` 或 `project-nezu.html` 改名，
再去 `js/site.js` 把菜单里的 `#` 换成新文件名。

## 排版规则（改内容时别打破它）

这套排版只有**一个字号：16px，行高 20px**。首页标语、章节标题、正文、
页脚全都一样大。层级靠三样东西做出来：

1. **加粗** —— 标题就是加粗的正文
2. **空行** —— 段落之间 20px，段落组之间 20–24px
3. **细线** —— 一条 1px 的黑线，用来分区

想强调什么，**不要放大字号**，加粗或者空一行就够了。这是参考站
（sulki-min.com）整套视觉成立的原因。

字体是 Noto Sans（西文）→ Hiragino / 苹方（中日文）→ Helvetica（兜底）。
Noto Sans 从 Google Fonts 拿，断网的时候会自动退回 Helvetica，不影响排版。

## 改页头、导航、页脚

**只改 `js/site.js` 一个文件**，四个页面一起变。

- 站名：文件最上面的 `SITE_NAME`（现在是 `1220:`）
- 菜单条目：`MENU_HTML` 里那几组 `<h3>` + `<ul>`
- 页脚：`FOOTER_HTML`

菜单里的 `href` 已经指向真实页面。以后每做一件作品，
复制一份 `work.html` 改名，再把菜单里的链接指过去。

## 首页左边那条信息栏

在 `index.html` 的 `<aside class="info-sidebar">` 里面。结构是：

```html
<p class="info-title">EXHIBITIONS</p>       <!-- 加粗小标题 -->
<div class="info-block info-list">
  <div class="row">
    <span class="label">2026.06</span>       <!-- 左列：年份，固定宽 -->
    <span class="value">内容占位</span>       <!-- 右列：内容，自动换行 -->
  </div>
  ...
</div>
```

- 加一条就复制一行 `<div class="row">`
- 想改左边年份那列的宽度：`css/style.css` 里的 `--label-col`（现在 72px）
- 想改整条边栏的宽度：`--sidebar`（现在 288px）
- 边栏会跟着页面滚，滚到底就停住。不想要这个效果，
  把 `.info-sidebar` 里 `position: sticky` 那 4 行删掉

## 论文表（publication.html）

一行论文就是一个 `<tr>`，五个 `<td>` 分别是年份 / 标题 / 作者 / 发表处 / 摘要。
加一篇就复制一行。表格在窄屏会自动塌成一条条的块，不会横向滚动。

**注意**：表格没有缩小字号，还是 16px，靠列宽和细线分层——
这是整套排版的规矩，别为了塞进更多列去调小字号。

## 换图片

1. 把图片放进 `images/`（jpg 或 png 都行）
2. 找到对应那一行，改三处：

```html
<a href="work-01.html" title="作品名">
  <img src="images/你的图.jpg" alt="作品名" width="720" height="540">
</a>
```

- `src` → 图片文件名
- `alt` / `title` → 作品名
- `width` / `height` → **在页面上显示多大**（不是原图尺寸）

最后这一步决定图墙的节奏：故意让大小不一样，才有那种松散拼贴感。
宽度写 90 就是小小一张，写 1200 就横跨整行。每行的图会**底边对齐**。

想加一张就整段复制，想删就整段删掉。

## 本地预览

```bash
python3 -m http.server 5173
```

浏览器打开 http://localhost:5173
（直接双击 index.html 也能看，起服务器只是更接近真实环境。）
