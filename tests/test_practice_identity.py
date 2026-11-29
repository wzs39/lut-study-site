import copy
import unittest
from test_lecture_ui import builder


class PracticeIdentityTests(unittest.TestCase):
    def fixture(self, body):
        return [{"id":"1", "lectures":[{"slug":"one", "html":'<section data-type="practice">'+body+'</section>'}]}]

    def test_selection_mirrors_direct_children_and_details_fallback(self):
        body='<section data-type="practice"><p> First <b>prompt</b> </p><details><summary>Answer</summary><p>hidden</p></details></section>'
        self.assertEqual(builder.practice_questions(body), [{"prompt":"First prompt", "stored_prompt":"First prompt", "explicit":""}])
        body='<section data-type="practice"><div class="qa"><div class="q">Question</div><details><p>answer</p></details></div><p>ignored</p><details><summary>ignored</summary></details></section>'
        self.assertEqual(builder.practice_questions(body), [{"prompt":"Question", "stored_prompt":"Question", "explicit":""}])

    def test_insert_reorder_retire_and_prompt_edits_require_explicit_registry(self):
        manifest={"version":1, "lectures":{"1/one":[
            {"id":"question-1","prompt":"old first","legacy_ids":["practice-1"],"legacy_prompts":{"practice-1":"old first"}},
            {"id":"question-2","prompt":"old second","legacy_ids":["practice-2"],"legacy_prompts":{"practice-2":"old second"}},
            {"id":"question-3","prompt":"new"}]}}
        data=builder.practice_catalogue(self.fixture('<ol><li>new</li><li>old second</li><li>old first</li></ol>'),manifest)
        self.assertEqual([row["id"] for row in data["questions"]["1/one"]],['question-3','question-2','question-1'])
        self.assertEqual(data['aliases']['1/one/practice-1'],'1/one/question-1')
        with self.assertRaises(ValueError):builder.practice_catalogue(self.fixture('<ol><li>unknown</li></ol>'),manifest)
        with self.assertRaises(ValueError):builder.practice_catalogue(self.fixture('<ol><li>old first</li></ol>'),manifest)
        retired=copy.deepcopy(manifest)
        retired['lectures']['1/one'][1]['active']=False
        retired['lectures']['1/one'][2]['active']=False
        self.assertEqual(len(builder.practice_catalogue(self.fixture('<ol><li>old first</li></ol>'),retired)['questions']['1/one']),1)

    def test_duplicate_prompt_fails_without_explicit_keys(self):
        manifest={"version":1,"lectures":{"1/one":[{"id":"question-1","prompt":"same"},{"id":"question-2","prompt":"same"}]}}
        with self.assertRaises(ValueError):builder.practice_catalogue(self.fixture('<ol><li>same</li><li>same</li></ol>'),manifest)
        rows=builder.practice_catalogue(self.fixture('<ol><li data-practice-key="question-2">same</li><li data-practice-key="question-1">same</li></ol>'),manifest)
        self.assertEqual(rows['questions']['1/one'][0]['id'],'question-2')

    def test_real_content_registry_is_complete_and_legacy_aliases_unique(self):
        courses=builder.load_courses();data=builder.practice_catalogue(courses)
        self.assertEqual(sum(len(rows) for rows in data['questions'].values()),sum(len(builder.practice_questions(l['html'])) for c in courses for l in c['lectures']))
        self.assertGreater(len(data['aliases']),600)

    def test_example_download_paths_work_in_nested_lecture_and_compilation(self):
        body='<a href="examples/information-processing/demo.py">下载</a><a href="https://example.com/x">外链</a>'
        self.assertIn('href="../../examples/information-processing/demo.py"',builder.fix_assets(body,'../../'))
        self.assertEqual(builder.fix_assets(body,''),body)
        self.assertIn('href="https://example.com/x"',builder.fix_assets(body,'../../'))
