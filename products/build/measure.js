const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+__dirname+'/measure.html');await p.evaluate(()=>document.fonts.ready);
const r=await p.evaluate(()=>({cards:[...document.querySelectorAll('.prompt')].map(e=>e.getBoundingClientRect().height+22),
 heads:[...document.querySelectorAll('.hd')].map(e=>e.getBoundingClientRect().height)}));
fs.writeFileSync(__dirname+'/heights.json',JSON.stringify(r));await b.close();})();
