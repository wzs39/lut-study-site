(function () {
  'use strict';
  var app=window.LUTLearning,root=document.documentElement,content=document.getElementById('page-content');
  if(!app||!content)return;
  var font=document.getElementById('reader-font'),line=document.getElementById('reader-line'),focus=document.getElementById('focus-reading');
  var lastPreferences='';
  var exit=document.createElement('button');exit.id='focus-exit';exit.type='button';exit.className='study-button focus-exit';exit.textContent='退出专注阅读';exit.hidden=true;
  if(focus){document.body.appendChild(exit);exit.addEventListener('click',function(){app.commit(app.store.setPreferences({focus:false}));});}
  function applyPreferences(){
    var prefs=app.store.read().preferences;
    var signature=JSON.stringify(prefs);if(signature===lastPreferences)return;lastPreferences=signature;
    root.style.setProperty('--reader-font-size',(prefs.fontSize/16)+'rem');root.style.setProperty('--reader-line-height',String(prefs.lineHeight));
    if(font)font.value=String(prefs.fontSize);if(line)line.value=String(prefs.lineHeight);
    root.classList.toggle('focus-reading',!!focus&&prefs.focus);
    exit.hidden=!focus||!prefs.focus;
    if(focus){focus.setAttribute('aria-pressed',String(prefs.focus));focus.textContent=prefs.focus?'退出专注阅读':'专注阅读';}
    window.dispatchEvent(new Event('resize'));
  }
  if(font)font.addEventListener('change',function(){app.commit(app.store.setPreferences({fontSize:Number(font.value)}));});
  if(line)line.addEventListener('change',function(){app.commit(app.store.setPreferences({lineHeight:Number(line.value)}));});
  if(focus)focus.addEventListener('click',function(){app.commit(app.store.setPreferences({focus:!app.store.read().preferences.focus}));});
  addEventListener('keydown',function(event){if(event.key==='Escape'&&root.classList.contains('focus-reading')&&!document.querySelector('dialog[open]'))app.commit(app.store.setPreferences({focus:false}));});
  addEventListener('lut:learning-changed',applyPreferences);applyPreferences();

  function copy(text){
    if(navigator.clipboard&&window.isSecureContext)return navigator.clipboard.writeText(text);
    return new Promise(function(resolve,reject){
      var field=document.createElement('textarea');field.value=text;field.className='clipboard-fallback';document.body.appendChild(field);field.select();
      var ok=false;try{ok=document.execCommand('copy');}catch(_){}field.remove();
      if(ok)resolve();else reject(new Error('请选中代码后手动复制。'));
    });
  }
  function enhanceCodeBlock(pre){
    if(pre.parentElement&&pre.parentElement.classList.contains('code-block'))return;
    var wrapper=document.createElement('div');wrapper.className='code-block';pre.before(wrapper);wrapper.appendChild(pre);
    var button=document.createElement('button');button.type='button';button.className='copy-code';button.textContent='复制代码';wrapper.appendChild(button);
    button.addEventListener('click',function(){
      copy((pre.querySelector('code')||pre).textContent).then(function(){
        button.textContent='已复制 ✓';button.classList.add('is-copied');
        clearTimeout(button._copyTimer);
        button._copyTimer=setTimeout(function(){button.textContent='复制代码';button.classList.remove('is-copied');},1600);
        app.notify('代码已复制。');
      }).catch(function(error){app.notify(error.message);});
    });
  }
  var pres=Array.from(content.querySelectorAll('pre'));
  if(pres.length<=40||!window.IntersectionObserver){
    pres.forEach(enhanceCodeBlock);
  }else{
    var preObserver=new IntersectionObserver(function(entries){
      entries.forEach(function(entry){
        if(!entry.isIntersecting)return;
        preObserver.unobserve(entry.target);
        enhanceCodeBlock(entry.target);
      });
    },{rootMargin:'400px 0px'});
    pres.forEach(function(pre){preObserver.observe(pre);});
  }

  var dialog=document.createElement('dialog');dialog.className='image-viewer';dialog.setAttribute('aria-label','图片大图预览');
  dialog.setAttribute('closedby','any');
  var close=document.createElement('button');close.type='button';close.className='study-button image-close';close.textContent='关闭大图';close.autofocus=true;dialog.appendChild(close);
  var image=document.createElement('img');image.alt='';dialog.appendChild(image);
  var caption=document.createElement('p');caption.className='sub';dialog.appendChild(caption);document.body.appendChild(dialog);
  close.addEventListener('click',function(){dialog.close();});
  if(!('closedBy' in HTMLDialogElement.prototype)){
    var pressedOutside=false;
    function outside(event){var rect=dialog.getBoundingClientRect();return event.clientX<rect.left||event.clientX>rect.right||event.clientY<rect.top||event.clientY>rect.bottom;}
    dialog.addEventListener('pointerdown',function(event){pressedOutside=outside(event);});
    dialog.addEventListener('pointerup',function(event){if(pressedOutside&&outside(event))dialog.close();});
  }
  function openImageModal(img,link,event){
    if(event.ctrlKey||event.metaKey||event.shiftKey||event.altKey||typeof dialog.showModal!=='function')return;
    var source=img.dataset.fullSrc||img.getAttribute('src'),url;
    try{url=new URL(source,location.href);}catch(_){return;}
    if(!['http:','https:','file:','blob:'].includes(url.protocol))return;
    if(link&&new URL(link.href,location.href).href!==url.href&&new URL(link.href,location.href).href!==img.src)return;
    event.preventDefault();image.src=url.href;image.alt=img.alt||'课程图片';caption.textContent=img.alt||'原始课程图片';dialog.showModal();
  }
  var imgs=Array.from(content.querySelectorAll('img'));
  if(imgs.length<=40){
    imgs.forEach(function(img){
      var link=img.closest('a'),trigger=link;
      if(!trigger){trigger=document.createElement('button');trigger.type='button';trigger.className='image-zoom';trigger.setAttribute('aria-label','查看大图：'+(img.alt||'课程图片'));img.before(trigger);trigger.appendChild(img);}
      trigger.addEventListener('click',function(event){openImageModal(img,link,event);});
    });
  }else{
    // On massive pages (all.html with 460+ images), use single delegated click listener to avoid 460 DOM mutations.
    content.classList.add('delegated-zoom');
    content.addEventListener('click',function(event){
      var img=event.target.closest('img');
      if(!img||!content.contains(img))return;
      openImageModal(img,img.closest('a'),event);
    });
  }

  var query=(new URLSearchParams(location.search).get('find')||'').slice(0,160);
  var article=document.querySelector('article[data-lecture-id]');if(!query||!article)return;
  var walker=document.createTreeWalker(article,NodeFilter.SHOW_TEXT,{acceptNode:function(node){return node.parentElement.closest('script,style,button,input,select,textarea,.study-toolbar,.lecture-head')?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT;}});
  var nodes=[],node;while((node=walker.nextNode()))nodes.push(node);
  var ranges=[],count=0,native=!!(window.CSS&&CSS.highlights&&window.Highlight);
  nodes.forEach(function(textNode){
    if(count>=2000)return;
    var parts=LUTSearch.segments(textNode.textContent,query);if(!parts.some(function(part){return part.match;}))return;
    var parent=textNode.parentElement;while(parent&&parent!==article){if(parent.tagName==='DETAILS')parent.open=true;parent=parent.parentElement;}
    var offset=0,fragment=document.createDocumentFragment();
    parts.forEach(function(part){
      if(part.match&&count<2000){
        count++;
        if(native){var range=new Range();range.setStart(textNode,offset);range.setEnd(textNode,offset+part.text.length);ranges.push(range);}
        else{var mark=document.createElement('mark');mark.className='lut-search-mark';mark.textContent=part.text;fragment.appendChild(mark);}
      }else if(!native)fragment.appendChild(document.createTextNode(part.text));
      offset+=part.text.length;
    });
    if(!native)textNode.replaceWith(fragment);
  });
  if(native){CSS.highlights.delete('lut-search');CSS.highlights.set('lut-search',new Highlight(...ranges));}
  var context=document.createElement('div');context.className='search-jump';
  var message=document.createElement('span');message.textContent='查找“'+query+'”：'+(count>=2000?'已高亮前 2000 处':count+' 处匹配');context.appendChild(message);
  var clear=document.createElement('button');clear.type='button';clear.className='study-button';clear.textContent='清除高亮';context.appendChild(clear);
  var first=article.querySelector('section[data-type]');if(first)first.before(context);
  clear.addEventListener('click',function(){
    if(native)CSS.highlights.delete('lut-search');
    article.querySelectorAll('mark.lut-search-mark').forEach(function(mark){var p=mark.parentNode;mark.replaceWith(document.createTextNode(mark.textContent));p.normalize();});
    context.remove();try{var url=new URL(location.href);url.searchParams.delete('find');history.replaceState(null,'',url);}catch(_){}
  });
})();

/* Progressive enhancement; static derivation remains available offline. */
(function(){
'use strict';
function init(){document.querySelectorAll('[data-unit-circle]').forEach(function(box){
 if(box.dataset.ready)return;box.dataset.ready='1';
 var label=document.createElement('label');label.textContent='调整辐角 θ（度） ';
 var slider=document.createElement('input');slider.type='range';slider.min='-180';slider.max='180';slider.value='45';slider.setAttribute('aria-label','复数辐角，单位度');
 var output=document.createElement('output');label.append(slider,output);box.append(label);
 var ns='http://www.w3.org/2000/svg',svg=document.createElementNS(ns,'svg');svg.setAttribute('viewBox','0 0 400 300');svg.setAttribute('role','img');svg.setAttribute('aria-label','单位圆上复数的实部与虚部投影');
 function el(tag,attrs){var e=document.createElementNS(ns,tag);Object.keys(attrs).forEach(function(k){e.setAttribute(k,attrs[k]);});svg.append(e);return e;}
 el('circle',{cx:200,cy:150,r:110,fill:'none',stroke:'currentColor'});
 el('path',{d:'M65 150H335 M200 15V285',stroke:'currentColor',opacity:'.5'});
 var ray=el('line',{x1:200,y1:150,stroke:'var(--accent)', 'stroke-width':3});
 var projection=el('path',{fill:'none',stroke:'currentColor','stroke-dasharray':'5 4'});
 var point=el('circle',{r:5,fill:'var(--accent)'});
 var tx=el('text',{x:340,y:145,fill:'currentColor'});tx.textContent='Re';
 var ty=el('text',{x:210,y:24,fill:'currentColor'});ty.textContent='Im';box.append(svg);
 var reset=document.createElement('button');reset.type='button';reset.className='study-button';reset.textContent='重置为45°';box.append(reset);
 function draw(){var a=Number(slider.value)*Math.PI/180,x=Math.cos(a),y=Math.sin(a),px=200+110*x,py=150-110*y;ray.setAttribute('x2',px);ray.setAttribute('y2',py);point.setAttribute('cx',px);point.setAttribute('cy',py);projection.setAttribute('d','M'+px+' 150V'+py+'H200');output.textContent=slider.value+'°；cos θ ≈ '+(Math.abs(x)<0.0005?0:x).toFixed(3)+'，sin θ ≈ '+(Math.abs(y)<0.0005?0:y).toFixed(3);}
 slider.addEventListener('input',draw);reset.addEventListener('click',function(){slider.value='45';draw();});draw();
});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();

/* A chosen epsilon determines delta analytically; the picture illustrates that proof. */
(function(){
function init(){document.querySelectorAll('article figure:has(svg)').forEach(function(figure){
 var svg=figure.querySelector('svg'),view=svg.viewBox.baseVal;
 if(view.width)figure.style.setProperty('--diagram-width',view.width+'px');
 figure.classList.add('academic-figure');figure.tabIndex=0;
 figure.setAttribute('role','region');figure.setAttribute('aria-label',(svg.getAttribute('aria-label')||'课程图示')+'；小屏幕可横向滚动查看');
});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();

(function(){
'use strict';
function init(){document.querySelectorAll('article figure[data-diagram-width]').forEach(function(figure){
 figure.style.setProperty('--diagram-width',figure.dataset.diagramWidth+'px');
 figure.classList.add('academic-figure','raster-figure');figure.tabIndex=0;figure.setAttribute('role','region');
 var img=figure.querySelector('img');figure.setAttribute('aria-label',(img&&img.alt||'课程图表')+'；小屏幕可横向滚动查看');
});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();

(function(){
'use strict';
function init(){document.querySelectorAll('[data-limit-proof]').forEach(function(box){
 if(box.dataset.ready)return;box.dataset.ready='1';
 var label=document.createElement('label');label.textContent='选择 ε ';
 var slider=document.createElement('input');slider.type='range';slider.min='0.1';slider.max='1.5';slider.step='0.1';slider.value='1';slider.setAttribute('aria-label','极限证明中的正数 epsilon');
 var output=document.createElement('output');label.append(slider,output);box.append(label);
 var ns='http://www.w3.org/2000/svg',svg=document.createElementNS(ns,'svg');svg.setAttribute('viewBox','0 0 480 340');svg.setAttribute('role','img');svg.setAttribute('aria-label','直线 y=2x+1 在点(1,3)附近的 epsilon 与 delta 开邻域');
 function el(tag,attrs){var e=document.createElementNS(ns,tag);Object.keys(attrs).forEach(function(k){e.setAttribute(k,attrs[k]);});svg.append(e);return e;}
 function x(v){return 65+v*140;}function y(v){return 310-v*55;}
 var horizontal=el('rect',{x:45,width:410,fill:'var(--accent)',opacity:'.12'});
 var vertical=el('rect',{y:20,height:290,fill:'var(--ok)',opacity:'.14'});
 el('path',{d:'M45 310H455 M65 325V20',stroke:'currentColor',fill:'none'});
 el('path',{d:'M'+x(0)+' '+y(1)+'L'+x(2.5)+' '+y(6),stroke:'var(--accent)','stroke-width':3,fill:'none'});
 var boundaries=el('path',{stroke:'currentColor','stroke-dasharray':'5 5',opacity:'.65',fill:'none'});
 el('circle',{cx:x(1),cy:y(3),r:5,fill:'var(--card)',stroke:'currentColor','stroke-width':2});
 [['x',452,333],['y',48,20],['y = 2x + 1',310,44],['(1, 3)',x(1)+9,y(3)-10]].forEach(function(a){el('text',{x:a[1],y:a[2],fill:'currentColor'}).textContent=a[0];});
 var lower=el('text',{x:70,fill:'currentColor'}),upper=el('text',{x:70,fill:'currentColor'});
 box.append(svg);
 var proof=document.createElement('p');proof.className='demo-proof';box.append(proof);
 var reset=document.createElement('button');reset.type='button';reset.className='study-button';reset.textContent='重置 ε = 1';box.append(reset);
 function draw(){var e=Number(slider.value),d=e/2;
  horizontal.setAttribute('y',y(3+e));horizontal.setAttribute('height',110*e);
  vertical.setAttribute('x',x(1-d));vertical.setAttribute('width',280*d);
  boundaries.setAttribute('d','M45 '+y(3-e)+'H455 M45 '+y(3+e)+'H455 M'+x(1-d)+' 20V310 M'+x(1+d)+' 20V310');
  lower.setAttribute('y',y(3-e)+18);lower.textContent='3 − ε';upper.setAttribute('y',y(3+e)-7);upper.textContent='3 + ε';
  output.textContent=e.toFixed(1)+'；δ = ε/2 = '+d.toFixed(2);
  proof.textContent='对任意 ε > 0，取 δ = ε/2 > 0。若 0 < |x − 1| < δ，则 |(2x + 1) − 3| = 2|x − 1| < 2δ = ε。虚线为开邻域边界；滑块只展示有限范围，以上代数推导适用于所有 ε > 0。';
 }
 slider.addEventListener('input',draw);reset.addEventListener('click',function(){slider.value='1';draw();});draw();
});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
