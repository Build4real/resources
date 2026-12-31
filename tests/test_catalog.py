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

    def test_invalid_submission_window(self):
        self.data["opportunities"][0]["submission_start_utc"] = "2028-01-01T00:00:00Z"
        self.assertTrue(any("window" in e for e in validate(self.data, self.now)))


if __name__ == "__main__":
    unittest.main()
