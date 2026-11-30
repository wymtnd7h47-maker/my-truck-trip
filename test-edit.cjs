require('./core.js'); const C=TruckCore, a=require('node:assert/strict');
const records=[{id:'a',date:'2026-11-28',order:1,from:'KHP',to:'Blk',count:1,remarks:''},{id:'b',date:'2026-11-28',order:2,from:'KHP',to:'Tg',count:1,remarks:''},{id:'c',date:'2026-11-30',order:1,from:'Kajang',to:'Tg',count:1,remarks:''}];
a.deepEqual(C.columns,['Date','Day','No','From','To','Trip','Remarks']);
a.equal(C.tripRemarks('',2),'Double trip');a.equal(C.tripRemarks('Double trip',1),'');a.equal(C.tripRemarks('waiting',2),'waiting');a.equal(C.tripRemarks('',4),'Count as 4 trips');
const edited=C.updateTrip(records,'b',{date:'2026-11-28',from:' KHP ',to:'Tg',count:2,remarks:''},'2026-11-30');a.equal(C.total(edited),4);a.equal(edited[1].remarks,'Double trip');a.equal(edited[1].order,2);a.equal(records[1].count,1);
const moved=C.updateTrip(records,'b',{...records[1],date:'2026-11-30'},'2026-11-30');a.equal(moved[1].order,2);a.deepEqual(C.ordered(moved,'2026-11').map(x=>x.number),[1,1,2]);
a.throws(()=>C.updateTrip(records,'b',{...records[1],date:'2026-12-01'},'2026-11-30'));a.throws(()=>C.updateTrip(records,'b',{...records[1],count:0},'2026-11-30'));a.throws(()=>C.updateTrip(records,'b',{...records[1],to:'  '},'2026-11-30'));a.throws(()=>C.updateTrip(records,'missing',records[1],'2026-11-30'));
console.log('Quick edit core assertions passed');
