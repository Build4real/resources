import copy
import datetime as dt
import unittest

from scripts.catalog import as_of_status, load_catalog, utc_datetime, validate


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.data = load_catalog()
        self.now = utc_datetime("2027-01-01T07:00:00Z")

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

    def test_stage_specific_boundaries(self):
        registration = "2026-12-31T18:29:00Z"
        submission = "2027-01-07T18:29:00Z"
        event = dict(status="open", deadline_kind="registration",
                     deadline_utc=registration, registration_deadline_utc=registration,
                     submission_deadline_utc=submission)
        reg = utc_datetime(registration)
        sub = utc_datetime(submission)
        second = dt.timedelta(seconds=1)
        self.assertEqual(as_of_status(event, reg-second), "registration-listed")
        self.assertEqual(as_of_status(event, reg), "registration-closed-submission-ahead")
        self.assertEqual(as_of_status(event, sub-second), "registration-closed-submission-ahead")
        self.assertEqual(as_of_status(event, sub), "submission-closed")
        self.assertEqual(as_of_status(dict(event, submission_deadline_utc=None), reg), "registration-closed")
        self.assertEqual(as_of_status(dict(event, deadline_kind="registration-and-submission", submission_deadline_utc=registration), reg), "submission-closed")
        self.assertEqual(as_of_status(dict(event,status="closed"), sub), "closed")
        self.assertEqual(as_of_status(dict(event,status="unconfirmed"), reg), "verify")
        foss = next(e for e in self.data["opportunities"] if e["id"] == "foss-hack-2027")
        self.assertEqual(as_of_status(foss, self.now), "upcoming")
        self.assertEqual(as_of_status(foss, utc_datetime(foss["submission_deadline_utc"])), "submission-closed")
        future = next(e for e in self.data["opportunities"] if e["id"] == "future-agi-hacks")
        self.assertEqual(as_of_status(future, self.now), "verify")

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


    def test_agent_interop_modules_preserve_distinct_scopes_and_dependencies(self):
        modules = {m["id"]: m for m in self.data["curriculum"]}
        self.assertEqual(modules["learn-agents-md"]["level"], "beginner")
        self.assertEqual(modules["learn-agent-skills"]["level"], "intermediate")
        self.assertIn("learn-mcp-foundations", modules["learn-mcp"]["prerequisites"])
        self.assertIn("learn-agent-skills", modules["learn-skills-over-mcp"]["prerequisites"])
        self.assertIn("learn-harness-sandbox", modules["learn-skills-over-mcp"]["prerequisites"])
        self.assertIn("learn-agent-evals", modules["learn-agent-skill-evals"]["prerequisites"])
        self.assertTrue(set(modules["learn-a2a"]["problem_ids"]).isdisjoint(modules["learn-mcp"]["problem_ids"]))
        self.assertTrue(any(r["id"] == "mcp-skills-builder" for r in self.data["roadmaps"]))

    def test_agent_tools_distinguish_project_and_service_terms(self):
        resources = {r["id"]: r for r in self.data["resources"]}
        for ident in ("mcp-typescript", "mcp-inspector", "mcp-registry", "mcp-ext-apps"):
            with self.subTest(ident=ident):
                self.assertEqual(resources[ident]["access"], "open-source")
                self.assertIn("Apache-2.0", resources[ident]["license"])
                self.assertIn("MIT", resources[ident]["license"])
        self.assertEqual(resources["mcp-ext-skills"]["license"], "Apache-2.0")
        self.assertEqual(resources["agent-skills-spec"]["license"], "Apache-2.0")
        self.assertEqual(resources["agents-md"]["license"], "MIT")
        self.assertNotEqual(resources["github-pages"]["access"], "open-source")


if __name__ == "__main__":
    unittest.main()
