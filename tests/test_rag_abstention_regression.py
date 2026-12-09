"""Regression tests for retrieval evidence gates, not semantic calibration."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from library_rag import (
    LibraryGraphRAGEngine, has_unseen_mixed_language_terms,
    should_abstain_from_retrieval,
)


class AbstentionPolicyTests(unittest.TestCase):
    def test_unrelated_vocabulary_growth_cannot_rescue_weak_direct_evidence(self):
        for oov in (0.60, 0.45, 0.40, 0.10, 0.0):
            with self.subTest(oov=oov):
                self.assertTrue(should_abstain_from_retrieval(
                    oov_ratio=oov, multi_cov=0.05, top_maxsim=0.10,
                    top_bm25=40.0, confidence_score=0.26, is_cross_lingual=False,
                    unseen_mixed_terms=True))

    def test_strong_local_evidence_not_rejected_by_new_guard(self):
        self.assertFalse(should_abstain_from_retrieval(
            oov_ratio=0.10, multi_cov=0.60, top_maxsim=0.70,
            top_bm25=40.0, confidence_score=0.70, is_cross_lingual=False))

    def test_cross_language_policy_unchanged(self):
        self.assertFalse(should_abstain_from_retrieval(
            oov_ratio=0.40, multi_cov=0.05, top_maxsim=0.10,
            top_bm25=40.0, confidence_score=0.26, is_cross_lingual=True,
            unseen_mixed_terms=True))

    def test_multiple_missing_literal_terms_not_numeric_or_subword_artifacts(self):
        self.assertTrue(has_unseen_mixed_language_terms("設定 widget_alpha gadget_beta 16", {}))
        self.assertFalse(has_unseen_mixed_language_terms("設定 widget_alpha 16", {}))
        self.assertFalse(has_unseen_mixed_language_terms("設定 widget_alpha gadget_beta", {"widget_alpha": 2}))
        self.assertFalse(has_unseen_mixed_language_terms("configure widget_alpha gadget_beta", {}))
        self.assertFalse(has_unseen_mixed_language_terms("只含中文與 16 32", {}))

    def test_other_direct_queries_keep_existing_policy(self):
        self.assertFalse(should_abstain_from_retrieval(
            oov_ratio=0.40, multi_cov=0.05, top_maxsim=0.10,
            top_bm25=40.0, confidence_score=0.26, is_cross_lingual=False,
            unseen_mixed_terms=False))

    def test_existing_guards_remain(self):
        self.assertTrue(should_abstain_from_retrieval(
            oov_ratio=0.50, multi_cov=0.10, top_maxsim=0.60,
            top_bm25=50.0, confidence_score=0.55, is_cross_lingual=True))
        self.assertTrue(should_abstain_from_retrieval(
            oov_ratio=0.10, multi_cov=0.60, top_maxsim=0.10,
            top_bm25=10.0, confidence_score=0.30, is_cross_lingual=True))


class CorpusAbstentionRegression(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.engine = LibraryGraphRAGEngine(ROOT)
        cls.engine.build_index(save_json=False)

    def test_existing_unanswerable_holdout(self):
        # This is a corpus-dependent regression, not a universal denylist.
        # Reassess labels from actual evidence if future corpus adds answers.
        items = json.loads((ROOT / "tests/holdout_rag_benchmark.json").read_text(encoding="utf-8"))["queries"]
        for item in items:
            if not item.get("expect_abstain"):
                continue
            for mode in ("dense_only", "bm25_only", "hybrid_rrf"):
                with self.subTest(id=item["id"], mode=mode):
                    result = self.engine.search(query=item["query"], lang=item.get("target_lang") or item["lang"], mode=mode, top_k_init=30, top_k_final=5, expand_dag=True)
                    self.assertTrue(result["low_confidence_abstain"], result["confidence_score"])

    def test_direct_bilingual_supported_queries(self):
        for lang, query, lib in (
            ("zh", "奇異值分解 零空間 任務可識別性", "LIB-101"),
            ("en", "task identifiability null space pseudoinverse", "LIB-101"),
            ("zh", "量測溯源 公差 防護帶 消費者風險", "LIB-801"),
            ("en", "metrological traceability tolerance guard bands", "LIB-801"),
        ):
            with self.subTest(lang=lang, query=query):
                result = self.engine.search(query=query, lang=lang, mode="hybrid_rrf", top_k_final=5)
                self.assertFalse(result["low_confidence_abstain"], result["confidence_score"])
                self.assertIn(lib, [h["call_number"] for h in result["hits"]])


if __name__ == "__main__":
    unittest.main()
