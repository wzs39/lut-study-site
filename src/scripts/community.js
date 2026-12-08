(function () {
  'use strict';

  var COMMENT_TOKENS_KEY = 'lut-v2-comment-tokens';
  var SYNC_KEY_STORAGE = 'lut-v2-sync-key';
  var SYNC_KEY_RE = /^LUT-[A-Z0-9]{4}-[A-Z0-9]{4}-[A-Z0-9]{4}$/;
  var PREVIEW_EXTS = { '.pdf': true, '.png': true, '.jpg': true, '.jpeg': true, '.webp': true, '.gif': true };
  var IMAGE_EXTS = { '.png': true, '.jpg': true, '.jpeg': true, '.webp': true, '.gif': true };

  var body = document.body;
  var siteRoot = (body && body.dataset && body.dataset.root) || '';
  var pageType = (body && body.dataset && body.dataset.page) || '';

  var configPromise = null;
  var healthPromise = null;
  var turnstileLoadPromise = null;

  var DEFAULT_CONFIG = {
    apiBase: '',
    r2PublicBase: 'https://pub-38a7790f275347929341e0a0a8d5f151.r2.dev',
    coursewareBaseUrl: 'https://pub-38a7790f275347929341e0a0a8d5f151.r2.dev/courseware',
    turnstileSiteKey: '',
    githubRepo: 'wzs39/lut-study-site'
  };

  /* ---------------- 1. Config, Health Probe & Turnstile ---------------- */
  function loadConfig() {
    if (configPromise) return configPromise;
    if (window.location && window.location.protocol === 'file:') {
      configPromise = Promise.resolve(Object.assign({}, DEFAULT_CONFIG));
      return configPromise;
    }
    configPromise = fetch(siteRoot + 'assets/runtime-config.json', { cache: 'no-cache' })
      .then(function (r) {
        if (!r.ok) return Object.assign({}, DEFAULT_CONFIG);
        return r.json();
      })
      .then(function (data) {
        return Object.assign({}, DEFAULT_CONFIG, data && typeof data === 'object' ? data : {});
      })
      .catch(function () {
        return Object.assign({}, DEFAULT_CONFIG);
      });
    return configPromise;
  }

  function joinApiUrl(apiBase, path) {
    var base = String(apiBase || '').replace(/\/+$/, '');
    var rel = String(path || '');
    if (rel.charAt(0) !== '/') rel = '/' + rel;
    return base + rel;
  }

  function probeHealthQuietly(healthUrl) {
    return new Promise(function (resolve) {
      var settled = false;
      function finish(val) {
        if (settled) return;
        settled = true;
        resolve(val);
      }

      if (
        typeof Worker === 'function' &&
        typeof Blob === 'function' &&
        typeof URL === 'function' &&
        typeof URL.createObjectURL === 'function'
      ) {
        try {
          var workerCode =
            'self.onmessage=function(e){' +
            'fetch(e.data,{cache:"no-store"}).then(function(r){' +
            'if(!r.ok){return r.text().catch(function(){}).then(function(){self.postMessage({ok:false});});}' +
            'return r.json().then(function(d){self.postMessage({ok:true,data:d});},function(){self.postMessage({ok:false});});' +
            '},function(){self.postMessage({ok:false});});' +
            '};';
          var blobUrl = URL.createObjectURL(new Blob([workerCode], { type: 'application/javascript' }));
          var worker = new Worker(blobUrl);
          var timer = setTimeout(function () {
            try { worker.terminate(); } catch (_) {}
            try { URL.revokeObjectURL(blobUrl); } catch (_) {}
            finish({ ok: false });
          }, 5000);

          worker.onmessage = function (ev) {
            clearTimeout(timer);
            try { worker.terminate(); } catch (_) {}
            try { URL.revokeObjectURL(blobUrl); } catch (_) {}
            finish(ev && ev.data ? ev.data : { ok: false });
          };
          worker.onerror = function () {
            clearTimeout(timer);
            try { worker.terminate(); } catch (_) {}
            try { URL.revokeObjectURL(blobUrl); } catch (_) {}
            finish({ ok: false });
          };
          worker.postMessage(healthUrl);
          return;
        } catch (_) {
          /* Fall through to standard fetch when Worker is restricted by CSP. */
        }
      }

      fetch(healthUrl, { cache: 'no-store' })
        .then(function (r) {
          if (!r.ok) return { ok: false };
          return r.json().then(function (d) {
            return { ok: true, data: d };
          }).catch(function () {
            return { ok: false };
          });
        })
        .then(finish)
        .catch(function () {
          finish({ ok: false });
        });
    });
  }

  function getHealth() {
    if (healthPromise) return healthPromise;
    healthPromise = loadConfig().then(function (cfg) {
      var offlineFallback = {
        online: false,
        apiBase: cfg.apiBase || '',
        turnstileSiteKey: cfg.turnstileSiteKey || '',
        passcodeEnabled: false,
        uploadsPaused: false,
        quota: null,
        config: cfg
      };

      var proto = window.location ? window.location.protocol : '';
      var host = window.location ? String(window.location.hostname || '').toLowerCase() : '';
      if (proto === 'file:' && !cfg.apiBase) {
        return offlineFallback;
      }
      if (!cfg.apiBase && (host === 'github.io' || host.slice(-10) === '.github.io')) {
        return offlineFallback;
      }

      var healthUrl;
      try {
        healthUrl = new URL(joinApiUrl(cfg.apiBase, '/api/health'), window.location.href).href;
      } catch (_) {
        return offlineFallback;
      }

      return probeHealthQuietly(healthUrl).then(function (res) {
        if (!res || !res.ok || !res.data || !res.data.online) {
          return offlineFallback;
        }
        var d = res.data;
        var siteKey = String(d.turnstileSiteKey || cfg.turnstileSiteKey || '').trim();
        var health = {
          online: true,
          apiBase: cfg.apiBase || '',
          turnstileSiteKey: siteKey,
          passcodeEnabled: Boolean(d.passcodeEnabled),
          uploadsPaused: Boolean(d.uploadsPaused || (d.quota && d.quota.uploadsPaused)),
          quota: d.quota || null,
          config: cfg
        };
        if (siteKey) {
          ensureTurnstileScript();
        }
        return health;
      });
    });
    return healthPromise;
  }

  function ensureTurnstileScript() {
    if (window.turnstile && typeof window.turnstile.render === 'function') {
      return Promise.resolve(window.turnstile);
    }
    if (turnstileLoadPromise) return turnstileLoadPromise;
    turnstileLoadPromise = new Promise(function (resolve) {
      var existing = document.querySelector('script[data-lut-turnstile="1"]');
      if (existing) {
        existing.addEventListener('load', function () {
          resolve(window.turnstile || null);
        });
        existing.addEventListener('error', function () {
          resolve(null);
        });
        return;
      }
      var s = document.createElement('script');
      s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit';
      s.async = true;
      s.defer = true;
      s.setAttribute('data-lut-turnstile', '1');
      s.onload = function () {
        resolve(window.turnstile || null);
      };
      s.onerror = function () {
        resolve(null);
      };
      document.head.appendChild(s);
    });
    return turnstileLoadPromise;
  }

  function mountTurnstile(container, opts) {
    if (!container) return Promise.resolve(null);
    var siteKey = opts && opts.siteKey ? String(opts.siteKey).trim() : '';
    if (!siteKey) {
      container.replaceChildren();
      return Promise.resolve(null);
    }
    return ensureTurnstileScript().then(function (ts) {
      if (!ts || typeof ts.render !== 'function') return null;
      container.replaceChildren();
      try {
        var widgetId = ts.render(container, {
          sitekey: siteKey,
          action: (opts && opts.action) || 'submit',
          callback: function (token) {
            if (opts && typeof opts.onToken === 'function') opts.onToken(token || '');
          },
          'expired-callback': function () {
            if (opts && typeof opts.onToken === 'function') opts.onToken('');
          },
          'error-callback': function () {
            if (opts && typeof opts.onToken === 'function') opts.onToken('');
          }
        });
        return widgetId;
      } catch (_) {
        return null;
      }
    });
  }

  function resetTurnstile(widgetId, onReset) {
    if (typeof onReset === 'function') onReset('');
    if (widgetId === null || widgetId === undefined) return;
    if (window.turnstile && typeof window.turnstile.reset === 'function') {
      try {
        window.turnstile.reset(widgetId);
      } catch (_) {}
    }
  }

  /* ---------------- 2. Safe Formatting & DOM Utilities ---------------- */
  function safeUrl(raw) {
    var s = String(raw || '').trim();
    if (!s) return '#';
    if (s.charAt(0) === '/' && s.charAt(1) !== '/') return s;
    if (/^https?:\/\//i.test(s)) return s;
    return '#';
  }

  function formatFileSize(bytes) {
    var n = Number(bytes) || 0;
    if (n < 1024) return n + ' B';
    if (n < 1048576) return (n / 1024).toFixed(1).replace(/\.0$/, '') + ' KB';
    if (n < 1073741824) return (n / 1048576).toFixed(2).replace(/\.00$/, '') + ' MB';
    return (n / 1073741824).toFixed(2) + ' GB';
  }

  function formatDateTime(iso) {
    if (!iso) return '';
    var d = new Date(iso);
    if (isNaN(d.getTime())) return String(iso);
    var pad = function (n) { return n < 10 ? '0' + n : String(n); };
    return (
      d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()) +
      ' ' + pad(d.getHours()) + ':' + pad(d.getMinutes())
    );
  }

  function appendInlineSegments(parent, text) {
    var s = String(text || '');
    var re = /(`[^`]+`|\*\*[^*]+\*\*)/g;
    var lastIdx = 0;
    var m;
    while ((m = re.exec(s)) !== null) {
      if (m.index > lastIdx) {
        parent.appendChild(document.createTextNode(s.slice(lastIdx, m.index)));
      }
      var tok = m[0];
      if (tok.charAt(0) === '`') {
        var code = document.createElement('code');
        code.textContent = tok.slice(1, -1);
        parent.appendChild(code);
      } else {
        var strong = document.createElement('strong');
        strong.textContent = tok.slice(2, -2);
        parent.appendChild(strong);
      }
      lastIdx = re.lastIndex;
    }
    if (lastIdx < s.length) {
      parent.appendChild(document.createTextNode(s.slice(lastIdx)));
    }
  }

  function renderSafeMarkdownDom(container, mdText) {
    container.replaceChildren();
    var lines = String(mdText || '').replace(/\r\n/g, '\n').split('\n');
    var inCode = false;
    var codeLines = [];
    var listEl = null;
    var listTag = '';
    var paraLines = [];

    function flushPara() {
      if (!paraLines.length) return;
      var p = document.createElement('p');
      appendInlineSegments(p, paraLines.join(' '));
      container.appendChild(p);
      paraLines = [];
    }

    function closeList() {
      if (listEl) {
        container.appendChild(listEl);
        listEl = null;
        listTag = '';
      }
    }

    for (var i = 0; i < lines.length; i += 1) {
      var line = lines[i];
      if (/^```/.test(line.trim())) {
        flushPara();
        closeList();
        if (inCode) {
          var pre = document.createElement('pre');
          var code = document.createElement('code');
          code.textContent = codeLines.join('\n');
          pre.appendChild(code);
          container.appendChild(pre);
          codeLines = [];
          inCode = false;
        } else {
          inCode = true;
        }
        continue;
      }
      if (inCode) {
        codeLines.push(line);
        continue;
      }
      var trimmed = line.trim();
      if (!trimmed) {
        flushPara();
        closeList();
        continue;
      }
      var hMatch = /^(#{1,4})\s+(.+)$/.exec(trimmed);
      if (hMatch) {
        flushPara();
        closeList();
        var level = Math.min(4, Math.max(2, hMatch[1].length));
        var h = document.createElement('h' + level);
        appendInlineSegments(h, hMatch[2]);
        container.appendChild(h);
        continue;
      }
      if (/^>\s?/.test(trimmed)) {
        flushPara();
        closeList();
        var bq = document.createElement('blockquote');
        var bp = document.createElement('p');
        appendInlineSegments(bp, trimmed.replace(/^>\s?/, ''));
        bq.appendChild(bp);
        container.appendChild(bq);
        continue;
      }
      var ulMatch = /^[-*]\s+(.+)$/.exec(trimmed);
      if (ulMatch) {
        flushPara();
        if (listTag !== 'ul') {
          closeList();
          listTag = 'ul';
          listEl = document.createElement('ul');
        }
        var uli = document.createElement('li');
        appendInlineSegments(uli, ulMatch[1]);
        listEl.appendChild(uli);
        continue;
      }
      var olMatch = /^\d+\.\s+(.+)$/.exec(trimmed);
      if (olMatch) {
        flushPara();
        if (listTag !== 'ol') {
          closeList();
          listTag = 'ol';
          listEl = document.createElement('ol');
        }
        var oli = document.createElement('li');
        appendInlineSegments(oli, olMatch[1]);
        listEl.appendChild(oli);
        continue;
      }
      closeList();
      paraLines.push(trimmed);
    }

    flushPara();
    closeList();
    if (inCode && codeLines.length) {
      var preTail = document.createElement('pre');
      var codeTail = document.createElement('code');
      codeTail.textContent = codeLines.join('\n');
      preTail.appendChild(codeTail);
      container.appendChild(preTail);
    }
  }

  function renderAttachmentList(files, apiBase) {
    var ul = document.createElement('ul');
    ul.className = 'att-list';
    (files || []).forEach(function (f) {
      if (!f) return;
      var ext = String(f.ext || '').toLowerCase();
      if (!ext && f.name && f.name.lastIndexOf('.') > 0) {
        ext = f.name.slice(f.name.lastIndexOf('.')).toLowerCase();
      }
      var href = safeUrl(joinApiUrl(apiBase, f.url || ''));

      var li = document.createElement('li');
      li.className = 'att-row';

      var meta = document.createElement('div');
      meta.className = 'att-row-meta';

      var pill = document.createElement('span');
      pill.className = 'file-type-pill';
      pill.textContent = ext.replace(/^\./, '').toUpperCase() || 'FILE';
      meta.appendChild(pill);

      var nameSpan = document.createElement('span');
      nameSpan.className = 'att-row-name';
      nameSpan.textContent = f.name || 'file';
      meta.appendChild(nameSpan);

      var sizeSpan = document.createElement('span');
      sizeSpan.className = 'file-chip-size';
      sizeSpan.textContent = formatFileSize(f.size);
      meta.appendChild(sizeSpan);

      li.appendChild(meta);

      var actions = document.createElement('div');
      actions.className = 'att-row-actions';

      if (PREVIEW_EXTS[ext]) {
        var previewLink = document.createElement('a');
        previewLink.className = 'btn btn-sm';
        previewLink.href = href;
        previewLink.target = '_blank';
        previewLink.rel = 'noopener';
        previewLink.textContent = '在线查看';
        actions.appendChild(previewLink);
      }

      var dlLink = document.createElement('a');
      dlLink.className = 'btn btn-sm btn-primary';
      dlLink.href = href;
      dlLink.setAttribute('download', f.name || 'file');
      dlLink.textContent = '下载';
      actions.appendChild(dlLink);

      li.appendChild(actions);

      if (IMAGE_EXTS[ext] && href !== '#') {
        var fig = document.createElement('figure');
        fig.className = 'att-image';
        fig.style.width = '100%';
        var img = document.createElement('img');
        img.src = href;
        img.alt = f.name || '附件图片';
        img.loading = 'lazy';
        fig.appendChild(img);
        var cap = document.createElement('figcaption');
        cap.textContent = (f.name || '') + ' · ' + formatFileSize(f.size);
        fig.appendChild(cap);
        li.appendChild(fig);
      }

      ul.appendChild(li);
    });
    return ul;
  }

  function renderUploadCard(u, apiBase, includeChapterBadge) {
    var card = document.createElement('article');
    card.className = 'community-item';
    card.dataset.uploadId = u.id || '';

    var meta = document.createElement('div');
    meta.className = 'community-meta';

    if (includeChapterBadge && u.chapter) {
      var chPill = document.createElement('span');
      chPill.className = 'pill pill-muted';
      chPill.textContent = u.chapter;
      meta.appendChild(chPill);
    }

    var titleEl = document.createElement('strong');
    titleEl.textContent = u.title || '同学笔记';
    meta.appendChild(titleEl);

    var badge = document.createElement('span');
    badge.className = 'contrib-badge';
    badge.textContent = '同学上传 · ' + (u.author || '匿名同学');
    meta.appendChild(badge);

    if (u.created_at) {
      var ts = document.createElement('span');
      ts.className = 'file-chip-size';
      ts.textContent = formatDateTime(u.created_at);
      meta.appendChild(ts);
    }
    card.appendChild(meta);

    if (u.tldr) {
      var tldrP = document.createElement('p');
      tldrP.className = 'course-row-meta';
      tldrP.textContent = u.tldr;
      card.appendChild(tldrP);
    }

    if (u.body_md) {
      var det = document.createElement('details');
      det.className = 'meta-drawer';
      var sum = document.createElement('summary');
      sum.textContent = '展开笔记正文';
      det.appendChild(sum);
      var bodyWrap = document.createElement('div');
      bodyWrap.className = 'drawer-body prose';
      renderSafeMarkdownDom(bodyWrap, u.body_md);
      det.appendChild(bodyWrap);
      card.appendChild(det);
    }

    if (Array.isArray(u.files) && u.files.length > 0) {
      card.appendChild(renderAttachmentList(u.files, apiBase));
    }

    var actions = document.createElement('div');
    actions.className = 'community-actions';
    actions.style.marginTop = '0.45rem';
    var reportBtn = document.createElement('button');
    reportBtn.type = 'button';
    reportBtn.className = 'btn btn-sm';
    reportBtn.textContent = '举报';
    reportBtn.addEventListener('click', function () {
      openReportModal({
        itemType: 'upload',
        itemId: u.id,
        label: '投稿资料 · ' + (u.title || u.id)
      });
    });
    actions.appendChild(reportBtn);
    card.appendChild(actions);

    return card;
  }

  /* ---------------- 3. Pure-JS SVG QR Encoder (Byte Mode, EC-M, V1-V6) ---------------- */
  var QR_EXP = new Array(512);
  var QR_LOG = new Array(256);
  (function initGalois() {
    var x = 1;
    for (var i = 0; i < 255; i += 1) {
      QR_EXP[i] = x;
      QR_EXP[i + 255] = x;
      QR_LOG[x] = i;
      x <<= 1;
      if (x & 0x100) x ^= 0x11d;
    }
    QR_LOG[0] = 0;
  })();

  function qrPolyMul(p, q) {
    var out = new Array(p.length + q.length - 1);
    for (var k = 0; k < out.length; k += 1) out[k] = 0;
    for (var i = 0; i < p.length; i += 1) {
      for (var j = 0; j < q.length; j += 1) {
        if (p[i] !== 0 && q[j] !== 0) {
          out[i + j] ^= QR_EXP[QR_LOG[p[i]] + QR_LOG[q[j]]];
        }
      }
    }
    return out;
  }

  function qrRsEncode(dataBytes, ecLen) {
    var gen = [1];
    for (var i = 0; i < ecLen; i += 1) {
      gen = qrPolyMul(gen, [1, QR_EXP[i]]);
    }
    var rem = dataBytes.slice();
    for (var z = 0; z < ecLen; z += 1) rem.push(0);
    for (var k = 0; k < dataBytes.length; k += 1) {
      var coef = rem[k];
      if (coef !== 0) {
        var logCoef = QR_LOG[coef];
        for (var j = 1; j < gen.length; j += 1) {
          if (gen[j] !== 0) {
            rem[k + j] ^= QR_EXP[logCoef + QR_LOG[gen[j]]];
          }
        }
      }
    }
    return rem.slice(dataBytes.length);
  }

  // EC Level M specs for Versions 1..6: [version, size, totalData, blocks, ecPerBlock, alignPos]
  var QR_VERSIONS_M = [
    [1, 21, 16, 1, 10, []],
    [2, 25, 28, 1, 16, [6, 18]],
    [3, 29, 44, 1, 26, [6, 22]],
    [4, 33, 64, 2, 18, [6, 26]],
    [5, 37, 86, 2, 24, [6, 30]],
    [6, 41, 108, 4, 16, [6, 34]]
  ];

  function encodeUtf8Bytes(str) {
    if (typeof TextEncoder === 'function') {
      return Array.prototype.slice.call(new TextEncoder().encode(str));
    }
    var utf8 = unescape(encodeURIComponent(str));
    var out = [];
    for (var i = 0; i < utf8.length; i += 1) out.push(utf8.charCodeAt(i));
    return out;
  }

  function buildQrMatrix(text) {
    var bytes = encodeUtf8Bytes(String(text || ''));
    var spec = null;
    for (var i = 0; i < QR_VERSIONS_M.length; i += 1) {
      if (bytes.length + 2 <= QR_VERSIONS_M[i][2]) {
        spec = QR_VERSIONS_M[i];
        break;
      }
    }
    if (!spec) {
      spec = QR_VERSIONS_M[QR_VERSIONS_M.length - 1];
      bytes = bytes.slice(0, spec[2] - 2);
    }

    var ver = spec[0];
    var size = spec[1];
    var totalData = spec[2];
    var numBlocks = spec[3];
    var ecPerBlock = spec[4];
    var alignCoords = spec[5];

    var bits = [];
    function pushBits(val, len) {
      for (var b = len - 1; b >= 0; b -= 1) bits.push((val >> b) & 1);
    }
    pushBits(0x4, 4);
    pushBits(bytes.length, 8);
    for (var bi = 0; bi < bytes.length; bi += 1) pushBits(bytes[bi], 8);
    var maxBits = totalData * 8;
    var term = Math.min(4, maxBits - bits.length);
    pushBits(0, term);
    while (bits.length % 8 !== 0) bits.push(0);

    var dataCodewords = [];
    for (var di = 0; di < bits.length; di += 8) {
      var cw = 0;
      for (var k = 0; k < 8; k += 1) cw = (cw << 1) | bits[di + k];
      dataCodewords.push(cw);
    }
    var padToggle = true;
    while (dataCodewords.length < totalData) {
      dataCodewords.push(padToggle ? 0xec : 0x11);
      padToggle = !padToggle;
    }

    var blockSize = Math.floor(totalData / numBlocks);
    var dataBlocks = [];
    var ecBlocks = [];
    var offset = 0;
    for (var bl = 0; bl < numBlocks; bl += 1) {
      var blk = dataCodewords.slice(offset, offset + blockSize);
      offset += blockSize;
      dataBlocks.push(blk);
      ecBlocks.push(qrRsEncode(blk, ecPerBlock));
    }

    var codewords = [];
    for (var c = 0; c < blockSize; c += 1) {
      for (var b1 = 0; b1 < numBlocks; b1 += 1) codewords.push(dataBlocks[b1][c]);
    }
    for (var e = 0; e < ecPerBlock; e += 1) {
      for (var b2 = 0; b2 < numBlocks; b2 += 1) codewords.push(ecBlocks[b2][e]);
    }

    var mod = [];
    var isFunc = [];
    for (var r = 0; r < size; r += 1) {
      mod.push(new Array(size).fill(0));
      isFunc.push(new Array(size).fill(false));
    }

    function setFunc(row, col, val) {
      if (row < 0 || row >= size || col < 0 || col >= size) return;
      mod[row][col] = val ? 1 : 0;
      isFunc[row][col] = true;
    }

    function placeFinder(r0, c0) {
      for (var dr = -1; dr <= 7; dr += 1) {
        for (var dc = -1; dc <= 7; dc += 1) {
          var rr = r0 + dr;
          var cc = c0 + dc;
          if (rr < 0 || rr >= size || cc < 0 || cc >= size) continue;
          var dark =
            dr >= 0 && dr <= 6 && dc >= 0 && dc <= 6 &&
            (dr === 0 || dr === 6 || dc === 0 || dc === 6 || (dr >= 2 && dr <= 4 && dc >= 2 && dc <= 4));
          setFunc(rr, cc, dark);
        }
      }
    }

    placeFinder(0, 0);
    placeFinder(0, size - 7);
    placeFinder(size - 7, 0);

    for (var t = 8; t < size - 8; t += 1) {
      setFunc(6, t, t % 2 === 0);
      setFunc(t, 6, t % 2 === 0);
    }

    for (var ai = 0; ai < alignCoords.length; ai += 1) {
      for (var aj = 0; aj < alignCoords.length; aj += 1) {
        var ar = alignCoords[ai];
        var ac = alignCoords[aj];
        if (isFunc[ar][ac]) continue;
        for (var dr2 = -2; dr2 <= 2; dr2 += 1) {
          for (var dc2 = -2; dc2 <= 2; dc2 += 1) {
            var adark = Math.max(Math.abs(dr2), Math.abs(dc2)) !== 1;
            setFunc(ar + dr2, ac + dc2, adark);
          }
        }
      }
    }

    setFunc(4 * ver + 9, 8, true);

    // Reserve format info cells
    for (var fi = 0; fi < 9; fi += 1) {
      if (fi !== 6) {
        setFunc(8, fi, false);
        setFunc(fi, 8, false);
      }
    }
    for (var fj = 0; fj < 8; fj += 1) {
      setFunc(8, size - 1 - fj, false);
      if (fj < 7) setFunc(size - 1 - fj, 8, false);
    }

    // Place data bits (mask 0: (r + c) % 2 === 0)
    var bitStream = [];
    for (var ci = 0; ci < codewords.length; ci += 1) {
      for (var kb = 7; kb >= 0; kb -= 1) bitStream.push((codewords[ci] >> kb) & 1);
    }

    var bitIdx = 0;
    var up = true;
    for (var col = size - 1; col >= 1; col -= 2) {
      if (col === 6) col = 5;
      for (var step = 0; step < size; step += 1) {
        var row = up ? size - 1 - step : step;
        for (var dc3 = 0; dc3 < 2; dc3 += 1) {
          var cc3 = col - dc3;
          if (!isFunc[row][cc3]) {
            var bit = bitIdx < bitStream.length ? bitStream[bitIdx++] : 0;
            mod[row][cc3] = bit ^ ((row + cc3) % 2 === 0 ? 1 : 0);
          }
        }
      }
      up = !up;
    }

    // Format info for EC-M (00) + Mask 0 (000) -> 5 bits = 00000 -> BCH = 0, XOR 0x5412 = 0x5412
    var fmt = 0x5412;
    for (var f = 0; f < 15; f += 1) {
      var fBit = ((fmt >> f) & 1) === 1;
      if (f < 6) setFunc(8, f, fBit);
      else if (f < 8) setFunc(8, f + 1, fBit);
      else setFunc(8, size - 15 + f, fBit);

      if (f < 8) setFunc(size - 1 - f, 8, fBit);
      else if (f < 9) setFunc(15 - f, 8, fBit);
      else setFunc(14 - f, 8, fBit);
    }

    return mod;
  }

  function renderQrSvg(container, text) {
    if (!container) return;
    var val = String(text || '').trim();
    if (!val) {
      container.replaceChildren();
      container.hidden = true;
      container.removeAttribute('data-qr-value');
      return;
    }
    var matrix = buildQrMatrix(val);
    var n = matrix.length;
    var pad = 4;
    var total = n + pad * 2;
    var svgNs = 'http://www.w3.org/2000/svg';

    var svg = document.createElementNS(svgNs, 'svg');
    svg.setAttribute('xmlns', svgNs);
    svg.setAttribute('viewBox', '0 0 ' + total + ' ' + total);
    svg.setAttribute('role', 'img');
    svg.setAttribute('aria-label', 'Sync Key 二维码: ' + val);

    var bg = document.createElementNS(svgNs, 'rect');
    bg.setAttribute('width', String(total));
    bg.setAttribute('height', String(total));
    bg.setAttribute('fill', '#ffffff');
    svg.appendChild(bg);

    var dParts = [];
    for (var r = 0; r < n; r += 1) {
      for (var c = 0; c < n; c += 1) {
        if (matrix[r][c]) {
          dParts.push('M' + (c + pad) + ',' + (r + pad) + 'h1v1h-1z');
        }
      }
    }
    var path = document.createElementNS(svgNs, 'path');
    path.setAttribute('d', dParts.join(''));
    path.setAttribute('fill', '#18181b');
    svg.appendChild(path);

    container.replaceChildren();
    container.appendChild(svg);
    container.setAttribute('data-qr-value', val);
    container.hidden = false;
  }

  /* ---------------- 4. Global Report Modal ---------------- */
  var reportModal = document.getElementById('report-modal');
  var reportForm = document.getElementById('report-form');
  var reportTargetType = document.getElementById('report-target-type');
  var reportTargetId = document.getElementById('report-target-id');
  var reportTargetLabel = document.getElementById('report-target-label');
  var reportReason = document.getElementById('report-reason');
  var reportDetail = document.getElementById('report-detail');
  var reportTurnstileEl = document.getElementById('report-turnstile');
  var reportStatus = document.getElementById('report-status');
  var reportSubmitBtn = document.getElementById('report-submit-btn');

  var reportTurnstileToken = '';
  var reportWidgetId = null;

  function setReportStatus(msg, tone) {
    if (!reportStatus) return;
    reportStatus.textContent = msg || '';
    reportStatus.classList.remove('is-ok', 'is-warn');
    if (tone === 'ok') reportStatus.classList.add('is-ok');
    else if (tone === 'warn') reportStatus.classList.add('is-warn');
  }

  function openReportModal(opts) {
    if (!reportModal) return;
    var itemType = (opts && opts.itemType) || 'comment';
    var itemId = (opts && opts.itemId) || '';
    var label = (opts && opts.label) || (itemType + ':' + itemId);

    if (reportTargetType) reportTargetType.value = itemType;
    if (reportTargetId) reportTargetId.value = itemId;
    if (reportTargetLabel) reportTargetLabel.textContent = '举报对象：' + label;
    if (reportDetail) reportDetail.value = '';
    setReportStatus('', '');
    if (reportSubmitBtn) reportSubmitBtn.disabled = false;

    if (!reportModal.open && typeof reportModal.showModal === 'function') {
      reportModal.showModal();
    }

    getHealth().then(function (health) {
      if (!health.online) {
        setReportStatus('当前处于离线静态模式，举报功能需连接社区 API 后使用。', 'warn');
        return;
      }
      if (health.turnstileSiteKey && reportTurnstileEl) {
        reportTurnstileToken = '';
        mountTurnstile(reportTurnstileEl, {
          siteKey: health.turnstileSiteKey,
          action: 'report_item',
          onToken: function (tok) { reportTurnstileToken = tok; }
        }).then(function (wid) {
          reportWidgetId = wid;
        });
      }
    });
  }

  if (reportForm) {
    reportForm.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var itemType = reportTargetType ? reportTargetType.value.trim() : '';
      var itemId = reportTargetId ? reportTargetId.value.trim() : '';
      var reason = reportReason ? reportReason.value.trim() : 'other';
      var detail = reportDetail ? reportDetail.value.trim() : '';
      if (!itemType || !itemId) {
        setReportStatus('缺少举报对象信息。', 'warn');
        return;
      }

      if (reportSubmitBtn) reportSubmitBtn.disabled = true;
      setReportStatus('正在提交举报…', '');

      getHealth().then(function (health) {
        if (!health.online) {
          throw new Error('当前处于离线静态模式，无法提交举报。');
        }
        return fetch(joinApiUrl(health.apiBase, '/api/reports'), {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            item_type: itemType,
            item_id: itemId,
            reason: reason,
            detail: detail,
            'cf-turnstile-response': reportTurnstileToken
          })
        }).then(function (r) {
          return r.json().catch(function () { return {}; }).then(function (data) {
            if (!r.ok || !data.ok) {
              throw new Error(data.error || ('举报提交失败 (HTTP ' + r.status + ')'));
            }
            return data;
          });
        });
      }).then(function () {
        setReportStatus('举报已提交，感谢反馈，管理员将尽快处理。', 'ok');
        if (reportDetail) reportDetail.value = '';
      }).catch(function (err) {
        setReportStatus((err && err.message) || '举报提交失败，请稍后重试。', 'warn');
      }).finally(function () {
        if (reportSubmitBtn) reportSubmitBtn.disabled = false;
        resetTurnstile(reportWidgetId, function () { reportTurnstileToken = ''; });
      });
    });
  }

  /* ---------------- 5. Global Sync Modal ---------------- */
  var syncModal = document.getElementById('sync-modal');
  var syncStatus = document.getElementById('sync-status');
  var syncKeyInput = document.getElementById('sync-key-input');
  var syncCreateBtn = document.getElementById('sync-create-btn');
  var syncPullBtn = document.getElementById('sync-pull-btn');
  var syncPushBtn = document.getElementById('sync-push-btn');
  var syncQrBox = document.getElementById('sync-qr-box');

  function setSyncStatus(msg, tone) {
    if (!syncStatus) return;
    syncStatus.textContent = msg || '';
    syncStatus.classList.remove('is-ok', 'is-warn');
    if (tone === 'ok') syncStatus.classList.add('is-ok');
    else if (tone === 'warn') syncStatus.classList.add('is-warn');
  }

  function readSavedSyncKey() {
    try {
      return (localStorage.getItem(SYNC_KEY_STORAGE) || '').trim().toUpperCase();
    } catch (_) {
      return '';
    }
  }

  function saveSyncKey(key) {
    try {
      if (key) localStorage.setItem(SYNC_KEY_STORAGE, key);
      else localStorage.removeItem(SYNC_KEY_STORAGE);
    } catch (_) {}
  }

  function refreshSyncModalUi() {
    if (!syncModal) return;
    var saved = readSavedSyncKey();
    if (syncKeyInput && !syncKeyInput.value.trim() && saved) {
      syncKeyInput.value = saved;
    }
    var curKey = syncKeyInput ? syncKeyInput.value.trim().toUpperCase() : saved;
    if (curKey && SYNC_KEY_RE.test(curKey)) {
      renderQrSvg(syncQrBox, curKey);
    } else if (syncQrBox) {
      syncQrBox.replaceChildren();
      syncQrBox.hidden = true;
    }

    getHealth().then(function (health) {
      if (!health.online) {
        setSyncStatus('当前为离线 / 静态托管模式，云同步暂不可用；下方本地 JSON 备份与合并功能 100% 可用。', 'warn');
        if (syncCreateBtn) syncCreateBtn.disabled = true;
        if (syncPullBtn) syncPullBtn.disabled = true;
        if (syncPushBtn) syncPushBtn.disabled = true;
      } else {
        setSyncStatus('云同步服务在线。创建或输入 Sync Key 即可跨设备双向合并学习进度。', 'ok');
        if (syncCreateBtn) syncCreateBtn.disabled = false;
        if (syncPullBtn) syncPullBtn.disabled = false;
        if (syncPushBtn) syncPushBtn.disabled = false;
      }
    });
  }

  if (syncModal) {
    document.querySelectorAll('[data-open-sync]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        if (!syncModal.open && typeof syncModal.showModal === 'function') {
          syncModal.showModal();
        }
        refreshSyncModalUi();
      });
    });

    if (syncCreateBtn) {
      syncCreateBtn.addEventListener('click', function () {
        var store = window.LUTStore ? window.LUTStore.readStore() : { lectures: {}, practice: {}, lastLecture: null };
        setSyncStatus('正在生成云端 Sync Key…', '');
        syncCreateBtn.disabled = true;
        getHealth().then(function (health) {
          if (!health.online) throw new Error('云同步服务离线，请使用下方本地 JSON 备份。');
          return fetch(joinApiUrl(health.apiBase, '/api/sync/create'), {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ payload: store, updatedAt: Date.now() })
          }).then(function (r) {
            return r.json().catch(function () { return {}; }).then(function (data) {
              if (!r.ok || !data.ok || !data.syncKey) {
                throw new Error(data.error || ('生成失败 (HTTP ' + r.status + ')'));
              }
              return data;
            });
          });
        }).then(function (data) {
          var key = String(data.syncKey).toUpperCase();
          if (syncKeyInput) syncKeyInput.value = key;
          saveSyncKey(key);
          renderQrSvg(syncQrBox, key);
          setSyncStatus('已生成 Sync Key：' + key + '（已将本地进度同步至云端）。', 'ok');
        }).catch(function (err) {
          setSyncStatus((err && err.message) || '生成 Sync Key 失败。', 'warn');
        }).finally(function () {
          syncCreateBtn.disabled = false;
        });
      });
    }

    if (syncPullBtn) {
      syncPullBtn.addEventListener('click', function () {
        var key = syncKeyInput ? syncKeyInput.value.trim().toUpperCase() : '';
        if (!SYNC_KEY_RE.test(key)) {
          setSyncStatus('请输入有效格式的 Sync Key（例如 LUT-XXXX-XXXX-XXXX）。', 'warn');
          return;
        }
        if (syncKeyInput) syncKeyInput.value = key;
        setSyncStatus('正在拉取云端学习进度…', '');
        syncPullBtn.disabled = true;

        getHealth().then(function (health) {
          if (!health.online) throw new Error('云同步服务离线，请使用下方本地 JSON 备份。');
          return fetch(joinApiUrl(health.apiBase, '/api/sync/' + encodeURIComponent(key)), {
            cache: 'no-store'
          }).then(function (r) {
            return r.json().catch(function () { return {}; }).then(function (data) {
              if (!r.ok || !data.ok) {
                throw new Error(data.error || ('拉取失败 (HTTP ' + r.status + ')'));
              }
              return data;
            });
          });
        }).then(function (data) {
          var merged = window.LUTStore ? window.LUTStore.mergeStore(data.payload || {}) : data.payload;
          saveSyncKey(key);
          renderQrSvg(syncQrBox, key);
          var lecCount = merged && merged.lectures ? Object.keys(merged.lectures).length : 0;
          var pracCount = merged && merged.practice ? Object.keys(merged.practice).length : 0;
          setSyncStatus('已拉取并按最新时间戳合并：共 ' + lecCount + ' 讲记录、' + pracCount + ' 道练习记录。', 'ok');
        }).catch(function (err) {
          setSyncStatus((err && err.message) || '拉取进度失败。', 'warn');
        }).finally(function () {
          syncPullBtn.disabled = false;
        });
      });
    }

    if (syncPushBtn) {
      syncPushBtn.addEventListener('click', function () {
        var key = syncKeyInput ? syncKeyInput.value.trim().toUpperCase() : '';
        var store = window.LUTStore ? window.LUTStore.readStore() : { lectures: {}, practice: {}, lastLecture: null };
        if (!key) {
          if (syncCreateBtn) syncCreateBtn.click();
          return;
        }
        if (!SYNC_KEY_RE.test(key)) {
          setSyncStatus('请输入有效格式的 Sync Key（例如 LUT-XXXX-XXXX-XXXX）。', 'warn');
          return;
        }
        if (syncKeyInput) syncKeyInput.value = key;
        setSyncStatus('正在推送并合并本地进度…', '');
        syncPushBtn.disabled = true;

        getHealth().then(function (health) {
          if (!health.online) throw new Error('云同步服务离线，请使用下方本地 JSON 备份。');
          return fetch(joinApiUrl(health.apiBase, '/api/sync/' + encodeURIComponent(key)), {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ payload: store, updatedAt: Date.now() })
          }).then(function (r) {
            return r.json().catch(function () { return {}; }).then(function (data) {
              if (!r.ok || !data.ok) {
                throw new Error(data.error || ('推送失败 (HTTP ' + r.status + ')'));
              }
              return data;
            });
          });
        }).then(function (data) {
          if (window.LUTStore && data.payload) {
            window.LUTStore.mergeStore(data.payload);
          }
          saveSyncKey(key);
          renderQrSvg(syncQrBox, key);
          setSyncStatus('已推送并双向合并云端进度（Sync Key: ' + key + '）。', 'ok');
        }).catch(function (err) {
          setSyncStatus((err && err.message) || '推送进度失败。', 'warn');
        }).finally(function () {
          syncPushBtn.disabled = false;
        });
      });
    }
  }

  /* ---------------- 6. Home Page Dynamic Courses ---------------- */
  if (pageType === 'home') {
    var dynMount = document.getElementById('dynamic-courses-mount');
    if (dynMount) {
      getHealth().then(function (health) {
        if (!health.online) return;
        return fetch(joinApiUrl(health.apiBase, '/api/courses'), { cache: 'no-store' })
          .then(function (r) {
            if (!r.ok) return null;
            return r.json();
          })
          .then(function (data) {
            if (!data || !Array.isArray(data.courses) || data.courses.length === 0) return;
            dynMount.replaceChildren();
            data.courses.forEach(function (c) {
              var row = document.createElement('article');
              row.className = 'course-row is-dynamic';
              row.dataset.courseId = c.id || '';
              row.dataset.cat = c.category || 'stem-cs';
              row.dataset.hasV2 = 'false';
              row.dataset.term = c.term || '2025-2026';
              row.dataset.school = c.school || 'LUT';
              row.dataset.status = c.status || 'active';

              var main = document.createElement('div');
              main.className = 'course-row-main';

              var titleRow = document.createElement('div');
              titleRow.className = 'course-row-title';

              var codeSpan = document.createElement('span');
              codeSpan.className = 'course-code';
              codeSpan.textContent = c.code || '';
              titleRow.appendChild(codeSpan);

              var link = document.createElement('a');
              link.href = siteRoot + 'course.html?id=' + encodeURIComponent(c.id);
              link.textContent = c.name_zh || c.code || c.id;
              titleRow.appendChild(link);

              var badge = document.createElement('span');
              badge.className = 'contrib-badge';
              badge.textContent = '同学建课';
              titleRow.appendChild(badge);

              if (c.author) {
                var authorPill = document.createElement('span');
                authorPill.className = 'pill pill-muted';
                authorPill.textContent = c.author;
                titleRow.appendChild(authorPill);
              }

              main.appendChild(titleRow);

              var metaParts = [];
              if (c.school) metaParts.push(c.school);
              if (c.term) metaParts.push(c.term);
              if (c.name_en) metaParts.push(c.name_en);
              if (c.summary) metaParts.push(c.summary);
              var metaP = document.createElement('p');
              metaP.className = 'course-row-meta';
              metaP.textContent = metaParts.join(' · ');
              main.appendChild(metaP);

              row.appendChild(main);

              var actions = document.createElement('div');
              actions.className = 'course-row-actions';
              var enterBtn = document.createElement('a');
              enterBtn.className = 'btn';
              enterBtn.href = siteRoot + 'course.html?id=' + encodeURIComponent(c.id);
              enterBtn.textContent = '进入课程 →';
              actions.appendChild(enterBtn);
              row.appendChild(actions);

              dynMount.appendChild(row);
            });

            try {
              window.dispatchEvent(new CustomEvent('lut:courses-updated', { detail: { count: data.courses.length } }));
            } catch (_) {}
          })
          .catch(function () {});
      });
    }
  }

  /* ---------------- 7. Course Page Community Chapters & Uploads ---------------- */
  if (pageType === 'course') {
    var commSection = document.getElementById('community-chapters-section');
    var commList = document.getElementById('community-chapters-list');
    var courseId = (body && body.dataset && body.dataset.courseId) || '';
    if (commSection && commList && courseId) {
      getHealth().then(function (health) {
        if (!health.online) return;
        return fetch(joinApiUrl(health.apiBase, '/api/courses/' + encodeURIComponent(courseId) + '/community'), {
          cache: 'no-store'
        })
          .then(function (r) {
            if (!r.ok) return null;
            return r.json();
          })
          .then(function (data) {
            if (!data || !data.ok) return;
            var uploads = Array.isArray(data.uploads) ? data.uploads : [];
            var chapters = Array.isArray(data.chapters) ? data.chapters : [];
            if (uploads.length === 0 && chapters.length === 0) return;

            commList.replaceChildren();
            uploads.forEach(function (u) {
              commList.appendChild(renderUploadCard(u, health.apiBase, true));
            });
            chapters.forEach(function (ch) {
              commList.appendChild(renderUploadCard({
                id: ch.id,
                chapter: ch.chapter,
                title: ch.title,
                tldr: ch.tldr,
                body_md: ch.body_md,
                author: ch.author,
                created_at: ch.created_at,
                files: []
              }, health.apiBase, true));
            });
            commSection.hidden = false;
          })
          .catch(function () {});
      });
    }
  }

  /* ---------------- 8. Lecture Page Community Attachments & Comments ---------------- */
  if (pageType === 'lecture') {
    var attSection = document.getElementById('community-attachments');
    var attList = document.getElementById('community-attachments-list');
    if (attSection && attList) {
      var lecCid = attSection.dataset.courseId || (body && body.dataset && body.dataset.courseId) || '';
      var lecChapter = (attSection.dataset.chapter || '').trim();
      if (lecCid) {
        getHealth().then(function (health) {
          if (!health.online) return;
          return fetch(joinApiUrl(health.apiBase, '/api/courses/' + encodeURIComponent(lecCid) + '/community'), {
            cache: 'no-store'
          })
            .then(function (r) {
              if (!r.ok) return null;
              return r.json();
            })
            .then(function (data) {
              if (!data || !data.ok) return;
              var uploads = Array.isArray(data.uploads) ? data.uploads : [];
              var norm = function (s) { return String(s || '').trim().toLowerCase().replace(/\s+/g, ' '); };
              var matched = lecChapter
                ? uploads.filter(function (u) { return norm(u.chapter) === norm(lecChapter); })
                : uploads;
              if (matched.length === 0) return;

              attList.replaceChildren();
              matched.forEach(function (u) {
                attList.appendChild(renderUploadCard(u, health.apiBase, false));
              });
              attSection.hidden = false;
            })
            .catch(function () {});
        });
      }
    }

    var commentsSec = document.getElementById('comments-section');
    if (commentsSec) {
      var targetKey = commentsSec.dataset.targetKey || (body && body.dataset && body.dataset.lectureId) || '';
      var commentsCount = document.getElementById('comments-count');
      var commentsList = document.getElementById('comments-list');
      var commentForm = document.getElementById('comment-form');
      var replyBanner = document.getElementById('comment-reply-banner');
      var replyText = document.getElementById('comment-reply-text');
      var replyCancel = document.getElementById('comment-reply-cancel');
      var parentIdInput = document.getElementById('comment-parent-id');
      var authorInput = document.getElementById('comment-author');
      var bodyInput = document.getElementById('comment-body');
      var passcodeWrap = document.getElementById('comment-passcode-wrap');
      var passcodeInput = document.getElementById('comment-passcode');
      var turnstileSlot = document.getElementById('comment-turnstile');
      var submitBtn = document.getElementById('comment-submit-btn');
      var commentStatus = document.getElementById('comment-status');

      var commentTurnstileToken = '';
      var commentWidgetId = null;
      var quoteAuthor = '';
      var quoteSnippet = '';

      function readCommentTokens() {
        try {
          var raw = localStorage.getItem(COMMENT_TOKENS_KEY);
          var parsed = raw ? JSON.parse(raw) : {};
          return parsed && typeof parsed === 'object' && !Array.isArray(parsed) ? parsed : {};
        } catch (_) {
          return {};
        }
      }

      function writeCommentTokens(map) {
        try {
          localStorage.setItem(COMMENT_TOKENS_KEY, JSON.stringify(map));
        } catch (_) {}
      }

      function clearReplyQuote() {
        if (parentIdInput) parentIdInput.value = '';
        quoteAuthor = '';
        quoteSnippet = '';
        if (replyText) replyText.textContent = '';
        if (replyBanner) replyBanner.hidden = true;
      }

      if (replyCancel) {
        replyCancel.addEventListener('click', clearReplyQuote);
      }

      function setCommentStatus(msg, tone) {
        if (!commentStatus) return;
        commentStatus.textContent = msg || '';
        commentStatus.classList.remove('is-ok', 'is-warn');
        if (tone === 'ok') commentStatus.classList.add('is-ok');
        else if (tone === 'warn') commentStatus.classList.add('is-warn');
      }

      function renderComments(comments, apiBase) {
        if (!commentsList) return;
        var list = Array.isArray(comments) ? comments : [];
        if (commentsCount) commentsCount.textContent = list.length + ' 条讨论';
        commentsList.replaceChildren();

        if (list.length === 0) {
          var empty = document.createElement('p');
          empty.className = 'home-sub';
          empty.textContent = '暂无讨论，欢迎发表第一个问题或解题补充！';
          commentsList.appendChild(empty);
          return;
        }

        var tokens = readCommentTokens();
        list.forEach(function (c) {
          var item = document.createElement('article');
          item.className = 'comment-item';
          item.dataset.commentId = c.id || '';

          var head = document.createElement('div');
          head.className = 'comment-head';
          var authSpan = document.createElement('span');
          authSpan.className = 'comment-author';
          authSpan.textContent = c.author || '匿名同学';
          head.appendChild(authSpan);
          var timeSpan = document.createElement('span');
          timeSpan.textContent = formatDateTime(c.created_at);
          head.appendChild(timeSpan);
          item.appendChild(head);

          if (c.quote_snippet || c.quote_author) {
            var qBlock = document.createElement('blockquote');
            qBlock.className = 'comment-quote';
            qBlock.textContent = '回复 ' + (c.quote_author || '匿名同学') + '：' + (c.quote_snippet || '');
            item.appendChild(qBlock);
          }

          var bodyP = document.createElement('p');
          bodyP.className = 'comment-body';
          bodyP.textContent = c.body || '';
          item.appendChild(bodyP);

          var actions = document.createElement('div');
          actions.className = 'comment-actions';

          var quoteBtn = document.createElement('button');
          quoteBtn.type = 'button';
          quoteBtn.className = 'btn btn-sm';
          quoteBtn.textContent = '引用回复';
          quoteBtn.addEventListener('click', function () {
            if (parentIdInput) parentIdInput.value = c.id || '';
            quoteAuthor = c.author || '匿名同学';
            quoteSnippet = String(c.body || '').trim().slice(0, 120);
            if (replyText) {
              replyText.textContent = '正在引用回复 ' + quoteAuthor + '：' + quoteSnippet.slice(0, 48);
            }
            if (replyBanner) replyBanner.hidden = false;
            if (bodyInput) bodyInput.focus();
          });
          actions.appendChild(quoteBtn);

          if (c.id && tokens[c.id]) {
            var delBtn = document.createElement('button');
            delBtn.type = 'button';
            delBtn.className = 'btn btn-sm';
            delBtn.textContent = '删除';
            delBtn.addEventListener('click', function () {
              var tok = tokens[c.id];
              delBtn.disabled = true;
              fetch(joinApiUrl(apiBase, '/api/comments/' + encodeURIComponent(c.id)), {
                method: 'DELETE',
                headers: { 'X-Delete-Token': tok }
              })
                .then(function (r) {
                  return r.json().catch(function () { return {}; }).then(function (d) {
                    if (!r.ok || !d.ok) throw new Error(d.error || ('删除失败 (HTTP ' + r.status + ')'));
                    return d;
                  });
                })
                .then(function () {
                  var updated = readCommentTokens();
                  delete updated[c.id];
                  writeCommentTokens(updated);
                  setCommentStatus('评论已删除。', 'ok');
                  return loadComments(apiBase);
                })
                .catch(function (err) {
                  delBtn.disabled = false;
                  setCommentStatus((err && err.message) || '删除评论失败。', 'warn');
                });
            });
            actions.appendChild(delBtn);
          }

          var repBtn = document.createElement('button');
          repBtn.type = 'button';
          repBtn.className = 'btn btn-sm';
          repBtn.textContent = '举报';
          repBtn.addEventListener('click', function () {
            openReportModal({
              itemType: 'comment',
              itemId: c.id,
              label: '评论 · ' + (c.author || '匿名同学')
            });
          });
          actions.appendChild(repBtn);

          item.appendChild(actions);
          commentsList.appendChild(item);
        });
      }

      function loadComments(apiBase) {
        if (!targetKey) return Promise.resolve();
        return fetch(joinApiUrl(apiBase, '/api/comments?target=' + encodeURIComponent(targetKey)), {
          cache: 'no-store'
        })
          .then(function (r) {
            if (!r.ok) throw new Error('HTTP ' + r.status);
            return r.json();
          })
          .then(function (data) {
            renderComments(data && data.comments ? data.comments : [], apiBase);
          })
          .catch(function () {
            if (commentsList) {
              commentsList.replaceChildren();
              var p = document.createElement('p');
              p.className = 'home-sub';
              p.textContent = '暂时无法加载评论区，请稍后刷新重试。';
              commentsList.appendChild(p);
            }
          });
      }

      getHealth().then(function (health) {
        if (!health.online) {
          if (commentsList) {
            commentsList.replaceChildren();
            var offlineP = document.createElement('p');
            offlineP.className = 'home-sub';
            offlineP.textContent = '当前为静态离线浏览模式，讨论区需连接社区 API 后使用。';
            commentsList.appendChild(offlineP);
          }
          if (submitBtn) submitBtn.disabled = true;
          return;
        }

        if (passcodeWrap && health.passcodeEnabled) {
          passcodeWrap.hidden = false;
        }
        if (health.turnstileSiteKey && turnstileSlot) {
          mountTurnstile(turnstileSlot, {
            siteKey: health.turnstileSiteKey,
            action: 'post_comment',
            onToken: function (tok) { commentTurnstileToken = tok; }
          }).then(function (wid) {
            commentWidgetId = wid;
          });
        }
        loadComments(health.apiBase);

        if (commentForm) {
          commentForm.addEventListener('submit', function (ev) {
            ev.preventDefault();
            var content = bodyInput ? bodyInput.value.trim() : '';
            if (!content) {
              setCommentStatus('请先输入评论内容。', 'warn');
              if (bodyInput) bodyInput.focus();
              return;
            }
            if (submitBtn) submitBtn.disabled = true;
            setCommentStatus('正在发表评论…', '');

            fetch(joinApiUrl(health.apiBase, '/api/comments'), {
              method: 'POST',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify({
                target_key: targetKey,
                body: content,
                author: authorInput ? authorInput.value.trim() : '',
                parent_id: parentIdInput ? parentIdInput.value.trim() : '',
                quote_author: quoteAuthor,
                quote_snippet: quoteSnippet,
                passcode: passcodeInput ? passcodeInput.value : '',
                'cf-turnstile-response': commentTurnstileToken
              })
            })
              .then(function (r) {
                return r.json().catch(function () { return {}; }).then(function (data) {
                  if (!r.ok || !data.ok) {
                    if (data.code === 'PASSCODE_REQUIRED' && passcodeWrap) {
                      passcodeWrap.hidden = false;
                    }
                    throw new Error(data.error || ('发表失败 (HTTP ' + r.status + ')'));
                  }
                  return data;
                });
              })
              .then(function (data) {
                if (data.comment && data.comment.id && data.deleteToken) {
                  var map = readCommentTokens();
                  map[data.comment.id] = data.deleteToken;
                  writeCommentTokens(map);
                }
                if (bodyInput) bodyInput.value = '';
                clearReplyQuote();
                setCommentStatus('评论发表成功！', 'ok');
                return loadComments(health.apiBase);
              })
              .catch(function (err) {
                setCommentStatus((err && err.message) || '发表评论失败。', 'warn');
              })
              .finally(function () {
                if (submitBtn) submitBtn.disabled = false;
                resetTurnstile(commentWidgetId, function () { commentTurnstileToken = ''; });
              });
          });
        }
      });
    }
  }

  window.LUTCommunity = {
    loadConfig: loadConfig,
    getHealth: getHealth,
    joinApiUrl: joinApiUrl,
    mountTurnstile: mountTurnstile,
    resetTurnstile: resetTurnstile,
    openReportModal: openReportModal,
    renderQrSvg: renderQrSvg,
    renderSafeMarkdownDom: renderSafeMarkdownDom,
    renderAttachmentList: renderAttachmentList,
    renderUploadCard: renderUploadCard,
    formatFileSize: formatFileSize,
    formatDateTime: formatDateTime,
    safeUrl: safeUrl
  };
})();
