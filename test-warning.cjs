'use strict';
const a=require('node:assert/strict');require('./core.js');require('./work.js');const W=TruckWork,C=TruckCore;
let w=W.create('2026-11-30');const date='2026-12-01';
a.deepEqual(W.overdue(w,[],date,21),['2026-11-30']);
a.deepEqual(W.overdue(w,[],date,22),['2026-11-30',date]);
a.deepEqual(W.overdue(w,[],'2026-12-02',0),['2026-11-30',date]);
a.deepEqual(W.overdue(W.create(date),[],date,21),[]);
a.deepEqual(W.overdue(W.create(date),[],date,22),[date]);
for(const s of ['noTrip','repair','off','medical','annual','holiday','done']){
 let n=W.setDays(w,[],[date],s,date);a.equal(W.valid(n),true);a.deepEqual(W.overdue(n,[],date,22),['2026-11-30']);
}
let n=W.setDays(w,[],[date,'2026-12-02'],'noTrip','2026-12-02');n=W.setDays(n,[],['2026-12-03'],'repair','2026-12-03');
const rr=W.report(n,[],'2026-12','2026-12-03');a.equal(rr[0].remarks,'No trip');a.equal(rr[2].remarks,'Truck repair');a.equal(C.total(rr),0);a.equal(W.stats(n,[],'2026-12','2026-12-03').noTrip,2);a.equal(W.stats(n,[],'2026-12','2026-12-03').repair,1);a.equal(W.stats(n,[],'2026-12','2026-12-03').working,2);
let sunday='2026-12-06';const r={id:'s',date:sunday,order:1,from:'A',to:'B',count:1,remarks:''};let sun=W.create(sunday);a.deepEqual(W.overdue(sun,[],sunday,22),[]);a.deepEqual(W.overdue(sun,[r],sunday,22),[sunday]);a.throws(()=>W.setDays(sun,[r],[sunday],'repair',sunday));a.throws(()=>W.setDays(sun,[r],[sunday],'noTrip',sunday));
let restored=JSON.parse(JSON.stringify(n));a.deepEqual(W.overdue(restored,[],'2026-12-03',22),['2026-11-30']);
let older=W.setDays(W.create(date),[],['2026-11-28'],'pending',date);a.deepEqual(W.overdue(older,[],date,21),['2026-11-28']);
a.deepEqual(W.overdue(W.setDays(w,[],['2026-11-30'],'done',date),[],date,21),[]);
a.deepEqual(W.overdue(W.setDays(n,[],[date],'reset',date),[],date,22),['2026-11-30',date]);
a.equal(W.status(W.create(date),[],'2026-12-02',date),'future');a.equal(W.labels.future,'Working day (upcoming)');
console.log('V1.2.1 deadline, cross-month, calendar status, persistence and report assertions passed');
