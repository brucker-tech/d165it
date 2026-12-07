/* D165.IT embed helper for Edlio pages.
   Usage in an Edlio Content block (source view):
     <iframe class="d165it-frame" src="https://tech.marengo165.org/index.html" title="D165.IT" style="width:100%;height:1900px;border:0;display:block" loading="lazy"></iframe>
     <script src="https://tech.marengo165.org/assets/embed.js"></script>
   Resizes each D165.IT iframe to its content height so visitors never scroll inside a box. */
(function () {
  if (window.__d165itEmbed) return; window.__d165itEmbed = true;
  var ORIGINS = ['https://tech.marengo165.org', 'https://brucker-tech.github.io'];
  window.addEventListener('message', function (e) {
    if (ORIGINS.indexOf(e.origin) < 0 || !e.data || !e.data.d165it) return;
    var frames = document.querySelectorAll('iframe');
    for (var i = 0; i < frames.length; i++) {
      if (frames[i].contentWindow !== e.source) continue;
      if (e.data.d165it === 'nav') {
        var f = frames[i];
        if (f.dataset.loaded && f.getBoundingClientRect().top < 0) f.scrollIntoView({ behavior: 'smooth', block: 'start' });
        f.dataset.loaded = '1';
      } else if (e.data.d165it === 'height') {
        var h = Math.max(400, Math.min(20000, Math.round(+e.data.height || 0)));
        frames[i].style.height = h + 'px';
        frames[i].setAttribute('scrolling', 'no');
      }
    }
  });
})();
