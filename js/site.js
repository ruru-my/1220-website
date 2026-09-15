/* ============================================================
   页头（导航栏）+ 页脚 —— 全站共用一份，写在这里。
   每个 html 里只放 <header data-site-header></header>
   和 <footer data-site-footer></footer> 两个占位。
   改这个文件，所有页面一起变。
   ============================================================ */

var SITE_NAME = '1220 (LuM; YangH)';
var INSTAGRAM = 'https://www.instagram.com/y1220l1220/';
var RM_YANG   = 'https://researchmap.jp/yanghsinyi';
var RM_LU     = 'https://researchmap.jp/lumengyao';

var HEADER_HTML = `
  <div id="site-title"><a href="index.html">${SITE_NAME}</a></div>
  <nav id="site-nav">
    <a href="exhibitions.html">exhibitions</a>
    <a href="dia-log.html">dia=log</a>
    <a href="${INSTAGRAM}" target="_blank" rel="noopener">instagram</a>
    <span class="nav-pair">researchmap :
      <a class="u" href="${RM_YANG}" target="_blank" rel="noopener">yang</a> /
      <a class="u" href="${RM_LU}" target="_blank" rel="noopener">lu</a></span>
  </nav>
`;

var FOOTER_HTML = `
  <div><a href="index.html">© 2026 1220 (LuM; YangH)</a></div>
`;

document.addEventListener('DOMContentLoaded', function () {
  var header = document.querySelector('[data-site-header]');
  var footer = document.querySelector('[data-site-footer]');
  if (header) { header.id = 'site-header'; header.innerHTML = HEADER_HTML; }
  if (footer) { footer.id = 'site-footer'; footer.innerHTML = FOOTER_HTML; }
});

/* ---- dia=log 翻转卡片 ----
   点击（或键盘 Enter / 空格，按钮原生支持）翻面，再点一次翻回。
   用事件委托：页面上有几张卡片都只需要这一段。 */
document.addEventListener('click', function (e) {
  var card = e.target && e.target.closest ? e.target.closest('.flip-card') : null;
  if (!card) return;
  var flipped = card.classList.toggle('is-flipped');
  card.setAttribute('aria-pressed', flipped ? 'true' : 'false');
});
