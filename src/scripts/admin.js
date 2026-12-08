(function () {
  'use strict';

  var TOKEN_SESSION_KEY = 'lut-v2-admin-token';

  var authForm = document.getElementById('admin-auth-form');
  var tokenInput = document.getElementById('admin-token-input');
  var loginBtn = document.getElementById('admin-login-btn');
  var logoutBtn = document.getElementById('admin-logout-btn');
  var authStatus = document.getElementById('admin-auth-status');
  var dashboard = document.getElementById('admin-dashboard');
  var quotaBar = document.getElementById('admin-quota-bar');
  var passcodeToggle = document.getElementById('admin-passcode-toggle');
  var passcodeStatus = document.getElementById('admin-passcode-status');
  var feedTabsEl = document.getElementById('admin-feed-tabs');
  var feedListEl = document.getElementById('admin-feed-list');

  if (!authForm || !dashboard) {
    return;
  }

  var comm = window.LUTCommunity;
  var state = {
    online: false,
    apiBase: '',
    activeTab: 'unreviewed',
    passcodeEnabled: false,
    bannedSet: {}
  };

  var TAB_LABELS = {
    unreviewed: '待审核',
    courses: '同学建课',
    uploads: '投稿与附件',
    comments: '讨论区评论',
    reports: '举报队列'
  };

  var TYPE_LABELS = {
    course: '课程',
    chapter: '章节',
    upload: '投稿',
    comment: '评论',
    report: '举报'
  };

  function readToken() {
    try {
      return (sessionStorage.getItem(TOKEN_SESSION_KEY) || '').trim();
    } catch (_) {
      return '';
    }
  }

  function saveToken(token) {
    try {
      if (token) sessionStorage.setItem(TOKEN_SESSION_KEY, token);
      else sessionStorage.removeItem(TOKEN_SESSION_KEY);
    } catch (_) {}
  }

  function setAuthStatus(msg, tone) {
    if (!authStatus) return;
    authStatus.textContent = msg || '';
    authStatus.classList.remove('is-ok', 'is-warn');
    if (tone === 'ok') authStatus.classList.add('is-ok');
    else if (tone === 'warn') authStatus.classList.add('is-warn');
  }

  function apiFetch(path, options) {
    var token = readToken();
    if (!token) return Promise.reject(new Error('请先输入管理员令牌。'));
    var url = comm ? comm.joinApiUrl(state.apiBase, path) : path;
    var opts = Object.assign({}, options || {});
    opts.headers = Object.assign({}, opts.headers || {}, {
      Authorization: 'Bearer ' + token
    });
    if (opts.body && typeof opts.body === 'object' && !(opts.body instanceof FormData)) {
      opts.headers['Content-Type'] = 'application/json';
      opts.body = JSON.stringify(opts.body);
    }
    return fetch(url, opts).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (data) {
        if (r.status === 401) {
          saveToken('');
          dashboard.hidden = true;
          if (logoutBtn) logoutBtn.hidden = true;
          throw new Error('管理员令牌无效或已过期，请重新登录。');
        }
        if (!r.ok || !data.ok) {
          throw new Error(data.error || ('请求失败 (HTTP ' + r.status + ')'));
        }
        return data;
      });
    });
  }

  function formatGiB(bytes) {
    var n = Number(bytes) || 0;
    return (n / 1073741824).toFixed(2) + ' GB';
  }

  function formatMiB(bytes) {
    var n = Number(bytes) || 0;
    return (n / 1048576).toFixed(1) + ' MB';
  }

  function buildMeterRow(labelText, usedBytes, maxBytes, formattedText) {
    var wrap = document.createElement('div');
    var head = document.createElement('div');
    head.className = 'submit-field-head';
    var lbl = document.createElement('strong');
    lbl.textContent = labelText;
    var val = document.createElement('span');
    val.className = 'char-count';
    val.textContent = formattedText;
    head.appendChild(lbl);
    head.appendChild(val);
    wrap.appendChild(head);

    var pct = maxBytes > 0 ? Math.min(100, Math.max(0, (usedBytes / maxBytes) * 100)) : 0;
    var track = document.createElement('div');
    track.className = 'quota-meter-track';
    var fill = document.createElement('div');
    fill.className = 'quota-meter-fill';
    if (pct >= 95) fill.classList.add('is-bad');
    else if (pct >= 75) fill.classList.add('is-warn');
    fill.style.width = pct.toFixed(1) + '%';
    track.appendChild(fill);
    wrap.appendChild(track);
    return wrap;
  }

  function renderQuota(quota) {
    if (!quotaBar || !quota) return;
    quotaBar.replaceChildren();

    var usedBytes = Number(quota.usedBytes || 0);
    var maxBytes = Number(quota.maxBytes || 9126805504);
    var dailyUsed = Number(quota.dailyUsedBytes || 0);
    var maxDaily = Number(quota.maxDailyBytes || 524288000);
    var uploadsBytes = Number(quota.uploadsBytes || 0);

    quotaBar.appendChild(
      buildMeterRow(
        'R2 总存储配额（基线课件 + 社区上传 ' + formatMiB(uploadsBytes) + '）',
        usedBytes,
        maxBytes,
        formatGiB(usedBytes) + ' / ' + formatGiB(maxBytes)
      )
    );
    quotaBar.appendChild(
      buildMeterRow(
        '今日 UTC 上传配额',
        dailyUsed,
        maxDaily,
        formatMiB(dailyUsed) + ' / ' + formatMiB(maxDaily)
      )
    );

    if (quota.uploadsPaused) {
      var warn = document.createElement('p');
      warn.className = 'field-error';
      warn.textContent = '已触发存储/每日配额熔断，当前站内上传已自动暂停。';
      quotaBar.appendChild(warn);
    }
  }

  function renderPasscodeState(enabled) {
    state.passcodeEnabled = Boolean(enabled);
    if (passcodeToggle) {
      passcodeToggle.textContent = state.passcodeEnabled ? '关闭班级投稿口令' : '开启班级投稿口令';
    }
    if (passcodeStatus) {
      passcodeStatus.textContent = state.passcodeEnabled
        ? '当前状态：已开启班级口令保护（投稿、建课与评论需输入口令）'
        : '当前状态：未开启口令（公开可投稿与评论）';
    }
  }

  function updateTabCounts(counts) {
    if (!feedTabsEl || !counts) return;
    feedTabsEl.querySelectorAll('[data-feed-tab]').forEach(function (btn) {
      var key = btn.dataset.feedTab;
      var base = TAB_LABELS[key] || key;
      var cnt = counts[key];
      btn.textContent = typeof cnt === 'number' ? (base + ' (' + cnt + ')') : base;
      var active = key === state.activeTab;
      btn.classList.toggle('is-active', active);
      btn.setAttribute('aria-pressed', String(active));
    });
  }

  function itemSummaryTitle(item) {
    var t = item.item_type;
    if (t === 'course') return (item.code || '') + ' · ' + (item.name_zh || item.id || '');
    if (t === 'upload') return '[' + (item.course_id || '') + ' / ' + (item.chapter || '') + '] ' + (item.title || item.id || '');
    if (t === 'comment') return '目标 ' + (item.target_key || '') + ' · ' + (item.author || '匿名同学');
    if (t === 'report') return '举报 ' + (item.item_type_target || item.reason || '') + ' → ' + (item.item_id || '');
    return item.id || '';
  }

  function renderFeed(data) {
    if (!feedListEl) return;
    feedListEl.replaceChildren();

    var bannedIps = Array.isArray(data.bannedIps) ? data.bannedIps : [];
    state.bannedSet = {};
    bannedIps.forEach(function (b) {
      if (b && b.ip_hash) state.bannedSet[b.ip_hash] = b;
    });

    if (bannedIps.length > 0) {
      var banBox = document.createElement('div');
      banBox.className = 'admin-quota-card';
      var banTitle = document.createElement('strong');
      banTitle.textContent = '已封禁 IP 哈希 (' + bannedIps.length + ')';
      banBox.appendChild(banTitle);

      var banList = document.createElement('div');
      banList.className = 'admin-feed-actions';
      bannedIps.forEach(function (b) {
        var chip = document.createElement('button');
        chip.type = 'button';
        chip.className = 'btn btn-sm';
        chip.textContent = '解封 ' + String(b.ip_hash).slice(0, 10) + '…';
        chip.addEventListener('click', function () {
          chip.disabled = true;
          apiFetch('/api/admin/ban', {
            method: 'DELETE',
            body: { ip_hash: b.ip_hash }
          }).then(function () {
            setAuthStatus('已解封 IP。', 'ok');
            return loadFeed(state.activeTab);
          }).catch(function (err) {
            setAuthStatus((err && err.message) || '解封失败。', 'warn');
            chip.disabled = false;
          });
        });
        banList.appendChild(chip);
      });
      banBox.appendChild(banList);
      feedListEl.appendChild(banBox);
    }

    var items = Array.isArray(data.items) ? data.items : [];
    if (items.length === 0) {
      var empty = document.createElement('p');
      empty.className = 'home-sub';
      empty.textContent = '当前分类队列为空。';
      feedListEl.appendChild(empty);
      return;
    }

    items.forEach(function (item) {
      var row = document.createElement('article');
      row.className = 'admin-feed-item';
      row.dataset.itemType = item.item_type || '';
      row.dataset.itemId = item.id || '';

      var head = document.createElement('div');
      head.className = 'admin-feed-head';

      var typePill = document.createElement('span');
      typePill.className = 'file-type-pill';
      typePill.textContent = TYPE_LABELS[item.item_type] || item.item_type || 'ITEM';
      head.appendChild(typePill);

      var titleStrong = document.createElement('strong');
      if (item.item_type === 'report') {
        titleStrong.textContent = '举报原因：' + (item.reason || '') + ' · 对象：' + (item.item_id || '');
      } else {
        titleStrong.textContent = itemSummaryTitle(item);
      }
      head.appendChild(titleStrong);

      var revBadge = document.createElement('span');
      revBadge.className = Number(item.reviewed || 0) === 1 ? 'v2-badge' : 'pill pill-muted';
      revBadge.textContent = Number(item.reviewed || 0) === 1 ? '已审核' : '未审核';
      head.appendChild(revBadge);

      if (item.created_at) {
        var ts = document.createElement('span');
        ts.className = 'file-chip-size';
        ts.textContent = comm ? comm.formatDateTime(item.created_at) : item.created_at;
        head.appendChild(ts);
      }
      row.appendChild(head);

      var detailParts = [];
      if (item.author) detailParts.push('作者：' + item.author);
      if (item.tldr) detailParts.push('摘要：' + item.tldr);
      if (item.summary) detailParts.push('简介：' + item.summary);
      if (item.body) detailParts.push(item.body);
      if (item.body_md) detailParts.push(item.body_md.slice(0, 200));
      if (item.detail) detailParts.push('说明：' + item.detail);
      if (item.ip_hash) detailParts.push('IP#' + String(item.ip_hash).slice(0, 10));

      if (detailParts.length > 0) {
        var desc = document.createElement('p');
        desc.className = 'course-row-meta';
        desc.textContent = detailParts.join(' · ');
        row.appendChild(desc);
      }

      if (Array.isArray(item.files) && item.files.length > 0 && comm) {
        row.appendChild(comm.renderAttachmentList(item.files, state.apiBase));
      }

      var actions = document.createElement('div');
      actions.className = 'admin-feed-actions';
      actions.style.marginTop = '0.45rem';

      if (Number(item.reviewed || 0) !== 1) {
        var revBtn = document.createElement('button');
        revBtn.type = 'button';
        revBtn.className = 'btn btn-sm';
        revBtn.textContent = '标记已审核';
        revBtn.addEventListener('click', function () {
          revBtn.disabled = true;
          apiFetch('/api/admin/review', {
            method: 'POST',
            body: { item_type: item.item_type, id: item.id, reviewed: true }
          }).then(function () {
            setAuthStatus('已标记为已审核。', 'ok');
            return loadFeed(state.activeTab);
          }).catch(function (err) {
            setAuthStatus((err && err.message) || '操作失败。', 'warn');
            revBtn.disabled = false;
          });
        });
        actions.appendChild(revBtn);
      }

      var delBtn = document.createElement('button');
      delBtn.type = 'button';
      delBtn.className = 'btn btn-sm';
      delBtn.textContent = '彻底删除';
      delBtn.addEventListener('click', function () {
        delBtn.disabled = true;
        apiFetch('/api/admin/item?item_type=' + encodeURIComponent(item.item_type) + '&id=' + encodeURIComponent(item.id), {
          method: 'DELETE',
          body: { item_type: item.item_type, id: item.id }
        }).then(function () {
          setAuthStatus('已彻底删除该条记录。', 'ok');
          return loadFeed(state.activeTab);
        }).catch(function (err) {
          setAuthStatus((err && err.message) || '删除失败。', 'warn');
          delBtn.disabled = false;
        });
      });
      actions.appendChild(delBtn);

      if (item.ip_hash) {
        var isBanned = Boolean(state.bannedSet[item.ip_hash]);
        var banBtn = document.createElement('button');
        banBtn.type = 'button';
        banBtn.className = 'btn btn-sm';
        banBtn.textContent = isBanned ? '解封 IP' : '封禁 IP';
        banBtn.addEventListener('click', function () {
          banBtn.disabled = true;
          apiFetch('/api/admin/ban', {
            method: isBanned ? 'DELETE' : 'POST',
            body: isBanned
              ? { ip_hash: item.ip_hash }
              : { ip_hash: item.ip_hash, reason: 'Admin moderation' }
          }).then(function () {
            setAuthStatus(isBanned ? '已解封该 IP。' : '已封禁该 IP。', 'ok');
            return loadFeed(state.activeTab);
          }).catch(function (err) {
            setAuthStatus((err && err.message) || 'IP 操作失败。', 'warn');
            banBtn.disabled = false;
          });
        });
        actions.appendChild(banBtn);
      }

      row.appendChild(actions);
      feedListEl.appendChild(row);
    });
  }

  function loadFeed(tab) {
    state.activeTab = tab || state.activeTab || 'unreviewed';
    return apiFetch('/api/admin/feed?tab=' + encodeURIComponent(state.activeTab), {
      cache: 'no-store'
    }).then(function (data) {
      dashboard.hidden = false;
      if (logoutBtn) logoutBtn.hidden = false;
      renderQuota(data.quota);
      renderPasscodeState(data.passcodeEnabled);
      updateTabCounts(data.counts);
      renderFeed(data);
      return data;
    });
  }

  if (authForm) {
    authForm.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var token = tokenInput ? tokenInput.value.trim() : '';
      if (!token) {
        setAuthStatus('请输入管理员令牌。', 'warn');
        return;
      }
      if (!state.online) {
        setAuthStatus('当前为离线静态模式，管理控制台需在线连接 Worker API。', 'warn');
        return;
      }
      saveToken(token);
      if (loginBtn) loginBtn.disabled = true;
      setAuthStatus('正在验证管理员权限…', '');
      loadFeed(state.activeTab)
        .then(function () {
          setAuthStatus('管理员验证通过。', 'ok');
        })
        .catch(function (err) {
          setAuthStatus((err && err.message) || '验证失败。', 'warn');
        })
        .finally(function () {
          if (loginBtn) loginBtn.disabled = false;
        });
    });
  }

  if (logoutBtn) {
    logoutBtn.addEventListener('click', function () {
      saveToken('');
      if (tokenInput) tokenInput.value = '';
      dashboard.hidden = true;
      logoutBtn.hidden = true;
      if (feedListEl) feedListEl.replaceChildren();
      setAuthStatus('已退出登录。', '');
    });
  }

  if (passcodeToggle) {
    passcodeToggle.addEventListener('click', function () {
      passcodeToggle.disabled = true;
      apiFetch('/api/admin/settings', {
        method: 'POST',
        body: { passcode_enabled: !state.passcodeEnabled }
      })
        .then(function (data) {
          renderPasscodeState(data.passcodeEnabled);
          setAuthStatus(data.passcodeEnabled ? '已开启班级口令保护。' : '已关闭班级口令保护。', 'ok');
        })
        .catch(function (err) {
          setAuthStatus((err && err.message) || '更新设置失败。', 'warn');
        })
        .finally(function () {
          passcodeToggle.disabled = false;
        });
    });
  }

  if (feedTabsEl) {
    feedTabsEl.addEventListener('click', function (ev) {
      var btn = ev.target.closest('[data-feed-tab]');
      if (!btn) return;
      var tab = btn.dataset.feedTab || 'unreviewed';
      loadFeed(tab).catch(function (err) {
        setAuthStatus((err && err.message) || '加载队列失败。', 'warn');
      });
    });
  }

  if (comm && typeof comm.getHealth === 'function') {
    comm.getHealth().then(function (health) {
      state.online = Boolean(health && health.online);
      state.apiBase = (health && health.apiBase) || '';
      if (!state.online) {
        setAuthStatus('当前为静态离线模式，管理控制台需在 Cloudflare Workers 在线环境下使用。', 'warn');
        return;
      }
      var existing = readToken();
      if (existing) {
        if (tokenInput) tokenInput.value = existing;
        loadFeed(state.activeTab).then(function () {
          setAuthStatus('已自动恢复管理会话。', 'ok');
        }).catch(function () {
          setAuthStatus('已保存的令牌已失效，请重新登录。', 'warn');
        });
      }
    });
  }
})();
