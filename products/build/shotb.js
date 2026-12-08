const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [n,w,h] of [['banner-krak-system',1920,1080],['banner-krak-starter',1920,1080],['banner-business',3000,1000],['logo',1024,1024]]){
 const p=await b.newPage({viewport:{width:w,height:h}});await p.goto('file://'+__dirname+'/'+n+'.html');await p.evaluate(()=>document.fonts.ready);
 await p.screenshot({path:__dirname+'/../whop/'+n+'.png'});await p.close();}
await b.close();})();
