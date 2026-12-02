const a=require('node:assert/strict'),fs=require('node:fs');
const h=fs.readFileSync('index.html','utf8'),s=fs.readFileSync('app.js','utf8'),w=fs.readFileSync('sw.js','utf8');
for(const id of ['voiceNav','voiceArea','speech','organize','customerInput','customerList','aliasList','dictionarySize','addCustomer']){a.ok(!h.includes(`id="${id}"`),`Removed UI: ${id}`);a.ok(!s.includes(`$('${id}')`),`Removed handler: ${id}`)}
a.ok(h.includes('＋ Entry</button>'));a.ok(h.includes('Add another trip'));a.ok(h.includes('Version 1.2.3'));a.ok(!h.includes('Smart Voice'));a.ok(w.includes('my-truck-trip-approved-1.2.3'));
a.ok(s.includes("KEY='my-truck-trip-approved-v1'"));a.ok(s.includes('version:3'));a.ok(!s.includes('C.organizeVoice'));a.ok(!s.includes('C.learnAlias'));a.ok(!s.includes('voiceOriginal'));
for(const id of ['manualNav','oldNav','reportNav','save','pdf','excel','print','sharePdf','shareExcel','copyTotal','shareTotal','backup','restore','expandReport','undoTrip','quickForm','quickDelete','fitReport','zoomIn','zoomOut'])a.ok(h.includes(`id="${id}"`),`Preserved UI: ${id}`);
const ids=new Set([...h.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]));for(const m of s.matchAll(/\$\('([^']+)'\)/g))a.ok(ids.has(m[1]),`Missing DOM id: ${m[1]}`);
console.log('Manual edition source and compatibility checks passed');

// V1.2.3: standalone report shortcut; retired readiness UI and runtime bindings.
for(const id of ["readiness","readinessDate","readinessBar","readinessDraft","readinessText"]){a.ok(!h.includes(`id="${id}"`));a.ok(!s.includes(`$('${id}')`))}
a.ok(!h.includes("Daily trip readiness"));a.ok(h.includes('<button id="homeReport" class="wide">View report</button>'));
a.ok(h.includes('id="draftNotice"'));a.ok(h.includes('id="confirmDay"'));
