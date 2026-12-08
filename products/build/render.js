const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [h,o] of [['krak-system.html','../The-Krak-System.pdf'],['krak-prompts.html','../The-Krak-Prompt-Pack.pdf'],['krak-prompts-bonus.html','../The-Krak-Prompt-Pack-BONUS.pdf']]){
 await p.goto('file://'+__dirname+'/'+h);await p.evaluate(()=>document.fonts.ready);
 await p.pdf({path:__dirname+'/'+o,width:'1080px',height:'1350px',printBackground:true});
 // overflow check
 const bad=await p.evaluate(()=>[...document.querySelectorAll('.pg')].map((s,i)=>{const f=s.querySelector('.foot').getBoundingClientRect().top;let m=0;for(const c of s.children){if(c.classList.contains('foot')||c.classList.contains('top')||c.classList.contains('art'))continue;m=Math.max(m,c.getBoundingClientRect().bottom)}return [i+1,Math.round(m-f)]}).filter(x=>x[1]>-10));
 console.log(h,'overflow',JSON.stringify(bad));
 const n=await p.evaluate(()=>document.querySelectorAll('.pg').length);
 for(let i=0;i<n;i++){const el=(await p.$$('.pg'))[i];await el.screenshot({path:`${__dirname}/shots/${h.split('.')[0]}-${String(i+1).padStart(2,'0')}.png`});}
}
await b.close();})();
