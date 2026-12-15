"""Failure-mode regression for the bounded Pages metadata guard."""
import copy
import sys
import unittest
from pathlib import Path
from urllib.error import HTTPError, URLError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from pages_artifact_guard import GuardError, wait_for_artifact

NAME = "github-pages-42-2"
SHA = "a" * 40
ITEM = {"id": 7, "name": NAME, "expired": False, "size_in_bytes": 123,
        "workflow_run": {"id": 42, "head_sha": SHA}}


def payload(*items):
    return {"total_count": len(items), "artifacts": list(items)}


class PagesArtifactGuardTests(unittest.TestCase):
    def run_guard(self, values):
        calls = []
        delays = []
        items = iter(values)

        def fetch():
            calls.append(1)
            result = next(items)
            if isinstance(result, Exception):
                raise result
            return result

        wait_for_artifact(fetch, NAME, 7, 42, SHA, sleep=delays.append, delays=(0, 1, 2))
        return len(calls), delays

    def test_normal(self):
        self.assertEqual(self.run_guard([payload(ITEM)]), (1, []))

    def test_visibility_delay(self):
        self.assertEqual(self.run_guard([payload(), payload(), payload(ITEM)]), (3, [1, 2]))

    def test_bounded_timeout(self):
        with self.assertRaisesRegex(GuardError, "bounded"):
            self.run_guard([payload(), payload(), payload()])

    def test_duplicates_fail_closed(self):
        with self.assertRaisesRegex(GuardError, "Duplicate"):
            self.run_guard([payload(ITEM, ITEM)])

    def test_wrong_id_or_name(self):
        for key, value in (("id", 8), ("name", "github-pages-42-1")):
            with self.subTest(key=key):
                item = dict(ITEM, **{key: value})
                with self.assertRaisesRegex(GuardError, "identity"):
                    self.run_guard([payload(item)])

    def test_wrong_run_or_revision(self):
        for key, value in (("id", 43), ("head_sha", "b" * 40)):
            with self.subTest(key=key):
                item = copy.deepcopy(ITEM)
                item["workflow_run"][key] = value
                with self.assertRaisesRegex(GuardError, "source"):
                    self.run_guard([payload(item)])

    def test_expired_or_empty(self):
        for key, value in (("expired", True), ("size_in_bytes", 0)):
            with self.subTest(key=key):
                with self.assertRaisesRegex(GuardError, "expired"):
                    self.run_guard([payload(dict(ITEM, **{key: value}))])

    def test_permission_and_rate_limit_fail_without_retry(self):
        for code in (401, 403, 429):
            with self.subTest(code=code):
                with self.assertRaisesRegex(GuardError, str(code)):
                    self.run_guard([HTTPError("https://api.github.com", code, "", {}, None)])

    def test_transient_errors_bounded(self):
        self.assertEqual(self.run_guard([URLError("network"), HTTPError("https://api.github.com", 503, "", {}, None), payload(ITEM)]), (3, [1, 2]))

    def test_invalid_or_incomplete_response(self):
        for data in ([], {"total_count": 2, "artifacts": [ITEM]}):
            with self.subTest(data=data):
                with self.assertRaises(GuardError):
                    self.run_guard([data])


if __name__ == "__main__":
    unittest.main()
