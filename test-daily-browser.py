from playwright.sync_api import sync_playwright
from pathlib import Path
from datetime import datetime
import json,re,base64,os,shutil,tempfile
root=Path(__file__).resolve().parent
h=(root/'index.html').read_text();h=re.sub(r'<script src="[^"]+"></script>','',h);h=re.sub(r'<link[^>]+>','',h);h=h.replace('</head>','<style>'+(root/'style.css').read_text()+'</style></head>');h=h.replace('src="icon-192.png"','src="data:image/png;base64,'+base64.b64encode((root/'icon-192.png').read_bytes()).decode()+'"')
KEY='my-truck-trip-approved-v1';output=Path(os.environ.get('TRUCK_TEST_OUTPUT',tempfile.gettempdir()));output.mkdir(parents=True,exist_ok=True)
records=[{'id':'a','date':'2026-12-01','order':1,'from':'Sample A','to':'Sample B','count':1,'remarks':''},{'id':'b','date':'2026-12-01','order':2,'from':'Sample C','to':'Sample D','count':1,'remarks':''},{'id':'c','date':'2026-11-30','order':1,'from':'Older A','to':'Older B','count':1,'remarks':''}]
seed={'records':records,'customers':[],'aliases':[],'theme':'light','draft':None,'work':{'start':'2026-11-30','days':{},'lastBackup':None}}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),args=['--no-sandbox']);page=b.new_page(viewport={'width':390,'height':844},timezone_id='Asia/Kuala_Lumpur');errors=[];dialogs=[];accept=[False];page.on('pageerror',lambda e:errors.append(str(e)))
 def handle(d):
  dialogs.append(d.message);d.accept() if accept[0] else d.dismiss()
 page.on('dialog',handle);page.set_content(h);page.clock.install(time=datetime.fromisoformat('2026-12-01T21:59:55+08:00'));page.evaluate('''([key,old])=>{const data={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>data[k]??null,setItem:(k,v)=>data[k]=String(v)}});localStorage.setItem(key,JSON.stringify(old))}''',[KEY,seed])
 for f in ['core.js','work.js','app.js']:page.add_script_tag(content=(root/f).read_text())
 def state():return page.evaluate(f"JSON.parse(localStorage.getItem('{KEY}'))")
 def clock(s):page.clock.set_fixed_time(datetime.fromisoformat(s));page.evaluate("window.dispatchEvent(new Event('focus'))")
 def counter():return page.locator('#workStats > div').filter(has=page.locator('small',has_text=re.compile('^Unconfirmed$'))).locator('strong').inner_text()
 def draft(active):assert page.locator('#draftNotice').evaluate('e=>!e.hidden')==active
 def simplified():
  assert page.locator('#readiness,#readinessDate,#readinessBar,#readinessDraft,#readinessText').count()==0
  assert page.get_by_text('Daily trip readiness',exact=True).count()==0
  assert page.locator('#homeReport').is_visible()
  assert page.locator('#homeReport').inner_text()=='View report'
  assert page.locator('#homeReport').evaluate("e=>e.parentElement.id==='home'")
 simplified();page.locator('#homeReport').click();assert page.locator('#report').is_visible();page.locator('#homeNav').click();simplified()
 def field(k):return page.locator(f'#review [aria-label="Trip 1 {k}"]')
 draft(False);assert counter()=='0';assert page.locator('#outstandingCount').inner_text()=='1';page.locator('#month').evaluate("e=>{e.value='2026-11';e.dispatchEvent(new Event('change'))}");assert counter()=='1';page.locator('#month').evaluate("e=>{e.value='2026-12';e.dispatchEvent(new Event('change'))}");assert counter()=='0'
 page.locator('#manualNav').click();assert page.locator('#savedTripsTitle').inner_text()=='Saved trips (2)';assert page.locator('#savedTripsList .savedTrip').count()==2;assert field('from').input_value()==''
 page.screenshot(path=str(output/'V1.2.3-Entry.png'),full_page=True)
 page.locator('#savedTripsToggle').click();assert not page.locator('#savedTripsList').is_visible();page.locator('#savedTripsToggle').click();assert page.locator('#savedTripsList').is_visible()
 page.locator('[data-saved-id=b]').click();assert field('from').input_value()=='Sample C';draft(False);field('from').fill('Edited C');draft(True);page.locator('[data-saved-id=a]').click();assert field('from').input_value()=='Edited C';assert dialogs[-1]=='Discard unsaved changes?';page.locator('#date').fill('2026-11-30');assert page.locator('#date').input_value()=='2026-12-01';assert state()['draft']['editing']=='b'
 page.locator('#save').click();assert len(state()['records'])==3;assert next(r for r in state()['records'] if r['id']=='b')['from']=='Edited C';assert next(r for r in state()['records'] if r['id']=='a')==records[0];assert page.locator('#savedTripsList').inner_text().find('Edited C')>=0;draft(False)
 page.locator('#date').fill('2026-11-30');assert page.locator('#savedTripsTitle').inner_text()=='Saved trips (1)';assert field('from').input_value()=='';page.locator('[data-saved-id=c]').click();assert field('from').input_value()=='Older A';field('from').fill('Older draft');draft(True);n=len(dialogs);page.locator('#clear').click();assert len(dialogs)==n;assert next(r for r in state()['records'] if r['id']=='c')==records[2]
 page.locator('#manualNav').click();assert page.locator('#date').input_value()=='2026-12-01';assert page.locator('#savedTripsTitle').inner_text()=='Saved trips (2)';field('from').fill('New A');field('to').fill('New B');draft(True);page.locator('#save').click();assert len(state()['records'])==4;assert page.locator('#savedTripsTitle').inner_text()=='Saved trips (3)';assert 'Next trip: 4' in page.locator('#dateInfo').inner_text()
 clock('2026-12-01T22:00:00+08:00');assert counter()=='1';assert page.locator('#outstandingCount').inner_text()=='2';page.locator('#homeNav').click();page.locator('#confirmDay').click();draft(False);assert counter()=='0';assert page.locator('#outstandingCount').inner_text()=='1';assert page.locator('html').get_attribute('data-warning')=='active';page.screenshot(path=str(output/'V1.2.3-Warning.png'),full_page=True)
 clock('2026-12-02T00:00:00+08:00');draft(False);assert page.locator('#todayLabel').inner_text().endswith('02/12/2026');assert counter()=='0';page.locator('#manualNav').click();assert page.locator('#savedTripsTitle').inner_text()=='Saved trips (0)';page.locator('#calendarNav').click();page.locator('[data-date="2026-12-02"]').click();page.locator('[data-work=repair]').click();draft(False);clock('2026-12-02T22:00:00+08:00');assert counter()=='0';assert page.locator('#outstandingCount').inner_text()=='1'
 page.locator('#reviewNav').click();page.locator('#outstandingList .reviewCard').first.get_by_text('Confirm records reviewed').click();assert page.locator('#outstandingCount').inner_text()=='0';assert page.locator('html').get_attribute('data-warning')=='normal';page.locator('#homeNav').click();simplified();page.screenshot(path=str(output/'V1.2.3-Simplified-Home.png'),full_page=True);assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');assert not errors,errors
 print('V1.2.3 browser tests passed: simplified Home and report shortcut, draft detection, midnight reset, month-scoped deadline and cross-month warning, saved list, collapse, direct edit, reject discard, new trip numbering, clear, repair and warning resolution.');b.close()
