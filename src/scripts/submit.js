(function () {
  'use strict';

  var URL_LIMIT = 5500;
  var MIN_BODY_LEN = 60;
  var MAX_BODY_LEN = 14000;
  var MAX_TITLE_LEN = 100;
  var MAX_TLDR_LEN = 80;
  var MAX_FILE_BYTES = 26214400;
  var MAX_TOTAL_BYTES = 104857600;
  var MAX_FILES = 10;

  var ALLOWED_EXTS = {
    '.pdf': 'PDF',
    '.pptx': 'PPTX',
    '.ppt': 'PPT',
    '.docx': 'DOCX',
    '.doc': 'DOC',
    '.xlsx': 'XLSX',
    '.xls': 'XLS',
    '.csv': 'CSV',
    '.md': 'MD',
    '.txt': 'TXT',
    '.py': 'CODE',
    '.ipynb': 'CODE',
    '.json': 'CODE',
    '.yaml': 'CODE',
    '.yml': 'CODE',
    '.sql': 'CODE',
    '.tex': 'CODE',
    '.png': 'IMG',
    '.jpg': 'IMG',
    '.jpeg': 'IMG',
    '.webp': 'IMG',
    '.gif': 'IMG',
    '.mp3': 'AUDIO',
    '.m4a': 'AUDIO',
    '.wav': 'AUDIO',
    '.mp4': 'VIDEO',
    '.zip': 'ZIP'
  };

  var BLOCKED_EXTS = {
    '.html': true, '.htm': true, '.xhtml': true, '.svg': true,
    '.js': true, '.mjs': true, '.cjs': true, '.exe': true,
    '.dll': true, '.bat': true, '.cmd': true, '.ps1': true,
    '.sh': true, '.jar': true, '.php': true, '.aspx': true,
    '.jsp': true, '.msi': true, '.scr': true, '.com': true
  };

  var form = document.getElementById('submit-form');
  if (!form) {
    return;
  }

  var courseSelect = document.getElementById('submit-course');
  var modeExisting = document.getElementById('mode-existing');
  var modeNew = document.getElementById('mode-new');
  var existingWrap = document.getElementById('existing-chapter-wrap');
  var newWrap = document.getElementById('new-chapter-wrap');
  var chapterSelect = document.getElementById('submit-chapter-select');
  var newChapterInput = document.getElementById('submit-new-chapter');
  var dupHint = document.getElementById('chapter-dup-hint');
  var titleInput = document.getElementById('submit-title');
  var tldrInput = document.getElementById('submit-tldr');
  var tldrCount = document.getElementById('tldr-count');
  var authorInput = document.getElementById('submit-author');
  var tabWrite = document.getElementById('tab-write');
  var tabPreview = document.getElementById('tab-preview');
  var fillTemplateBtn = document.getElementById('fill-template-btn');
  var bodyInput = document.getElementById('submit-body');
  var previewBox = document.getElementById('submit-preview');
  var bodyCount = document.getElementById('body-count');
  var dropzone = document.getElementById('submit-files-dropzone');
  var fileInput = document.getElementById('submit-files');
  var fileListEl = document.getElementById('submit-file-list');
  var fileErrorEl = document.getElementById('submit-file-error');
  var filesOnlyToggle = document.getElementById('files-only-toggle');
  var consentCheckbox = document.getElementById('submit-consent');
  var githubBtn = document.getElementById('submit-github-btn');
  var downloadBtn = document.getElementById('submit-download-btn');
  var copyBtn = document.getElementById('submit-copy-btn');
  var statusEl = document.getElementById('submit-status');

  var state = {
    repo: (form.dataset && form.dataset.repo) || 'wzs39/lut-study-site',
    courses: [],
    courseMap: {},
    files: [],
    pendingCourse: '',
    pendingChapter: '',
    lastIssueUrlTooLong: false,
    activeTab: 'write'
  };

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  function safeHref(rawUrl) {
    var trimmed = String(rawUrl || '').trim();
    if (/^https?:\/\//i.test(trimmed)) {
      return escapeHtml(trimmed);
    }
    return '#';
  }

  function formatInline(escapedLine) {
    var codeSpans = [];
    var withPlaceholders = escapedLine.replace(/`([^`]+)`/g, function (_, code) {
      var idx = codeSpans.length;
      codeSpans.push('<code>' + code + '</code>');
      return '\u0000CODE' + idx + '\u0000';
    });

    withPlaceholders = withPlaceholders.replace(/\[([^\]]+)\]\(([^)]+)\)/g, function (_, label, url) {
      return '<a href="' + safeHref(url) + '" target="_blank" rel="noopener">' + label + '</a>';
    });
    withPlaceholders = withPlaceholders.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
    withPlaceholders = withPlaceholders.replace(/\*([^*]+)\*/g, '<em>$1</em>');

    return withPlaceholders.replace(/\u0000CODE(\d+)\u0000/g, function (_, idx) {
      return codeSpans[Number(idx)] || '';
    });
  }

  function renderSafeMarkdown(mdText) {
    var lines = String(mdText || '').replace(/\r\n/g, '\n').split('\n');
    var html = [];
    var inCode = false;
    var codeLines = [];
    var listTag = '';
    var paraLines = [];

    function flushPara() {
      if (paraLines.length > 0) {
        html.push('<p>' + formatInline(escapeHtml(paraLines.join(' '))) + '</p>');
        paraLines = [];
      }
    }

    function closeList() {
      if (listTag) {
        html.push('</' + listTag + '>');
        listTag = '';
      }
    }

    for (var i = 0; i < lines.length; i += 1) {
      var line = lines[i];
      if (/^```/.test(line.trim())) {
        flushPara();
        closeList();
        if (inCode) {
          html.push('<pre><code>' + escapeHtml(codeLines.join('\n')) + '</code></pre>');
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

      var headingMatch = /^(#{2,4})\s+(.+)$/.exec(trimmed);
      if (headingMatch) {
        flushPara();
        closeList();
        var level = headingMatch[1].length;
        html.push('<h' + level + '>' + formatInline(escapeHtml(headingMatch[2])) + '</h' + level + '>');
        continue;
      }

      if (/^>\s?/.test(trimmed)) {
        flushPara();
        closeList();
        html.push('<blockquote><p>' + formatInline(escapeHtml(trimmed.replace(/^>\s?/, ''))) + '</p></blockquote>');
        continue;
      }

      var ulMatch = /^[-*]\s+(.+)$/.exec(trimmed);
      if (ulMatch) {
        flushPara();
        if (listTag !== 'ul') {
          closeList();
          listTag = 'ul';
          html.push('<ul>');
        }
        html.push('<li>' + formatInline(escapeHtml(ulMatch[1])) + '</li>');
        continue;
      }

      var olMatch = /^\d+\.\s+(.+)$/.exec(trimmed);
      if (olMatch) {
        flushPara();
        if (listTag !== 'ol') {
          closeList();
          listTag = 'ol';
          html.push('<ol>');
        }
        html.push('<li>' + formatInline(escapeHtml(olMatch[1])) + '</li>');
        continue;
      }

      closeList();
      paraLines.push(trimmed);
    }

    flushPara();
    closeList();
    if (inCode) {
      html.push('<pre><code>' + escapeHtml(codeLines.join('\n')) + '</code></pre>');
    }

    if (html.length === 0) {
      return '<p class="submit-hint">暂无正文内容，请先填写 Markdown 笔记正文或点击「填入推荐笔记模板」。</p>';
    }
    return html.join('\n');
  }

  function setStatus(message, tone) {
    if (!statusEl) {
      return;
    }
    statusEl.textContent = message || '';
    statusEl.classList.remove('is-ok', 'is-warn');
    if (tone === 'ok') {
      statusEl.classList.add('is-ok');
    } else if (tone === 'warn') {
      statusEl.classList.add('is-warn');
    }
  }

  function copyToClipboard(text) {
    if (navigator.clipboard && typeof navigator.clipboard.writeText === 'function') {
      return navigator.clipboard.writeText(text).then(function () {
        return true;
      }).catch(function () {
        return false;
      });
    }
    try {
      var tmp = document.createElement('textarea');
      tmp.value = text;
      tmp.setAttribute('readonly', '');
      tmp.style.position = 'fixed';
      tmp.style.left = '-9999px';
      document.body.appendChild(tmp);
      tmp.select();
      var ok = document.execCommand('copy');
      document.body.removeChild(tmp);
      return Promise.resolve(Boolean(ok));
    } catch (_) {
      return Promise.resolve(false);
    }
  }

  function getChapterMode() {
    return modeNew && modeNew.checked ? 'new' : 'existing';
  }

  function getSelectedCourse() {
    var cid = courseSelect ? courseSelect.value : '';
    return state.courseMap[cid] || null;
  }

  function getChapterName() {
    if (getChapterMode() === 'new') {
      return newChapterInput ? newChapterInput.value.trim() : '';
    }
    return chapterSelect ? chapterSelect.value.trim() : '';
  }

  function makeSlug(title, courseId) {
    var ascii = String(title || '')
      .toLowerCase()
      .replace(/[^a-z0-9]+/g, '-')
      .replace(/^-+|-+$/g, '')
      .slice(0, 36);
    if (!ascii) {
      ascii = 'note';
    }
    var sum = 0;
    var raw = String(courseId || '') + ':' + String(title || '');
    for (var i = 0; i < raw.length; i += 1) {
      sum = ((sum << 5) - sum + raw.charCodeAt(i)) | 0;
    }
    var hex = Math.abs(sum).toString(16).slice(0, 6);
    return 'contrib-' + ascii + '-' + hex;
  }

  function yamlQuote(val) {
    var text = String(val || '').replace(/\r?\n/g, ' ').trim();
    return '"' + text.replace(/\\/g, '\\\\').replace(/"/g, '\\"') + '"';
  }

  function getFileExt(name) {
    var base = String(name || '').trim();
    var idx = base.lastIndexOf('.');
    if (idx <= 0 || idx === base.length - 1) {
      return '';
    }
    return base.slice(idx).toLowerCase();
  }

  function formatFileSize(bytes) {
    var n = Number(bytes) || 0;
    if (n < 1024) {
      return n + ' B';
    }
    if (n < 1048576) {
      return (n / 1024).toFixed(1).replace(/\.0$/, '') + ' KB';
    }
    return (n / 1048576).toFixed(2).replace(/\.00$/, '') + ' MB';
  }

  function showFileError(msg) {
    if (!fileErrorEl) {
      return;
    }
    if (!msg) {
      fileErrorEl.textContent = '';
      fileErrorEl.hidden = true;
      return;
    }
    fileErrorEl.textContent = msg;
    fileErrorEl.hidden = false;
  }

  function hasAttachmentMode() {
    return state.files.length > 0 || Boolean(filesOnlyToggle && filesOnlyToggle.checked);
  }

  function totalFileBytes() {
    var total = 0;
    for (var i = 0; i < state.files.length; i += 1) {
      total += state.files[i].size;
    }
    return total;
  }

  function importTextFile(item) {
    if (!bodyInput || !item || !item.file) {
      return;
    }
    var applyText = function (rawText) {
      var text = String(rawText || '').replace(/\r\n/g, '\n').trim();
      if (!text) {
        setStatus('文件「' + item.name + '」内容为空。', 'warn');
        return;
      }
      var existing = bodyInput.value.trim();
      bodyInput.value = existing ? existing + '\n\n' + text : text;
      setEditorTab('write');
      refreshAll();
      setStatus('已将「' + item.name + '」导入正文编辑区。', 'ok');
    };

    if (typeof item.file.text === 'function') {
      item.file.text().then(applyText).catch(function () {
        setStatus('无法读取文件「' + item.name + '」，请确认文件为 UTF-8 编码。', 'warn');
      });
      return;
    }
    if (typeof FileReader === 'function') {
      var reader = new FileReader();
      reader.onload = function () {
        applyText(reader.result);
      };
      reader.onerror = function () {
        setStatus('无法读取文件「' + item.name + '」。', 'warn');
      };
      reader.readAsText(item.file, 'UTF-8');
    }
  }

  function renderFileList() {
    if (!fileListEl) {
      return;
    }
    fileListEl.innerHTML = '';
    fileListEl.hidden = state.files.length === 0;

    for (var i = 0; i < state.files.length; i += 1) {
      (function (idx, item) {
        var li = document.createElement('li');
        li.className = 'file-chip';

        var main = document.createElement('div');
        main.className = 'file-chip-main';

        var pill = document.createElement('span');
        pill.className = 'file-type-pill';
        pill.textContent = item.pill;

        var nameSpan = document.createElement('span');
        nameSpan.className = 'file-chip-name';
        nameSpan.textContent = item.name;
        nameSpan.title = item.name;

        var sizeSpan = document.createElement('span');
        sizeSpan.className = 'file-chip-size';
        sizeSpan.textContent = formatFileSize(item.size);

        main.appendChild(pill);
        main.appendChild(nameSpan);
        main.appendChild(sizeSpan);

        var actions = document.createElement('div');
        actions.className = 'file-chip-actions';

        if (item.ext === '.md' || item.ext === '.txt') {
          var importBtn = document.createElement('button');
          importBtn.type = 'button';
          importBtn.className = 'btn btn-sm file-import-btn';
          importBtn.textContent = '导入到正文';
          importBtn.addEventListener('click', function () {
            importTextFile(item);
          });
          actions.appendChild(importBtn);
        }

        var removeBtn = document.createElement('button');
        removeBtn.type = 'button';
        removeBtn.className = 'btn btn-sm file-remove-btn';
        removeBtn.textContent = '移除';
        removeBtn.setAttribute('aria-label', '移除附件 ' + item.name);
        removeBtn.addEventListener('click', function () {
          state.files.splice(idx, 1);
          clearErrorIfWithinLimits();
          renderFileList();
          refreshAll();
        });
        actions.appendChild(removeBtn);

        li.appendChild(main);
        li.appendChild(actions);
        fileListEl.appendChild(li);
      })(i, state.files[i]);
    }
  }

  function clearErrorIfWithinLimits() {
    if (state.files.length <= MAX_FILES && totalFileBytes() <= MAX_TOTAL_BYTES) {
      showFileError('');
    }
  }

  function addFiles(candidateList) {
    var list = candidateList ? Array.prototype.slice.call(candidateList) : [];
    if (list.length === 0) {
      return;
    }
    var errors = [];
    var runningTotal = totalFileBytes();

    for (var i = 0; i < list.length; i += 1) {
      var file = list[i];
      if (!file) {
        continue;
      }
      var name = String(file.name || '').trim() || 'unnamed';
      var ext = getFileExt(name);
      var size = Number(file.size) || 0;

      if (BLOCKED_EXTS[ext]) {
        errors.push('已拦截危险文件「' + name + '」（安全限制禁止 ' + ext + '）');
        continue;
      }
      if (!ext || !ALLOWED_EXTS[ext]) {
        errors.push('不支持的文件格式「' + name + '」（仅支持文档/代码/音视频/图片/ZIP 常见学习格式）');
        continue;
      }
      if (size > MAX_FILE_BYTES) {
        errors.push('「' + name + '」超过单文件 25 MiB 上限（' + formatFileSize(size) + '）');
        continue;
      }

      var isDup = state.files.some(function (existing) {
        return existing.name === name && existing.size === size;
      });
      if (isDup) {
        continue;
      }
      if (state.files.length >= MAX_FILES) {
        errors.push('每次投稿最多选择 ' + MAX_FILES + ' 个文件（「' + name + '」未加入）');
        continue;
      }
      if (runningTotal + size > MAX_TOTAL_BYTES) {
        errors.push('所有文件总体积超过 100 MiB 上限（「' + name + '」未加入）');
        continue;
      }

      runningTotal += size;
      state.files.push({
        file: file,
        name: name,
        ext: ext,
        size: size,
        pill: ALLOWED_EXTS[ext]
      });
    }

    if (errors.length > 0) {
      showFileError(errors.join('；'));
    } else {
      showFileError('');
    }
    renderFileList();
    refreshAll();
  }

  function buildFullMarkdown() {
    var course = getSelectedCourse();
    var cid = course ? course.id : (courseSelect ? courseSelect.value : '');
    var archetype = course && course.archetype ? course.archetype : 'stem';
    var chapterName = getChapterName();
    var title = titleInput ? titleInput.value.trim() : '';
    var tldr = tldrInput ? tldrInput.value.trim() : '';
    var author = authorInput && authorInput.value.trim() ? authorInput.value.trim() : '匿名同学';
    var body = bodyInput ? bodyInput.value.trim() : '';
    var slug = makeSlug(title, cid);
    if (!body && state.files.length > 0) {
      body = '## 资料说明\n\n' + tldr + '\n\n' + state.files.map(function (f) {
        return '- `' + f.name + '` (' + formatFileSize(f.size) + ')';
      }).join('\n');
    }

    var lines = [
      '---',
      'id: ' + yamlQuote(cid + '/' + slug),
      'course_id: ' + yamlQuote(cid),
      'slug: ' + yamlQuote(slug),
      'chapter: ' + yamlQuote(chapterName),
      'order: 99',
      'archetype: ' + yamlQuote(archetype),
      'quality: "contributed"',
      'contributor: ' + yamlQuote(author),
      'title: ' + yamlQuote(title),
      'subtitle: "Contributor Note"',
      'tldr: ' + yamlQuote(tldr),
      'prerequisites:',
      '  - ' + yamlQuote('已完成本课程前置章节基础内容'),
      'outcomes:',
      '  - ' + yamlQuote(tldr),
      'sources:',
      '  - file: "同学投稿"',
      '    pages: "GitHub Issue"',
      '    note: ' + yamlQuote('由 ' + author + ' 投稿整理'),
      '---',
      '',
      body
    ];
    return lines.join('\n') + '\n';
  }

  function buildAttachmentsReminder() {
    if (state.files.length > 0) {
      return (
        '请将以下已选本地文件直接拖入下方输入框（GitHub 会自动生成附件链接）：\n' +
        state.files.map(function (f) {
          return '- ' + f.name + ' (' + formatFileSize(f.size) + ')';
        }).join('\n')
      );
    }
    if (filesOnlyToggle && filesOnlyToggle.checked) {
      return '请将要分享的 PDF / PPT / Word / 代码 / 图片 / 压缩包文件直接拖入此处上传。';
    }
    return '';
  }

  function buildIssueUrl(includeBody) {
    var cid = courseSelect ? courseSelect.value : '';
    var mode = getChapterMode();
    var chapterName = getChapterName();
    var title = titleInput ? titleInput.value.trim() : '';
    var tldr = tldrInput ? tldrInput.value.trim() : '';
    var author = authorInput && authorInput.value.trim() ? authorInput.value.trim() : '匿名同学';
    var body = bodyInput ? bodyInput.value.trim() : '';
    var attachmentsReminder = buildAttachmentsReminder();

    var params = new URLSearchParams();
    params.set('template', 'submit-note.yml');
    params.set('title', '[投稿笔记] ' + cid + ' · ' + chapterName + ' · ' + title);
    params.set('course_id', cid);
    params.set('chapter_mode', mode);
    params.set('chapter_name', chapterName);
    params.set('note_title', title);
    params.set('tldr', tldr);
    params.set('author', author);
    if (attachmentsReminder) {
      params.set('attachments', attachmentsReminder);
    }
    if (includeBody && body) {
      params.set('note_body', body);
    }
    return 'https://github.com/' + state.repo + '/issues/new?' + params.toString();
  }

  function checkDuplicateChapter() {
    if (!dupHint) {
      return;
    }
    if (getChapterMode() !== 'new') {
      dupHint.textContent = '';
      dupHint.hidden = true;
      dupHint.classList.remove('is-warn');
      return;
    }
    var course = getSelectedCourse();
    var candidate = newChapterInput ? newChapterInput.value.trim().toLowerCase().replace(/\s+/g, ' ') : '';
    if (!course || !candidate) {
      dupHint.textContent = '';
      dupHint.hidden = true;
      dupHint.classList.remove('is-warn');
      return;
    }
    var chapters = Array.isArray(course.chapters) ? course.chapters : [];
    var matched = chapters.some(function (ch) {
      return String(ch || '').trim().toLowerCase().replace(/\s+/g, ' ') === candidate;
    });
    if (matched) {
      dupHint.textContent = '提示：该章节名称已存在于课程目录中，建议切换为「提交到已有章节」。';
      dupHint.hidden = false;
      dupHint.classList.add('is-warn');
    } else {
      dupHint.textContent = '';
      dupHint.hidden = true;
      dupHint.classList.remove('is-warn');
    }
  }

  function syncChapterModeUI() {
    var isNew = getChapterMode() === 'new';
    if (existingWrap) {
      existingWrap.hidden = isNew;
    }
    if (newWrap) {
      newWrap.hidden = !isNew;
    }
    if (chapterSelect) {
      chapterSelect.required = !isNew;
    }
    if (newChapterInput) {
      newChapterInput.required = isNew;
    }
    checkDuplicateChapter();
  }

  function populateChapters(preferredChapter) {
    if (!chapterSelect) {
      return;
    }
    var course = getSelectedCourse();
    chapterSelect.innerHTML = '';

    if (!course) {
      var pickOpt = document.createElement('option');
      pickOpt.value = '';
      pickOpt.textContent = '请先选择目标课程…';
      chapterSelect.appendChild(pickOpt);
      return;
    }

    var chapters = Array.isArray(course.chapters) ? course.chapters : [];

    if (chapters.length === 0) {
      var emptyOpt = document.createElement('option');
      emptyOpt.value = '';
      emptyOpt.textContent = '暂无已有章节，请切换到「新开一个章节」';
      chapterSelect.appendChild(emptyOpt);
      return;
    }

    var matched = false;
    for (var i = 0; i < chapters.length; i += 1) {
      var chName = String(chapters[i] || '');
      var opt = document.createElement('option');
      opt.value = chName;
      opt.textContent = chName;
      if (preferredChapter && chName === preferredChapter) {
        opt.selected = true;
        matched = true;
      }
      chapterSelect.appendChild(opt);
    }
    if (!matched && chapterSelect.options.length > 0) {
      chapterSelect.selectedIndex = 0;
    }
  }

  function updateCounters() {
    var tldrLen = tldrInput ? tldrInput.value.trim().length : 0;
    var bodyLen = bodyInput ? bodyInput.value.trim().length : 0;
    if (tldrCount) {
      tldrCount.textContent = tldrLen + ' / ' + MAX_TLDR_LEN;
    }
    if (bodyCount) {
      bodyCount.textContent = bodyLen + (hasAttachmentMode() ? ' 字（附件模式，正文可选）' : ' 字');
    }
  }

  function validateForm() {
    var cid = courseSelect ? courseSelect.value.trim() : '';
    var chapter = getChapterName();
    var title = titleInput ? titleInput.value.trim() : '';
    var tldr = tldrInput ? tldrInput.value.trim() : '';
    var body = bodyInput ? bodyInput.value.trim() : '';
    var consent = Boolean(consentCheckbox && consentCheckbox.checked);
    var attachMode = hasAttachmentMode();

    var missing = [];
    if (!cid) {
      missing.push('课程');
    }
    if (!chapter) {
      missing.push(getChapterMode() === 'new' ? '新章节名称' : '已有章节');
    }
    if (!title || title.length > MAX_TITLE_LEN) {
      missing.push('笔记标题（1–100 字）');
    }
    if (!tldr || tldr.length > MAX_TLDR_LEN) {
      missing.push('一句话总结（1–80 字）');
    }
    if ((!attachMode && body.length < MIN_BODY_LEN) || body.length > MAX_BODY_LEN) {
      missing.push('Markdown 正文（60–14000 字，或上传附件）');
    }
    if (!consent) {
      missing.push('勾选确认协议');
    }

    var valid = missing.length === 0;

    if (downloadBtn) {
      downloadBtn.disabled = !valid;
    }
    if (copyBtn) {
      copyBtn.disabled = !valid;
    }
    if (githubBtn) {
      if (valid) {
        var fullUrl = buildIssueUrl(true);
        state.lastIssueUrlTooLong = fullUrl.length > URL_LIMIT;
        githubBtn.setAttribute('aria-disabled', 'false');
        githubBtn.setAttribute('href', state.lastIssueUrlTooLong ? buildIssueUrl(false) : fullUrl);
      } else {
        state.lastIssueUrlTooLong = false;
        githubBtn.setAttribute('aria-disabled', 'true');
        githubBtn.removeAttribute('href');
      }
    }

    return { valid: valid, missing: missing };
  }

  function refreshAll() {
    updateCounters();
    checkDuplicateChapter();
    if (state.activeTab === 'preview' && previewBox && bodyInput) {
      previewBox.innerHTML = renderSafeMarkdown(bodyInput.value);
    }
    var result = validateForm();
    if (result.valid) {
      if (state.lastIssueUrlTooLong) {
        setStatus('正文较长（预填链接超过 5,500 字符）：点击「在 GitHub 上提交投稿」时将自动复制正文到剪贴板，请直接粘贴进 Issue 正文框。', 'warn');
      } else {
        setStatus('校验通过，可点击「在 GitHub 上提交投稿」或下载 / 复制标准 Markdown。', 'ok');
      }
    } else {
      setStatus('', '');
    }
    return result;
  }

  function setEditorTab(tab) {
    state.activeTab = tab === 'preview' ? 'preview' : 'write';
    var isPreview = state.activeTab === 'preview';
    if (bodyInput) {
      bodyInput.hidden = isPreview;
    }
    if (previewBox) {
      previewBox.hidden = !isPreview;
      if (isPreview && bodyInput) {
        previewBox.innerHTML = renderSafeMarkdown(bodyInput.value);
      }
    }
    if (tabWrite) {
      tabWrite.setAttribute('aria-selected', String(!isPreview));
      tabWrite.classList.toggle('is-active', !isPreview);
    }
    if (tabPreview) {
      tabPreview.setAttribute('aria-selected', String(isPreview));
      tabPreview.classList.toggle('is-active', isPreview);
    }
  }

  function templateForArchetype(archetype) {
    if (archetype === 'language') {
      return [
        '## 1. 核心语言点与结构',
        '',
        '- **规则摘要**：在这里用 1–2 句话写清本条笔记的语法/词汇/发音规律。',
        '- **例句对照**：原句 → 改写或常见搭配（注明时态、格变化或重音位置）。',
        '',
        '## 2. 高频易错与自查清单',
        '',
        '1. 写出一处常见中式迁移错误，并说明正确写法与原因。',
        '2. 附一个可在对话或写作中直接套用的句子模板。'
      ].join('\n');
    }
    if (archetype === 'guide') {
      return [
        '## 1. 核心流程与规则',
        '',
        '- **适用场景**：说明本补充笔记对应的选课、考试、报告或校园事务步骤。',
        '- **关键时间节点与要求**：列出截止口径、提交通道与常见材料清单。',
        '',
        '## 2. 避坑提醒与检查项',
        '',
        '1. 记录自己或同学实际踩过的坑及解决方法。',
        '2. 列出提交/执行前的最终自检要点。'
      ].join('\n');
    }
    return [
      '## 1. 核心概念与推导脉络',
      '',
      '- **定义与适用条件**：用直白语言写清关键定义、定理前提或算法不变式。',
      '- **步骤拆解**：按 1 → 2 → 3 梳理计算、证明或代码实现的关键步骤。',
      '',
      '## 2. 典型易错与验算例题',
      '',
      '> **避坑提醒**：写出一处最容易丢分的符号、边界条件或复杂度误区。',
      '',
      '1. 给出一道典型小题及完整验算过程（确保结果可直接复现）。'
    ].join('\n');
  }

  function applyUrlPrefill() {
    var params = new URLSearchParams(window.location.search || '');
    var qCourse = (params.get('course') || '').trim();
    var qChapter = (params.get('chapter') || '').trim();
    state.pendingCourse = qCourse;
    state.pendingChapter = qChapter;

    if (qCourse && courseSelect) {
      for (var i = 0; i < courseSelect.options.length; i += 1) {
        if (courseSelect.options[i].value === qCourse) {
          courseSelect.selectedIndex = i;
          break;
        }
      }
    }
  }

  function hydrateCatalog(data) {
    if (!data || !Array.isArray(data.courses)) {
      return;
    }
    if (data.repo) {
      state.repo = String(data.repo);
    }
    state.courses = data.courses;
    state.courseMap = {};

    var selectedBefore = courseSelect ? courseSelect.value : '';
    if (courseSelect && courseSelect.options.length === 0) {
      for (var i = 0; i < data.courses.length; i += 1) {
        var c = data.courses[i];
        var opt = document.createElement('option');
        opt.value = c.id;
        opt.textContent = c.id + ' · ' + c.code + ' · ' + c.name_zh;
        courseSelect.appendChild(opt);
      }
    }

    for (var j = 0; j < data.courses.length; j += 1) {
      var item = data.courses[j];
      state.courseMap[String(item.id)] = item;
    }

    if (state.pendingCourse && state.courseMap[state.pendingCourse] && courseSelect) {
      courseSelect.value = state.pendingCourse;
    } else if (selectedBefore && courseSelect) {
      courseSelect.value = selectedBefore;
    }

    populateChapters(state.pendingChapter);
    if (state.pendingChapter && chapterSelect && chapterSelect.value !== state.pendingChapter) {
      if (modeNew && newChapterInput) {
        modeNew.checked = true;
        newChapterInput.value = state.pendingChapter;
      }
    }
    syncChapterModeUI();
    refreshAll();
  }

  /* ---------------- Wire Events ---------------- */
  if (courseSelect) {
    courseSelect.addEventListener('change', function () {
      state.pendingChapter = '';
      populateChapters('');
      refreshAll();
    });
  }
  if (modeExisting) {
    modeExisting.addEventListener('change', function () {
      syncChapterModeUI();
      refreshAll();
    });
  }
  if (modeNew) {
    modeNew.addEventListener('change', function () {
      syncChapterModeUI();
      refreshAll();
    });
  }
  if (chapterSelect) {
    chapterSelect.addEventListener('change', refreshAll);
  }
  if (newChapterInput) {
    newChapterInput.addEventListener('input', refreshAll);
  }
  if (titleInput) {
    titleInput.addEventListener('input', refreshAll);
  }
  if (tldrInput) {
    tldrInput.addEventListener('input', refreshAll);
  }
  if (authorInput) {
    authorInput.addEventListener('input', refreshAll);
  }
  if (bodyInput) {
    bodyInput.addEventListener('input', refreshAll);
  }
  if (consentCheckbox) {
    consentCheckbox.addEventListener('change', refreshAll);
  }
  if (filesOnlyToggle) {
    filesOnlyToggle.addEventListener('change', refreshAll);
  }
  if (fileInput) {
    fileInput.addEventListener('change', function () {
      addFiles(fileInput.files);
    });
  }
  if (dropzone) {
    dropzone.addEventListener('click', function (ev) {
      if (!fileInput || ev.target === fileInput || (ev.target && ev.target.closest && ev.target.closest('button, label, input'))) {
        return;
      }
      fileInput.click();
    });
    dropzone.addEventListener('keydown', function (ev) {
      if ((ev.key === 'Enter' || ev.key === ' ') && fileInput) {
        ev.preventDefault();
        fileInput.click();
      }
    });
    dropzone.addEventListener('dragenter', function (ev) {
      ev.preventDefault();
      ev.stopPropagation();
      dropzone.classList.add('is-dragover');
    });
    dropzone.addEventListener('dragover', function (ev) {
      ev.preventDefault();
      ev.stopPropagation();
      dropzone.classList.add('is-dragover');
    });
    dropzone.addEventListener('dragleave', function (ev) {
      ev.stopPropagation();
      if (!ev.relatedTarget || !dropzone.contains(ev.relatedTarget)) {
        dropzone.classList.remove('is-dragover');
      }
    });
    dropzone.addEventListener('drop', function (ev) {
      ev.preventDefault();
      ev.stopPropagation();
      dropzone.classList.remove('is-dragover');
      if (ev.dataTransfer && ev.dataTransfer.files) {
        addFiles(ev.dataTransfer.files);
      }
    });
  }

  if (tabWrite) {
    tabWrite.addEventListener('click', function () {
      setEditorTab('write');
    });
  }
  if (tabPreview) {
    tabPreview.addEventListener('click', function () {
      setEditorTab('preview');
    });
  }
  if (fillTemplateBtn && bodyInput) {
    fillTemplateBtn.addEventListener('click', function () {
      var course = getSelectedCourse();
      var arch = course && course.archetype ? course.archetype : 'stem';
      bodyInput.value = templateForArchetype(arch);
      refreshAll();
      setEditorTab('write');
      bodyInput.focus();
    });
  }

  if (githubBtn) {
    githubBtn.addEventListener('click', function (ev) {
      var res = validateForm();
      if (!res.valid) {
        ev.preventDefault();
        setStatus('请先完善必填项：' + res.missing.join('、') + '。', 'warn');
        return;
      }
      if (state.lastIssueUrlTooLong && bodyInput) {
        copyToClipboard(bodyInput.value.trim()).then(function (ok) {
          if (ok) {
            setStatus('正文较长已自动复制到剪贴板，请在打开的 GitHub Issue 页面粘贴到「笔记正文」栏。', 'ok');
          } else {
            setStatus('预填链接已省略正文，请手动复制上方正文并粘贴到 GitHub Issue 页面。', 'warn');
          }
        });
      }
    });
  }

  if (downloadBtn) {
    downloadBtn.addEventListener('click', function () {
      var res = validateForm();
      if (!res.valid) {
        setStatus('请先完善必填项：' + res.missing.join('、') + '。', 'warn');
        return;
      }
      var cid = courseSelect ? courseSelect.value.trim() : 'note';
      var title = titleInput ? titleInput.value.trim() : 'note';
      var filename = makeSlug(title, cid) + '.md';
      var content = buildFullMarkdown();
      var blob = new Blob([content], { type: 'text/markdown;charset=utf-8' });
      var url = URL.createObjectURL(blob);
      var a = document.createElement('a');
      a.href = url;
      a.download = filename;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      setTimeout(function () {
        URL.revokeObjectURL(url);
      }, 1000);
      setStatus('已生成并下载 ' + filename + '。', 'ok');
    });
  }

  if (copyBtn) {
    copyBtn.addEventListener('click', function () {
      var res = validateForm();
      if (!res.valid) {
        setStatus('请先完善必填项：' + res.missing.join('、') + '。', 'warn');
        return;
      }
      var fullMd = buildFullMarkdown();
      copyToClipboard(fullMd).then(function (ok) {
        if (ok) {
          setStatus('已复制完整 YAML+Markdown 到剪贴板。', 'ok');
        } else {
          setStatus('浏览器限制剪贴板权限，请使用「下载标准 .md 文件」。', 'warn');
        }
      });
    });
  }

  /* ---------------- Init ---------------- */
  applyUrlPrefill();
  syncChapterModeUI();
  setEditorTab('write');
  refreshAll();

  var rootRel = (document.body && document.body.dataset.root) || '';
  var catalogUrl = rootRel + 'assets/submit-catalog.json';
  fetch(catalogUrl)
    .then(function (resp) {
      if (!resp.ok) {
        throw new Error('HTTP ' + resp.status);
      }
      return resp.json();
    })
    .then(hydrateCatalog)
    .catch(function () {
      setStatus('章节目录加载失败，请刷新页面重试（仍可使用「新开一个章节」）。', 'warn');
    });
})();
