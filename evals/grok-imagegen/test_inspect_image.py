"""Offline regression checks for the evidence reported by the C2PA reader."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "skills/media/grok-imagegen/scripts"))
from inspect_image import summarize


class CreationEvidence(unittest.TestCase):
    def setUp(self):
        # Relevant fields from the Grok Build JPEG, without the user's image.
        self.checks = {
            "success": [{"code": "claimSignature.validated"}, {"code": "assertion.dataHash.match"}],
            "failure": [{"code": "signingCredential.untrusted"}],
        }
        self.action = {"action": "c2pa.created", "softwareAgent": "Grok Imagine"}
        self.report = {
            "validation_state": "Valid",
            "validation_results": {"activeManifest": self.checks},
            "active_manifest": "output",
            "manifests": {"output": {
                "signature_info": {"common_name": "xAI Grok Imagine"},
                "assertions": [{"label": "c2pa.actions.v2", "data": {"actions": [self.action]}}],
            }},
        }

    def test_self_signed_creation(self):
        result = summarize(self.report)
        self.assertTrue(result["integrity_valid"])
        self.assertFalse(result["signer_trusted"])
        self.assertEqual(result["created_by"], ["Grok Imagine"])

    def test_incomplete_evidence(self):
        self.assertFalse(summarize({})["integrity_valid"])
        self.checks["success"].pop()
        self.assertEqual(summarize(self.report)["created_by"], [])

    def test_conflicting_validation_results(self):
        self.checks["failure"].append({"code": "assertion.dataHash.mismatch"})
        self.assertEqual(summarize(self.report)["created_by"], [])
        self.assertFalse(summarize(self.report)["integrity_valid"])

    def test_editor_and_signer_do_not_identify_creator(self):
        self.action["action"] = "c2pa.edited"
        self.assertEqual(summarize(self.report)["created_by"], [])

    def test_different_creator_is_preserved(self):
        self.action["softwareAgent"] = {"name": "Other generator"}
        self.assertEqual(summarize(self.report)["created_by"], ["Other generator"])


if __name__ == "__main__":
    unittest.main()
