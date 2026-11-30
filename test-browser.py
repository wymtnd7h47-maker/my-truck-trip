from playwright.sync_api import sync_playwright
from pathlib import Path
import json,re
root=Path(__file__).resolve().parent
h=(root/'index.html').read_text();h=re.sub(r'<script src="[^"]+"></script>','',h);h=re.sub(r'<link[^>]+>','',h);h=h.replace('</head>','<style>'+ (root/'style.css').read_text()+'</style></head>')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept());page.set_content(h)
 # Browser DOM test with synthetic localStorage because navigation is blocked by policy.
 page.evaluate('''() => {const data = {}; Object.defineProperty(window,'localStorage',{value:{getItem:k=>data[k]??null,setItem:(k,v)=>data[k]=String(v)}}); localStorage.setItem('my-truck-trip-approved-v1',JSON.stringify({records:[{id:'old',date:new Date().toLocaleDateString('en-CA'),order:1,from:'A',to:'B',count:1,remarks:''}],customers:['A','B'],aliases:[['Aaa','A']],theme:'light',draft:null}));}''')
 page.add_script_tag(content=(root/'core.js').read_text());page.add_script_tag(content=(root/'app.js').read_text());assert not errors,errors
 assert page.locator('#voiceNav,#voiceArea,#customerList').count()==0
 assert page.locator('#entryTitle').inner_text()=='Entry';assert page.locator('#review .reviewCard').count()==1
 assert page.locator('#monthCount').inner_text()=='1'; assert page.locator('#todayCount').inner_text()=='1'
 page.locator('#review input[aria-label="Trip 1 from"]').fill('Test From');page.locator('#review input[aria-label="Trip 1 to"]').fill('Test To');page.locator('#review input[aria-label="Trip 1 count"]').fill('2');assert page.locator('#review textarea').input_value()=='Double trip';page.locator('#save').click();assert page.locator('#monthCount').inner_text()=='3';assert page.locator('#review .reviewCard').count()==1
 page.locator('#expandReport').click();assert page.locator('#fullReport').evaluate('(e)=>e.open');page.locator('#fullBody tr').nth(1).click();page.locator('#quickPlus').click();page.locator('#quickForm button[type=submit]').click();assert page.locator('#fullTotal').inner_text()=='4 trips';page.locator('#undoTrip').click();assert page.locator('#fullTotal').inner_text()=='3 trips';page.locator('#fullBody tr').nth(1).click();page.locator('#quickDelete').click();assert page.locator('#fullTotal').inner_text()=='1 trips';page.locator('#undoTrip').click();assert page.locator('#fullTotal').inner_text()=='3 trips';page.locator('#closeReport').click()
 page.locator('#oldNav').click();assert page.locator('#entryTitle').inner_text()=='Add forgotten trip';page.locator('#manualNav').click();assert page.locator('#entryTitle').inner_text()=='Entry';page.locator('#addRow').click();assert page.locator('#review .reviewCard').count()==2;page.locator('#clear').click();assert page.locator('#review .reviewCard').count()==1
 state=page.evaluate("JSON.parse(localStorage.getItem('my-truck-trip-approved-v1'))");assert len(state['records'])==2;assert state['records'][0]['id']=='old';assert state['aliases']==[['Aaa','A']];assert not errors,errors
 print('Browser DOM integration passed: existing data, manual entry, count remarks, add/clear, forgotten trip, expand, quick edit, delete/undo, totals, preserved aliases. No page errors. Simulated storage; no real navigation/service worker.');b.close()
