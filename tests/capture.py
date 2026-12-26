"""Capture the fictional initial day and mobile conflict states. Supply a new output directory."""
import os,sys,shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
out=Path(sys.argv[1])
out.mkdir(parents=True,exist_ok=False)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('PDA_BROWSER') or shutil.which('chromium'))
    for i,slug in enumerate(['restaurant','property-maintenance','garage-management']):
        for mobile in (False,True):
            p=b.new_page(viewport=dict(width=390 if mobile else 1440,height=844 if mobile else 900),locale='en-GB')
            p.goto((root/'examples'/slug/'index.html').as_uri())
            assert p.locator('.ticket').count()==8
            if mobile:
                p.locator('#add').click()
                p.locator('#subject').fill(['Rowan','Window repair · Hill 12','Lyra · Tyres'][i])
                p.locator('#hour').select_option('17:00' if i==0 else '09:00')
                p.locator('#save').click()
                assert 'already booked' in p.locator('#error').inner_text()
            p.mouse.move(0,0)
            p.screenshot(path=out/(slug+('-mobile' if mobile else '')+'.png'),animations='disabled',caret='hide')
            p.close()
    b.close()
