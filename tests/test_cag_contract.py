"""CAG compiler contract tests; no model inference or cache execution."""
import json
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from library_rag import LibraryGraphRAGEngine


class CAGContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.engine = LibraryGraphRAGEngine(ROOT)
        cls.engine.build_index(save_json=False)

    def test_valid_bilingual_topology_and_estimate(self):
        for target in ("LIB-101", "LIB-301", "LIB-603", "LIB-801", "LIB-907"):
            for lang in ("zh", "en"):
                for mode in ("compact", "full"):
                    with self.subTest(target=target, lang=lang, mode=mode):
                        b = self.engine.compile_cag_bundle([target.lower()], lang, mode)
                        order = b["topological_subgraph_order"]
                        self.assertIn(target, order)
                        self.assertEqual(len(order), len(set(order)))
                        for n in order:
                            for p in self.engine.dag_prereqs[n]:
                                self.assertLess(order.index(p), order.index(n))
                        self.assertGreater(b["estimated_tokens"], 0)
                        self.assertEqual(b["llama3_8b_fp16_kv_cache_gb"],
                                         round(b["estimated_tokens"] * 131072 / 1024**3, 4))
                        self.assertFalse(b["cache_materialized"])
                        self.assertTrue(b["routing_is_heuristic"])
                        self.assertIn("lexical", b["token_count_method"])
                        self.assertEqual(b["bundle_scope"], "rules_and_titles_only" if mode == "compact" else "source_documents")

    def test_unknown_and_malformed_targets_rejected(self):
        for targets in ([], ["LIB-999"], ["LIB-101","LIB-999"], ["not-a-lib"], [123], "LIB-101"):
            with self.subTest(targets=targets), self.assertRaises(ValueError):
                self.engine.compile_cag_bundle(targets)

    def test_invalid_language_and_mode_rejected(self):
        for lang, mode in (("invalid", "full"), ("en", "invalid")):
            with self.subTest(lang=lang, mode=mode), self.assertRaises(ValueError):
                self.engine.compile_cag_bundle(["LIB-101"], lang, mode)

    def test_missing_source_and_compact_rules_rejected(self):
        with patch.dict(self.engine.volume_files, {("LIB-101","zh"): None}):
            with self.assertRaises(ValueError):
                self.engine.compile_cag_bundle(["LIB-101"], "zh", "full")
        with patch.dict(self.engine.volume_rules, {("LIB-101","zh"): []}):
            with self.assertRaises(ValueError):
                self.engine.compile_cag_bundle(["LIB-101"], "zh", "compact")

    def test_cli_unknown_target_nonzero(self):
        p = subprocess.run([sys.executable, str(ROOT/"scripts/library_rag.py"), "compile-cag", "LIB-999"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(p.returncode, 2)
        self.assertIn("Unknown CAG call numbers", p.stderr)

    def test_mcp_unknown_target_returns_error(self):
        request = {"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"library_compile_cag","arguments":{"call_numbers":["LIB-101","LIB-999"]}}}
        p = subprocess.run([sys.executable, str(ROOT/"scripts/library_rag.py"), "--mcp"], cwd=ROOT, input=json.dumps(request)+"\n", capture_output=True, text=True, timeout=30)
        self.assertEqual(p.returncode, 0, p.stderr)
        response = json.loads(p.stdout.strip().splitlines()[-1])
        self.assertTrue(response["result"]["isError"])
        self.assertIn("Unknown CAG call numbers", response["result"]["content"][0]["text"])


if __name__ == "__main__":
    unittest.main()
