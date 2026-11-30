from playwright.sync_api import sync_playwright
from pathlib import Path
import json,re,base64,os,shutil,tempfile
root=Path(__file__).resolve().parent
h=(root/'index.html').read_text();h=re.sub(r'<script src="[^"]+"></script>','',h);h=re.sub(r'<link[^>]+>','',h);h=h.replace('</head>','<style>'+ (root/'style.css').read_text()+'</style></head>')
KEY='my-truck-trip-approved-v1'
output=Path(os.environ.get('TRUCK_TEST_OUTPUT',tempfile.gettempdir()));output.mkdir(parents=True,exist_ok=True)
h=h.replace('src="icon-192.png"','src="data:image/png;base64,'+base64.b64encode((root/'icon-192.png').read_bytes()).decode()+'"')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),args=['--no-sandbox']);page=b.new_page(viewport={'width':390,'height':844},timezone_id='Asia/Kuala_Lumpur',accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept());page.set_content(h)
 page.clock.install(time=__import__('datetime').datetime.fromisoformat('2026-12-08T22:05:00+08:00'))
 old={'records':[{'id':'old','date':'2026-12-08','order':1,'from':'A','to':'B','count':1,'remarks':''}],'customers':['A','B'],'aliases':[['Aaa','A']],'theme':'light','draft':None}
 page.evaluate('''([key,old])=>{const data={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>data[k]??null,setItem:(k,v)=>data[k]=String(v)}});localStorage.setItem(key,JSON.stringify(old))}''',[KEY,old])
 for file in ['core.js','work.js','app.js']:page.add_script_tag(content=(root/file).read_text())
 assert not errors,errors
 assert page.locator('#voiceNav,#voiceArea,#customerList').count()==0
 assert page.locator('#dailyTitle').inner_text()=='DAILY TRIP WARNING'
 assert page.locator('#monthCount').inner_text()=='1';assert page.locator('#todayCount').inner_text()=='1';assert page.locator('#outstandingCount').inner_text()=='1'
 page.locator('#confirmDay').click();assert page.locator('#outstandingCount').inner_text()=='0'
 page.locator('#calendarNav').click();assert 'Sunday / Off day' in page.locator('[data-date="2026-12-06"]').get_attribute('aria-label');page.locator('[data-date="2026-12-07"]').click();page.locator('[data-work=medical]').click();assert 'Medical leave' in page.locator('[data-date="2026-12-07"]').get_attribute('aria-label')
 page.locator('#multiDates').check();page.locator('[data-date="2026-12-07"]').click();page.locator('[data-date="2026-12-09"]').click();page.locator('[data-date="2026-12-10"]').click();page.locator('[data-work=annual]').click();assert 'Annual leave' in page.locator('[data-date="2026-12-09"]').get_attribute('aria-label')
 page.locator('#reportNav').click();assert 'Medical leave (MC)' in page.locator('#body').inner_text();assert 'Sunday / Off day' in page.locator('#body').inner_text();assert page.locator('#reportTotal').inner_text()=='1';assert page.locator('#body tr').count()==8
 page.locator('#manualNav').click();assert page.locator('#entryTitle').inner_text()=='Entry';assert page.locator('#review .reviewCard').count()==1
 page.locator('#review input[aria-label="Trip 1 from"]').fill('Test From');page.locator('#review input[aria-label="Trip 1 to"]').fill('Test To');page.locator('#review input[aria-label="Trip 1 count"]').fill('2');assert page.locator('#review textarea').input_value()=='Double trip';page.locator('#save').click();assert page.locator('#monthCount').inner_text()=='3';assert page.locator('#outstandingCount').inner_text()=='1'
 page.locator('#reportNav').click();page.locator('#expandReport').click();assert page.locator('#fullReport').evaluate('(e)=>e.open');page.locator('#fullBody tr:not(.calendarRow)').nth(1).click();page.locator('#quickPlus').click();page.locator('#quickForm button[type=submit]').click();assert page.locator('#fullTotal').inner_text()=='4 trips';page.locator('#undoTrip').click();assert page.locator('#fullTotal').inner_text()=='3 trips';page.locator('#fullBody tr:not(.calendarRow)').nth(1).click();page.locator('#quickDelete').click();assert page.locator('#fullTotal').inner_text()=='1 trips';page.locator('#undoTrip').click();assert page.locator('#fullTotal').inner_text()=='3 trips';page.locator('#closeReport').click()
 page.locator('#manualNav').click();page.locator('#oldNav').click();assert page.locator('#entryTitle').inner_text()=='Add forgotten trip';page.locator('#addRow').click();assert page.locator('#review .reviewCard').count()==2;page.locator('#clear').click();assert page.locator('#review .reviewCard').count()==1
 page.locator('#calendarNav').click();page.locator('#multiDates').uncheck();page.locator('[data-date="2026-12-06"]').click();page.locator('#calendarEntry').click();page.locator('#review input[aria-label="Trip 1 from"]').fill('Sunday A');page.locator('#review input[aria-label="Trip 1 to"]').fill('Sunday B');page.locator('#save').click();page.locator('#reportNav').click();assert 'Sunday A' in page.locator('#body').inner_text();assert 'Sunday / Off day' not in page.locator('#body').inner_text();assert page.locator('#reportTotal').inner_text()=='4'
 page.locator('#theme').click();assert page.locator('html').get_attribute('data-theme')=='dark';page.locator('#homeNav').click();page.screenshot(path=str(output/'truck-v120-preview.png'),full_page=True)
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 state=page.evaluate(f"JSON.parse(localStorage.getItem('{KEY}'))");assert len(state['records'])==3;assert state['records'][0]['id']=='old';assert state['aliases']==[['Aaa','A']];assert state['work']['days']['2026-12-09']=='annual'
 with page.expect_download() as dl:page.locator('#backup').click()
 path=dl.value.path();backup=json.loads(Path(path).read_text());assert backup['version']==3;assert backup['work']['days']['2026-12-09']=='annual';assert len(backup['records'])==3
 page.locator('#reportNav').click()
 with page.expect_download() as dl:page.locator('#pdf').click()
 dl.value.save_as(str(output/'truck-v120-browser.pdf'))
 with page.expect_download() as dl:page.locator('#excel').click()
 dl.value.save_as(str(output/'truck-v120-browser.xlsx'))
 page.evaluate('window.print=()=>{}');page.locator('#print').click();assert 'Medical leave (MC)' in page.locator('#printReport').text_content();assert 'Sunday A' in page.locator('#printReport').text_content()
 page.locator('#backupFile').set_input_files({'name':'legacy.json','mimeType':'application/json','buffer':json.dumps({'version':2,**old}).encode()});assert page.locator('#monthCount').inner_text()=='1';page.locator('#backupFile').set_input_files({'name':'new.json','mimeType':'application/json','buffer':json.dumps(backup).encode()});assert page.locator('#monthCount').inner_text()=='4';assert 'Medical leave (MC)' in page.locator('#body').inner_text();assert not errors,errors
 print('Browser integration passed: upgrade/migration, 10 PM warning, confirmation, Sunday, leave, multi-date, report, manual entry, edit/delete/undo, forgotten trip, theme, backup v3, old restore v2, PDF and XLSX downloads. Simulated storage, no service-worker test.');b.close()
