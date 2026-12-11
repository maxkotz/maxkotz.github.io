// Mobile menu, research dropdown, publication filters
(function () {
  var toggle = document.querySelector('.nav-toggle');
  var menu = document.getElementById('nav-menu');
  if (toggle) toggle.addEventListener('click', function () {
    var open = menu.classList.toggle('open');
    toggle.setAttribute('aria-expanded', open);
  });

  document.querySelectorAll('.sub-toggle').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var li = btn.parentElement;
      var open = li.classList.toggle('open');
      btn.setAttribute('aria-expanded', open);
    });
  });
  document.addEventListener('click', function (e) {
    document.querySelectorAll('.has-sub.open').forEach(function (li) {
      if (!li.contains(e.target) && window.innerWidth > 760) {
        li.classList.remove('open');
        li.querySelector('.sub-toggle').setAttribute('aria-expanded', false);
      }
    });
  });

  var filters = document.querySelectorAll('.filter');
  filters.forEach(function (f) {
    f.addEventListener('click', function () {
      filters.forEach(function (x) { x.classList.toggle('active', x === f); });
      var key = f.dataset.filter, shown = 0;
      document.querySelectorAll('#pubs .pub').forEach(function (p) {
        var ok = key === 'all' || p.dataset.themes.split(' ').indexOf(key) !== -1;
        p.hidden = !ok; if (ok) shown++;
      });
      document.getElementById('pubs-empty').hidden = shown > 0;
    });
  });

  // YouTube: show a thumbnail, load the (privacy-enhanced) player only on click
  document.querySelectorAll('.video-frame.yt').forEach(function (el) {
    el.addEventListener('click', function () {
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + el.dataset.yt + '?autoplay=1&rel=0';
      f.title = el.dataset.title;
      f.allow = 'accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture; fullscreen';
      f.allowFullscreen = true;
      el.innerHTML = ''; el.appendChild(f);
    }, { once: true });
  });
})();
