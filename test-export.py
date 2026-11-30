# Optional export QA dependencies: PyMuPDF and openpyxl. Uses only synthetic data.
from pathlib import Path
import subprocess, tempfile, json
import fitz
from openpyxl import load_workbook
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
 subprocess.run(['node','-e', '''require('./core.js');require('./work.js');const fs=require('fs'),C=TruckCore,W=TruckWork;let w=W.create('2026-12-01'),today='2026-12-31',records=[];w=W.setDays(w,[],['2026-12-07'],'medical',today);w=W.setDays(w,[],['2026-12-09'],'off',today);w=W.setDays(w,[],['2026-12-11'],'annual',today);for(let d of W.monthDates('2026-12')){if(d.endsWith('-07')||d.endsWith('-09')||d.endsWith('-11')||C.day(d)==='Sunday')continue;for(let i=1;i<=4;i++)records.push({id:d+'-'+i,date:d,order:i,from:'Jalan Industri '+('W'.repeat(120))+' '+i,to:'Persiaran Perindustrian Bukit Angkat '+('Factory '.repeat(15)),count:i===2?2:1,remarks:i===1?'Long note '+('M'.repeat(200)):i===2?'Double trip':''})}let rows=W.report(w,records,'2026-12',today);fs.writeFileSync(process.argv[1]+'/test.pdf',C.pdf(rows,'2026-12'));fs.writeFileSync(process.argv[1]+'/test.xlsx',C.xlsx(rows,'2026-12'));fs.writeFileSync(process.argv[1]+'/expected.json',JSON.stringify({total:C.total(rows),rows:rows.length}));''',tmp],cwd=root,check=True)
 expected=json.loads(Path(tmp,'expected.json').read_text());doc=fitz.open(Path(tmp,'test.pdf'));assert len(doc)>1;alltext=''
 for page in doc:
  t=page.get_text();alltext+=t;assert all(x in t for x in ['Date','Day','No','From','To','Trip','Remarks']);assert abs(page.rect.width-842)<1 and abs(page.rect.height-595)<1
  for b in page.get_text('dict')['blocks']:
   for line in b.get('lines',[]):
    for span in line['spans']:
     assert span['size'] in (9,12,14,22),span
     x0,y0,x1,y1=span['bbox'];assert x0>=29 and x1<=813 and y0>=10 and y1<=590,span
 assert all(s in alltext for s in ['Medical leave (MC)','Sunday / Off day','Annual leave','Double trip'])
 sheet=load_workbook(Path(tmp,'test.xlsx'),data_only=True).active;assert sheet.max_row==expected['rows']+2;assert sheet.cell(sheet.max_row,6).value==expected['total'];assert sum(row[5] for row in list(sheet.values)[1:-1] if isinstance(row[5],int))==expected['total'];assert any(row[6]=='Medical leave (MC)' for row in sheet.values)
 print(f'PDF/XLSX stress test passed: {len(doc)} pages, {expected["rows"]} rows, {expected["total"]} trips; all text bounds and font sizes valid, repeated headers and totals checked.')
