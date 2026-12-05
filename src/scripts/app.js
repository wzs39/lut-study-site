(function () {
  'use strict';

  var THEME_KEY = 'lut-v2-theme';
  var STORE_KEY = 'lut-v2-learning';
  var rootEl = document.documentElement;
  var body = document.body;
  var siteRoot = (body && body.dataset.root) || '';
  var pageType = (body && body.dataset.page) || '';

  /* ---------------- 1. Persistence Store ---------------- */
  function readStore() {
    try {
      var raw = localStorage.getItem(STORE_KEY);
      if (!raw) return { lectures: {}, practice: {}, lastLecture: null };
      var parsed = JSON.parse(raw);
      return {
        lectures: parsed && typeof parsed.lectures === 'object' && parsed.lectures ? parsed.lectures : {},
        practice: parsed && typeof parsed.practice === 'object' && parsed.practice ? parsed.practice : {},
        lastLecture: parsed && parsed.lastLecture && parsed.lastLecture.id ? parsed.lastLecture : null
      };
    } catch (_) {
      return { lectures: {}, practice: {}, lastLecture: null };
    }
  }

  function writeStore(data) {
    try {
      localStorage.setItem(STORE_KEY, JSON.stringify(data));
    } catch (_) {
      /* Storage unavailable in restricted privacy contexts. */
    }
  }

  function setLectureState(id, patch) {
    var state = readStore();
    var prev = state.lectures[id] || { status: 'unstarted' };
    state.lectures[id] = Object.assign({}, prev, patch, { updatedAt: Date.now() });
    writeStore(state);
    return state;
  }

  function setQuestionState(qid, status) {
    var state = readStore();
    state.practice[qid] = { status: status, updatedAt: Date.now() };
    writeStore(state);
    return state;
  }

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
      focusBtn.textContent = on ? '退出' : '专注';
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

  /* ---------------- 4. Lazy Search & Practice Data Loaders ---------------- */
  var searchCache = null;
  function loadSearchData() {
    if (searchCache) return searchCache;
    searchCache = fetch(siteRoot + 'assets/search-data.json')
      .then(function (r) {
        if (!r.ok) throw new Error('Failed to load search index');
        return r.json();
      })
      .catch(function (err) {
        searchCache = null;
        throw err;
      });
    return searchCache;
  }

  var practiceCache = null;
  function loadPracticeData() {
    if (practiceCache) return practiceCache;
    practiceCache = fetch(siteRoot + 'assets/practice-data.json')
      .then(function (r) {
        if (!r.ok) throw new Error('No separate practice index');
        return r.json();
      })
      .then(function (data) {
        if (data && Array.isArray(data.practice)) return data;
        throw new Error('Invalid practice index');
      })
      .catch(function () {
        return loadSearchData();
      })
      .catch(function (err) {
        practiceCache = null;
        throw err;
      });
    return practiceCache;
  }

  /* ---------------- 5. Course Progress Hydration & Homepage Filters ---------------- */
  function hydrateCourseProgress() {
    var pState = readStore();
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

    var filterBtns = Array.from(document.querySelectorAll('.filter-btn[data-cat]'));
    var courseRows = Array.from(document.querySelectorAll('.course-row'));
    filterBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var cat = btn.dataset.cat;
        filterBtns.forEach(function (b) {
          var active = b === btn;
          b.classList.toggle('is-active', active);
          b.setAttribute('aria-pressed', String(active));
        });
        courseRows.forEach(function (row) {
          var show = false;
          if (cat === 'all') show = true;
          else if (cat === 'v2') show = row.dataset.hasV2 === 'true';
          else show = row.dataset.cat === cat;
          row.hidden = !show;
        });
      });
    });
  }

  /* ---------------- 6. Course Page: Reflect Stored Status ---------------- */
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
  }

  /* ---------------- 7. Lecture Page: Status, Practice & TOC Spy ---------------- */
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

    // Lightweight TOC highlight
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

    // Reading progress bar (#read-progress)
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

  /* ---------------- 8. Review Page: Combined Course x Tier Filters & Flashcards ---------------- */
  if (pageType === 'review') {
    var courseBtns = Array.from(document.querySelectorAll('[data-course-filter]'));
    var tierBtns = Array.from(document.querySelectorAll('[data-tier-filter]'));
    var examItems = Array.from(document.querySelectorAll('.review-list .exam-item'));
    var wrongList = document.getElementById('wrong-practice-list');
    var statusOut = document.getElementById('review-count') || document.getElementById('review-filter-status');
    var activeCourse = 'all';
    var activeTier = 'all';

    function renderWrongList() {
      if (!wrongList) return;
      var store = readStore();
      var flagged = Object.keys(store.practice).filter(function (qid) {
        var st = store.practice[qid] && store.practice[qid].status;
        if (st !== 'wrong' && st !== 'retry') return false;
        return activeCourse === 'all' || qid.indexOf(activeCourse + '/') === 0;
      });
      wrongList.replaceChildren();
      if (!flagged.length) {
        var empty = document.createElement('p');
        empty.className = 'home-sub';
        empty.textContent = '当前筛选下暂无“做错了”或“待重做”的练习题。';
        wrongList.appendChild(empty);
        if (statusOut) statusOut.textContent = '0 道错题与待重做题目';
        return;
      }
      var loading = document.createElement('p');
      loading.className = 'home-sub';
      loading.textContent = '加载错题列表中…';
      wrongList.appendChild(loading);

      loadPracticeData().then(function (data) {
        wrongList.replaceChildren();
        var map = new Map((data.practice || []).map(function (p) { return [p.id, p]; }));
        var count = 0;
        flagged.forEach(function (qid) {
          var p = map.get(qid);
          var row = document.createElement('article');
          row.className = 'exam-item';
          var head = document.createElement('div');
          head.className = 'exam-item-head';
          var badge = document.createElement('span');
          badge.className = 'tier-pill';
          badge.dataset.tier = 'warn';
          badge.textContent = store.practice[qid].status === 'wrong' ? '做错了' : '待重做';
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
        if (statusOut) statusOut.textContent = '显示 ' + count + ' 道错题与待重做题目';
      }).catch(function () {
        wrongList.textContent = '无法加载题库索引。';
      });
    }

    function applyReviewFilters() {
      var emptyMsg = document.getElementById('review-empty');
      if (activeTier === 'wrong') {
        examItems.forEach(function (it) { it.hidden = true; });
        if (emptyMsg) emptyMsg.hidden = true;
        if (wrongList) {
          wrongList.hidden = false;
          renderWrongList();
        }
        return;
      }
      if (wrongList) wrongList.hidden = true;
      var visibleCount = 0;
      examItems.forEach(function (it) {
        var matchCourse = activeCourse === 'all' || it.dataset.courseId === activeCourse;
        var matchTier = activeTier === 'all' || it.dataset.tier === activeTier;
        var match = matchCourse && matchTier;
        it.hidden = !match;
        if (match) visibleCount++;
      });
      if (emptyMsg) emptyMsg.hidden = visibleCount > 0;
      if (statusOut) {
        var prefix = activeTier === 'all' ? '显示 ' : (activeTier === 'must' ? '仅看必考：' : '仅看易错：');
        statusOut.textContent = prefix + visibleCount + ' 条考点';
      }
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

    // Flashcard drill modal (#flashcard-modal)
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
        loadPracticeData().then(function (data) {
          var store = readStore();
          var all = (data.practice || []).slice();
          var priority = all.filter(function (p) {
            var st = store.practice[p.id] && store.practice[p.id].status;
            return st === 'wrong' || st === 'retry';
          });
          var rest = all.filter(function (p) {
            var st = store.practice[p.id] && store.practice[p.id].status;
            return st !== 'wrong' && st !== 'retry';
          });
          deck = priority.concat(rest);
          fcIdx = 0;
          renderCard();
        }).catch(function () {
          if (fcPrompt) fcPrompt.textContent = '加载题库失败，请稍后重试。';
        });
      });
    }
  }

  /* ---------------- 9. Global Command Palette (#cmd-modal) ---------------- */
  var cmdTrigger = document.getElementById('cmd-trigger');
  var cmdModal = document.getElementById('cmd-modal');
  var cmdInput = document.getElementById('cmd-input');
  var cmdResults = document.getElementById('cmd-results');
  var cmdStatus = document.getElementById('cmd-status');
  var cmdSelected = -1;
  var cmdItems = [];

  function renderCmdResults(query) {
    if (!cmdResults) return;
    var tokens = (query || '').trim().toLowerCase().split(/\s+/).filter(Boolean);
    var matches = cmdItems.filter(function (item) {
      if (!tokens.length) return item.type === 'course' || item.type === 'lecture';
      var hay = ((item.title || '') + ' ' + (item.subtitle || '') + ' ' + (item.keywords || '')).toLowerCase();
      return tokens.every(function (t) { return hay.indexOf(t) !== -1; });
    }).slice(0, 20);

    cmdResults.replaceChildren();
    cmdSelected = matches.length ? 0 : -1;
    if (cmdStatus) {
      cmdStatus.textContent = tokens.length
        ? ('匹配 ' + matches.length + ' 条结果 · ↑↓ 选择，Enter 跳转')
        : ('课程与讲义速览（' + matches.length + ' 项）· 输入关键词检索全文标题、考点与术语');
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
    loadSearchData().then(function (data) {
      cmdItems = Array.isArray(data.items) ? data.items : [];
      renderCmdResults(cmdInput ? cmdInput.value : '');
    }).catch(function () {
      if (cmdStatus) cmdStatus.textContent = '搜索索引加载失败。';
    });
  }

  if (cmdTrigger && cmdModal) {
    cmdTrigger.addEventListener('click', openCmdPalette);
  }

  if (cmdInput && cmdResults) {
    cmdInput.addEventListener('input', function () {
      renderCmdResults(cmdInput.value);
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

  // Close buttons & backdrop click for all dialog.modal elements
  document.querySelectorAll('dialog.modal').forEach(function (dlg) {
    dlg.querySelectorAll('[data-cmd-close], [data-close-modal], .modal-close').forEach(function (btn) {
      btn.addEventListener('click', function () { dlg.close(); });
    });
    dlg.addEventListener('click', function (ev) {
      if (ev.target === dlg) dlg.close();
    });
  });

  /* ---------------- 10. Global Keyboard Shortcuts ---------------- */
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
