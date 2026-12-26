from pathlib import Path
import json,runpy
base=Path(__file__).resolve().parents[1]
review=runpy.run_path(str(base/'skills/professional-demo-apps/scripts/workflow.py'))['review']
files=list((base/'industry-packs').glob('*.json'))
assert len(files)==5
for file in files:
 data=json.loads(file.read_text(encoding='utf8'))
 assert review(data)['handoff']['remote_permission'] is False
 assert len(set((r['hour'],r['unit']) for r in data['records']))==len(data['records'])
 page=base/'examples'/file.stem/'index.html'
 if data['ui']['idx']<3:
  body=page.read_text(encoding='utf8')
  assert json.JSONDecoder().raw_decode(body.split('const pack=')[1])[0]==data
  assert len(data['records'])==8
 print(file.stem,'PASS')
