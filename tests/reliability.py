import json,subprocess,sys,tempfile,unittest,runpy
from pathlib import Path
root=Path(__file__).resolve().parents[1]
skill=root/'skills/professional-demo-apps'
script=skill/'scripts/workflow.py'
review=runpy.run_path(str(script))['review']
class Reliability(unittest.TestCase):
    def setUp(self):
        self.d=json.loads((skill/'assets/garage.json').read_bytes())
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.file=Path(self.tmp.name)/'test input.json'
    def cli(self,raw,ok=False):
        self.file.write_bytes(raw)
        p=subprocess.run([sys.executable,'-I',script,self.file],capture_output=True,timeout=5)
        self.assertEqual(p.returncode,0 if ok else 1)
        self.assertNotIn(b'Traceback',p.stderr)
        if not ok:self.assertFalse(p.stdout)
        self.assertEqual(self.file.read_bytes(),raw)
    def test_duplicate(self):
        self.cli(b'{"synthetic":false,'+json.dumps(self.d).encode()[1:])
    def test_bom(self):self.cli(json.dumps(self.d).encode('utf-8-sig'),True)
    def test_nan(self):self.cli(b'{"extra":NaN,'+json.dumps(self.d).encode()[1:])
    def test_unicode(self):
        self.d['project']='डेमो • 試験'
        self.cli(json.dumps(self.d,ensure_ascii=False).encode(),True)
    def test_invalid_bytes(self):self.cli(bytes([255]))
    def test_state_spacing(self):
        self.d['flows'][0]['end']=' Requested '
        with self.assertRaises(ValueError): review(self.d)
    def test_incomplete_after_gate(self):
        del self.d['checks']
        self.assertEqual(review(self.d,'data')['data']['total'],3)
        with self.assertRaises(ValueError):review(self.d)
    def test_shared_screen(self):
        self.d["flows"].append(dict(self.d["flows"][0]))
        self.assertEqual(review(self.d)["build"].count("Bay calendar"),1)
    def test_replay(self):
        self.d['feedback'].append(dict(self.d['feedback'][0],priority='P0'))
        a=json.dumps(self.d)
        r=review(self.d)
        self.assertEqual(r['feedback'][0]['priority'],'P0')
        self.assertEqual(r,review(self.d))
        self.assertEqual(a,json.dumps(self.d))
    def test_evidence(self):
        self.d['research']=[dict(basis='fact',date='2024-02-29',source='https://example.org/',claim='Fixture')]
        review(self.d)
        for field,value in [('date','2025-02-29'),('date','20240229'),('source','https://'),('source','https://a b/'),('source','https://example.org:65536'),('source','file:///local')]:
            with self.subTest(value=value):
                row=self.d['research'][0]
                before=row[field]
                row[field]=value
                with self.assertRaises(ValueError):review(self.d)
                row[field]=before
    def test_integrity(self):
        import shutil
        dest=Path(self.tmp.name)/'copy'
        shutil.copytree(root,dest,ignore=shutil.ignore_patterns('.git'))
        def verify(code):
            p=subprocess.run([sys.executable,'-I',dest/'validate.py'],capture_output=True)
            self.assertEqual(p.returncode,code)
        verify(0)
        bad=dest/'extra.txt'
        bad.touch()
        verify(1)
        bad.unlink()
        (dest/'README.md').write_text('tampered')
        verify(1)
if __name__=='__main__':unittest.main()
