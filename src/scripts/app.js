(function () {
  'use strict';

  var THEME_KEY = 'lut-v2-theme';
  var STORE_KEY = 'lut-v2-learning';
  var DAY_MS = 86400000;
  var DEFAULT_R2_CW_BASE = 'https://pub-38a7790f275347929341e0a0a8d5f151.r2.dev/courseware';
  var rootEl = document.documentElement;
  var body = document.body;
  var siteRoot = (body && body.dataset.root) || '';
  var pageType = (body && body.dataset.page) || '';

  /* ---------------- 1. Persistence Store & SM-2-lite ---------------- */
  function normalizeStore(parsed) {
    var src = parsed && typeof parsed === 'object' ? parsed : {};
    return {
      version: 2,
      lectures: src.lectures && typeof src.lectures === 'object' && !Array.isArray(src.lectures) ? src.lectures : {},
      practice: src.practice && typeof src.practice === 'object' && !Array.isArray(src.practice) ? src.practice : {},
      lastLecture: src.lastLecture && typeof src.lastLecture === 'object' && src.lastLecture.id ? src.lastLecture : null
    };
  }

  function readStore() {
    try {
      var raw = localStorage.getItem(STORE_KEY);
      if (!raw) return normalizeStore(null);
      return normalizeStore(JSON.parse(raw));
    } catch (_) {
      return normalizeStore(null);
    }
  }

  function isQuestionDue(entry, nowMs) {
    if (!entry || !entry.status) return false;
    var now = typeof nowMs === 'number' ? nowMs : Date.now();
    if (typeof entry.nextReviewAt === 'number' && !isNaN(entry.nextReviewAt)) {
      return entry.nextReviewAt <= now;
    }
    return entry.status === 'wrong' || entry.status === 'retry';
  }

  function computeDueCount(storeOpt) {
    var st = storeOpt ? normalizeStore(storeOpt) : readStore();
    var now = Date.now();
    return Object.keys(st.practice).filter(function (qid) {
      return isQuestionDue(st.practice[qid], now);
    }).length;
  }

  function updateDueBadges(storeOpt) {
    var count = computeDueCount(storeOpt);
    var badge = document.getElementById('due-count-badge');
    if (badge) {
      badge.textContent = String(count);
    }
  }

  function writeStore(data) {
    var normalized = normalizeStore(data);
    try {
      localStorage.setItem(STORE_KEY, JSON.stringify(normalized));
    } catch (_) {
      /* Storage unavailable in restricted privacy contexts. */
    }
    hydrateCourseProgress(normalized);
    updateDueBadges(normalized);
    try {
      window.dispatchEvent(new CustomEvent('lut:store-updated', { detail: normalized }));
    } catch (_) {}
    return normalized;
  }

  function setLectureState(id, patch) {
    var state = readStore();
    var prev = state.lectures[id] || { status: 'unstarted' };
    state.lectures[id] = Object.assign({}, prev, patch, { updatedAt: Date.now() });
    return writeStore(state);
  }

  function setQuestionState(qid, status) {
    var state = readStore();
    var prev = state.practice[qid] || {};
    var now = Date.now();
    var prevReps = Number(prev.reps) || 0;
    var prevInterval = Number(prev.intervalDays) || 0;
    var reps = prevReps;
    var intervalDays = prevInterval;
    var nextReviewAt = now;

    if (status === 'mastered') {
      reps = prevReps + 1;
      if (reps === 1) intervalDays = 1;
      else if (reps === 2) intervalDays = 3;
      else intervalDays = Math.min(60, Math.round(Math.max(1, prevInterval) * 2.2));
      nextReviewAt = now + intervalDays * DAY_MS;
    } else if (status === 'retry') {
      reps = 0;
      intervalDays = 1;
      nextReviewAt = now;
    } else if (status === 'wrong') {
      reps = 0;
      intervalDays = 0;
      nextReviewAt = now;
    }

    state.practice[qid] = {
      status: status,
      reps: reps,
      intervalDays: intervalDays,
      nextReviewAt: nextReviewAt,
      updatedAt: now
    };
    return writeStore(state);
  }

  function mergeMapByTimestamp(localMap, remoteMap) {
    var out = Object.assign({}, localMap || {});
    var rMap = remoteMap && typeof remoteMap === 'object' ? remoteMap : {};
    Object.keys(rMap).forEach(function (key) {
      var rVal = rMap[key];
      if (!rVal || typeof rVal !== 'object') return;
      var lVal = out[key];
      var lTs = lVal && typeof lVal.updatedAt === 'number' ? lVal.updatedAt : 0;
      var rTs = typeof rVal.updatedAt === 'number' ? rVal.updatedAt : 0;
      if (!lVal || rTs >= lTs) {
        out[key] = Object.assign({}, lVal || {}, rVal);
      }
    });
    return out;
  }

  function mergeStore(remote) {
    var local = readStore();
    if (!remote || typeof remote !== 'object') return local;
    var rNorm = normalizeStore(remote);
    var mergedLectures = mergeMapByTimestamp(local.lectures, rNorm.lectures);
    var mergedPractice = mergeMapByTimestamp(local.practice, rNorm.practice);

    var mergedLast = local.lastLecture;
    if (rNorm.lastLecture && rNorm.lastLecture.id) {
      var lLastTs = mergedLast && typeof mergedLast.updatedAt === 'number' ? mergedLast.updatedAt : 0;
      var rLastTs = typeof rNorm.lastLecture.updatedAt === 'number' ? rNorm.lastLecture.updatedAt : 0;
      if (!mergedLast || rLastTs >= lLastTs) {
        mergedLast = rNorm.lastLecture;
      }
    }

    return writeStore({
      version: 2,
      lectures: mergedLectures,
      practice: mergedPractice,
      lastLecture: mergedLast
    });
  }

  function exportJson() {
    var s = readStore();
    return JSON.stringify(
      {
        schema: 'lut-v2-learning-1',
        exportedAt: new Date().toISOString(),
        version: 2,
        lectures: s.lectures,
        practice: s.practice,
        lastLecture: s.lastLecture
      },
      null,
      2
    );
  }

  function importJson(jsonTextOrObj) {
    var parsed = typeof jsonTextOrObj === 'string' ? JSON.parse(jsonTextOrObj) : jsonTextOrObj;
    if (!parsed || typeof parsed !== 'object' || Array.isArray(parsed)) {
      throw new Error('无效的备份 JSON 格式');
    }
    var hasLectures = parsed.lectures && typeof parsed.lectures === 'object' && !Array.isArray(parsed.lectures);
    var hasPractice = parsed.practice && typeof parsed.practice === 'object' && !Array.isArray(parsed.practice);
    if (!hasLectures && !hasPractice) {
      throw new Error('备份 JSON 缺少 lectures 或 practice 字段');
    }
    return mergeStore(parsed);
  }

  window.LUTStore = {
    readStore: readStore,
    writeStore: writeStore,
    mergeStore: mergeStore,
    exportJson: exportJson,
    importJson: importJson,
    computeDueCount: computeDueCount
  };

  /* ---------------- 2. Theme Toggle ---------------- */
  function currentTheme() {
    return rootEl.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
  }

  function applyTheme(theme) {
    rootEl.setAttribute('data-theme', theme);
    try { localStorage.setItem(THEME_KEY, theme); } catch (_) {}
    var btn = document.getElementById('theme-toggle');
    if (btn) {
      btn.setAttribute('aria-pressed', String(theme === 'dark'));
      btn.setAttribute('aria-label', theme === 'dark' ? '切换为浅色主题' : '切换为深色主题');
    }
  }

  var themeBtn = document.getElementById('theme-toggle');
  if (themeBtn) {
    applyTheme(currentTheme());
    themeBtn.addEventListener('click', function () {
      applyTheme(currentTheme() === 'dark' ? 'light' : 'dark');
    });
  }

  /* ---------------- 3. Focus Mode & Mobile Reader Nav ---------------- */
  var focusBtn = document.getElementById('focus-toggle');
  function setFocus(on) {
    rootEl.classList.toggle('focus-reading', Boolean(on));
    if (focusBtn) {
      focusBtn.setAttribute('aria-pressed', String(Boolean(on)));
      focusBtn.textContent = on ? '退出' : '专注阅读';
    }
  }
  if (focusBtn) {
    focusBtn.addEventListener('click', function () {
      setFocus(!rootEl.classList.contains('focus-reading'));
    });
  }

  var navToggle = document.getElementById('nav-toggle');
  var readerNav = document.getElementById('reader-nav') || document.querySelector('.reader-nav');
  if (navToggle && readerNav) {
    navToggle.addEventListener('click', function () {
      var open = !readerNav.classList.contains('is-open');
      readerNav.classList.toggle('is-open', open);
      navToggle.setAttribute('aria-expanded', String(open));
    });
    readerNav.addEventListener('click', function (ev) {
      if (ev.target.closest('a') && window.innerWidth <= 920) {
        readerNav.classList.remove('is-open');
        navToggle.setAttribute('aria-expanded', 'false');
      }
    });
  }

  /* ---------------- 4. Sharded Asset Loaders ---------------- */
  var manifestCache = null;
  var shardCache = {};
  var searchCoreCache = null;

  function fetchJson(relPath) {
    return fetch(siteRoot + relPath).then(function (r) {
      if (!r.ok) throw new Error('HTTP ' + r.status + ' for ' + relPath);
      return r.json();
    });
  }

  function loadManifest() {
    if (manifestCache) return manifestCache;
    manifestCache = fetchJson('assets/shards/manifest.json').catch(function (err) {
      manifestCache = null;
      throw err;
    });
    return manifestCache;
  }

  function loadCourseShard(cid) {
    var key = String(cid || '').trim();
    if (!key) return Promise.reject(new Error('Empty course id'));
    if (shardCache[key]) return shardCache[key];
    shardCache[key] = fetchJson('assets/shards/course-' + encodeURIComponent(key) + '.json').catch(function (err) {
      delete shardCache[key];
      throw err;
    });
    return shardCache[key];
  }

  function loadSearchCore() {
    if (searchCoreCache) return searchCoreCache;
    searchCoreCache = fetchJson('assets/search-core.json').catch(function (err) {
      searchCoreCache = null;
      throw err;
    });
    return searchCoreCache;
  }

  function formatBytes(bytes) {
    var n = Number(bytes) || 0;
    if (n < 1024) return n + ' B';
    if (n < 1048576) return (n / 1024).toFixed(1).replace(/\.0$/, '') + ' KB';
    return (n / 1048576).toFixed(1).replace(/\.0$/, '') + ' MB';
  }

  function encodeRelPath(rel) {
    return String(rel || '').split('/').filter(Boolean).map(function (seg) {
      return encodeURIComponent(seg);
    }).join('/');
  }

  /* ---------------- 5. Course Progress Hydration & Homepage Filters ---------------- */
  function hydrateCourseProgress(storeOpt) {
    var pState = storeOpt ? normalizeStore(storeOpt) : readStore();
    document.querySelectorAll('[data-course-progress]').forEach(function (el) {
      var cid = el.dataset.courseProgress || '';
      var total = Number(el.dataset.v2Total || 0);
      if (!cid || !total) return;
      var prefix = cid + '/';
      var done = Object.keys(pState.lectures).filter(function (id) {
        return id.indexOf(prefix) === 0 && pState.lectures[id] && pState.lectures[id].status === 'mastered';
      }).length;
      el.textContent = '已掌握 ' + done + ' / ' + total + ' 讲';
      el.classList.toggle('is-complete', done >= total);
    });
  }
  hydrateCourseProgress();
  updateDueBadges();

  if (pageType === 'home') {
    var state = readStore();
    var continueBar = document.getElementById('continue-bar');
    if (continueBar && state.lastLecture && state.lastLecture.url) {
      var last = state.lastLecture;
      var masteredCount = Object.values(state.lectures).filter(function (x) {
        return x && x.status === 'mastered';
      }).length;
      continueBar.replaceChildren();
      var span = document.createElement('span');
      span.textContent = '继续学习：';
      var link = document.createElement('a');
      link.href = siteRoot + last.url;
      link.textContent = (last.courseName ? last.courseName + ' · ' : '') + (last.title || last.id);
      span.appendChild(link);
      var meta = document.createElement('span');
      meta.className = 'pill pill-muted';
      meta.textContent = '已掌握 ' + masteredCount + ' 讲';
      continueBar.appendChild(span);
      continueBar.appendChild(meta);
      continueBar.hidden = false;
    }

    var statusBtns = Array.from(document.querySelectorAll('[data-status-filter]'));
    var filterBtns = Array.from(document.querySelectorAll('.filter-btn[data-cat]'));
    var activeStatus = 'active';
    var activeCat = 'all';

    function applyHomeFilters() {
      var courseRows = Array.from(document.querySelectorAll('.course-ledger .course-row'));
      courseRows.forEach(function (row) {
        var rowStatus = row.dataset.status || 'active';
        var matchStatus = activeStatus === 'all' || rowStatus === activeStatus;
        var matchCat = false;
        if (activeCat === 'all') matchCat = true;
        else if (activeCat === 'v2') matchCat = row.dataset.hasV2 === 'true';
        else matchCat = row.dataset.cat === activeCat;
        row.hidden = !(matchStatus && matchCat);
      });
    }

    statusBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        activeStatus = btn.dataset.statusFilter || 'active';
        statusBtns.forEach(function (b) {
          var active = b === btn;
          b.classList.toggle('is-active', active);
          b.setAttribute('aria-pressed', String(active));
        });
        applyHomeFilters();
      });
    });

    filterBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        activeCat = btn.dataset.cat || 'all';
        filterBtns.forEach(function (b) {
          var active = b === btn;
          b.classList.toggle('is-active', active);
          b.setAttribute('aria-pressed', String(active));
        });
        applyHomeFilters();
      });
    });

    window.addEventListener('lut:courses-updated', applyHomeFilters);
    document.addEventListener('lut:courses-updated', applyHomeFilters);
    applyHomeFilters();
  }

  /* ---------------- 6. Course Page: Stored Status & Lazy R2 Courseware Hub ---------------- */
  var STATUS_LABELS = { unstarted: '未开始', studying: '学习中', review: '待复习', mastered: '已掌握' };
  if (pageType === 'course') {
    var cState = readStore();
    document.querySelectorAll('[data-lecture-badge]').forEach(function (badge) {
      var info = cState.lectures[badge.dataset.lectureBadge];
      if (info && info.status && info.status !== 'unstarted') {
        badge.textContent = STATUS_LABELS[info.status] || info.status;
        badge.dataset.status = info.status;
      }
    });

    var cwHub = document.getElementById('courseware-hub');
    var cwList = document.getElementById('courseware-list');
    var cwLoaded = false;
    function hydrateCoursewareHub() {
      if (!cwHub || !cwList || cwLoaded || !cwHub.open) return;
      var cid = cwHub.dataset.courseId || body.dataset.courseId || '';
      if (!cid) return;
      cwLoaded = true;
      cwList.replaceChildren();
      var loading = document.createElement('p');
      loading.className = 'home-sub';
      loading.textContent = '正在加载本课原始课件索引…';
      cwList.appendChild(loading);

      Promise.all([loadManifest().catch(function () { return null; }), loadCourseShard(cid)]).then(function (res) {
        var manifest = res[0];
        var shard = res[1];
        var baseUrl = (manifest && manifest.r2BaseUrl) || DEFAULT_R2_CW_BASE;
        baseUrl = String(baseUrl).replace(/\/+$/, '');
        var files = shard && Array.isArray(shard.courseware) ? shard.courseware : [];
        cwList.replaceChildren();
        if (!files.length) {
          var empty = document.createElement('p');
          empty.className = 'home-sub';
          empty.textContent = '本课程暂无关联原始课件文件。';
          cwList.appendChild(empty);
          return;
        }
        files.forEach(function (file) {
          var rel = String(file.rel || '');
          var fileCid = String(file.cid || cid);
          var href = baseUrl + '/' + encodeURIComponent(fileCid) + '/' + encodeRelPath(rel);
          var row = document.createElement('div');
          row.className = 'cw-item';

          var meta = document.createElement('div');
          meta.className = 'cw-meta';
          var pill = document.createElement('span');
          pill.className = 'file-type-pill';
          pill.textContent = String(file.ext || '').replace(/^\./, '').toUpperCase() || 'FILE';
          meta.appendChild(pill);

          var nameLink = document.createElement('a');
          nameLink.className = 'cw-name';
          nameLink.href = href;
          nameLink.target = '_blank';
          nameLink.rel = 'noopener';
          nameLink.textContent = file.name || rel;
          meta.appendChild(nameLink);

          var sizeSpan = document.createElement('span');
          sizeSpan.className = 'file-chip-size';
          sizeSpan.textContent = formatBytes(file.size);
          meta.appendChild(sizeSpan);
          row.appendChild(meta);

          var actions = document.createElement('div');
          actions.className = 'cw-actions';
          var openBtn = document.createElement('a');
          openBtn.className = 'btn btn-sm';
          openBtn.href = href;
          openBtn.target = '_blank';
          openBtn.rel = 'noopener';
          openBtn.textContent = '打开直链 ↗';
          actions.appendChild(openBtn);
          row.appendChild(actions);

          cwList.appendChild(row);
        });
      }).catch(function () {
        cwLoaded = false;
        cwList.replaceChildren();
        var err = document.createElement('p');
        err.className = 'home-sub';
        err.textContent = '课件索引加载失败，请稍后重试。';
        cwList.appendChild(err);
      });
    }

    if (cwHub) {
      cwHub.addEventListener('toggle', hydrateCoursewareHub);
      if (cwHub.open) hydrateCoursewareHub();
    }
  }

  /* ---------------- 7. Lecture Page: Status, Practice, Print & TOC Spy ---------------- */
  if (pageType === 'lecture') {
    var lecId = body.dataset.lectureId || '';
    var lecTitle = body.dataset.lectureTitle || document.title;
    var lecUrl = body.dataset.lectureUrl || '';
    var courseName = body.dataset.courseName || '';

    var current = readStore();
    var existing = current.lectures[lecId] || { status: 'unstarted' };
    var nextStatus = existing.status === 'unstarted' ? 'studying' : existing.status;
    current.lectures[lecId] = Object.assign({}, existing, {
      status: nextStatus,
      title: lecTitle,
      url: lecUrl,
      courseName: courseName,
      updatedAt: Date.now()
    });
    current.lastLecture = {
      id: lecId,
      title: lecTitle,
      url: lecUrl,
      courseName: courseName,
      updatedAt: Date.now()
    };
    writeStore(current);

    var lecStatusBtns = Array.from(document.querySelectorAll('[data-lecture-status]'));
    function syncLectureButtons(status) {
      lecStatusBtns.forEach(function (btn) {
        var active = btn.dataset.lectureStatus === status;
        btn.classList.toggle('is-active', active);
        btn.setAttribute('aria-pressed', String(active));
      });
    }
    syncLectureButtons(nextStatus);

    lecStatusBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var chosen = btn.dataset.lectureStatus;
        if (!STATUS_LABELS[chosen]) return;
        setLectureState(lecId, {
          status: chosen,
          title: lecTitle,
          url: lecUrl,
          courseName: courseName
        });
        syncLectureButtons(chosen);
      });
    });

    var practiceItems = Array.from(document.querySelectorAll('.practice-item[data-qid]'));
    function syncPracticeItem(item, status) {
      item.querySelectorAll('[data-q-status]').forEach(function (btn) {
        var active = btn.dataset.qStatus === status;
        btn.classList.toggle('is-active', active);
        btn.setAttribute('aria-pressed', String(active));
      });
    }
    practiceItems.forEach(function (item) {
      var qid = item.dataset.qid;
      var savedQ = current.practice[qid];
      syncPracticeItem(item, savedQ ? savedQ.status : '');
      item.querySelectorAll('[data-q-status]').forEach(function (btn) {
        btn.addEventListener('click', function () {
          var qStatus = btn.dataset.qStatus;
          setQuestionState(qid, qStatus);
          syncPracticeItem(item, qStatus);
        });
      });
    });

    var printCheatBtn = document.getElementById('print-cheat-btn');
    if (printCheatBtn) {
      printCheatBtn.addEventListener('click', function () {
        window.print();
      });
    }

    var tocLinks = Array.from(document.querySelectorAll('.reader-nav a[href^="#"]'));
    var tocTargets = tocLinks.map(function (a) {
      return document.getElementById(decodeURIComponent(a.hash.slice(1)));
    });
    var spyTimer = null;
    function updateTocSpy() {
      var activeLink = null;
      for (var i = 0; i < tocTargets.length; i++) {
        var el = tocTargets[i];
        if (el && el.getBoundingClientRect().top <= 110) activeLink = tocLinks[i];
      }
      tocLinks.forEach(function (a) { a.classList.toggle('is-current', a === activeLink); });
    }
    if (tocLinks.length) {
      window.addEventListener('scroll', function () {
        if (spyTimer) return;
        spyTimer = requestAnimationFrame(function () { spyTimer = null; updateTocSpy(); });
      }, { passive: true });
      updateTocSpy();
    }

    var progressBar = document.getElementById('read-progress');
    var topbarEl = document.querySelector('header.topbar');
    if (progressBar) {
      var progRaf = null;
      function updateReadProgress() {
        if (topbarEl) {
          rootEl.style.setProperty('--topbar-h', Math.ceil(topbarEl.getBoundingClientRect().height) + 'px');
        }
        var maxScroll = document.documentElement.scrollHeight - window.innerHeight;
        var pct = maxScroll > 0 ? Math.min(100, Math.max(0, (window.scrollY / maxScroll) * 100)) : 0;
        progressBar.style.width = pct.toFixed(2) + '%';
      }
      function scheduleProgress() {
        if (progRaf) return;
        progRaf = requestAnimationFrame(function () { progRaf = null; updateReadProgress(); });
      }
      window.addEventListener('scroll', scheduleProgress, { passive: true });
      window.addEventListener('resize', scheduleProgress, { passive: true });
      updateReadProgress();
    }
  }

  /* ---------------- 8. Review Page: Sharded Hydration, Filters, SM-2 Flashcards & Print ---------------- */
  if (pageType === 'review') {
    var courseBtns = Array.from(document.querySelectorAll('[data-course-filter]'));
    var tierBtns = Array.from(document.querySelectorAll('[data-tier-filter]'));
    var examListEl = document.getElementById('review-exam-list');
    var wrongList = document.getElementById('wrong-practice-list');
    var statusOut = document.getElementById('review-count') || document.getElementById('review-filter-status');
    var emptyMsg = document.getElementById('review-empty');

    var urlCourse = '';
    try {
      urlCourse = new URLSearchParams(window.location.search || '').get('course') || '';
    } catch (_) {}
    var activeCourse = urlCourse || 'all';
    var activeTier = 'all';

    if (activeCourse !== 'all') {
      courseBtns.forEach(function (b) {
        var active = b.dataset.courseFilter === activeCourse;
        b.classList.toggle('is-active', active);
        b.setAttribute('aria-pressed', String(active));
      });
    }

    var reviewPrintBtn = document.getElementById('review-print-btn');
    if (reviewPrintBtn) {
      reviewPrintBtn.addEventListener('click', function () {
        window.print();
      });
    }

    function loadShardsForScope(courseFilter) {
      if (courseFilter && courseFilter !== 'all') {
        return loadCourseShard(courseFilter).then(function (shard) {
          return [shard];
        });
      }
      return loadManifest().then(function (manifest) {
        var list = (manifest && Array.isArray(manifest.courses)) ? manifest.courses : [];
        return Promise.all(
          list.map(function (c) {
            return loadCourseShard(c.id).catch(function () { return null; });
          })
        ).then(function (shards) {
          return shards.filter(Boolean);
        });
      });
    }

    function buildExamArticle(item, shard) {
      var art = document.createElement('article');
      art.className = 'exam-item';
      art.dataset.tier = item.tier || 'must';
      art.dataset.courseId = String(item.course_id || (shard && shard.id) || '');
      art.dataset.lectureId = String(item.lecture_id || '');

      var head = document.createElement('div');
      head.className = 'exam-item-head';
      var pill = document.createElement('span');
      pill.className = 'tier-pill';
      pill.dataset.tier = item.tier || 'must';
      pill.textContent = item.tier === 'must' ? '必考' : '易错';
      head.appendChild(pill);

      var titleSpan = document.createElement('span');
      titleSpan.className = 'exam-item-title';
      titleSpan.textContent = item.title || '';
      head.appendChild(titleSpan);
      art.appendChild(head);

      var detail = document.createElement('div');
      detail.className = 'exam-item-detail';
      detail.innerHTML = item.detail_html || '';
      art.appendChild(detail);

      var srcP = document.createElement('p');
      srcP.className = 'home-sub';
      srcP.style.marginTop = '0.4rem';
      var link = document.createElement('a');
      link.href = siteRoot + (item.url || '');
      var courseLabel = item.course_name || (shard && shard.name_zh) || '';
      link.textContent = courseLabel + ' · ' + (item.lecture_title || '') + ' →';
      srcP.appendChild(link);
      art.appendChild(srcP);

      return art;
    }

    function renderPracticeQueue(mode) {
      if (!wrongList) return;
      var store = readStore();
      var now = Date.now();
      var targetIds = Object.keys(store.practice).filter(function (qid) {
        var entry = store.practice[qid];
        if (!entry || !entry.status) return false;
        var matchCourse = activeCourse === 'all' || qid.indexOf(activeCourse + '/') === 0;
        if (!matchCourse) return false;
        if (mode === 'due') return isQuestionDue(entry, now);
        return entry.status === 'wrong' || entry.status === 'retry';
      });

      wrongList.replaceChildren();
      if (!targetIds.length) {
        var empty = document.createElement('p');
        empty.className = 'home-sub';
        empty.textContent = mode === 'due'
          ? '当前筛选下暂无今日到期的复习题。'
          : '当前筛选下暂无“做错了”或“待重做”的练习题。';
        wrongList.appendChild(empty);
        if (statusOut) {
          statusOut.textContent = mode === 'due' ? '0 道今日到期复习题' : '0 道错题与待重做题目';
        }
        return;
      }

      var loading = document.createElement('p');
      loading.className = 'home-sub';
      loading.textContent = mode === 'due' ? '加载到期复习题中…' : '加载错题列表中…';
      wrongList.appendChild(loading);

      var neededCourseIds = [];
      targetIds.forEach(function (qid) {
        var cid = qid.split('/')[0];
        if (cid && neededCourseIds.indexOf(cid) === -1) neededCourseIds.push(cid);
      });

      Promise.all(
        neededCourseIds.map(function (cid) {
          return loadCourseShard(cid).catch(function () { return null; });
        })
      ).then(function (shards) {
        wrongList.replaceChildren();
        var map = new Map();
        shards.forEach(function (s) {
          if (!s || !Array.isArray(s.practice)) return;
          s.practice.forEach(function (p) {
            map.set(p.id, Object.assign({ course: s.name_zh || '' }, p));
          });
        });

        var count = 0;
        targetIds.forEach(function (qid) {
          var p = map.get(qid);
          var entry = store.practice[qid] || {};
          var row = document.createElement('article');
          row.className = 'exam-item';

          var head = document.createElement('div');
          head.className = 'exam-item-head';
          var badge = document.createElement('span');
          badge.className = 'tier-pill';
          badge.dataset.tier = entry.status === 'mastered' ? 'must' : 'warn';
          badge.textContent = entry.status === 'wrong' ? '做错了' : (entry.status === 'retry' ? '待重做' : '到期复习');
          head.appendChild(badge);

          var title = document.createElement('h3');
          title.textContent = p ? (p.course + ' · ' + p.lecture) : qid;
          head.appendChild(title);
          row.appendChild(head);

          if (p) {
            var promptEl = document.createElement('p');
            promptEl.className = 'exam-detail';
            promptEl.textContent = p.prompt;
            row.appendChild(promptEl);

            var srcP = document.createElement('p');
            srcP.className = 'exam-source';
            var link = document.createElement('a');
            link.href = siteRoot + p.url;
            link.textContent = '回到原讲义练习 →';
            srcP.appendChild(link);
            row.appendChild(srcP);
          }

          wrongList.appendChild(row);
          count++;
        });

        if (statusOut) {
          statusOut.textContent = mode === 'due'
            ? ('显示 ' + count + ' 道今日到期复习题')
            : ('显示 ' + count + ' 道错题与待重做题目');
        }
      }).catch(function () {
        wrongList.replaceChildren();
        var err = document.createElement('p');
        err.className = 'home-sub';
        err.textContent = '无法加载课程题库分片。';
        wrongList.appendChild(err);
      });
    }

    var renderToken = 0;
    function applyReviewFilters() {
      updateDueBadges();
      if (activeTier === 'wrong' || activeTier === 'due') {
        if (examListEl) examListEl.hidden = true;
        if (emptyMsg) emptyMsg.hidden = true;
        if (wrongList) {
          wrongList.hidden = false;
          renderPracticeQueue(activeTier);
        }
        return;
      }

      if (wrongList) wrongList.hidden = true;
      if (examListEl) {
        examListEl.hidden = false;
        examListEl.replaceChildren();
        var loading = document.createElement('p');
        loading.className = 'home-sub';
        loading.textContent = '正在加载考点清单…';
        examListEl.appendChild(loading);
      }

      var token = ++renderToken;
      loadShardsForScope(activeCourse).then(function (shards) {
        if (token !== renderToken || !examListEl) return;
        examListEl.replaceChildren();
        var frag = document.createDocumentFragment();
        var visibleCount = 0;
        shards.forEach(function (shard) {
          var pts = Array.isArray(shard.exam_points) ? shard.exam_points : [];
          pts.forEach(function (pt) {
            var ptCourseId = String(pt.course_id || shard.id || '');
            if (activeCourse !== 'all' && ptCourseId !== activeCourse) return;
            if (activeTier !== 'all' && pt.tier !== activeTier) return;
            frag.appendChild(buildExamArticle(pt, shard));
            visibleCount++;
          });
        });
        examListEl.appendChild(frag);
        if (emptyMsg) emptyMsg.hidden = visibleCount > 0;
        if (statusOut) {
          var prefix = activeTier === 'all' ? '显示 ' : (activeTier === 'must' ? '仅看必考：' : '仅看易错：');
          statusOut.textContent = prefix + visibleCount + ' 条考点';
        }
      }).catch(function () {
        if (token !== renderToken || !examListEl) return;
        examListEl.replaceChildren();
        if (statusOut) statusOut.textContent = '加载考点分片失败，请刷新重试。';
      });
    }

    courseBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        activeCourse = btn.dataset.courseFilter || 'all';
        courseBtns.forEach(function (b) {
          var active = b === btn;
          b.classList.toggle('is-active', active);
          b.setAttribute('aria-pressed', String(active));
        });
        applyReviewFilters();
      });
    });

    tierBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        activeTier = btn.dataset.tierFilter || 'all';
        tierBtns.forEach(function (b) {
          var active = b === btn;
          b.classList.toggle('is-active', active);
          b.setAttribute('aria-pressed', String(active));
        });
        applyReviewFilters();
      });
    });

    applyReviewFilters();

    var fcLaunch = document.getElementById('flashcard-launch');
    var fcModal = document.getElementById('flashcard-modal');
    if (fcLaunch && fcModal) {
      var deck = [];
      var fcIdx = 0;
      var fcSource = document.getElementById('fc-source');
      var fcCount = document.getElementById('fc-count');
      var fcPrompt = document.getElementById('fc-prompt');
      var fcHint = document.getElementById('fc-hint');
      var fcAns = document.getElementById('fc-answer');

      function renderCard() {
        var item = deck[fcIdx];
        if (!item) {
          if (fcSource) fcSource.textContent = '';
          if (fcCount) fcCount.textContent = '0 / 0';
          if (fcPrompt) fcPrompt.textContent = '题库暂无可抽查练习题。';
          if (fcHint) fcHint.hidden = true;
          if (fcAns) fcAns.hidden = true;
          return;
        }
        if (fcSource) fcSource.textContent = (item.course || '') + ' · ' + (item.lecture || '');
        if (fcCount) fcCount.textContent = (fcIdx + 1) + ' / ' + deck.length;
        if (fcPrompt) fcPrompt.textContent = item.prompt || '';
        if (fcHint) {
          fcHint.textContent = item.hint ? '提示：' + item.hint : '本题无额外提示。';
          fcHint.hidden = true;
        }
        if (fcAns) {
          fcAns.textContent = item.answer ? '解析：' + item.answer : '';
          fcAns.hidden = true;
        }
      }

      fcModal.addEventListener('click', function (ev) {
        var btn = ev.target.closest('[data-fc]');
        if (!btn) return;
        var act = btn.dataset.fc;
        if (act === 'hint') {
          if (fcHint) fcHint.hidden = false;
        } else if (act === 'answer') {
          if (fcAns) fcAns.hidden = false;
        } else if (act === 'mastered') {
          if (deck[fcIdx]) setQuestionState(deck[fcIdx].id, 'mastered');
          if (deck.length) { fcIdx = (fcIdx + 1) % deck.length; renderCard(); }
        } else if (act === 'retry') {
          if (deck[fcIdx]) setQuestionState(deck[fcIdx].id, 'retry');
          if (deck.length) { fcIdx = (fcIdx + 1) % deck.length; renderCard(); }
        } else if (act === 'next') {
          if (deck.length) { fcIdx = (fcIdx + 1) % deck.length; renderCard(); }
        } else if (act === 'close') {
          fcModal.close();
        }
      });

      fcLaunch.addEventListener('click', function () {
        if (typeof fcModal.showModal === 'function') fcModal.showModal();
        if (fcPrompt) fcPrompt.textContent = '加载题库中…';
        loadShardsForScope(activeCourse).then(function (shards) {
          var store = readStore();
          var now = Date.now();
          var all = [];
          shards.forEach(function (s) {
            if (s && Array.isArray(s.practice)) {
              s.practice.forEach(function (p) {
                all.push(Object.assign({ course: s.name_zh || '' }, p));
              });
            }
          });

          var dueItems = [];
          var unseenItems = [];
          var futureItems = [];
          all.forEach(function (p) {
            var entry = store.practice[p.id];
            if (!entry || !entry.status) {
              unseenItems.push(p);
            } else if (isQuestionDue(entry, now)) {
              dueItems.push({ item: p, entry: entry });
            } else {
              futureItems.push({ item: p, entry: entry });
            }
          });

          dueItems.sort(function (a, b) {
            var aScore = a.entry.status === 'wrong' ? 0 : (a.entry.status === 'retry' ? 1 : 2);
            var bScore = b.entry.status === 'wrong' ? 0 : (b.entry.status === 'retry' ? 1 : 2);
            if (aScore !== bScore) return aScore - bScore;
            return (Number(a.entry.nextReviewAt) || 0) - (Number(b.entry.nextReviewAt) || 0);
          });
          futureItems.sort(function (a, b) {
            return (Number(a.entry.nextReviewAt) || 0) - (Number(b.entry.nextReviewAt) || 0);
          });

          deck = dueItems.map(function (x) { return x.item; })
            .concat(unseenItems)
            .concat(futureItems.map(function (x) { return x.item; }));
          fcIdx = 0;
          renderCard();
        }).catch(function () {
          if (fcPrompt) fcPrompt.textContent = '加载题库失败，请稍后重试。';
        });
      });
    }
  }

  /* ---------------- 9. Global Command Palette (#cmd-modal) Progressive Sharded Search ---------------- */
  var cmdTrigger = document.getElementById('cmd-trigger');
  var cmdModal = document.getElementById('cmd-modal');
  var cmdInput = document.getElementById('cmd-input');
  var cmdResults = document.getElementById('cmd-results');
  var cmdStatus = document.getElementById('cmd-status');
  var cmdSelected = -1;
  var cmdItems = [];
  var shardSearchPromise = null;
  var shardSearchLoaded = false;

  function mergeCmdItems(extraItems) {
    var byKey = new Map();
    cmdItems.concat(extraItems || []).forEach(function (item) {
      if (!item || !item.url) return;
      var k = (item.type || '') + '|' + item.url + '|' + (item.title || '');
      var prev = byKey.get(k);
      if (!prev) {
        byKey.set(k, Object.assign({}, item));
      } else if (item.keywords) {
        prev.keywords = ((prev.keywords || '') + ' ' + item.keywords).trim();
      }
    });
    cmdItems = Array.from(byKey.values());
  }

  function ensureAllShardsForSearch() {
    if (shardSearchLoaded) return Promise.resolve();
    if (shardSearchPromise) return shardSearchPromise;
    shardSearchPromise = loadManifest().then(function (manifest) {
      var list = (manifest && Array.isArray(manifest.courses)) ? manifest.courses : [];
      return Promise.all(
        list.map(function (c) {
          return loadCourseShard(c.id).catch(function () { return null; });
        })
      );
    }).then(function (shards) {
      var extra = [];
      (shards || []).forEach(function (s) {
        if (!s) return;
        if (Array.isArray(s.search_items)) {
          extra = extra.concat(s.search_items);
        }
        if (Array.isArray(s.exam_points)) {
          s.exam_points.forEach(function (pt) {
            extra.push({
              type: 'exam',
              title: pt.title || '',
              subtitle: (pt.tier === 'must' ? '必考' : '易错') + ' · ' + (s.name_zh || '') + ' · ' + (pt.lecture_title || ''),
              url: pt.url || ''
            });
          });
        }
      });
      mergeCmdItems(extra);
      shardSearchLoaded = true;
    }).catch(function () {
      shardSearchPromise = null;
    });
    return shardSearchPromise;
  }

  function renderCmdResults(query) {
    if (!cmdResults) return;
    var trimmed = (query || '').trim();
    var tokens = trimmed.toLowerCase().split(/\s+/).filter(Boolean);
    var matches = cmdItems.filter(function (item) {
      if (!tokens.length) return item.type === 'course' || item.type === 'lecture';
      var hay = ((item.title || '') + ' ' + (item.subtitle || '') + ' ' + (item.keywords || '')).toLowerCase();
      return tokens.every(function (t) { return hay.indexOf(t) !== -1; });
    }).slice(0, 20);

    cmdResults.replaceChildren();
    cmdSelected = matches.length ? 0 : -1;
    if (cmdStatus) {
      cmdStatus.textContent = tokens.length
        ? ('匹配 ' + matches.length + ' 条结果 · ↑↓ 选择，Enter 跳转' + (trimmed.length >= 2 && !shardSearchLoaded ? '（正在展开分片索引…）' : ''))
        : ('课程与讲义速览（' + matches.length + ' 项）· 输入 2 字及以上检索全站标题、考点与术语');
    }
    if (!matches.length) {
      var empty = document.createElement('li');
      empty.className = 'cmd-sub';
      empty.style.padding = '0.6rem';
      empty.textContent = '未找到匹配讲义、考点或术语。';
      cmdResults.appendChild(empty);
      return;
    }
    matches.forEach(function (item, idx) {
      var li = document.createElement('li');
      var a = document.createElement('a');
      a.href = siteRoot + item.url;
      if (idx === 0) a.classList.add('is-selected');
      var left = document.createElement('span');
      left.textContent = item.title;
      var right = document.createElement('span');
      right.className = 'cmd-sub';
      right.textContent = item.subtitle || item.type;
      a.appendChild(left);
      a.appendChild(right);
      a.addEventListener('click', function () {
        if (cmdModal && cmdModal.open) cmdModal.close();
      });
      li.appendChild(a);
      cmdResults.appendChild(li);
    });
  }

  function openCmdPalette() {
    if (!cmdModal || typeof cmdModal.showModal !== 'function') return;
    if (!cmdModal.open) cmdModal.showModal();
    if (cmdInput) {
      cmdInput.value = '';
      cmdInput.focus();
    }
    loadSearchCore().then(function (data) {
      mergeCmdItems(Array.isArray(data.items) ? data.items : []);
      renderCmdResults(cmdInput ? cmdInput.value : '');
    }).catch(function () {
      if (cmdStatus) cmdStatus.textContent = '核心搜索索引加载失败。';
    });
  }

  if (cmdTrigger && cmdModal) {
    cmdTrigger.addEventListener('click', openCmdPalette);
  }

  if (cmdInput && cmdResults) {
    cmdInput.addEventListener('input', function () {
      var val = cmdInput.value;
      renderCmdResults(val);
      if (val.trim().length >= 2 && !shardSearchLoaded) {
        ensureAllShardsForSearch().then(function () {
          if (cmdModal && cmdModal.open) {
            renderCmdResults(cmdInput.value);
          }
        });
      }
    });
    cmdInput.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape' && cmdModal && cmdModal.open) {
        ev.preventDefault();
        cmdModal.close();
        return;
      }
      var links = Array.from(cmdResults.querySelectorAll('a'));
      if (!links.length) return;
      if (ev.key === 'ArrowDown') {
        ev.preventDefault();
        cmdSelected = (cmdSelected + 1) % links.length;
      } else if (ev.key === 'ArrowUp') {
        ev.preventDefault();
        cmdSelected = (cmdSelected - 1 + links.length) % links.length;
      } else if (ev.key === 'Enter' && cmdSelected >= 0 && links[cmdSelected]) {
        ev.preventDefault();
        links[cmdSelected].click();
        return;
      } else {
        return;
      }
      links.forEach(function (a, i) {
        a.classList.toggle('is-selected', i === cmdSelected);
        if (i === cmdSelected) a.scrollIntoView({ block: 'nearest' });
      });
    });
  }

  /* ---------------- 10. Sync Modal Offline Backup & Modal Dismissal ---------------- */
  var syncModal = document.getElementById('sync-modal');
  if (syncModal) {
    document.querySelectorAll('[data-open-sync]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        if (!syncModal.open && typeof syncModal.showModal === 'function') {
          syncModal.showModal();
        }
      });
    });

    var exportBtn = document.getElementById('backup-export-btn');
    var importInput = document.getElementById('backup-import-input');
    var backupStatus = document.getElementById('backup-status');

    function setBackupStatus(msg, tone) {
      if (!backupStatus) return;
      backupStatus.textContent = msg || '';
      backupStatus.classList.remove('is-ok', 'is-warn');
      if (tone) backupStatus.classList.add(tone);
    }

    if (exportBtn) {
      exportBtn.addEventListener('click', function () {
        try {
          var content = exportJson();
          var dateStr = new Date().toISOString().slice(0, 10);
          var blob = new Blob([content], { type: 'application/json;charset=utf-8' });
          var url = URL.createObjectURL(blob);
          var a = document.createElement('a');
          a.href = url;
          a.download = 'lut-study-backup-' + dateStr + '.json';
          document.body.appendChild(a);
          a.click();
          document.body.removeChild(a);
          setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
          setBackupStatus('已导出本地学习进度备份 JSON。', 'is-ok');
        } catch (err) {
          setBackupStatus('导出失败：' + (err && err.message ? err.message : '未知错误'), 'is-warn');
        }
      });
    }

    if (importInput) {
      importInput.addEventListener('change', function () {
        var file = importInput.files && importInput.files[0];
        if (!file) return;
        var handleText = function (raw) {
          try {
            var merged = importJson(String(raw || ''));
            var lecCount = Object.keys(merged.lectures || {}).length;
            var pracCount = Object.keys(merged.practice || {}).length;
            setBackupStatus('已成功合并导入：共 ' + lecCount + ' 讲记录与 ' + pracCount + ' 道练习记录。', 'is-ok');
          } catch (err) {
            setBackupStatus('导入失败：' + (err && err.message ? err.message : 'JSON 格式无效'), 'is-warn');
          } finally {
            importInput.value = '';
          }
        };
        if (typeof file.text === 'function') {
          file.text().then(handleText).catch(function () {
            setBackupStatus('无法读取所选 JSON 文件。', 'is-warn');
            importInput.value = '';
          });
        } else if (typeof FileReader === 'function') {
          var reader = new FileReader();
          reader.onload = function () { handleText(reader.result); };
          reader.onerror = function () {
            setBackupStatus('无法读取所选 JSON 文件。', 'is-warn');
            importInput.value = '';
          };
          reader.readAsText(file, 'UTF-8');
        }
      });
    }
  }

  document.querySelectorAll('dialog.modal').forEach(function (dlg) {
    dlg.querySelectorAll('[data-cmd-close], [data-close-modal], .modal-close').forEach(function (btn) {
      btn.addEventListener('click', function () { dlg.close(); });
    });
    dlg.addEventListener('click', function (ev) {
      if (ev.target === dlg) dlg.close();
    });
  });

  /* ---------------- 11. Global Keyboard Shortcuts ---------------- */
  document.addEventListener('keydown', function (ev) {
    var active = document.activeElement;
    var inInput = active && (active.tagName === 'INPUT' || active.tagName === 'TEXTAREA' || active.tagName === 'SELECT' || active.isContentEditable);

    if ((ev.ctrlKey || ev.metaKey) && ev.key.toLowerCase() === 'k') {
      ev.preventDefault();
      openCmdPalette();
      return;
    }
    if (inInput) return;

    if (ev.key === '/' && !ev.ctrlKey && !ev.metaKey && !ev.altKey) {
      ev.preventDefault();
      openCmdPalette();
    } else if (ev.key.toLowerCase() === 'f' && !ev.ctrlKey && !ev.metaKey && !ev.altKey && focusBtn) {
      ev.preventDefault();
      setFocus(!rootEl.classList.contains('focus-reading'));
    } else if ((ev.key === '[' || ev.key === ']') && !ev.ctrlKey && !ev.metaKey && !ev.altKey && !document.querySelector('dialog[open]')) {
      var pager = document.querySelector('.lecture-pager');
      if (pager) {
        var targetUrl = ev.key === '[' ? pager.dataset.prevUrl : pager.dataset.nextUrl;
        if (targetUrl) {
          ev.preventDefault();
          window.location.href = targetUrl;
        }
      }
    } else if (ev.key === 'Escape' && rootEl.classList.contains('focus-reading') && !document.querySelector('dialog[open]')) {
      setFocus(false);
    }
  });
})();
