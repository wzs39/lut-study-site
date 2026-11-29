(function () {
  'use strict';
  var app=window.LUTLearning;if(!app)return;
  var identity=window.LUTPracticeIdentity, registry=(window.LUT_LEARNING_CATALOG||{}).practice||{questions:{},aliases:{}};
  var section=document.querySelector('article[data-lecture-id] #sec-practice');
  var statuses={todo:'未做',done:'已完成',wrong:'做错了',retry:'需要重做'};
  if(section){
    var lecture=section.closest('article').dataset.lectureId;
    var questions=Array.from(section.querySelectorAll(':scope > .qa, :scope > ol > li, :scope > ul > li'));
    var detailsFallback=false;
    if(!questions.length){
      var dets=Array.from(section.querySelectorAll(':scope > details'));
      if(dets.length){questions=dets;detailsFallback=true;}
      else questions=[section];
    }
    questions.forEach(function(question,index){
      var prompt='';
      if(detailsFallback){
        var prev=question.previousElementSibling;
        prompt=(prev&&prev.tagName==='P'?prev.textContent:question.querySelector('summary')?question.querySelector('summary').textContent:'').trim();
      }else{
        var copy=question.cloneNode(true);copy.querySelectorAll('details,.ans').forEach(function(answer){answer.remove();});
        prompt=copy.textContent.trim();
      }
      var match=identity&&identity.resolve(registry.questions[lecture],prompt,question.dataset.practiceKey);
      if(!match){
        var warning=document.createElement('p');warning.className='sub';warning.textContent='此题的学习记录对应关系待确认，暂不能标记或收藏。';question.after(warning);return;
      }
      var id=lecture+'/'+match.id;
      prompt=identity.normalize(prompt).slice(0,1200);
      var anchorTarget=detailsFallback&&question.previousElementSibling&&question.previousElementSibling.tagName==='P'?question.previousElementSibling:question;
      if(!anchorTarget.id)anchorTarget.id=match.id;
      else{var anchor=document.createElement('span');anchor.id=match.id;anchor.className='practice-anchor';anchor.tabIndex=-1;anchorTarget.prepend(anchor);}
      var controls=document.createElement('div');controls.className='practice-controls';
      var label=document.createElement('label');label.textContent=questions.length>1?'第 '+(index+1)+' 题自评':'本讲练习自评';
      var select=document.createElement('select');select.name='practice-status-'+(index+1);select.dataset.practiceId=id;
      Object.keys(statuses).forEach(function(value){var option=document.createElement('option');option.value=value;option.textContent=statuses[value];select.appendChild(option);});
      label.appendChild(select);controls.appendChild(label);
      var bookmark=document.createElement('button');bookmark.type='button';bookmark.className='study-button';bookmark.textContent='收藏题目';controls.appendChild(bookmark);
      function refresh(){var row=app.store.read().practice[id]||{status:'todo',bookmarked:false};select.value=row.status;bookmark.setAttribute('aria-pressed',String(row.bookmarked));bookmark.textContent=row.bookmarked?'已收藏':'收藏题目';}
      select.addEventListener('change',function(){app.commit(app.store.setPractice(id,{status:select.value,prompt:prompt}),'练习状态已更新。');});
      bookmark.addEventListener('click',function(){var row=app.store.read().practice[id]||{};app.commit(app.store.setPractice(id,{bookmarked:!row.bookmarked,prompt:prompt}));});
      if(detailsFallback)question.after(controls);
      else question.appendChild(controls);
      refresh();addEventListener('lut:learning-changed',refresh);
    });
    if(/^#(?:practice|question)-\d+$/.test(location.hash)){var fragment=location.hash.slice(1);var alias=registry.aliases[lecture+'/'+fragment];if(alias)fragment=alias.split('/')[2];var target=document.getElementById(fragment);if(target){target.tabIndex=-1;target.focus({preventScroll:true});target.scrollIntoView({block:'start',behavior:'instant'});}}
  }
  var list=document.getElementById('practice-book-list');if(!list)return;
  var course=document.getElementById('practice-course'),filter=document.getElementById('practice-filter');
  function render(){
    var state=app.store.read();
    var records=Object.entries(state.practice).filter(function(pair){return !(registry.aliases[pair[0]]&&state.practice[registry.aliases[pair[0]]]&&identity.normalize(pair[1].prompt)===(registry.legacyPrompts||{})[pair[0]])&&(pair[1].bookmarked||['wrong','retry'].includes(pair[1].status));});
    document.getElementById('practice-book-count').textContent=String(records.length);
    records=records.filter(function(pair){
      return(!course.value||pair[0].split('/')[0]===course.value)&&(filter.value==='all'||(filter.value==='bookmarked'?pair[1].bookmarked:pair[1].status===filter.value));
    }).sort(function(a,b){return b[1].updatedAt-a[1].updatedAt;});
    list.replaceChildren();
    if(!records.length){var empty=document.createElement('p');empty.className='sub';empty.textContent='当前筛选下没有错题或收藏。在讲义的练习板块标记后会显示在这里。';list.appendChild(empty);return;}
    records.forEach(function(pair){
      var id=pair[0],row=pair[1],lectureId=id.split('/').slice(0,2).join('/'),entry=app.entries.get(lectureId);
      var item=document.createElement('div');item.className='practice-book-item';
      var current=identity&&identity.locate(registry,id);
      var a=document.createElement(current&&entry?'a':'span');
      if(current&&entry){a.href=app.prefix+entry.url+'#'+current.row.id;a.textContent=entry.title+' · 第 '+current.number+' 题';}
      else a.textContent=(entry?entry.title:lectureId)+' · '+(id.includes('/practice-')?'旧记录对应关系待确认':'题目已退役或暂不可用');
      item.appendChild(a);
      var state=document.createElement('span');state.className='study-state';state.textContent=statuses[row.status]+(row.bookmarked?' · 已收藏':'');item.appendChild(state);
      var prompt=document.createElement('p');prompt.textContent=row.prompt.slice(0,260);item.appendChild(prompt);
      var done=document.createElement('button');done.type='button';done.className='study-button';done.textContent='已完成重做';done.addEventListener('click',function(){app.commit(app.store.setPractice(id,{status:'done',bookmarked:row.bookmarked}));});item.appendChild(done);
      list.appendChild(item);
    });
  }
  [course,filter].forEach(function(control){control.addEventListener('change',render);});
  addEventListener('lut:learning-changed',render);render();
})();
