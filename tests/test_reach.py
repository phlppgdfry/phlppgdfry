import copy
import tempfile
from pathlib import Path
import unittest
from unittest.mock import patch

from scripts import measure_reach as reach


def repo(name, stars=0, **extra):
    return {"id": name, "name": name.split("/")[1], "full_name": name,
            "owner": {"login": name.split("/")[0]}, "stargazers_count": stars,
            "private": False, "fork": False, "archived": False, **extra}


class ReachTests(unittest.TestCase):
    def test_collection_counts_each_upstream_once_and_filters_private_and_own(self):
        def fake(path):
            if path == "users/phlppgdfry":
                return {"followers": 18}
            if path.startswith("users/phlppgdfry/repos?"):
                return [repo("phlppgdfry/tool", 5), repo("phlppgdfry/secret", 90, private=True),
                        repo("phlppgdfry/fork", 2, fork=True)]
            if path == "repos/team/tool":
                return repo("team/tool", 100)
            self.fail(path)
        items = [{"repository_url": "https://api.github.com/repos/" + name} for name in
                 ["team/tool", "team/tool", "phlppgdfry/tool", "octocat/Spoon-Knife"]]
        with patch.object(reach, "api", side_effect=fake), patch.object(reach, "search_merged", return_value=items):
            snapshot = reach.collect()
        self.assertEqual(snapshot["public_owned_repository_stars"], 7)
        self.assertEqual(snapshot["merged_upstream_prs"], 2)
        self.assertEqual(snapshot["unique_upstream_repository_stars"], 100)
        self.assertEqual(snapshot["unique_upstream_repositories"], 1)

    def test_search_paginates_and_deduplicates(self):
        first = [{"id": n} for n in range(100)]
        second = [{"id": 99}, {"id": 100}]
        with patch.object(reach, "api", side_effect=[
            {"total_count": 101, "incomplete_results": False, "items": first},
            {"total_count": 101, "incomplete_results": False, "items": second},
        ]) as api:
            self.assertEqual(len(reach.search_merged()), 101)
            self.assertIn("page=2", api.call_args.args[0])

    def test_search_rejects_truncation_incomplete_and_missing_matches(self):
        for response in [
            {"total_count": 1001, "incomplete_results": False, "items": []},
            {"total_count": 1, "incomplete_results": True, "items": []},
            {"total_count": 1, "incomplete_results": False, "items": []},
        ]:
            with self.subTest(response=response), patch.object(reach, "api", return_value=response):
                with self.assertRaises(ValueError):
                    reach.search_merged()

    def test_failed_collection_preserves_snapshot_and_report(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "REACH.md").write_text("previous report")
            with patch.object(reach, "ROOT", root), patch.object(reach, "collect", side_effect=RuntimeError("offline")):
                with self.assertRaises(RuntimeError):
                    reach.main()
            self.assertEqual((root / "REACH.md").read_text(), "previous report")
            self.assertFalse((root / "data").exists())

    def test_comparison_uses_an_earlier_day_not_the_same_day(self):
        snapshot = {"collected_at": "2026-12-22T10:00:00+00:00", "followers": 18,
                    "public_owned_repository_stars": 42, "merged_upstream_prs": 9,
                    "unique_upstream_repositories": 4, "unique_upstream_repository_stars": 4905,
                    "owned_repositories": [], "upstream_repositories": []}
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            with patch.object(reach, "ROOT", root), patch.object(reach, "collect", return_value=snapshot):
                reach.main()
                reach.main()
            self.assertIn("first snapshot; no comparison yet", (root / "REACH.md").read_text())
        previous = copy.deepcopy(snapshot)
        previous["followers"] = 20
        self.assertIn("| Followers | 18 | -2 |", reach.render(snapshot, previous))


if __name__ == "__main__":
    unittest.main()
