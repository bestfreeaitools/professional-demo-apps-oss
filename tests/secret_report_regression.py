"""Regression coverage for the narrow CSP digest exception (stdlib only)."""
import base64
import hashlib
import runpy
import unittest
from pathlib import Path

root = Path(__file__).resolve().parents[1]
helper = runpy.run_path(str(root / "tests/secret_report.py"))
reviewed_digest = helper["reviewed_digest"]
verify_findings = helper["verify_findings"]
allowed_digests = helper["allowed_digests"]
SCRIPT = 'const value = "&amp; <tag>";\nconst n = 1;'
DIGEST = "sha256-" + base64.b64encode(hashlib.sha256(SCRIPT.encode()).digest()).decode()
HASH = hashlib.sha1(DIGEST.encode()).hexdigest()
PATH = "examples/restaurant/index.html"


def document(script=SCRIPT, tag="script", attrs="", policy=None):
    policy = policy if policy is not None else f"default-src 'none'; script-src '{DIGEST}'"
    return (f'<!doctype html>\n<meta http-equiv="Content-Security-Policy" content="{policy}">\n'
            f'<{tag}{attrs}>{script}</{tag}>')


class DigestTests(unittest.TestCase):
    def test_plain_script(self):
        self.assertEqual(reviewed_digest(document()), HASH)

    def test_uppercase_script(self):
        self.assertEqual(reviewed_digest(document(tag="SCRIPT")), HASH)

    def test_mixed_case_script(self):
        self.assertEqual(reviewed_digest(document(tag="ScRiPt").replace("</ScRiPt>", "</sCrIPt>")), HASH)

    def test_actual_examples(self):
        self.assertEqual(len(allowed_digests(root)), 3)

    def test_comments_not_scripts(self):
        self.assertEqual(reviewed_digest(document().replace("<script>", "<!-- <script>fake</script> -->\n<script>")), HASH)

    def test_altered_script(self):
        with self.assertRaises(ValueError):
            reviewed_digest(document(script=SCRIPT + " "))

    def test_second_script(self):
        with self.assertRaises(ValueError):
            reviewed_digest(document() + "<SCRIPT>other</SCRIPT>")

    def test_external_script(self):
        with self.assertRaises(ValueError):
            reviewed_digest(document(attrs=' src="other.js"'))

    def test_unclosed_script(self):
        with self.assertRaises(ValueError):
            reviewed_digest(document().replace("</script>", ""))

    def test_self_closing_script(self):
        with self.assertRaises(ValueError):
            reviewed_digest(document().replace("<script>", "<script/>"))

    def test_hash_outside_policy(self):
        with self.assertRaises(ValueError):
            reviewed_digest(document(policy="default-src 'none'") + f"<!-- '{DIGEST}' -->")

    def test_multiple_script_directives(self):
        with self.assertRaises(ValueError):
            reviewed_digest(document(policy=f"script-src '{DIGEST}'; script-src 'none'"))

    def test_unsafe_additional_source(self):
        with self.assertRaises(ValueError):
            reviewed_digest(document(policy=f"script-src '{DIGEST}' 'unsafe-inline'"))

    def test_duplicate_csp(self):
        with self.assertRaises(ValueError):
            reviewed_digest(document().replace("<script>", '<meta http-equiv="Content-Security-Policy" content="script-src none"><script>'))

    def test_moved_csp(self):
        with self.assertRaises(ValueError):
            reviewed_digest("\n" + document())


class FindingTests(unittest.TestCase):
    def check(self, path=PATH, **updates):
        finding = {"type": "Base64 High Entropy String", "line_number": 2, "hashed_secret": HASH}
        finding.update(updates)
        verify_findings({"results": {path: [finding]}}, {PATH: HASH})

    def test_exact_finding(self):
        self.check()

    def test_wrong_location(self):
        with self.assertRaises(ValueError):
            self.check(line_number=3)

    def test_wrong_path(self):
        with self.assertRaises(ValueError):
            self.check(path="other.html")

    def test_wrong_type(self):
        with self.assertRaises(ValueError):
            self.check(type="Private Key")

    def test_wrong_hash(self):
        with self.assertRaises(ValueError):
            self.check(hashed_secret=hashlib.sha1(b"unrelated public digest").hexdigest())


if __name__ == "__main__":
    unittest.main()
