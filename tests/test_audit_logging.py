
import unittest
import json
import tempfile
from pathlib import Path
from app.audit_logger import log_event


class TestAuditLogging(unittest.TestCase):

    def test_required_events(self):
        events = [
            "USER_REQUEST_RECEIVED",
            "PII_MASKED",
            "HUMAN_REVIEW_REQUESTED",
            "AI_RESPONSE_GENERATED",
            "GOVERNANCE_CONTROL_TRIGGERED"
        ]

        with tempfile.TemporaryDirectory() as folder:
            log_file = Path(folder) / "test.log"

            for event in events:
                log_event(event, log_file)

            with open(log_file, encoding="utf-8") as file:
                records = [
                    json.loads(line) for line in file
                ]

            self.assertEqual(len(records), len(events))

            for record, event in zip(records, events):
                self.assertEqual(record["event_type"], event)
                self.assertIn("timestamp", record)
                self.assertEqual(
                    set(record.keys()),
                    {"timestamp", "event_type"}
                )


if __name__ == "__main__":
    unittest.main()
