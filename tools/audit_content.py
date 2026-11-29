"""Read-only structural audit; does not certify mathematical correctness."""
import json
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = "overview detail keywords examples practice exam checklist mapping".split()

class Audit(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.sections = []
        self.details = 0
        self.errors = []
        self.svg = 0
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "section" and "data-type" in attrs:
            self.sections.append(attrs["data-type"])
        if tag == "details": self.details += 1
        if tag == "svg":
            self.svg += 1
            if not (attrs.get("viewbox") or attrs.get("viewBox")):
                self.errors.append("SVG lacks viewBox")
            if not (attrs.get("aria-label") or attrs.get("aria-labelledby") or attrs.get("role") == "img"):
                self.errors.append("SVG lacks accessible image semantics")
    def handle_endtag(self, tag):
        if tag == "details":
            self.details -= 1
            if self.details < 0: self.errors.append("unmatched details closing tag")

def audit(root=ROOT):
    errors, warnings, lectures, graphics = [], [], 0, 0
    for path in sorted((root / "content").glob("*.json")):
        course = json.loads(path.read_text(encoding="utf-8"))
        seen = set()
        for lecture in course["lectures"]:
            key = course["id"] + "/" + lecture["slug"]
            if lecture["slug"] in seen: errors.append(key + ": duplicate slug")
            seen.add(lecture["slug"])
            parser = Audit(); parser.feed(lecture["html"])
            if parser.sections != REQUIRED: parser.errors.append("sections must occur once in canonical order")
            if parser.details: parser.errors.append("unbalanced details")
            if "\ufffd" in lecture["html"]: warnings.append(key + ": replacement character needs source review")
            if "not-open" in lecture["slug"]: warnings.append(key + ": availability state requires review")
            errors.extend(key + ": " + error for error in parser.errors)
            lectures += 1; graphics += parser.svg
    return {"lectures": lectures, "inline_svg": graphics, "errors": errors, "review_warnings": warnings,
            "limits": "Structure only: proofs, source coverage and answer correctness require independent review."}

if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, ensure_ascii=False, indent=2))
    raise SystemExit(bool(report["errors"]))
