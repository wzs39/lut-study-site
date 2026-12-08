(function () {
  'use strict';

  var rootEl = document.getElementById('dyn-course-root');
  if (!rootEl) {
    return;
  }

  var breadcrumbEl = document.getElementById('dyn-course-breadcrumb');
  var comm = window.LUTCommunity;

  function renderNotice(titleText, descText, links) {
    rootEl.replaceChildren();
    var header = document.createElement('header');
    header.className = 'course-header';

    var h1 = document.createElement('h1');
    h1.textContent = titleText;
    header.appendChild(h1);

    var p = document.createElement('p');
    p.className = 'home-sub';
    p.textContent = descText;
    header.appendChild(p);

    if (Array.isArray(links) && links.length > 0) {
      var actions = document.createElement('p');
      actions.className = 'course-actions';
      links.forEach(function (item, idx) {
        if (idx > 0) actions.appendChild(document.createTextNode(' '));
        var a = document.createElement('a');
        a.className = item.primary ? 'btn btn-primary' : 'btn';
        a.href = item.href;
        a.textContent = item.label;
        actions.appendChild(a);
      });
      header.appendChild(actions);
    }

    rootEl.appendChild(header);
  }

  var params = new URLSearchParams(window.location.search || '');
  var courseId = (params.get('id') || '').trim();

  if (!courseId) {
    if (breadcrumbEl) breadcrumbEl.textContent = '未指定课程';
    renderNotice(
      '未指定动态课程 ID',
      '请从首页课程目录选择同学新建的课程，或前往投稿页新建一门课程。',
      [
        { href: 'index.html', label: '返回课程目录', primary: false },
        { href: 'submit.html?mode=new-course', label: '新建课程 +', primary: true }
      ]
    );
    return;
  }

  if (!comm || typeof comm.getHealth !== 'function') {
    renderNotice(
      '无法初始化社区模块',
      '请刷新页面重试，或返回课程目录。',
      [{ href: 'index.html', label: '返回课程目录', primary: false }]
    );
    return;
  }

  comm.getHealth().then(function (health) {
    if (!health.online) {
      if (breadcrumbEl) breadcrumbEl.textContent = '离线模式';
      renderNotice(
        '当前为静态离线浏览模式',
        '同学新建的动态课程与社区上传资料需在连接 Cloudflare Workers 后端后查看。',
        [{ href: 'index.html', label: '返回课程目录', primary: true }]
      );
      return;
    }

    fetch(comm.joinApiUrl(health.apiBase, '/api/courses/' + encodeURIComponent(courseId) + '/community'), {
      cache: 'no-store'
    })
      .then(function (r) {
        if (!r.ok) throw new Error('HTTP ' + r.status);
        return r.json();
      })
      .then(function (data) {
        if (!data || !data.ok || !data.course) {
          if (breadcrumbEl) breadcrumbEl.textContent = '未找到课程';
          renderNotice(
            '未找到该动态课程',
            '未在社区数据库中找到课程「' + courseId + '」，可能尚未创建或已被管理员移除。',
            [
              { href: 'index.html', label: '返回课程目录', primary: false },
              { href: 'submit.html?mode=new-course', label: '新建课程 +', primary: true }
            ]
          );
          return;
        }

        var c = data.course;
        var uploads = Array.isArray(data.uploads) ? data.uploads : [];
        var chapters = Array.isArray(data.chapters) ? data.chapters : [];

        if (breadcrumbEl) breadcrumbEl.textContent = c.name_zh || c.code || c.id;
        document.title = (c.name_zh || c.code || '同学建课') + ' · LUT 讲义站';

        rootEl.replaceChildren();

        var header = document.createElement('header');
        header.className = 'course-header';

        var metaTop = document.createElement('p');
        metaTop.className = 'home-sub';
        var topParts = [c.code, c.name_en, c.school, c.term].filter(Boolean);
        metaTop.textContent = topParts.join(' · ');
        header.appendChild(metaTop);

        var h1 = document.createElement('h1');
        h1.textContent = (c.name_zh || c.code || c.id) + ' ';
        var badge = document.createElement('span');
        badge.className = 'contrib-badge';
        badge.textContent = '同学建课';
        h1.appendChild(badge);
        header.appendChild(h1);

        if (c.summary) {
          var sumP = document.createElement('p');
          sumP.className = 'home-sub';
          sumP.textContent = c.summary;
          header.appendChild(sumP);
        }

        var statP = document.createElement('p');
        statP.className = 'home-sub';
        statP.textContent =
          '发起人：' + (c.author || '匿名同学') +
          ' · 创建时间：' + (comm.formatDateTime(c.created_at) || '未知') +
          ' · 已收录 ' + uploads.length + ' 份笔记/资料';
        header.appendChild(statP);

        var actions = document.createElement('p');
        actions.className = 'course-actions';

        var submitLink = document.createElement('a');
        submitLink.className = 'btn btn-primary';
        submitLink.href = 'submit.html?course=' + encodeURIComponent(c.id);
        submitLink.textContent = '向本课投稿笔记 / 上传资料 →';
        actions.appendChild(submitLink);

        actions.appendChild(document.createTextNode(' '));

        var reportBtn = document.createElement('button');
        reportBtn.type = 'button';
        reportBtn.className = 'btn';
        reportBtn.textContent = '举报本课程';
        reportBtn.addEventListener('click', function () {
          comm.openReportModal({
            itemType: 'course',
            itemId: c.id,
            label: '同学建课 · ' + (c.code ? c.code + ' ' : '') + (c.name_zh || c.id)
          });
        });
        actions.appendChild(reportBtn);

        header.appendChild(actions);
        rootEl.appendChild(header);

        // Merge uploads and dynamic_chapters by chapter name
        var itemsByChapter = new Map();
        function pushChapterItem(chName, cardItem) {
          var key = String(chName || '未分章节').trim() || '未分章节';
          if (!itemsByChapter.has(key)) itemsByChapter.set(key, []);
          itemsByChapter.get(key).push(cardItem);
        }

        uploads.forEach(function (u) {
          pushChapterItem(u.chapter, u);
        });
        chapters.forEach(function (ch) {
          pushChapterItem(ch.chapter, {
            id: ch.id,
            course_id: ch.course_id,
            chapter: ch.chapter,
            title: ch.title,
            tldr: ch.tldr,
            body_md: ch.body_md,
            author: ch.author,
            created_at: ch.created_at,
            files: []
          });
        });

        var sec = document.createElement('section');
        sec.setAttribute('aria-label', '课程章节与同学投稿');

        if (itemsByChapter.size === 0) {
          var emptyBox = document.createElement('div');
          emptyBox.className = 'chapter-group';
          var emptyP = document.createElement('p');
          emptyP.className = 'home-sub';
          emptyP.textContent = '该课程暂无章节笔记或学习附件，欢迎点击上方按钮发布第一份资料！';
          emptyBox.appendChild(emptyP);
          sec.appendChild(emptyBox);
        } else {
          itemsByChapter.forEach(function (items, chName) {
            var group = document.createElement('div');
            group.className = 'chapter-group';

            var headRow = document.createElement('div');
            headRow.className = 'section-header';

            var h2 = document.createElement('h2');
            h2.textContent = chName;
            headRow.appendChild(h2);

            var addChLink = document.createElement('a');
            addChLink.className = 'btn btn-sm';
            addChLink.href = 'submit.html?course=' + encodeURIComponent(c.id) + '&chapter=' + encodeURIComponent(chName);
            addChLink.textContent = '补充本章节 →';
            headRow.appendChild(addChLink);

            group.appendChild(headRow);

            var listDiv = document.createElement('div');
            listDiv.className = 'community-list';
            items.forEach(function (item) {
              listDiv.appendChild(comm.renderUploadCard(item, health.apiBase, false));
            });
            group.appendChild(listDiv);
            sec.appendChild(group);
          });
        }

        rootEl.appendChild(sec);
      })
      .catch(function () {
        if (breadcrumbEl) breadcrumbEl.textContent = '加载失败';
        renderNotice(
          '课程详情加载失败',
          '无法从社区 API 获取课程数据，请稍后刷新重试。',
          [{ href: 'index.html', label: '返回课程目录', primary: true }]
        );
      });
  });
})();
