from playwright.sync_api import sync_playwright
from pathlib import Path
from datetime import datetime
import json,re,base64,os,shutil,tempfile
root=Path(__file__).resolve().parent
h=(root/'index.html').read_text();h=re.sub(r'<script src="[^"]+"></script>','',h);h=re.sub(r'<link[^>]+>','',h);h=h.replace('</head>','<style>'+ (root/'style.css').read_text()+'</style></head>')
h=h.replace('src="icon-192.png"','src="data:image/png;base64,'+base64.b64encode((root/'icon-192.png').read_bytes()).decode()+'"')
KEY='my-truck-trip-approved-v1'
output=Path(os.environ.get('TRUCK_TEST_OUTPUT',tempfile.gettempdir()));output.mkdir(parents=True,exist_ok=True)
records=[dict(id='a',date='2026-12-01',order=1,from_='First',to='One',count=1,remarks=''),dict(id='b',date='2026-12-01',order=2,from_='Second',to='Two',count=2,remarks='Double trip'),dict(id='c',date='2026-11-30',order=1,from_='Previous',to='Three',count=1,remarks='')]
for r in records:r['from']=r.pop('from_')
seed={'records':records,'customers':[],'aliases':[],'theme':'light','draft':None,'work':{'start':'2026-11-30','days':{'2026-11-30':'done'},'lastBackup':None}}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),args=['--no-sandbox']);ctx=b.new_context(viewport={'width':390,'height':844},timezone_id='Asia/Kuala_Lumpur',accept_downloads=True)
 def setup(page,data,when):
  page.set_content(h);page.clock.install(time=datetime.fromisoformat(when));page.evaluate('''([key,old])=>{const data={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>data[k]??null,setItem:(k,v)=>data[k]=String(v)}});localStorage.setItem(key,JSON.stringify(old))}''',[KEY,data]);
  for file in ['core.js','work.js','app.js']:page.add_script_tag(content=(root/file).read_text())
 def saved(page):return page.evaluate(f"JSON.parse(localStorage.getItem('{KEY}'))")
 errors=[];dialogs=[];page=ctx.new_page();page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda x:(dialogs.append(x.message),x.accept()));setup(page,seed,'2026-12-01T21:59:58+08:00')
 def warning(n):
  assert page.locator('#outstandingCount').inner_text()==str(n)
  assert page.locator('html').get_attribute('data-warning')==('active' if n else 'normal')
  assert page.locator('#openReminder').is_visible()==bool(n)
 warning(0);page.screenshot(path=str(output/'My-Truck-Trip-v1.2.1-Normal.png'),full_page=True)
 page.clock.run_for(3000);warning(1);assert page.locator('#dailyTitle').inner_text()=='DAILY TRIP WARNING';assert page.locator('#dismissReminder').count()==0
 for nav in ['manualNav','calendarNav','reviewNav','reportNav','homeNav']:
  page.locator('#'+nav).click();warning(1)
 page.screenshot(path=str(output/'My-Truck-Trip-v1.2.1-Red-Warning.png'),full_page=True)
 page.locator('#theme').click();warning(1);assert page.locator('html').get_attribute('data-theme')=='dark';page.locator('#theme').click()
 page.locator('#reportNav').click();page.locator('#expandReport').click();assert page.locator('#fullWarning').is_visible();page.locator('#fullBody tr:not(.calendarRow)').first.click();assert page.locator('#quickWarning').is_visible();page.locator('#quickClose').click();page.locator('#closeReport').click()
 # Simulate reopening with exactly the same persisted storage on the following day.
 data=saved(page);page.close();page=ctx.new_page();page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda x:(dialogs.append(x.message),x.accept()));setup(page,data,'2026-12-02T09:00:00+08:00');warning(1)
 page.clock.set_fixed_time(datetime.fromisoformat('2026-12-02T22:00:00+08:00'));page.evaluate("window.dispatchEvent(new Event('focus'))");warning(2)
 page.locator('#reviewNav').click();assert page.locator('#outstandingList .reviewCard').count()==2;page.locator('#outstandingList .reviewCard').first.get_by_text('Confirm records reviewed').click();warning(1)
 page.locator('#calendarNav').click();assert page.locator('[data-work=done],[data-work=pending]').count()==0;page.locator('[data-date="2026-12-02"]').click();page.locator('[data-work=noTrip]').click();warning(0)
 page.locator('[data-date="2026-12-01"]').click();assert page.locator('[data-work=noTrip]').is_disabled() and page.locator('[data-work=repair]').is_disabled()
 page.locator('[data-date="2026-12-03"]').click();page.locator('[data-work=repair]').click();assert 'Truck repair' in page.locator('[data-date="2026-12-03"]').get_attribute('aria-label');assert 'Working day' in page.locator('[data-date="2026-12-04"]').get_attribute('aria-label')
 page.screenshot(path=str(output/'My-Truck-Trip-v1.2.1-Calendar.png'),full_page=True)
 # Today is now Dec 3, repair day, no warning. Report remarks and real trip totals unchanged.
 page.clock.set_fixed_time(datetime.fromisoformat('2026-12-03T22:00:00+08:00'));page.evaluate("window.dispatchEvent(new Event('focus'))");warning(0);page.locator('#reportNav').click();assert 'No trip' in page.locator('#body').inner_text();assert 'Truck repair' in page.locator('#body').inner_text();assert page.locator('#reportTotal').inner_text()=='3'
 page.locator('#body tr:not(.calendarRow)').first.click();assert page.locator('#review input[aria-label="Trip 1 from"]').input_value()=='First';assert page.locator('#tripPicker option').count()==2
 n=len(dialogs);page.locator('#date').fill('2026-11-30');assert len(dialogs)==n;assert page.locator('#review input[aria-label="Trip 1 from"]').input_value()=='Previous';assert saved(page)['draft']['editing']=='c'
 page.locator('#date').fill('2026-12-01');page.locator('#tripPicker').select_option('b');assert page.locator('#review input[aria-label="Trip 1 from"]').input_value()=='Second';assert saved(page)['draft']['editing']=='b'
 page.locator('#review input[aria-label="Trip 1 from"]').fill('Unsaved');n=len(dialogs);page.locator('#date').fill('2026-11-30');assert len(dialogs)==n+1;assert page.locator('#review input[aria-label="Trip 1 from"]').input_value()=='Previous'
 page.locator('#date').fill('2026-12-02');assert page.locator('#review input[aria-label="Trip 1 from"]').input_value()=='';assert saved(page)['draft']['editing'] is None;page.locator('#date').fill('2026-12-01');assert page.locator('#review input[aria-label="Trip 1 from"]').input_value()=='First'
 page.locator('#review input[aria-label="Trip 1 from"]').fill('Clear me');n=len(dialogs);page.locator('#clear').click();assert len(dialogs)==n;assert page.locator('#review input[aria-label="Trip 1 from"]').input_value()=='';assert saved(page)['records']==records
 # Export and backup the new work statuses, then restore them.
 page.locator('#reportNav').click();
 with page.expect_download() as dl:page.locator('#pdf').click()
 dl.value.save_as(str(output/'My-Truck-Trip-v1.2.1-Sample-Report.pdf'))
 with page.expect_download() as dl:page.locator('#excel').click()
 dl.value.save_as(str(output/'My-Truck-Trip-v1.2.1-Sample-Report.xlsx'))
 with page.expect_download() as dl:page.locator('#backup').click()
 backup=json.loads(Path(dl.value.path()).read_text());assert backup['work']['days']['2026-12-02']=='noTrip' and backup['work']['days']['2026-12-03']=='repair';assert backup['records']==records
 page.locator('#backupFile').set_input_files({'name':'new.json','mimeType':'application/json','buffer':json.dumps(backup).encode()});assert saved(page)['records']==records;assert 'Truck repair' in page.locator('#body').inner_text();warning(0)
 # Reject a discard prompt and verify no change to the active saved record.
 page.locator('#reportNav').click();page.locator('#body tr:not(.calendarRow)').first.click();page.locator('#review input[aria-label="Trip 1 from"]').fill('Edited first');
 # Use a new page to exercise the negative decision without the accept handler.
 q=ctx.new_page();q.on('pageerror',lambda e:errors.append(str(e)));q.on('dialog',lambda dialog:dialog.dismiss());setup(q,saved(page),'2026-12-03T22:00:00+08:00');q.locator('#manualNav').click();q.locator('#date').fill('2026-11-30');assert q.locator('#date').input_value()=='2026-12-01';assert q.locator('#review input[aria-label="Trip 1 from"]').input_value()=='Edited first';assert saved(q)['draft']['editing']=='a'
 q.locator('#save').click();after=saved(q)['records'];assert len(after)==len(records);assert next(r for r in after if r['id']=='a')['from']=='Edited first';assert next(r for r in after if r['id']=='a')['date']=='2026-12-01';assert next(r for r in after if r['id']=='b')==records[1];assert next(r for r in after if r['id']=='c')==records[2];assert q.locator('#outstandingCount').inner_text()=='1';q.close()
 assert not errors,errors
 print('V1.2.1 browser tests passed: 10 PM transition, all tabs, theme, full report and quick edit warning, simulated reopen, accumulation, partial resolution, status exclusions, date switching, no popup on clear, exact record preservation, exports, restore.');b.close()
