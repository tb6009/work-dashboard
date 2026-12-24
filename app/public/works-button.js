(function () {
  if (window.top !== window.self) return; // 다른 화면 안에 끼워 보일 때는 숨긴다
  var a = document.createElement('a');
  a.id = 'jiniius-works-button';
  a.href = '/outcome';
  a.textContent = '← jiniius Works';
  a.style.cssText = 'position:fixed;left:16px;bottom:16px;z-index:2147483647;background:#000;color:#fff;border-left:6px solid #ffd900;padding:9px 14px;font:700 13px/1.2 Pretendard,"Apple SD Gothic Neo",sans-serif;text-decoration:none;letter-spacing:0;box-shadow:0 2px 8px rgba(0,0,0,.25)';
  var s = document.createElement('style');
  s.textContent = '@media print{#jiniius-works-button{display:none}}';
  document.body.appendChild(s);
  document.body.appendChild(a);
})();
