"""Korean uses the same language, structure and validation boundaries."""
from pathlib import Path
from types import SimpleNamespace
import sys
import tempfile
import unittest
from unittest.mock import patch

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import alternate_links
import anchors
import i18n_check
import precommit
import translation_delta
import translation_guard

ROOT = Path(__file__).resolve().parents[2]


class KoreanSupportTests(unittest.TestCase):
    def test_language_sets_and_source_mapping(self):
        self.assertIn("ko", anchors.LANGS)
        self.assertIn("ko", i18n_check.LANGS)
        self.assertIn("ko", precommit.LANGS)
        self.assertEqual(set(anchors.LANGS) - {"en"}, set(translation_delta.DEFAULT_LANGS))
        self.assertEqual(set(translation_delta.DEFAULT_LANGS), set(translation_guard.LANGS))
        self.assertEqual(Path("docs/ko/docs/faq/index.md"),
                         translation_delta.target_path_for_lang("docs/en/docs/faq/index.md", "ko"))
        self.assertEqual(Path("docs/ko/mkdocs.yml"),
                         translation_delta.target_path_for_lang("docs/en/mkdocs.yml", "ko"))

    def test_missing_korean_baseline_is_not_inherited(self):
        cache = {"docs/en/docs/page.md": {"targets": {"de": {"source_hash": "german"}}}}
        self.assertEqual({}, translation_delta.target_record(cache, "docs/en/docs/page.md", "ko"))

    def test_korean_prose_and_half_width_punctuation_are_allowed(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "ko/docs/page.md"
            text = "# 원격 액세스 {#remote-access}\n\n제어 대상 장치(원격 호스트)에 연결하세요! 연결되었나요?\n"
            with patch.object(anchors, "DOCS_ROOT", Path(directory)):
                page = anchors.load_page("ko", path, text)
            issues = []
            i18n_check.check_text("ko", page, issues)
            self.assertEqual([], issues)

    def test_untranslated_english_and_missing_sections_still_fail(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for lang, text in (("en", "# Remote access {#remote-access}\n\n## Setup {#setup}\n\nConnect your device to the network.\n"),
                               ("ko", "# 원격 액세스 {#remote-access}\n\nConnect your device to the network.\n")):
                path = root / lang / "docs/page.md"
                path.parent.mkdir(parents=True)
                path.write_text(text, encoding="utf-8")
            with patch.object(anchors, "DOCS_ROOT", root), patch.object(i18n_check, "DOCS_ROOT", root):
                issues = i18n_check.check_page("ko", "page.md")
            kinds = {issue.check for issue in issues}
            self.assertIn("english-text", kinds)
            self.assertIn("missing-section", kinds)

    def test_missing_korean_page_is_detected(self):
        page = SimpleNamespace()
        with patch.object(i18n_check, "redirect_map", return_value={}):
            issues = []
            i18n_check.check_files("ko", {}, {"page.md": page}, issues)
        self.assertIn("missing-page", {issue.check for issue in issues})

    def test_language_selector_uses_equivalent_korean_page_or_home_fallback(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "ko/docs/faq/page.md"
            target.parent.mkdir(parents=True)
            target.write_text("# 안내 {#guide}\n", encoding="utf-8")
            config = {"docs_dir": str(root / "en/docs"), "extra": {"alternate": [
                {"name": "한국어", "link": "/kvm/ko/", "lang": "ko"}]}}
            page = SimpleNamespace(file=SimpleNamespace(src_path="faq/page.md"), url="faq/page/")
            context = alternate_links.on_page_context({}, page, config, None)
            self.assertEqual("/kvm/ko/faq/page/", context["alternate_links"][0]["link"])
            page.file.src_path = "faq/missing.md"
            context = alternate_links.on_page_context({}, page, config, None)
            self.assertEqual("/kvm/ko/", context["alternate_links"][0]["link"])
            self.assertEqual("/kvm/ko/", config["extra"]["alternate"][0]["link"])

    def test_korean_site_and_fast_preview_use_korean_search(self):
        for filename in ("mkdocs.yml", "mkdocs.fast.yml"):
            config = yaml.safe_load((ROOT / "docs/ko" / filename).read_text(encoding="utf-8"))
            search = next(plugin["search"] for plugin in config["plugins"]
                          if isinstance(plugin, dict) and "search" in plugin)
            self.assertEqual("ko", search["lang"])

    def test_korean_guard_keeps_scope_and_regulatory_boundaries(self):
        for path in ("docs/ko/docs/page.md", "docs/ko/mkdocs.yml"):
            self.assertTrue(translation_guard.allowed_path(path), path)
        for path in ("docs/en/docs/page.md", "scripts/anchors.py",
                     "docs/ko/docs/regulatory_statement.md",
                     "docs/ko/docs/fcc_ic_compliance_statements.md",
                     "docs/ko/../../scripts/anchors.py", "docs/uk/mkdocs.yml"):
            self.assertFalse(translation_guard.allowed_path(path), path)


if __name__ == "__main__":
    unittest.main()
