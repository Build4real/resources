import copy
import datetime as dt
import unittest

from scripts.catalog import as_of_status, load_catalog, utc_datetime, validate


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.data = load_catalog()
        self.now = utc_datetime("2026-12-31T07:00:00Z")

    def test_seed_valid(self):
        self.assertEqual(validate(self.data, self.now), [])

    def test_duplicate_slug(self):
        self.data["resources"].append(copy.deepcopy(self.data["resources"][0]))
        self.assertTrue(any("duplicate slug" in e for e in validate(self.data, self.now)))

    def test_reject_cleartext_and_credentials(self):
        self.data["opportunities"][0]["registration_url"] = "http://example.org"
        self.data["resources"][0]["source_url"] = "https://secret@example.org"
        self.assertEqual(len(validate(self.data, self.now)), 2)

    def test_future_verification(self):
        self.data["resources"][0]["source_checked_at"] = "2030-01-01"
        self.assertTrue(any("future" in e for e in validate(self.data, self.now)))

    def test_license_required(self):
        self.data["resources"][0]["license"] = None
        self.assertTrue(any("license" in e for e in validate(self.data, self.now)))

    def test_deadline_and_future_submission_window(self):
        upcoming = next(e for e in self.data["opportunities"] if e["status"] == "upcoming")
        self.assertEqual(as_of_status(upcoming, self.now), "upcoming")
        self.assertEqual(as_of_status(upcoming, utc_datetime(upcoming["submission_start_utc"])), "open")
        closed = dict(upcoming, status="closed")
        self.assertEqual(as_of_status(closed, self.now), "closed")
        self.assertEqual(as_of_status(upcoming, utc_datetime(upcoming["deadline_utc"])), "expired")
        self.assertEqual(as_of_status(self.data["opportunities"][0], self.now), "open")

    def test_unknown_deadline_no_invented_timestamp(self):
        event = next(e for e in self.data["opportunities"] if e["deadline_utc"] is None)
        self.assertEqual(as_of_status(event, utc_datetime("2030-01-01T00:00:00Z")), "verify")
        self.assertEqual(validate(self.data, self.now), [])
        event["deadline_utc"] = "2027-01-20"
        self.assertTrue(any("UTC timestamp" in e for e in validate(self.data, self.now)))

    def test_provenance_and_issue_links(self):
        problem = next(p for p in self.data["problem_statements"] if "issue_url" in p)
        problem["source_kind"] = "official"
        problem["issue_url"] = "https://github.com/Other/repo/issues/1"
        problem["acceptance"] = []
        errors = validate(self.data, self.now)
        self.assertEqual(len(errors), 3)

    def test_invalid_challenge_source(self):
        event = self.data["opportunities"][0]
        event["challenge_status"] = "invented"
        event["challenge_source_url"] = "javascript:alert(1)"
        event["challenge_links"] = None
        self.assertEqual(len(validate(self.data, self.now)), 3)

    def test_curriculum_prerequisite_order_and_level(self):
        beginner = self.data["curriculum"][0]
        beginner["prerequisites"] = [beginner["id"], "nonexistent"]
        self.assertEqual(sum("prerequisite must be" in e for e in validate(self.data, self.now)), 2)
        beginner["prerequisites"] = []
        last = self.data["curriculum"][-1]
        last["level"] = "beginner"
        self.assertTrue(any("prerequisite level exceeds" in e for e in validate(self.data, self.now)))

    def test_curriculum_problem_refs_and_artifact(self):
        module = self.data["curriculum"][0]
        module["problem_ids"] = ["missing"]
        module["deliverable"] = ""
        module["acceptance"] = ["one only"]
        self.assertEqual(len(validate(self.data, self.now)), 3)

    def test_curriculum_references_and_issue_urls(self):
        module = self.data["curriculum"][0]
        module["references"] = [{"name": "bad", "url": "http://example.org"}]
        module["issue_url"] = "https://github.com/Other/repo/issues/1"
        self.assertEqual(len(validate(self.data, self.now)), 2)

    def test_invalid_submission_window(self):
        self.data["opportunities"][0]["submission_start_utc"] = "2028-01-01T00:00:00Z"
        self.assertTrue(any("window" in e for e in validate(self.data, self.now)))


if __name__ == "__main__":
    unittest.main()
