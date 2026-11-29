require('./core.js');const C=TruckCore,a=require('node:assert/strict');
const phrase='First trip Balakong to Teluk Gong, second trip SMI to KHP, third trip KHP to Balakong, third trip count as two trips';
const r=C.parse(phrase);a.equal(r.length,3);a.deepEqual(r.map(x=>[x.from,x.to,x.count]),[['Balakong','Teluk Gong',1],['SMI','KHP',1],['KHP','Balakong',2]]);a.equal(C.total(r),4);a.equal(r[2].remarks,'Double trip');a.equal(C.parse('SMI to KHP remarks 1 trip count as 2 trip')[0].count,2);a.equal(C.parse('SMI to KHP remarks waiting 3 hours')[0].remarks,'waiting 3 hours');a.equal(C.parse('SMI to KHP count as three trips')[0].count,3);a.equal(C.parse('unknown route')[0].from,'');a.equal(C.day('2026-11-29'),'Sunday');a.equal(C.validDate('2026-02-30'),false);a.equal(C.validDate('2028-02-29'),true);
let records=r.map((x,i)=>({...x,id:String(i),date:'2026-11-29',order:i+1}));records.push({id:'old',date:'2026-11-27',order:1,from:'SMI',to:'KHP',count:2,remarks:'Double trip'});let rows=C.ordered(records,'2026-11');a.deepEqual(rows.map(x=>x.number),[1,1,2,3]);a.equal(rows[0].date,'2026-11-27');a.equal(C.total(rows),6);a.equal(C.total(C.ordered(records.filter(x=>x.id!=='old'),'2026-11')),4);a.equal(C.total(C.ordered(records.map(x=>x.id==='old'?{...x,count:1}:x),'2026-11')),5);a.equal(C.ordered(records,'2026-12').length,0);a.equal(C.suggest('Teluk Gongg',['Teluk Gong'])[0],'Teluk Gong');a.deepEqual(C.columns,['Date','Day','Trip','From','To','Count','Remarks']);a.equal(Buffer.from(C.pdf(rows,'2026-11')).subarray(0,8).toString(),'%PDF-1.4');a.equal(Buffer.from(C.xlsx(rows,'2026-11')).readUInt32LE(),0x04034b50);console.log('All core assertions passed');

// Malaysian voice upgrade
const v=C.organizeVoice('KHP to Telugu');a.equal(v[0].to,'Teluk Gong');a.equal(v[0].voiceOriginal.to,'Telugu');a.equal(C.organizeVoice('k h p to s m i')[0].from,'KHP');a.equal(C.organizeVoice('k h p to s m i')[0].to,'SMI');a.equal(C.organizeVoice('sungai petani to port klang')[0].from,'Sungai Petani');a.equal(C.organizeVoice('KHP to Tell look gong')[0].to,'Tell look gong');a.equal(C.nameSuggestions('Tell look gong')[0],'Teluk Gong');a.equal(C.nameSuggestions('Bala Kong')[0],'Balakong');a.equal(C.organizeVoice('KHP to Unique New Company')[0].to,'Unique New Company');let aliases=C.learnAlias([],'Tell look gong','Teluk Gong');a.equal(C.organizeVoice('KHP to Tell look gong',[],aliases)[0].to,'Teluk Gong');a.equal(C.learnAlias(aliases,'Tell look gong','KHP').length,1);a.equal(C.validAliases(aliases),true);a.equal(C.validAliases([['bad',null]]),false);a.equal(C.organizeVoice('SMI to Telugu count as two trips')[0].count,2);a.equal(C.organizeVoice('SMI to Telugu count as two trips')[0].remarks,'Double trip');a.equal(C.organizeVoice('KHP to Telugu',['Telugu'])[0].to,'Telugu');a.equal(C.organizeVoice(phrase).length,3);console.log('Smart voice assertions passed; '+C.PLACES.length+' built-in names');

const slangCases=[
 ['Trip pertama dari Balakong ke Teluk Gong, lepas tu trip kedua SMI pi KHP',[['Balakong','Teluk Gong',1],['SMI','KHP',1]]],
 ['KHP pi Telugu kira dua trip',[['KHP','Teluk Gong',2]]],
 ['Trip satu dari SMI pergi ke KHP, trip dua KHP ke Balakong',[['SMI','KHP',1],['KHP','Balakong',1]]],
 ['SMI to KHP satu trip kira dua trip',[['SMI','KHP',2]]],
 ['KHP ke Teluk Gong count dua trip',[['KHP','Teluk Gong',2]]],
 ['SMI to KHP catatan tunggu lama',[['SMI','KHP',1]]],
 ['KHP to Unique New Company',[['KHP','Unique New Company',1]]],
];for(const [input,expected] of slangCases){a.deepEqual(C.organizeVoice(input).map(x=>[x.from,x.to,x.count]),expected,input)}
a.equal(C.organizeVoice('SMI to KHP catatan tunggu lama')[0].remarks,'tunggu lama');console.log('Malaysia speaking slang: '+slangCases.length+' route cases and remark check passed');
const tamilCases=[
 ['முதல் டிரிப் கே எச் பி இருந்து தெலுக் கோங் க்கு',[['KHP','Teluk Gong',1,'']]],
 ['KHP la irundhu Teluk Gong ku',[['KHP','Teluk Gong',1,'']]],
 ['முதல் ட்ரிப் பாலகோங் இருந்து தெலுக் கோங் க்கு, அப்புறம் இரண்டாவது ட்ரிப் எஸ் எம் ஐ இருந்து கே எச் பி க்கு',[['Balakong','Teluk Gong',1,''],['SMI','KHP',1,'']]],
 ['KHP to Telugu ரெண்டு டிரிப் கணக்கு போடு',[['KHP','Teluk Gong',2,'Double trip']]],
 ['KHP to Telugu count rendu trip',[['KHP','Teluk Gong',2,'Double trip']]],
 ['mudhal trip KHP lendhu Teluk Gong ku, rendavathu trip SMI to KHP',[['KHP','Teluk Gong',1,''],['SMI','KHP',1,'']]],
 ['KHP-லிருந்து Teluk Gong-க்கு',[['KHP','Teluk Gong',1,'']]],
 ['KHP to SMI குறிப்பு லேட்',[['KHP','SMI',1,'லேட்']]],
 ['KHP to SMI ரெண்டு டிரிப்பா கணக்கு போடு',[['KHP','SMI',2,'Double trip']]],
 ['KHP to SMI rendu trip count pannu',[['KHP','SMI',2,'Double trip']]],
 ['KHP to SMI, அடுத்து டிரிப் SMI to KHP',[['KHP','SMI',1,''],['SMI','KHP',1,'']]],
 ['KHP to புதிய நிறுவனம்',[['KHP','புதிய நிறுவனம்',1,'']]],
 ['KHP-லிருந்து Teluk Gong-க்கு குறிப்பு லேட்',[['KHP','Teluk Gong',1,'லேட்']]],
 ['KHP to SMI count மூணு trip',[['KHP','SMI',3,'Triple trip']]],
 ['KHP to SMI count ௨ trip',[['KHP','SMI',2,'Double trip']]],
 ['KHP to SMI remarks waiting 3 hours',[['KHP','SMI',1,'waiting 3 hours']]],
];for(const [input,expected] of tamilCases)a.deepEqual(C.organizeVoice(input).map(x=>[x.from,x.to,x.count,x.remarks]),expected,input);
a.notEqual(C.nameKey('கா'),C.nameKey('கி'));a.equal(C.organizeVoice('KHP to புதிய நிறுவனம்',[],C.learnAlias([],'புதிய நிறுவனம்','New Company'))[0].to,'New Company');console.log('Tamil/Tanglish: '+tamilCases.length+' scenarios and 2 dictionary checks passed');
