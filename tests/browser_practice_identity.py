"""Browser migration checks using generated course/home pages, no user profile or data."""
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import threading
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from playwright.sync_api import sync_playwright

import build

ROOT = Path(__file__).resolve().parents[1]

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args): pass

@contextmanager
def site():
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(ROOT)))
    thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
    try: yield "http://127.0.0.1:%d/" % server.server_port
    finally: server.shutdown(); thread.join(); server.server_close()

def app_catalogue():
    courses = build.load_courses()
    practice = build.practice_catalogue(courses)
    lectures = []
    for course in courses:
        for lecture in course["lectures"]:
            lectures.append({"id":str(course["id"])+"/"+lecture["slug"],
                "url":"c/%s/%s.html" % (course["id"],lecture["slug"]),
                "title":lecture.get("title_zh",""),"courseTitle":course.get("name_zh",""),
                "course":str(course["id"]),"part":lecture.get("part",""),"revision":""})
    return {"lectures":lectures,"courses":[{"id":str(c["id"]),"title":c.get("name_zh","")} for c in courses],"practice":practice}

def run():
    manifest=json.loads((ROOT/"data/practice-identities.json").read_text(encoding="utf-8"))
    catalogue=app_catalogue(); lecture_id="29428/digital-orientation"
    row=next(q for q in manifest["lectures"][lecture_id] if "practice-1" in q.get("legacy_ids",[]))
    old_prompt=row["legacy_prompts"]["practice-1"]
    initial={"schema":"lut-learning","version":1,"lectures":{},"practice":{
        lecture_id+"/practice-1":{"status":"wrong","bookmarked":True,"prompt":old_prompt,"updatedAt":10},
        "30352/ch12-not-open/practice-1":{"status":"retry","bookmarked":True,"prompt":"历史状态核验任务","updatedAt":11}}}
    with site() as base, sync_playwright() as p:
        browser=p.chromium.launch(headless=True);page=browser.new_page()
        page.route("**/assets/learning.bundle.js",lambda route:route.abort())
        page.goto(base+"c/29428/digital-orientation.html")
        assert page.locator('article[data-lecture-id="29428/digital-orientation"]').count()==1
        page.evaluate("data=>{window.LUT_LEARNING_CATALOG=data.catalog;localStorage.setItem('lut-learning-v1',JSON.stringify(data.state));}",{"catalog":catalogue,"state":initial})
        for name in ["practice-identity.js","study-store.js"]:page.add_script_tag(content=(ROOT/"assets"/name).read_text(encoding="utf-8"))
        page.add_script_tag(content=(ROOT/"assets/study.js").read_text(encoding="utf-8"))
        page.add_script_tag(content=(ROOT/"assets/practice.js").read_text(encoding="utf-8"))
        controls=page.locator('article[data-lecture-id] select[data-practice-id]')
        assert controls.count()==len(catalogue["practice"]["questions"][lecture_id])
        assert controls.first.get_attribute("data-practice-id")==lecture_id+"/question-1"
        assert controls.first.input_value()=="wrong"
        controls.first.select_option("done")
        saved=page.evaluate("JSON.parse(localStorage.getItem('lut-learning-v1'))")
        backup=page.evaluate("JSON.parse(localStorage.getItem('lut-learning-before-practice-ids-v1'))")
        assert backup==initial and saved["practice"][lecture_id+"/practice-1"]["status"]=="wrong"
        assert saved["practice"][lecture_id+"/question-1"]["status"]=="done"

        page.goto(base+"index.html")
        page.evaluate("data=>{window.LUT_LEARNING_CATALOG=data;}",catalogue)
        for name in ["practice-identity.js","study-store.js"]:page.add_script_tag(content=(ROOT/"assets"/name).read_text(encoding="utf-8"))
        page.add_script_tag(content=(ROOT/"assets/study.js").read_text(encoding="utf-8"))
        page.add_script_tag(content=(ROOT/"assets/practice.js").read_text(encoding="utf-8"))
        book=page.locator("#practice-book-list")
        confirmed=book.locator("a[href*='digital-orientation.html#question-1']")
        assert confirmed.count()==1 and "第 1 题" in confirmed.text_content()
        unresolved=book.get_by_text("旧记录对应关系待确认")
        assert unresolved.count()==1

        # A valid Chinese backup whose UTF-8 byte length exceeds 2 MB, while JS
        # string length remains well below the store's 8-million-code-unit limit.
        large_practice={}
        for n in range(800):
            large_practice["29428/digital-orientation/question-%d"%(1000+n)]={
                "status":"done","bookmarked":False,"prompt":"中文备份"+"测"*900,"updatedAt":100+n}
        payload=json.dumps({"schema":"lut-learning","version":1,"lectures":{},"practice":large_practice},ensure_ascii=False)
        encoded=payload.encode("utf-8")
        assert len(encoded)>2_000_000 and len(payload)<8_000_000
        page.locator("#import-study").set_input_files({"name":"large-chinese-backup.json","mimeType":"application/json","buffer":encoded})
        page.wait_for_function("JSON.parse(localStorage.getItem('lut-learning-v1')).practice['29428/digital-orientation/question-1799']?.status==='done'")
        assert "学习记录已合并" in page.locator("#study-notice").text_content()
        print("PASS: generated lecture and home pages preserve a HEAD-prompt-confirmed legacy record, retain unresolved records, use stable links, back up before writing, and import a >2MB UTF-8 Chinese backup via the real file input")
        browser.close()

if __name__=="__main__":run()
