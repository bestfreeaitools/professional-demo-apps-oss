"""Only permit reviewed public CSP digests that match the actual script."""
import base64
import hashlib
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
allowed = {}
for name in ("garage-management", "property-maintenance", "restaurant"):
    path = f"examples/{name}/index.html"
    html = (root / path).read_text(encoding="utf8")
    script, = re.findall(r"<script>(.*?)</script>", html, re.S)
    digest = "sha256-" + base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
    assert f"'{digest}'" in html, path
    allowed[path] = hashlib.sha1(digest.encode()).hexdigest()
report = json.loads(Path(sys.argv[1]).read_text())
for path, findings in report["results"].items():
    for finding in findings:
        assert (finding["type"] == "Base64 High Entropy String"
                and finding["line_number"] == 2
                and finding["hashed_secret"] == allowed.get(path)), f"Unexpected finding: {path}"
print("PASS: scan contains only verified public script integrity digests")
