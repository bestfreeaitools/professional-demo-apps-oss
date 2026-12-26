"""Check local Markdown references, gallery dimensions and template layout."""
from pathlib import Path
import re,struct
root=Path(__file__).resolve().parents[1]
links=0
for p in root.rglob('*.md'):
    if '.git' in p.parts: continue
    body=p.read_text(encoding='utf8')
    for link in re.findall(r'!?\[[^\]\n]*\]\(([^)]+)\)',body):
        if link.startswith(('https://','http://','#')):continue
        target=(p.parent/link.split('#')[0]).resolve()
        assert target.is_relative_to(root) and target.exists(),(p,link)
        links+=1
gallery=(root/'docs/gallery.md').read_text()
for name in ['garage-management','property-maintenance','restaurant']:
    for suffix,size in [('',(1440,900)),('-mobile',(390,844))]:
        rel=f'screenshots/{name}{suffix}.png'
        b=(root/'docs'/rel).read_bytes()
        assert rel in gallery and b.startswith(b'\x89PNG') and struct.unpack('>II',b[16:24])==size
for name in ('bug','feature'):
    head=(root/'.github/ISSUE_TEMPLATE'/f'{name}.md').read_text().split('---')[1]
    assert 'name: ' in head and 'about: ' in head
version=re.search(r'version: "([^"]+)"',(root/'skills/professional-demo-apps/SKILL.md').read_text()).group(1)
for name in ['README.md','RELEASE.md','CHANGELOG.md','TEST-REPORT.md']:
    assert version in (root/name).read_text(encoding='utf8')
assert f'Professional Demo Apps / {version}' in (root/'START.html').read_text(encoding='utf8')
print('PASS',links,'local Markdown references, six gallery images, templates and release version')
