"""Read-only package checks. Run on an extracted review bundle."""
import hashlib
from pathlib import Path
import re

root = Path(__file__).resolve().parent
skill = root / "skills/professional-demo-apps"

def require(ok, message):
    if not ok:
        raise SystemExit(message)

paths = [p for p in root.rglob("*") if p.relative_to(root).parts[0] != ".git"]
require(not any(p.is_symlink() for p in paths), "Symlink found")
files = {p.relative_to(root).as_posix(): p for p in paths if p.is_file()}
expected = {}
for line in files["SHA256SUMS"].read_text().splitlines():
    digest, name = line.split("  ", 1)
    require(name not in expected, "Duplicate path")
    expected[name] = digest
require(set(files) == set(expected) | {"SHA256SUMS"}, "Unexpected or missing file")
for name, digest in expected.items():
    require(hashlib.sha256(files[name].read_bytes()).hexdigest() == digest, "Changed: " + name)
require((skill/"LICENSE").read_bytes() == (root/"LICENSE").read_bytes(), "License mismatch")
require(len(list(root.rglob("SKILL.md"))) == 1, "Duplicate skill")
body = (skill/"SKILL.md").read_text(encoding="utf-8")
for marker in ("name: professional-demo-apps", "Planning is read-only", "distinct explicit authority", "untrusted data"):
    require(marker in body, "Missing guard or metadata")
links = re.findall(r'\]\(([^)]+)\)', body)
require(len(set(links)) == 15, "Resource count")
for link in links:
    target = (skill/link).resolve()
    require(target.is_relative_to(skill) and target.is_file(), "Invalid skill resource")
print("PASS: inventory, checksums, licenses, skill markers and 15 resources")
