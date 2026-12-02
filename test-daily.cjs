'use strict';
const a=require('node:assert/strict');require('./core.js');require('./work.js');const W=TruckWork;
const today='2026-12-01',w=W.create('2026-11-30');
a.equal(W.monthOverdue(w,[],'2026-12',today,21),0);a.equal(W.monthOverdue(w,[],'2026-11',today,21),1);a.equal(W.monthOverdue(w,[],'2026-12',today,22),1);a.equal(W.monthOverdue(w,[],'2026-12','2026-12-02',21),1);a.equal(W.monthOverdue(w,[],'2026-12','2026-12-02',22),2);
let resolved=W.setDays(w,[],[today],'noTrip',today);a.equal(W.monthOverdue(resolved,[],'2026-12',today,22),0);a.equal(W.monthOverdue(resolved,[],'2026-11',today,22),1);
console.log('Selected-month 10 PM deadline checks passed');
