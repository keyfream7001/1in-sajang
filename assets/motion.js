/* 1인사장 자료실·판매 페이지 공통 움직임: 등장, 숫자 카운트업, 강조 글자 효과.
   과하지 않게: 한 번만, 0.6초 안팎, 움직임 줄이기 설정이면 전부 끔. */
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduce || !('IntersectionObserver' in window)) return;
  var root = document.documentElement;
  root.classList.add('mv');
  var sales = !!document.getElementById('pricing');

  function tag(list, cls) {
    Array.prototype.forEach.call(list, function (el) {
      if (el.closest('.rv') || el.closest('[hidden]') || el.closest('#beta-timer')) return;
      el.classList.add('rv'); if (cls) el.classList.add(cls);
    });
  }
  if (sales) {
    // 카드처럼 생긴 상자 먼저, 그다음 제목·그림·문장
    var boxes = [].filter.call(document.querySelectorAll('section div, section li, header'), function (d) {
      var s = d.getAttribute('style') || '';
      return /border-radius:\s*(1[4-9]|2\d|3\d)px/.test(s) && /(border:|background:)/.test(s) && d.offsetHeight < 900;
    });
    tag(document.querySelectorAll('.scene'));
    tag(boxes);
    tag(document.querySelectorAll('section h1, section h2, section h3'), 'rv-h');
    tag(document.querySelectorAll('section img'), 'rv-img');
    tag(document.querySelectorAll('section p, section li, section a, footer'));
  } else {
    tag(document.querySelectorAll('.intro.hero .herotxt > *, .cathead > *, article > h1, article > .meta, article > .tag'));
    tag(document.querySelectorAll('.heroimg'), 'rv-img');
    tag(document.querySelectorAll('.chips, h2.sec, .related > h2'), 'rv-h');
    tag(document.querySelectorAll('.card, .shelf, .promo, .cta'));
    tag(document.querySelectorAll('.rows li'), 'rv-row');
    tag(document.querySelectorAll('article > *'));
  }
  // 같은 부모 안에서는 차례로 등장
  var seen = new Map();
  [].forEach.call(document.querySelectorAll('.rv'), function (el) {
    var p = el.parentNode, i = seen.get(p) || 0; seen.set(p, i + 1);
    el.style.transitionDelay = Math.min(i, 6) * 70 + 'ms';
  });
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      e.target.classList.add('in'); io.unobserve(e.target);
      setTimeout(function () { e.target.style.transitionDelay = ''; }, 1200);
    });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
  [].forEach.call(document.querySelectorAll('.rv'), function (el) { io.observe(el); });

  // 숫자 카운트업: 숫자만 든 글자 조각을 찾아 감싼다
  var scope = sales ? document.querySelectorAll('section') : document.querySelectorAll('.chips em, .shelf h2 em');
  var nums = [];
  [].forEach.call(scope, function (sc) {
    var w = document.createTreeWalker(sc, NodeFilter.SHOW_TEXT), n, list = [];
    while ((n = w.nextNode())) list.push(n);
    list.forEach(function (t) {
      if (t.parentNode.closest('#beta-timer, script, style, svg, .cu, [data-nocu]')) return;
      var m = /^(\s*)(\d{1,3}(?:,\d{3})+|\d{2,6})(\s*)$/.exec(t.nodeValue);
      if (!m) { m = /^(\s*)(\d{1,3}(?:,\d{3})+)(원?.*)$/.exec(t.nodeValue); if (!m) return; }
      var to = parseInt(m[2].replace(/,/g, ''), 10); if (!(to >= 5)) return;
      var sp = document.createElement('span'); sp.className = 'cu'; sp.textContent = m[2];
      sp.dataset.to = to; sp.dataset.comma = /,/.test(m[2]) ? '1' : '';
      var f = document.createDocumentFragment();
      if (m[1]) f.appendChild(document.createTextNode(m[1])); f.appendChild(sp);
      if (m[3]) f.appendChild(document.createTextNode(m[3]));
      t.parentNode.replaceChild(f, t); nums.push(sp);
    });
  });
  // 손으로 마크업한 숫자(.cu[data-to])도 포함. data-dec 로 소수 자리 지원
  [].forEach.call(document.querySelectorAll('.cu[data-to]'), function (el) { if (nums.indexOf(el) < 0) nums.push(el); });
  function runCount(el) {
    var to = parseFloat(el.dataset.to), comma = el.dataset.comma, dec = +el.dataset.dec || 0, t0 = null, dur = 900;
    el.style.display = 'inline-block'; el.style.minWidth = el.offsetWidth + 'px';
    function fmt(v) { return comma ? v.toLocaleString('en-US', { minimumFractionDigits: dec, maximumFractionDigits: dec }) : v.toFixed(dec); }
    function step(ts) {
      if (!t0) t0 = ts; var k = Math.min(1, (ts - t0) / dur), e = 1 - Math.pow(1 - k, 3);
      el.textContent = k < 1 ? fmt(Math.round(to * e * Math.pow(10, dec)) / Math.pow(10, dec)) : fmt(to);
      if (k < 1) requestAnimationFrame(step); else { el.style.minWidth = ''; el.style.display = ''; }
    }
    el.textContent = fmt(0); requestAnimationFrame(step);
  }
  var io2 = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return; io2.unobserve(e.target); runCount(e.target);
    });
  }, { threshold: 0.6 });
  nums.forEach(function (n) { if (!n.closest('.pr')) io2.observe(n); });  // 가격 칸은 아래 순서 연출에서 시작

  // 한 번만 쓰는 감시 도우미
  function watch(el, thr, fn) {
    var o = new IntersectionObserver(function (es) {
      if (!es[0].isIntersecting) return; o.disconnect(); fn(el);
    }, { threshold: thr });
    o.observe(el);
  }
  // 가격: 정가 보임 → 취소선 → 할인가 툭 나타나며 카운트업
  [].forEach.call(document.querySelectorAll('.pr'), function (pr) {
    watch(pr, 0.6, function () {
      pr.classList.add('go');
      var n = pr.querySelector('.cu[data-to]');
      if (n) { n.textContent = '0'; setTimeout(function () { runCount(n); }, 1050); }
    });
  });
  // 통계 "승인 2번": 2가 날아와 박힘 + 칸이 살짝 흔들림
  [].forEach.call(document.querySelectorAll('[data-slam]'), function (p) {
    var box = p.parentNode;
    watch(box, 0.6, function () { box.classList.add('slamgo'); p.classList.add('go'); });
  });
  // 히어로 "두 번": 도장 찍히듯 + 형광펜
  [].forEach.call(document.querySelectorAll('.stamp'), function (st) {
    st.classList.add('pt');
    watch(st, 0.9, function () { st.classList.add('go'); setTimeout(function () { st.classList.add('on'); }, 1100); });
  });

  // 강조 글자: 형광펜이 왼쪽에서 그어지는 효과
  var pts = sales
    ? [].filter.call(document.querySelectorAll('section h1 span, section h2 span, section b, section strong'), function (s) {
        return /#D6FF40/i.test(s.getAttribute('style') || '') || (s.tagName !== 'SPAN' && /#D6FF40/i.test(getComputedStyle(s).color.replace(/rgb\(214, 255, 64\)/, '#D6FF40')));
      })
    : document.querySelectorAll('.intro.hero h1 em, article strong, article mark');
  var io3 = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('on'); io3.unobserve(e.target); } });
  }, { threshold: 1 });
  [].forEach.call(pts, function (p) { if (p.closest('.cu')) return; p.classList.add('pt'); io3.observe(p); });

  // 채팅창: 한 마디씩 주고받는 것처럼
  [].forEach.call(document.querySelectorAll('.chat'), function (chat) {
    var msgs = [].slice.call(chat.querySelectorAll('.msg')); if (!msgs.length) return;
    var ioc = new IntersectionObserver(function (es) {
      if (!es[0].isIntersecting) return; ioc.disconnect();
      var i = 0;
      (function next() {
        if (i >= msgs.length) return;
        var el = msgs[i++];
        if (el.classList.contains('ai')) {
          // 안쪽 요소를 그대로 떼어 두었다 되돌려서(그림 다시 불러오지 않음) 높이가 튀지 않게 한다
          var kids = [].slice.call(el.childNodes), w = el.offsetWidth, h = el.offsetHeight;
          el.style.minWidth = w + 'px'; el.style.minHeight = h + 'px'; el.style.boxSizing = 'border-box';
          el.textContent = ''; var d = document.createElement('span'); d.className = 'dots';
          d.innerHTML = '<i></i><i></i><i></i>'; el.appendChild(d); el.classList.add('show');
          setTimeout(function () {
            el.textContent = ''; kids.forEach(function (k) { el.appendChild(k); });
            setTimeout(next, 750);
          }, 900);
        } else { el.classList.add('show'); setTimeout(next, 800); }
      })();
    }, { rootMargin: '0px 0px -30% 0px', threshold: 0 });  // 긴 블록도: 윗부분이 화면 아래 70% 선을 넘으면 시작
    ioc.observe(chat);
  });

  // 머리 줄: 내려가면 살짝 떠 보이게
  var hd = document.querySelector('body > header');
  if (hd) window.addEventListener('scroll', function () { hd.classList.toggle('scrolled', window.scrollY > 8); }, { passive: true });
})();
