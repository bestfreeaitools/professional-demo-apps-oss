"""Print candidate checksums for the existing inventory and named additions. Never writes files."""
from pathlib import Path
import sys,hashlib
root=Path(__file__).resolve().parents[1]
names={line.split('  ',1)[1] for line in (root/'SHA256SUMS').read_text().splitlines()}
for name in sys.argv[1:]:
    if name.startswith('-'):
        names.remove(name[1:])
    else:
        names.add(name)
for name in sorted(names):
    p=root/name
    if (not p.resolve().is_relative_to(root) or '.git' in p.parts or
        name=='SHA256SUMS' or not p.is_file() or p.is_symlink() or
        p.relative_to(root).as_posix()!=name or any(c in name for c in '\r\n')):
        sys.exit('Review the path list')
    print(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+name)
