"""Checks for malformed persisted records, literal labels and blocked external requests."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os,shutil
root=Path(__file__).resolve().parents[1]
with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.environ.get('PDA_BROWSER') or (None if os.environ.get('PDA_MANAGED') else shutil.which('chromium')))
    for i,slug in enumerate(['restaurant','property-maintenance','garage-management']):
        p=b.new_page()
        p.goto((root/'examples'/slug/'index.html').as_uri())
        # Deliberately corrupt two records, retaining distinct IDs.
        p.evaluate("""() => {let a=structuredClone(pack.records); a[1].unit=a[0].unit; a[1].hour=a[0].hour; a[0].label='corrupt record';localStorage.setItem(key,JSON.stringify(a))}""")
        p.reload()
        assert 'Invalid saved' in p.locator('#msg').inner_text()
        assert 'corrupt record' not in p.locator('#list').inner_text()
        p.locator('#add').click()
        p.locator('#subject').fill('<img src=x onerror=alert(1)>')
        p.locator('#hour').select_option('22:00' if i==0 else '17:00')
        p.locator('#save').click()
        assert '<img src=x' in p.locator('#list').inner_text()
        assert p.locator('#list img').count()==0
        assert p.evaluate("async()=>{const blocked=new Promise(resolve=>{document.addEventListener('securitypolicyviolation',e=>resolve(e.violatedDirective==='connect-src'),{once:true});setTimeout(()=>resolve(false),2000)});try{await fetch('https://example.invalid/')}catch{}return await blocked}")
        assert p.locator('meta[http-equiv="Content-Security-Policy"]').count()==1
        p.close();print(slug,'security checks PASS')
    b.close()
