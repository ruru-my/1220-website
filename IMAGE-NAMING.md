# 图片命名表 —— 全站每一页

> 2026-09-15 由 `tools/image-table.py` 从当前页面自动扫描生成。加图或改页面后重新跑一次：`python3 tools/image-table.py`

## 命名规则

```
<项目代号>_<两位序号>_<类型>.jpg
```

| 类型 | 用在哪 | 形状 |
|---|---|---|
| `card` | 首页 / 一览页卡片 | **正方形**（会被裁成正方形） |
| `main` | 作品 / 项目详情页左侧三栏的图 | 竖横都可，宽度固定铺满三栏 |
| `install` | 展览页左侧的展示风景 | 竖横都可 |
| `portrait` | about 页左栏 | 竖横都可 |
| `flip` | dia=log 翻转卡片正面 | **正方形** |

**状态**：✅ 已就位　↺ 暂借卡片图（能用；想换专门的图就按表命名）　△ 用的是还没改名的原图　⬜ 灰色占位　↪ 展览页沿用作品页的图

**放在哪**：`images/<文件夹>/<文件名>`。文件夹沿用现在按作品建的那些；about 放 `images/About/`（要新建）。**展览页不单独放图**，自动沿用对应作品页的图和文字。

**想加更多图**：详情页图位不限数量，按序号往后排（`_04_main.jpg`、`_05_main.jpg`…）放进文件夹，告诉我一声就加进页面。

---

## 首页 / 一览

### 首页

`index.html`

| # | 卡片 | 状态 | 文件 |
|---|---|---|---|
| 1 | NEZU_Boxed Ukiyo (as Column) | ✅ 已就位 | `images-web/NEZU_Boxed Ukiyo/nezu01_01_card.jpg` |
| 2 | Minatomachi_“Wait Here When the Red Light Is On”（as Poem） | ✅ 已就位 | `images-web/Minatomachi/minato01_01_card.jpg` |
| 3 | HUMAN⇄STAR_観星 Lore of the Stargazers（as Lore） | ✅ 已就位 | `images-web/HUMAN⇄STAR LORE/humanstar_01_card.jpg` |
| 4 | NEZU_Discourse (as Nonfiction Literature) | ✅ 已就位 | `images-web/NEZU_Discourse/nezu02_01_card.jpg` |
| 5 | NEZU_Regional No.1 (as Ethnography) | ✅ 已就位 | `images-web/NEZU_Regional No.1/nezu03_01_card.jpg` |
| 6 | YAMANOTE_Plan: K_Alice (as Novel) | ✅ 已就位 | `images-web/YAMANOTE_K_Alice/yamanote_01_card.jpg` |
| 7 | re_search | ✅ 已就位 | `images-web/re_search/research_01_card.jpg` |
| 8 | HAISHA (as script) | ✅ 已就位 | `images-web/Haisha/haisha_01_card.jpg` |
| 9 | tanzaku | ✅ 已就位 | `images-web/tanzaku/tanzaku_01_card.jpg` |
| 10 | Dialog | ✅ 已就位 | `images-web/Dialog/dialog_01_card.jpg` |
| 11 | 根津プロジェクト：営みの美術館 2022-2024 | ✅ 已就位 | `images-web/nezu-project/nezupj_01_card.jpg` |
| 12 | 解体祭 | ✅ 已就位 | `images-web/解体祭/kaitaisai_01_card.jpg` |
| 13 | CAFA×MAU WORKSHOP 都市における知覚と体験 | ✅ 已就位 | `images-web/CAFA × MAU WORKSHOP/cafamau_01_card.jpg` |
| 14 | Material and System: Tanaka Yoshihisa | ✅ 已就位 | `images-web/Material and System Tanaka/tanaka_01_card.jpg` |
| 15 | DNP・武蔵美・良品計画「つながる楽しい楽市」 | ✅ 已就位 | `images-web/tsunagaru-rakuichi/tsunagaru_01_card.jpg` |
| 16 | Column_Japanese Creative Studio Visit Series: EDGE | ✅ 已就位 | `images-web/Column_EDGE/edge_01_card.jpg` |
| 17 | Goshoura Art Plan | ✅ 已就位 | `images-web/Goshoura Art Plan/goshoura_01_card.jpg` |
| 18 | Convivi Lab Visual Identity & Posters | ✅ 已就位 | `images-web/Convivi Lab/convivi_01_card.jpg` |

### Artworks 一览（view all）

`artworks.html`

| # | 卡片 | 状态 | 文件 |
|---|---|---|---|
| 1 | NEZU_Boxed Ukiyo (as Column) | ✅ 已就位 | `images-web/NEZU_Boxed Ukiyo/nezu01_01_card.jpg` |
| 2 | Minatomachi_“Wait Here When the Red Light Is On”（as Poem） | ✅ 已就位 | `images-web/Minatomachi/minato01_01_card.jpg` |
| 3 | HUMAN⇄STAR_観星 Lore of the Stargazers（as Lore） | ✅ 已就位 | `images-web/HUMAN⇄STAR LORE/humanstar_01_card.jpg` |
| 4 | NEZU_Discourse (as Nonfiction Literature) | ✅ 已就位 | `images-web/NEZU_Discourse/nezu02_01_card.jpg` |
| 5 | NEZU_Regional No.1 (as Ethnography) | ✅ 已就位 | `images-web/NEZU_Regional No.1/nezu03_01_card.jpg` |
| 6 | YAMANOTE_Plan: K_Alice (as Novel) | ✅ 已就位 | `images-web/YAMANOTE_K_Alice/yamanote_01_card.jpg` |
| 7 | re_search | ✅ 已就位 | `images-web/re_search/research_01_card.jpg` |
| 8 | HAISHA (as script) | ✅ 已就位 | `images-web/Haisha/haisha_01_card.jpg` |
| 9 | tanzaku | ✅ 已就位 | `images-web/tanzaku/tanzaku_01_card.jpg` |
| 10 | Dialog | ✅ 已就位 | `images-web/Dialog/dialog_01_card.jpg` |
| 11 | Re-Discourse: 寄せ集め1号 (as Nonfiction Literature) | ✅ 已就位 | `images-web/NEZU_Discourse/nezu02_01_card.jpg` |

和首页是**同一批文件**，不用另外准备。

### Research & Projects 一览（view all）

`planning.html`

| # | 卡片 | 状态 | 文件 |
|---|---|---|---|
| 1 | 根津プロジェクト：営みの美術館 2022-2024 | ✅ 已就位 | `images-web/nezu-project/nezupj_01_card.jpg` |
| 2 | 解体祭 | ✅ 已就位 | `images-web/解体祭/kaitaisai_01_card.jpg` |
| 3 | CAFA×MAU WORKSHOP 都市における知覚と体験 | ✅ 已就位 | `images-web/CAFA × MAU WORKSHOP/cafamau_01_card.jpg` |
| 4 | Material and System: Tanaka Yoshihisa | ✅ 已就位 | `images-web/Material and System Tanaka/tanaka_01_card.jpg` |
| 5 | DNP・武蔵美・良品計画「つながる楽しい楽市」 | ✅ 已就位 | `images-web/tsunagaru-rakuichi/tsunagaru_01_card.jpg` |
| 6 | Column_Japanese Creative Studio Visit Series: EDGE | ✅ 已就位 | `images-web/Column_EDGE/edge_01_card.jpg` |
| 7 | Goshoura Art Plan | ✅ 已就位 | `images-web/Goshoura Art Plan/goshoura_01_card.jpg` |
| 8 | Convivi Lab Visual Identity & Posters | ✅ 已就位 | `images-web/Convivi Lab/convivi_01_card.jpg` |

和首页是**同一批文件**，不用另外准备。

---

## ABOUT

### about & contact

`about.html`　·　文件夹 `images/About/`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 图 01 | ✅ 已就位 | `about_01_portrait.jpg` | `about_01_portrait.jpg` |

---

## 作品页 ARTWORK

### NEZU_Boxed Ukiyo (as Column)

`work-boxed-ukiyo.html`　·　文件夹 `images/NEZU_Boxed Ukiyo/`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 图 01 | ✅ 已就位 | `nezu01_01_main.jpg` | `nezu01_01_main.jpg` |
| 图 02 | ✅ 已就位 | `nezu01_02_main.jpg` | `nezu01_02_main.jpg` |
| 图 03 | ✅ 已就位 | `nezu01_03_main.jpg` | `nezu01_03_main.jpg` |
| 图 04 | ✅ 已就位 | `nezu01_04_main.jpg` | `nezu01_04_main.jpg` |
| 图 05 | ✅ 已就位 | `nezu01_05_main.jpg` | `nezu01_05_main.jpg` |
| 图 06 | ✅ 已就位 | `nezu01_06_main.jpg` | `nezu01_06_main.jpg` |
| 图 07 | ✅ 已就位 | `nezu01_07_main.jpg` | `nezu01_07_main.jpg` |
| 图 08 | ✅ 已就位 | `nezu01_08_main.jpg` | `nezu01_08_main.jpg` |

### Minatomachi_“Wait Here When the Red Light Is On”（as Poem）

`work-minatomachi-01.html`　·　文件夹 `images/Minatomachi/`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 图 01 | ✅ 已就位 | `minato01_01_main.jpg` | `minato01_01_main.jpg` |
| 图 02 | ✅ 已就位 | `minato01_02_main.jpg` | `minato01_02_main.jpg` |
| 图 03 | ✅ 已就位 | `minato01_03_main.jpg` | `minato01_03_main.jpg` |
| 图 04 | ✅ 已就位 | `minato01_04_main.jpg` | `minato01_04_main.jpg` |
| 图 05 | ✅ 已就位 | `minato01_05_main.jpg` | `minato01_05_main.jpg` |

### HUMAN⇄STAR_観星 Lore of the Stargazers（as Lore）

`work-human-star.html`　·　文件夹 `images/HUMAN⇄STAR LORE/`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 图 01 | ✅ 已就位 | `humanstar_01_main.jpg` | `humanstar_01_main.jpg` |
| 图 02 | ✅ 已就位 | `humanstar_02_main.jpg` | `humanstar_02_main.jpg` |
| 图 03 | ✅ 已就位 | `humanstar_03_main.jpg` | `humanstar_03_main.jpg` |
| 图 04 | ✅ 已就位 | `humanstar_04_main.jpg` | `humanstar_04_main.jpg` |
| 图 05 | ✅ 已就位 | `humanstar_05_main.jpg` | `humanstar_05_main.jpg` |
| 图 06 | ✅ 已就位 | `humanstar_06_main.jpg` | `humanstar_06_main.jpg` |
| 图 07 | ✅ 已就位 | `humanstar_07_main.jpg` | `humanstar_07_main.jpg` |

### NEZU_Discourse (as Nonfiction Literature)

`work-discourse.html`　·　文件夹 `images/NEZU_Discourse/`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 图 01 | ✅ 已就位 | `nezu02_01_main.jpg` | `nezu02_01_main.jpg` |
| 图 02 | ✅ 已就位 | `nezu02_02_main.jpg` | `nezu02_02_main.jpg` |
| 图 03 | ✅ 已就位 | `nezu02_03_main.jpg` | `nezu02_03_main.jpg` |
| 图 04 | ✅ 已就位 | `nezu02_04_main.jpg` | `nezu02_04_main.jpg` |
| 图 05 | ✅ 已就位 | `nezu02_05_main.jpg` | `nezu02_05_main.jpg` |
| 图 06 | ✅ 已就位 | `nezu02_06_main.jpg` | `nezu02_06_main.jpg` |
| 图 07 | ✅ 已就位 | `nezu02_07_main.jpg` | `nezu02_07_main.jpg` |

### NEZU_Regional No.1 (as Ethnography)

`work-regional-no1.html`　·　文件夹 `images/NEZU_Regional No.1/`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 图 01 | ✅ 已就位 | `nezu03_01_main.jpg` | `nezu03_01_main.jpg` |
| 图 02 | ✅ 已就位 | `nezu03_02_main.jpg` | `nezu03_02_main.jpg` |
| 图 03 | ✅ 已就位 | `nezu03_03_main.jpg` | `nezu03_03_main.jpg` |
| 图 04 | ✅ 已就位 | `nezu03_04_main.jpg` | `nezu03_04_main.jpg` |
| 图 05 | ✅ 已就位 | `nezu03_05_main.jpg` | `nezu03_05_main.jpg` |
| 图 06 | ✅ 已就位 | `nezu03_06_main.jpg` | `nezu03_06_main.jpg` |
| 图 07 | ✅ 已就位 | `nezu03_07_main.jpg` | `nezu03_07_main.jpg` |
| 图 08 | ✅ 已就位 | `nezu03_08_main.jpg` | `nezu03_08_main.jpg` |

### YAMANOTE_Plan: K_Alice (as Novel)

`work-k-alice.html`　·　文件夹 `images/YAMANOTE_K_Alice/`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 图 01 | ✅ 已就位 | `yamanote_01_main.jpg` | `yamanote_01_main.jpg` |
| 图 02 | ✅ 已就位 | `yamanote_02_main.jpg` | `yamanote_02_main.jpg` |
| 图 03 | ✅ 已就位 | `yamanote_03_main.jpg` | `yamanote_03_main.jpg` |
| 图 04 | ✅ 已就位 | `yamanote_04_main.jpg` | `yamanote_04_main.jpg` |
| 图 05 | ✅ 已就位 | `yamanote_05_main.jpg` | `yamanote_05_main.jpg` |
| 图 06 | ✅ 已就位 | `yamanote_06_main.jpg` | `yamanote_06_main.jpg` |
| 图 07 | ✅ 已就位 | `yamanote_07_main.jpg` | `yamanote_07_main.jpg` |
| 图 08 | ✅ 已就位 | `yamanote_08_main.jpg` | `yamanote_08_main.jpg` |
| 图 09 | ✅ 已就位 | `yamanote_09_main.jpg` | `yamanote_09_main.jpg` |
| 图 10 | ✅ 已就位 | `yamanote_10_main.jpg` | `yamanote_10_main.jpg` |

### re_search

`work-re-search.html`　·　文件夹 `images/re_search/`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 图 01 | ✅ 已就位 | `research_01_main.jpg` | `research_01_main.jpg` |
| 图 02 | ✅ 已就位 | `research_02_main.jpg` | `research_02_main.jpg` |
| 图 03 | ✅ 已就位 | `research_03_main.jpg` | `research_03_main.jpg` |
| 图 04 | ✅ 已就位 | `research_04_main.jpg` | `research_04_main.jpg` |
| 图 05 | ✅ 已就位 | `research_05_main.jpg` | `research_05_main.jpg` |
| 图 06 | ✅ 已就位 | `research_06_main.jpg` | `research_06_main.jpg` |
| 图 07 | ✅ 已就位 | `research_07_main.jpg` | `research_07_main.jpg` |
| 图 08 | ✅ 已就位 | `research_08_main.jpg` | `research_08_main.jpg` |
| 图 09 | ✅ 已就位 | `research_09_main.jpg` | `research_09_main.jpg` |
| 图 10 | ✅ 已就位 | `research_10_main.jpg` | `research_10_main.jpg` |

### HAISHA (as script)

`work-haisha.html`　·　文件夹 `images/Haisha/`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 图 01 | ↺ 暂借卡片图 | `haisha_01_card.jpg` | `haisha_01_main.jpg` |

### tanzaku

`work-tanzaku.html`　·　文件夹 `images/tanzaku/`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 图 01 | ✅ 已就位 | `tanzaku_01_main.jpg` | `tanzaku_01_main.jpg` |
| 图 02 | ✅ 已就位 | `tanzaku_02_main.jpg` | `tanzaku_02_main.jpg` |
| 图 03 | ✅ 已就位 | `tanzaku_03_main.jpg` | `tanzaku_03_main.jpg` |
| 图 04 | ✅ 已就位 | `tanzaku_04_main.jpg` | `tanzaku_04_main.jpg` |
| 图 05 | ✅ 已就位 | `tanzaku_05_main.jpg` | `tanzaku_05_main.jpg` |
| 图 06 | ✅ 已就位 | `tanzaku_06_main.jpg` | `tanzaku_06_main.jpg` |

### Re-Discourse: 寄せ集め1号

`work-re-discourse.html`　·　文件夹 `images/Re-editing Discourse_ a symposium about the dialogue flow between/`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 图 01 | ✅ 已就位 | `nezu04_01_main.jpg` | `nezu04_01_main.jpg` |
| 图 02 | ✅ 已就位 | `nezu04_02_main.jpg` | `nezu04_02_main.jpg` |
| 图 03 | ✅ 已就位 | `nezu04_03_main.jpg` | `nezu04_03_main.jpg` |
| 图 04 | ✅ 已就位 | `nezu04_04_main.jpg` | `nezu04_04_main.jpg` |
| 图 05 | ✅ 已就位 | `nezu04_05_main.jpg` | `nezu04_05_main.jpg` |
| 图 06 | ✅ 已就位 | `nezu04_06_main.jpg` | `nezu04_06_main.jpg` |
| 图 07 | ✅ 已就位 | `nezu04_07_main.jpg` | `nezu04_07_main.jpg` |

---

## dia=log

### dia=log

`dia-log.html`　·　文件夹 `images/Dialog/`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 卡片 01 | ✅ 已就位 | `dialog_01_card.jpg` | `dialog_01_card.jpg` |
| 卡片 02 | ✅ 已就位 | `dialog_01_flip.jpg` | `dialog_01_flip.jpg` |
| 卡片 03 | ✅ 已就位 | `dialog_02_flip.jpg` | `dialog_02_flip.jpg` |
| 卡片 04 | ✅ 已就位 | `dialog_03_flip.jpg` | `dialog_03_flip.jpg` |
| 卡片 05 | ✅ 已就位 | `dialog_05_flip.jpg` | `dialog_05_flip.jpg` |
| 卡片 06 | ✅ 已就位 | `dialog_06_flip.jpg` | `dialog_06_flip.jpg` |
| 卡片 07 | ✅ 已就位 | `dialog_07_flip.jpg` | `dialog_07_flip.jpg` |
| 卡片 08 | ✅ 已就位 | `dialog_08_flip.jpg` | `dialog_08_flip.jpg` |

---

## 项目页 PROJECT

### 根津プロジェクト：営みの美術館

`project-nezu.html`　·　文件夹 `images/根津プロジェクト/`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 图 01 | ✅ 已就位 | `nezupj_01_main.jpg` | `nezupj_01_main.jpg` |
| 图 02 | ✅ 已就位 | `nezupj_02_main.jpg` | `nezupj_02_main.jpg` |
| 图 03 | ✅ 已就位 | `nezupj_03_main.jpg` | `nezupj_03_main.jpg` |
| 图 04 | ✅ 已就位 | `nezupj_04_main.jpg` | `nezupj_04_main.jpg` |
| 图 05 | ✅ 已就位 | `nezupj_06_main.jpg` | `nezupj_06_main.jpg` |
| 图 06 | ✅ 已就位 | `nezupj_07_main.jpg` | `nezupj_07_main.jpg` |
| 图 07 | ✅ 已就位 | `nezupj_08_main.jpg` | `nezupj_08_main.jpg` |
| 图 08 | ✅ 已就位 | `nezupj_09_main.jpg` | `nezupj_09_main.jpg` |
| 图 09 | ✅ 已就位 | `nezupj_10_main.jpg` | `nezupj_10_main.jpg` |
| 图 10 | ✅ 已就位 | `nezupj_11_main.jpg` | `nezupj_11_main.jpg` |
| 图 11 | ✅ 已就位 | `nezupj_12_main.jpg` | `nezupj_12_main.jpg` |
| 图 12 | ✅ 已就位 | `nezupj_13_main.jpg` | `nezupj_13_main.jpg` |
| 图 13 | ✅ 已就位 | `nezupj_14_main.jpg` | `nezupj_14_main.jpg` |
| 图 14 | ✅ 已就位 | `nezupj_15_main.jpg` | `nezupj_15_main.jpg` |
| 图 15 | ✅ 已就位 | `nezupj_16_main.jpg` | `nezupj_16_main.jpg` |

### 解体祭

`project-kaitaisai.html`　·　文件夹 `images/解体祭/`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 图 01 | ✅ 已就位 | `kaitaisai_01_main.jpg` | `kaitaisai_01_main.jpg` |
| 图 02 | ✅ 已就位 | `kaitaisai_02_main.jpg` | `kaitaisai_02_main.jpg` |
| 图 03 | ✅ 已就位 | `kaitaisai_03_main.jpg` | `kaitaisai_03_main.jpg` |
| 图 04 | ✅ 已就位 | `kaitaisai_04_main.jpg` | `kaitaisai_04_main.jpg` |

### CAFA×MAU WORKSHOP 都市における知覚と体験

`project-mau-cafa.html`　·　文件夹 `images/CAFA × MAU WORKSHOP/`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 图 01 | ✅ 已就位 | `cafamau_01_main.jpg` | `cafamau_01_main.jpg` |
| 图 02 | ✅ 已就位 | `cafamau_02_main.jpg` | `cafamau_02_main.jpg` |
| 图 03 | ✅ 已就位 | `cafamau_03_main.jpg` | `cafamau_03_main.jpg` |
| 图 04 | ✅ 已就位 | `cafamau_04_main.jpg` | `cafamau_04_main.jpg` |
| 图 05 | ✅ 已就位 | `cafamau_05_main.jpg` | `cafamau_05_main.jpg` |
| 图 06 | ✅ 已就位 | `cafamau_06_main.jpg` | `cafamau_06_main.jpg` |
| 图 07 | ✅ 已就位 | `cafamau_07_main.jpg` | `cafamau_07_main.jpg` |
| 图 08 | ✅ 已就位 | `cafamau_08_main.jpg` | `cafamau_08_main.jpg` |
| 图 09 | ✅ 已就位 | `cafamau_09_main.jpg` | `cafamau_09_main.jpg` |
| 图 10 | ✅ 已就位 | `cafamau_10_main.jpg` | `cafamau_10_main.jpg` |
| 图 11 | ✅ 已就位 | `cafamau_11_main.jpg` | `cafamau_11_main.jpg` |

### Material and System: Tanaka Yoshihisa

`project-tanaka.html`　·　文件夹 `images/Material and System Tanaka/`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 图 01 | ✅ 已就位 | `tanaka_01_main.jpg` | `tanaka_01_main.jpg` |
| 图 02 | ✅ 已就位 | `tanaka_02_main.jpg` | `tanaka_02_main.jpg` |
| 图 03 | ✅ 已就位 | `tanaka_03_main.jpg` | `tanaka_03_main.jpg` |

### DNP・武蔵美・良品計画「つながる楽しい楽市」

`project-tsunagaru.html`　·　文件夹 `images/つながる楽しい楽市/`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 图 01 | ✅ 已就位 | `tsunagaru_01_main.jpg` | `tsunagaru_01_main.jpg` |
| 图 02 | ✅ 已就位 | `tsunagaru_02_main.jpg` | `tsunagaru_02_main.jpg` |

### Column_Japanese Creative Studio Visit Series: EDGE

`project-edge.html`　·　文件夹 `images/Column_EDGE/`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 图 01 | ✅ 已就位 | `edge_01_main.jpg` | `edge_01_main.jpg` |
| 图 02 | ✅ 已就位 | `edge_02_main.jpg` | `edge_02_main.jpg` |
| 图 03 | ✅ 已就位 | `edge_03_main.jpg` | `edge_03_main.jpg` |
| 图 04 | ✅ 已就位 | `edge_04_main.jpg` | `edge_04_main.jpg` |
| 图 05 | ✅ 已就位 | `edge_05_main.jpg` | `edge_05_main.jpg` |
| 图 06 | ✅ 已就位 | `edge_06_main.jpg` | `edge_06_main.jpg` |
| 图 07 | ✅ 已就位 | `edge_07_main.jpg` | `edge_07_main.jpg` |
| 图 08 | ✅ 已就位 | `edge_08_main.jpg` | `edge_08_main.jpg` |

### Goshoura Art Plan

`project-goshoura.html`　·　文件夹 `images/Goshoura Art Plan/`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 图 01 | ↺ 暂借卡片图 | `goshoura_01_card.jpg` | `goshoura_01_main.jpg` |

### Convivi Lab Visual Identity & Posters

`project-convivi.html`　·　文件夹 `images/Convivi Lab/`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 图 01 | ✅ 已就位 | `convivi_02_main.jpg` | `convivi_02_main.jpg` |
| 图 02 | ✅ 已就位 | `convivi_04_main.jpg` | `convivi_04_main.jpg` |
| 图 03 | ✅ 已就位 | `convivi_05_main.jpg` | `convivi_05_main.jpg` |
| 图 04 | ✅ 已就位 | `convivi_06_main.jpg` | `convivi_06_main.jpg` |
| 图 05 | ✅ 已就位 | `convivi_07_main.jpg` | `convivi_07_main.jpg` |
| 图 06 | ✅ 已就位 | `convivi_08_main.jpg` | `convivi_08_main.jpg` |
| 图 07 | ✅ 已就位 | `convivi_09_main.jpg` | `convivi_09_main.jpg` |
| 图 08 | ✅ 已就位 | `convivi_10_main.jpg` | `convivi_10_main.jpg` |

---

## 展览页 EXHIBITIONS

### Lore of the Stargazers | wenliang.C x 1220

`exhibition-lore.html`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 展示风景 01 | ↪ 沿用作品页 | `humanstar_01_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 02 | ↪ 沿用作品页 | `humanstar_02_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 03 | ↪ 沿用作品页 | `humanstar_03_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 04 | ↪ 沿用作品页 | `humanstar_04_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 05 | ↪ 沿用作品页 | `humanstar_05_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 06 | ↪ 沿用作品页 | `humanstar_06_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 07 | ↪ 沿用作品页 | `humanstar_07_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |

### Textopia: Dwelling Places of Language

`exhibition-textopia.html`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 展示风景 01 | ↪ 沿用作品页 | `minato01_01_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 02 | ↪ 沿用作品页 | `minato01_02_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 03 | ↪ 沿用作品页 | `minato01_03_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 04 | ↪ 沿用作品页 | `minato01_04_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 05 | ↪ 沿用作品页 | `minato01_05_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |

### Musashino Art University 1/M gallery

`exhibition-mau-1m.html`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 展示风景 01 | ↪ 沿用作品页 | `yamanote_01_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 02 | ↪ 沿用作品页 | `yamanote_02_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 03 | ↪ 沿用作品页 | `yamanote_03_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 04 | ↪ 沿用作品页 | `yamanote_04_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 05 | ↪ 沿用作品页 | `yamanote_05_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 06 | ↪ 沿用作品页 | `yamanote_06_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 07 | ↪ 沿用作品页 | `yamanote_07_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 08 | ↪ 沿用作品页 | `yamanote_08_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 09 | ↪ 沿用作品页 | `yamanote_09_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 10 | ↪ 沿用作品页 | `yamanote_10_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |

### MUJIcom Ichigaya

`exhibition-mujicom.html`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 展示风景 01 | ↪ 沿用作品页 | `nezu01_01_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 02 | ↪ 沿用作品页 | `nezu01_02_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 03 | ↪ 沿用作品页 | `nezu01_03_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 04 | ↪ 沿用作品页 | `nezu01_04_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 05 | ↪ 沿用作品页 | `nezu01_05_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 06 | ↪ 沿用作品页 | `nezu01_06_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 07 | ↪ 沿用作品页 | `nezu01_07_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 08 | ↪ 沿用作品页 | `nezu01_08_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |

### 1/M Ichigaya

`exhibition-1m-ichigaya.html`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 展示风景 01 | ↪ 沿用作品页 | `nezu04_01_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 02 | ↪ 沿用作品页 | `nezu04_02_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 03 | ↪ 沿用作品页 | `nezu04_03_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 04 | ↪ 沿用作品页 | `nezu04_04_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 05 | ↪ 沿用作品页 | `nezu04_05_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 06 | ↪ 沿用作品页 | `nezu04_06_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 07 | ↪ 沿用作品页 | `nezu04_07_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |

### Visual Studies Exhibition, Suwon

`exhibition-suwon.html`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 展示风景 01 | ↪ 沿用作品页 | `nezu01_01_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 02 | ↪ 沿用作品页 | `nezu01_02_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 03 | ↪ 沿用作品页 | `nezu01_03_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 04 | ↪ 沿用作品页 | `nezu01_04_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 05 | ↪ 沿用作品页 | `nezu01_05_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 06 | ↪ 沿用作品页 | `nezu01_06_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 07 | ↪ 沿用作品页 | `nezu01_07_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 08 | ↪ 沿用作品页 | `nezu01_08_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |

### Nezu Itonami Neighborhood Art Museum

`exhibition-nezu-itonami.html`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 展示风景 01 | ↪ 沿用作品页 | `nezu03_01_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 02 | ↪ 沿用作品页 | `nezu03_02_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 03 | ↪ 沿用作品页 | `nezu03_03_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 04 | ↪ 沿用作品页 | `nezu03_04_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 05 | ↪ 沿用作品页 | `nezu03_05_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 06 | ↪ 沿用作品页 | `nezu03_06_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 07 | ↪ 沿用作品页 | `nezu03_07_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 08 | ↪ 沿用作品页 | `nezu03_08_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |

### Kannon Street Shopping District

`exhibition-kannon-street.html`

| 图位 | 状态 | 现在是 | 命名成 |
|---|---|---|---|
| 展示风景 01 | ↪ 沿用作品页 | `nezu02_01_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 02 | ↪ 沿用作品页 | `nezu02_02_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 03 | ↪ 沿用作品页 | `nezu02_03_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 04 | ↪ 沿用作品页 | `nezu02_04_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 05 | ↪ 沿用作品页 | `nezu02_05_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 06 | ↪ 沿用作品页 | `nezu02_06_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |
| 展示风景 07 | ↪ 沿用作品页 | `nezu02_07_main.jpg` | `改对应作品页的图，再跑 tools/build-exhibitions.py` |

---

## 合计

| 状态 | 图位数 |
|---|---|
| ✅ 已就位 | 165 |
| ↺ 暂借卡片图 | 2 |
| △ 原图未改名 | 0 |
| ⬜ 占位 | 0 |
| ↪ 沿用作品页 | 60 |