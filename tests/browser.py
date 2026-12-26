"""Optional Chromium checks. Requires playwright and local Chromium."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import shutil,sys,os
root=Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ.get('PDA_BROWSER') or (None if os.environ.get('PDA_MANAGED') else shutil.which('chromium')),headless=True)
 for n,slug in enumerate(['restaurant','property-maintenance','garage-management']):
  p=browser.new_page()
  p.set_default_timeout(8000)
  errors=[]
  p.on('pageerror',lambda error:errors.append(str(error)))
  p.goto((root/'START.html').as_uri())
  p.locator('a').nth(n).click()
  p.wait_for_url('**/'+slug+'/index.html')
  loc=p.locator
  def click(s):loc(s).first.click()
  def count(k):assert loc('.ticket').count()==k,slug
  def stats():return loc('#stats strong').all_text_contents()
  count(8)
  for w in [1440,1366,1024,768,390,360]:
   p.set_viewport_size(dict(width=w,height=900))
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),(slug,w)
   assert loc('.ticket').evaluate_all('els=>els.every(x=>x.scrollWidth<=x.clientWidth+1)'),(slug,w,'ticket')
   click('#add')
   assert loc('dialog').evaluate('x=>x.scrollWidth<=x.clientWidth+1')
   p.keyboard.press('Escape')
   if w in (1366,390) and len(sys.argv)>1:p.screenshot(path=sys.argv[1]+slug+str(w)+'.png',full_page=True)
  initial=stats()
  loc('#search').fill('notfound');count(0);click('#clear')
  loc('#filter').select_option(index=1);count(5 if n==0 else 4);click('#clear')
  if n==0:click('[data-table]');count(2);click('#clear')
  loc('#who').select_option(index=1);count(2);click('#clear')
  click('#add');loc('#subject').fill('Sample 99')
  if n==0:
   loc('#amount').fill('6');click('#save');assert 'seats' in loc('#error').inner_text();loc('#amount').fill('2')
  loc('#hour').select_option('17:00' if n==0 else '09:00')
  click('#save');assert 'already booked' in loc('#error').inner_text()
  assert stats()==initial
  loc('#hour').select_option('22:00' if n==0 else '17:00');click('#save');count(9)
  assert int(stats()[1])==int(initial[1])+1
  loc('#search').fill('Sample 99');count(1);click('[data-edit]');loc('#subject').fill('Revision');click('#save')
  p.reload();loc('#search').fill('Revision');count(1)
  click('[data-next]');click('[data-next]');assert int(stats()[3])==int(initial[3])+1
  click('[data-edit]');click('#remove');click('#save');count(8);assert stats()==initial
  click('[data-next]');click('#reset');click('#save');p.reload();assert stats()==initial
  assert not errors,errors
  print(slug,'PASS',initial,flush=True)
  p.close()
 browser.close()
