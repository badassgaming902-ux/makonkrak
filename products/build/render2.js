const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [h,o] of [['first-crack.html','../v2/The-First-Crack-FREE.pdf'],['crack-protocol.html','../v2/The-Crack-Protocol.pdf'],['krak-prompts-dark.html','../v2/The-Krak-Prompts-BONUS.pdf']]){
 await p.goto('file://'+__dirname+'/'+h);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await p.pdf({path:__dirname+'/'+o,width:'1080px',height:'1350px',printBackground:true});
 const bad=await p.evaluate(()=>[...document.querySelectorAll('.pg')].map((s,i)=>{const f=s.querySelector('.foot').getBoundingClientRect().top;let m=0;for(const c of s.children){if(c.classList.contains('foot')||c.classList.contains('top')||c.classList.contains('art')||c.classList.contains('crackline'))continue;m=Math.max(m,c.getBoundingClientRect().bottom)}return [i+1,Math.round(m-f)]}).filter(x=>x[1]>-10));
 console.log(h,'overflow',JSON.stringify(bad));
 const els=await p.$$('.pg');for(let i=0;i<els.length;i++)await els[i].screenshot({path:`${__dirname}/shots2/${h.split('.')[0]}-${String(i+1).padStart(2,'0')}.png`});
}
await b.close();})();
