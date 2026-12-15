"""Tests for scripts/render_flow.py. Run: python3 -m pytest tests/"""
import io
import json
import os
import re
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import render_flow as R  # noqa: E402

GLOSS = """# GLOSSARY
## 1. Registration
| Term | Full form | Plain meaning | Analogy | Where used |
|---|---|---|---|---|
| IEC | Importer Exporter Code | Your licence number to trade across borders. | "Aadhaar for your trading business" | REGISTRATION.md |
| AD code | Authorised Dealer code | Bank code that links your forex to your shipments. | "Your bank's PIN code at the port" | REGISTRATION.md |
| B/L | Bill of Lading | Shipping line receipt that is also title to the goods. | "The valet ticket" | SHIPPING.md |
| CB / CHA | Customs Broker | Licensed agent who files customs papers for you. | "Your CA, but for customs" | X.md |
"""
MISTAKES = """| ID | | Trigger | Mistake | Consequence | Fix |
|---|---|---|---|---|---|
| W-02 | ⚠️ | First export | AD code not registered at the port | SB can't be filed | Register per port |
"""


def flow(**kw):
    base = {"title": "Test flow", "steps": [{"title": "Get IEC", "actor": "you"}]}
    base.update(kw)
    return base


class Fixture(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        ref = Path(cls.tmp.name) / "references"
        ref.mkdir()
        (ref / "GLOSSARY.md").write_text(GLOSS, encoding="utf-8")
        (ref / "COMMON_MISTAKES.md").write_text(MISTAKES, encoding="utf-8")
        cls.root = Path(cls.tmp.name)
        cls.g = R.load_glossary(ref / "GLOSSARY.md")
        cls.w = R.load_warnings(ref / "COMMON_MISTAKES.md")

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()


class Parsing(Fixture):
    def test_glossary_aliases_and_header_skipped(self):
        self.assertIn("IEC", self.g)
        self.assertIn("CB", self.g)
        self.assertIn("CHA", self.g)
        self.assertNotIn("Term", self.g)
        self.assertEqual(self.g["IEC"]["analogy"], "Aadhaar for your trading business")

    def test_warning_titles(self):
        self.assertEqual(self.w["W-02"]["mistake"], "AD code not registered at the port")


class Rendering(Fixture):
    def html(self, f, gloss=True):
        R.validate(f, self.w)
        return R.render(f, self.g if gloss else {}, self.w)

    def test_order_numbers_and_actor_classes(self):
        out = self.html(flow(steps=[{"title": "Alpha", "actor": "you"}, {"title": "Beta", "actor": "bank"},
                                    {"title": "Gamma", "actor": "customs", "type": "gate"}]))
        self.assertLess(out.index("Alpha"), out.index("Beta"))
        self.assertLess(out.index("Beta"), out.index("Gamma"))
        self.assertIn('class="step t-step a-you"', out)
        self.assertIn('class="step t-gate a-customs"', out)
        self.assertIn("Don&#x27;t move on until", out)
        self.assertEqual(re.findall(r'<span class="num"><span>(\d+)</span>', out), ["1", "2", "3"])

    def test_branches(self):
        out = self.html(flow(steps=[{"title": "Make it?", "type": "decision", "branches": [
            {"label": "Manufacturer", "steps": [{"title": "Produce", "actor": "you"}]},
            {"label": "Merchant", "steps": [{"title": "Buy", "actor": "supplier"}, {"title": "Ship", "actor": "cb"}]},
            {"label": "Neither", "steps": []}]}]))
        self.assertIn('class="branches n3"', out)
        for lbl in ("Manufacturer", "Merchant", "Neither"):
            self.assertIn(f'<span class="blabel">{lbl}</span>', out)
        self.assertIn(">1b.2<", out)
        self.assertIn("Carry on to the next step", out)

    def test_wid_badge_and_note(self):
        out = self.html(flow(steps=[{"title": "Register AD code", "actor": "bank", "warn": ["W-02"]}]))
        self.assertIn('<span class="wid" title="AD code not registered at the port">W-02</span>', out)
        self.assertIn("Fix: Register per port", out)

    def test_glossary_tooltip_once_per_card(self):
        out = self.html(flow(steps=[{"title": "Get IEC", "detail": "IEC is issued by DGFT; keep the IEC safe."}]))
        self.assertEqual(out.count('data-term="IEC"'), 1)
        self.assertIn('data-full="Importer Exporter Code"', out)

    def test_glossary_whole_word_and_slash_terms(self):
        out = self.html(flow(steps=[{"title": "Collect B/L", "detail": "RECIEVED; AD codes; AD code done"}]))
        self.assertIn('data-term="B/L"', out)
        self.assertIn('data-term="AD code"', out)  # matches the whole phrase, not inside "AD codes"
        self.assertEqual(out.count('data-term="AD code"'), 1)
        self.assertNotIn('data-term="IEC"', out)  # "RECIEVED" must not match

    def test_no_glossary(self):
        self.assertNotIn('class="g"', self.html(flow(), gloss=False))

    def test_escaping(self):
        evil = '<script>alert(1)</script>"><img src=x onerror=1>'
        out = self.html(flow(title=evil, subtitle=evil, steps=[
            {"title": evil, "detail": evil, "time": evil, "docs": [evil]},
            {"title": "d", "type": "decision", "branches": [{"label": evil, "steps": []}]}]))
        self.assertNotIn("<script>alert", out)
        self.assertNotIn("<img src=x", out)
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", out)
        self.assertEqual(out.count("<script>"), 1)  # only the page's own script

    def test_page_contract(self):
        out = self.html(flow())
        self.assertTrue(out.startswith("<title>Test flow</title>"))
        self.assertIn('@media (prefers-color-scheme: dark){:root:not([data-theme="light"])', out)
        self.assertIn(':root[data-theme="dark"]', out)
        self.assertIn("padding-left:max(16px,env(safe-area-inset-left,0px))", out)
        self.assertNotIn("<!doctype", out.lower())
        self.assertTrue(R.render(flow(), {}, {}, standalone=True).startswith("<!doctype html>"))

    def test_legend_lists_only_used_actors(self):
        out = self.html(flow(steps=[{"title": "a", "actor": "bank"}, {"title": "b", "type": "decision",
                                    "branches": [{"label": "x", "steps": [{"title": "c", "actor": "carrier"}]}]}]))
        legend = out[out.index('<nav class="legend"'):out.index("</nav>")]
        self.assertIn('data-actor="bank"', legend)
        self.assertIn('data-actor="carrier"', legend)
        self.assertNotIn('data-actor="customs"', legend)


class Validation(Fixture):
    def bad(self, f, msg):
        with self.assertRaises(R.FlowError) as cm:
            R.validate(f, self.w)
        self.assertIn(msg, str(cm.exception))

    def test_errors(self):
        self.bad([], "JSON object")
        self.bad({"steps": [{"title": "x"}]}, "'title' is required")
        self.bad(flow(steps=[]), "non-empty")
        self.bad(flow(steps=[{"title": "x", "actor": "ceo"}]), "unknown actor")
        self.bad(flow(steps=[{"title": "x", "type": "loop"}]), "unknown type")
        self.bad(flow(steps=[{"title": "x", "warn": ["W2"]}]), "must look like")
        self.bad(flow(steps=[{"title": "x", "warn": ["W-99"]}]), "not in references")
        self.bad(flow(steps=[{"title": "x", "type": "decision"}]), "1-3 'branches'")
        self.bad(flow(steps=[{"title": "x", "type": "decision", "branches": [{"label": str(i)} for i in range(4)]}]),
                 "1-3 'branches'")
        self.bad(flow(steps=[{"title": "x", "branches": []}]), "only type 'decision'")
        nested = {"title": "inner", "type": "decision", "branches": [{"label": "a", "steps": []}]}
        self.bad(flow(steps=[{"title": "x", "type": "decision", "branches": [{"label": "a", "steps": [nested]}]}]),
                 "one level deep")

    def test_defaults(self):
        f = R.validate(flow(), self.w)
        self.assertEqual(f["steps"][0]["type"], "step")
        self.assertEqual(f["steps"][0]["actor"], "you")


class Cli(Fixture):
    def test_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            good, bad, out = Path(d, "g.json"), Path(d, "b.json"), Path(d, "o.html")
            good.write_text(json.dumps(flow()), encoding="utf-8")
            bad.write_text(json.dumps(flow(steps=[{"title": "x", "actor": "ceo"}])), encoding="utf-8")
            with redirect_stderr(io.StringIO()), redirect_stderr(io.StringIO()):
                self.assertEqual(R.main([str(good), "-o", str(out), "--root", str(self.root)]), 0)
            self.assertIn("data-term", out.read_text(encoding="utf-8"))
            err = io.StringIO()
            with redirect_stderr(err):
                self.assertEqual(R.main([str(bad), "--root", str(self.root)]), 2)
            self.assertIn("unknown actor", err.getvalue())

    def test_bundled_examples_render(self):
        warns = R.load_warnings(ROOT / "references" / "COMMON_MISTAKES.md")
        for p in sorted((ROOT / "scripts" / "examples" / "flows").glob("*.json")):
            with self.subTest(p.name):
                f = R.validate(json.loads(p.read_text(encoding="utf-8")), warns)
                self.assertIn("<ol class=\"flow\">", R.render(f, {}, warns))


if __name__ == "__main__":
    unittest.main()
