"""Only permit reviewed public CSP digests that match the actual script."""
import base64
import hashlib
import json
import sys
from html.parser import HTMLParser
from pathlib import Path

root = Path(__file__).resolve().parents[1]
EXAMPLES = ("garage-management", "property-maintenance", "restaurant")


class ExampleParser(HTMLParser):
    """Read the toolkit's single, plain inline script and CSP meta element.

    This is a consistency check for our own static example files, not an HTML
    sanitizer. Reject ambiguous or unsupported layouts rather than widening
    the secret scanner exception.
    """

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.policy = None
        self.in_script = False
        self.script = None
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag == "meta":
            fields = dict(attrs)
            if (fields.get("http-equiv") or "").lower() == "content-security-policy":
                if (self.policy is not None or len(fields) != len(attrs)
                        or self.getpos()[0] != 2 or self.script is not None
                        or self.in_script or not fields.get("content")):
                    raise ValueError("Unexpected CSP meta layout")
                self.policy = fields["content"]
        elif tag == "script":
            if attrs or self.in_script or self.script is not None or self.policy is None:
                raise ValueError("Expected one plain inline script after CSP")
            self.in_script = True

    def handle_startendtag(self, tag, attrs):
        if tag == "script":
            raise ValueError("Self-closing script is not supported")
        self.handle_starttag(tag, attrs)

    def handle_data(self, data):
        if self.in_script:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if tag == "script":
            if not self.in_script:
                raise ValueError("Unexpected script end tag")
            self.script = "".join(self.parts)
            self.in_script = False


def reviewed_digest(html):
    parser = ExampleParser()
    parser.feed(html)
    parser.close()
    if parser.in_script or parser.script is None or parser.policy is None:
        raise ValueError("Missing or unclosed inline script or CSP")
    digest = "sha256-" + base64.b64encode(
        hashlib.sha256(parser.script.encode("utf8")).digest()).decode("ascii")
    script_sources = [
        tokens[1:] for directive in parser.policy.split(";")
        if (tokens := directive.split()) and tokens[0].lower() == "script-src"
    ]
    if script_sources != [[f"'{digest}'"]]:
        raise ValueError("CSP script-src must contain only the actual script digest")
    return hashlib.sha1(digest.encode("ascii")).hexdigest()


def allowed_digests(directory):
    allowed = {}
    for name in EXAMPLES:
        path = f"examples/{name}/index.html"
        allowed[path] = reviewed_digest((directory / path).read_text(encoding="utf8"))
    return allowed


def verify_findings(report, allowed):
    for path, findings in report["results"].items():
        for finding in findings:
            if (path not in allowed
                    or finding["type"] != "Base64 High Entropy String"
                    or finding["line_number"] != 2
                    or finding["hashed_secret"] != allowed[path]):
                raise ValueError(f"Unexpected finding: {path}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: secret_report.py /path/outside/project/report.json")
    report = json.loads(Path(sys.argv[1]).read_text(encoding="utf8"))
    verify_findings(report, allowed_digests(root))
    print("PASS: scan contains only verified public script integrity digests")
