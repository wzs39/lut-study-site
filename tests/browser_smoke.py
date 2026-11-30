"""Browser acceptance checks. CI launches Chromium; local work may attach to owned CDP."""
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
import json
from pathlib import Path
import threading

from playwright.sync_api import sync_playwright


ROOT = Path(__file__).resolve().parents[1]


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@contextmanager
def site():
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(ROOT)))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield "http://127.0.0.1:%d/" % server.server_port
    finally:
        server.shutdown()
        server.server_close()


def check_learning(context, base):
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(base + "index.html")
    page.locator("#q").fill("二进制浮点")
    page.wait_for_function("document.querySelectorAll('#search-result-list li').length>0")
    assert page.locator("#search-result-list mark").count() > 0
    page.locator("#search-result-list a").first.click()
    page.wait_for_selector("article[data-lecture-id]")
    assert page.locator(".search-jump").is_visible()
    lecture_id = page.locator("article[data-lecture-id]").get_attribute("data-lecture-id")
    lecture_url = page.url.split("?")[0].split("#")[0]
    page.get_by_role("radio", name="已掌握", exact=True).check()
    page.goto(base + "review.html")
    checkbox = page.locator('input.tick[data-study-id="%s"]' % lecture_id)
    assert checkbox.is_checked()
    checkbox.uncheck()
    page.goto(lecture_url)
    assert page.get_by_role("radio", name="待复习", exact=True).is_checked()

    page.locator(".reader-options summary").click()
    page.locator("#reader-font").select_option("22")
    page.locator("#reader-line").select_option("2.1")
    page.reload()
    assert page.locator("#reader-font").input_value() == "22"
    assert page.locator("#reader-line").input_value() == "2.1"
    page.locator("#focus-reading").click()
    assert not page.locator(".page-side").is_visible()
    assert page.locator("#focus-exit").is_visible()
    page.locator("#focus-exit").click()
    assert page.locator(".page-side").is_visible()
    context.grant_permissions(["clipboard-read", "clipboard-write"], origin=base.rstrip("/"))
    page.locator(".copy-code").first.click()
    page.wait_for_function("document.querySelector('#study-notice').textContent.includes('代码已复制')")
    # Search ranking changes as lectures expand; test media on a real image-bearing page.
    image_file = next(path for path in sorted((ROOT / "c").glob("*/*.html"))
                      if "<img " in path.read_text(encoding="utf-8"))
    page.goto(base + image_file.relative_to(ROOT).as_posix())
    page.locator(".page-content details").evaluate_all("nodes => nodes.forEach(n => n.open = true)")
    image = page.locator(".page-content img").first
    image.scroll_into_view_if_needed()
    image.click()
    assert page.locator(".image-viewer").is_visible()
    page.keyboard.press("Escape")
    assert not page.locator(".image-viewer").is_visible()

    page.goto(lecture_url)
    question = page.locator("select[data-practice-id]").first
    question.select_option("wrong")
    page.goto(base + "index.html")
    page.locator("#practice-book summary").click()
    assert int(page.locator("#practice-book-count").text_content()) >= 1
    page.locator(".practice-book-item a").first.click()
    assert page.url.endswith("#question-1")
    assert page.locator("select[data-practice-id]").first.input_value() == "wrong"
    page.wait_for_function("Object.values(JSON.parse(localStorage.getItem('lut-learning-v1')).lectures).some(x=>x.anchor)")
    page.goto(base + "index.html")
    assert page.locator(".continue-link").is_visible()

    page.locator("#q").fill('<img src=x onerror="window.__searchAttack=1">')
    page.locator("#search-form button[type=submit]").click()
    page.wait_for_function("document.querySelector('#search-status').textContent.includes('没有匹配')")
    assert page.evaluate("window.__searchAttack") is None
    # Content updates keep the learning status but invalidate the old reading anchor.
    page.evaluate('(id)=>{var s=JSON.parse(localStorage.getItem("lut-learning-v1"));s.lectures[id].revision="000000000000";s.lectures[id].anchor="sec-practice";localStorage.setItem("lut-learning-v1",JSON.stringify(s));}',lecture_id)
    page.goto(lecture_url+'?resume=1#sec-practice')
    page.wait_for_function('location.hash==="#sec-overview"')
    assert page.get_by_role('radio',name='待复习',exact=True).is_checked()
    assert not errors, errors
    page.close()
    print("PASS: full-text deep links, progress/review, resume, preferences/focus, code copy, image dialog, practice and query text safety", flush=True)


def check_math_rendering(context, base):
    page = context.new_page()
    page.add_init_script("""Object.defineProperty(window, 'renderMathInElement', {
      configurable: true,
      set(fn) {
        Object.defineProperty(window, 'renderMathInElement', {
          configurable: true,
          writable: true,
          value(root, options) {
            window.__lutMathOptions = options;
            return fn(root, options);
          }
        });
      }
    });""")
    checks = {
        "c/30565/matrices-gauss-jordan.html": True,
        "c/80/ch2-matrices.html": True,
        "c/33295/t11-henkilotiedot.html": False,
        "c/32632/l2-reading-chunking.html": False,
    }
    for path, expects_math in checks.items():
        page.goto(base + path)
        page.wait_for_function("window.__lutMathOptions !== undefined")
        delimiters = page.evaluate("window.__lutMathOptions.delimiters.map(d => [d.left, d.right])")
        slash = chr(92)
        assert delimiters == [["$$", "$$"], ["$", "$"], [slash + "[", slash + "]"], [slash + "(", slash + ")"]], delimiters
        assert page.locator(".katex-error").count() == 0, path
        if expects_math:
            assert page.locator("article .katex").count() > 0, path
        if path.endswith("t11-henkilotiedot.html"):
            assert page.locator("article code .katex").count() == 0
        if path.endswith("l2-reading-chunking.html"):
            assert "$810m / $2bn" in page.locator("article code").all_text_contents()
    page.close()
    print("PASS: math delimiters remain literal, matrix formulas render, and punctuation/currency text stays intact", flush=True)


def check_offline(browser):
    context = browser.new_context()
    page = context.new_page()
    page.goto((ROOT / "index.html").as_uri())
    page.locator("#q").fill("二进制浮点")
    page.wait_for_function("document.querySelectorAll('#search-result-list li').length>0")
    context.close()
    print("PASS: offline file:// full-text search", flush=True)


def check_layout(context, base):
    catalogue=json.loads((ROOT/'data/learning-catalog.js').read_text(encoding='utf-8').split('=',1)[1].rstrip(';\n'))
    first=catalogue['lectures'][0];course=first['course'];lecture=first['url']
    paths=['index.html','review.html','extend.html','all.html','upload.html',f'c/{course}/index.html',f'c/{course}/part-1.html',lecture,f'c/{course}/reader.html']
    page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    for width in [320,768,1024,1440]:
        page.set_viewport_size({'width':width,'height':1000})
        for path in paths:
            page.goto(base+path)
            page.wait_for_function('window.LUTLearning !== undefined')
            assert page.locator('nav[aria-label="站点导航"] a').count()==5,(path,width)
            assert page.locator('#directory-toggle').count()==1
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'),(path,width,page.evaluate('document.documentElement.scrollWidth'))
            if width==320:
                page.locator('#directory-toggle').click()
                assert page.locator('#directory-content').is_visible()
                page.locator('#directory-toggle').click()
        page.goto(base+lecture)
        page.locator('.reader-options summary').click()
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'),('expanded preferences',width)
    page.goto(base+lecture)
    assert '未记录' in page.locator('.lecture-sources').text_content()
    assert '未附原文件' in page.locator('.lecture-sources').text_content()
    image_lecture=next((c['id'],l['slug']) for path in sorted((ROOT/'content').glob('*.json')) for c in [json.loads(path.read_text(encoding='utf-8'))] for l in c['lectures'] if '<img ' in l.get('html',''))
    page.goto(base+'c/%s/%s.html'%image_lecture)
    image=page.locator('.page-content img').first
    assert int(image.get_attribute('width'))>0 and image.get_attribute('data-full-src')
    image.scroll_into_view_if_needed();image.click()
    assert page.locator('.image-viewer img').get_attribute('src')==page.evaluate('(source)=>new URL(source,location.href).href',image.get_attribute('data-full-src'))
    page.keyboard.press('Escape')
    trigger=image.locator('..');trigger.focus();page.keyboard.press('Enter')
    assert page.locator('.image-viewer').is_visible()
    page.keyboard.press('Escape')
    assert trigger.evaluate('(el)=>document.activeElement===el')
    assert not errors,errors
    if os.environ.get('QA_OUTPUT'):
        output=Path(os.environ['QA_OUTPUT']);output.mkdir(parents=True,exist_ok=True)
        for width in [320,1440]:
            page.set_viewport_size({'width':width,'height':1000});page.goto(base+lecture)
            page.screenshot(path=str(output/f'lecture-{width}.png'))
        page.goto(base+'index.html');page.screenshot(path=str(output/'home-1440.png'))
        page.emulate_media(color_scheme='dark');page.reload()
        assert page.evaluate('getComputedStyle(document.documentElement).getPropertyValue("--bg").trim()')=='#12161c'
        page.screenshot(path=str(output/'home-dark-1440.png'))
    page.close();print('PASS: 9 page types × 4 viewport widths, unified navigation, provenance and original-image access',flush=True)


def check_sharing(browser,base):
    context=browser.new_context();page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(base+'upload.html');page.wait_for_selector('.mat-form')
    page.locator('select[name="course_id"]').select_option('__new_course__')
    page.locator('input[name="new_course_id"]').fill('browser-local-course')
    page.locator('input[name="new_course_name"]').fill('Browser Local Course')
    page.locator('[data-create-course-button]').click()
    page.wait_for_function("document.querySelector('[data-create-course] .mat-create-status').textContent.includes('课程已创建')")
    page.locator('select[name="part_index"]').select_option('__new_part__')
    page.locator('input[name="new_part_name"]').fill('Browser Local Chapter')
    page.locator('[data-create-part-button]').click()
    page.wait_for_function("document.querySelector('[data-create-part] .mat-create-status').textContent.includes('章节已创建')")
    assert page.locator('select[name="course_id"]').input_value()=='browser-local-course'
    assert page.locator('select[name="part_index"]').input_value()=='1'
    page.locator('[data-mode="note"]').click()
    for number in [1,2]:
        page.locator('input[name="title"]').fill('Browser test note')
        page.locator('textarea[name="note_markdown"]').fill('Revision '+str(number)+' <img src=x onerror="window.__noteAttack=1">')
        page.locator('.mat-form button[type="submit"]').click()
        page.wait_for_function("document.querySelector('.mat-status').textContent.includes('仅当前浏览器可见')")
        page.wait_for_function("!document.querySelector('.mat-form button[type=submit]').disabled")
    page.wait_for_function("document.querySelectorAll('.mat-item').length===2")
    assert page.locator('.mat-item:visible').count()==1
    page.get_by_role('button',name='展开较早的同名记录',exact=False).click()
    assert page.locator('.mat-item:visible').count()==2
    page.locator('.mat-item button[data-act="preview"]').first.click()
    assert page.locator('dialog.mat-modal').is_visible()
    assert page.evaluate('window.__noteAttack') is None
    page.keyboard.press('Escape');assert not page.locator('dialog.mat-modal').is_visible()
    page.reload();page.wait_for_selector('.mat-item');assert page.locator('.mat-item').count()==2
    assert page.locator('select[name="course_id"] option[value="browser-local-course"]').count()==1
    page.locator('select[name="course_id"]').select_option('browser-local-course')
    assert 'Browser Local Chapter' in page.locator('select[name="part_index"]').all_text_contents()[0]
    for number in [1,2]:
        page.locator('[data-mode="file"]').click()
        page.locator('input[name="title"]').fill('Local file '+str(number))
        page.locator('input[name="file"]').set_input_files({"name":f"local-{number}.pdf","mimeType":"application/pdf","buffer":b"%PDF-1.4 browser test"})
        page.locator('.mat-form button[type="submit"]').click()
        page.wait_for_function("document.querySelector('.mat-status').textContent.includes('已保存到本机浏览器预览')")
        page.wait_for_function(f"document.querySelectorAll('.mat-item').length==={number+2}")

    requests=[];cloud=[];cloud_courses=[];cloud_chapters=[];storage_uploads=[];service_state={'fail_post':False}
    def service(route):
        request=route.request;requests.append(request.method)
        assert request.headers.get('apikey')=='sb_publishable_test'
        assert 'authorization' not in request.headers
        path=request.url.split('?',1)[0]
        if '/storage/v1/object/' in path:
            storage_uploads.append(path)
            route.fulfill(status=200,content_type='application/json',body=json.dumps({'Key':path.rsplit('/',1)[-1]}))
            return
        table=path.rsplit('/',1)[-1]
        if request.method=='POST' and table=='chapter_materials' and service_state['fail_post']:
            route.fulfill(status=403,content_type='application/json',body='{"message":"test write denied"}')
            return
        if request.method=='GET':
            rows={'chapter_materials':cloud,'material_courses':cloud_courses,'material_chapters':cloud_chapters}.get(table,[])
            route.fulfill(status=200,content_type='application/json',body=json.dumps(rows));return
        data=request.post_data_json
        row={**data,'created_at':'2020-01-01T00:00:00Z'}
        if table=='material_courses': cloud_courses.append(row)
        elif table=='material_chapters': cloud_chapters.append(row)
        elif table=='chapter_materials': cloud.append({**row,'id':'contract-record-'+str(len(cloud)+1)})
        else: raise AssertionError('unexpected cloud endpoint: '+request.url)
        route.fulfill(status=201,content_type='application/json',body=json.dumps([row]))
    context.route('https://learning-test.supabase.co/**',service)
    page.locator('#sharing-setup summary').click()
    page.locator('#sharing-url').fill('https://learning-test.supabase.co')
    page.locator('#sharing-key').fill('sb_secret_test')
    page.locator('#sharing-test').click()
    page.wait_for_function("document.querySelector('#sharing-status').textContent.includes('公开')")
    assert not requests
    page.locator('#sharing-key').fill('sb_publishable_test')
    page.locator('#sharing-test').click()
    page.wait_for_function("!document.querySelector('#sharing-save').disabled")
    assert requests==['GET','GET','GET']
    page.locator('#sharing-save').click();page.wait_for_selector('.mat-form')
    page.locator('select[name="course_id"]').select_option('__new_course__')
    page.locator('input[name="new_course_id"]').fill('browser-cloud-course')
    page.locator('input[name="new_course_name"]').fill('Browser Cloud Course')
    page.locator('[data-create-course-button]').click()
    page.wait_for_function("document.querySelector('[data-create-course] .mat-create-status').textContent.includes('课程已创建')")
    page.locator('select[name="part_index"]').select_option('__new_part__')
    page.locator('input[name="new_part_name"]').fill('Shared Chapter')
    page.locator('[data-create-part-button]').click()
    page.wait_for_function("document.querySelector('[data-create-part] .mat-create-status').textContent.includes('章节已创建')")
    for number in [1,2]:
        page.locator('input[name="title"]').fill('Cloud file '+str(number))
        page.locator('input[name="file"]').set_input_files({"name":f"cloud-{number}.pdf","mimeType":"application/pdf","buffer":b"%PDF-1.4 cloud test"})
        page.locator('.mat-form button[type="submit"]').click()
        page.wait_for_function("document.querySelector('.mat-status').textContent.includes('云端已收录')")
    assert len(cloud)==2 and len(storage_uploads)==2
    assert all(row['course_id']=='browser-cloud-course' and row['part_index']==1 for row in cloud)
    assert len({path.rsplit('/',1)[-1] for path in storage_uploads})==2
    page.locator('select[name="course_id"]').select_option('30565')
    page.locator('select[name="part_index"]').select_option('__new_part__')
    page.locator('input[name="new_part_name"]').fill('Cloud chapter under existing course')
    page.locator('[data-create-part-button]').click()
    page.wait_for_function("document.querySelector('[data-create-part] .mat-create-status').textContent.includes('章节已创建')")
    assert any(row['course_id']=='30565' for row in cloud_courses)
    assert any(row['course_id']=='30565' and row['part_name']=='Cloud chapter under existing course' for row in cloud_chapters)
    page.locator('[data-mode="note"]').click()
    page.locator('input[name="title"]').fill('Cloud contract test')
    page.locator('textarea[name="note_markdown"]').fill('Simulated service contract; no real upload')
    page.locator('.mat-form button[type="submit"]').click()
    page.wait_for_function("document.querySelector('.mat-status').textContent.includes('云端已收录')")
    assert len(cloud)==3 and cloud[-1]['kind']=='note'
    shared_context=browser.new_context();shared_context_errors=[]
    shared_context.route('**/assets/config.js',lambda route:route.fulfill(status=200,content_type='text/javascript',body="window.STUDY_SITE_CONFIG=Object.assign({},window.STUDY_SITE_CONFIG||{},{supabaseUrl:'https://learning-test.supabase.co',supabaseAnonKey:'sb_publishable_test'});"))
    shared_context.route('https://learning-test.supabase.co/**',service)
    shared_page=shared_context.new_page();shared_page.on('pageerror',lambda error:shared_context_errors.append(str(error)))
    shared_page.goto(base+'upload.html');shared_page.wait_for_selector('.mat-form')
    shared_page.wait_for_function("document.querySelectorAll('select[name=\\\"course_id\\\"] option[value=\\\"browser-cloud-course\\\"]').length===1")
    shared_page.locator('select[name="course_id"]').select_option('browser-cloud-course')
    assert 'Shared Chapter' in shared_page.locator('select[name="part_index"]').all_text_contents()[0]
    shared_page.wait_for_function("document.querySelectorAll('#upload-hub .mat-item').length===3")
    assert not shared_context_errors,shared_context_errors
    shared_context.close()
    service_state['fail_post']=True
    page.locator('input[name="title"]').fill('Rejected contract test')
    page.locator('textarea[name="note_markdown"]').fill('Keep this draft after a failed request')
    page.locator('.mat-form button[type="submit"]').click()
    page.wait_for_function("document.querySelector('.mat-status').textContent.includes('403')")
    assert page.locator('textarea[name="note_markdown"]').input_value()=='Keep this draft after a failed request'
    assert len(cloud)==3
    assert not errors,errors
    context.close();print('PASS: local/cloud course and chapter creation, same-chapter multi-file upload, local persistence/history, safe previews, public-key validation and mocked cloud permissions',flush=True)


def main():
    with site() as base, sync_playwright() as p:
        cdp = os.environ.get("BROWSER_CDP")
        browser = p.chromium.connect_over_cdp(cdp) if cdp else p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width":1440,"height":1000}, reduced_motion="reduce")
        try:
            check_learning(context, base)
            check_math_rendering(context, base)
            check_layout(context, base)
            check_sharing(browser, base)
            check_offline(browser)
        finally:
            context.close()
            if not cdp:
                browser.close()


if __name__ == "__main__":
    main()
