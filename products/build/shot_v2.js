const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [h,w,ht] of [['v2-banner-crack-protocol',1920,1080],['v2-banner-first-crack',1920,1080],['v2-banner-business',3000,1000]]){
 const p=await b.newPage({viewport:{width:w,height:ht}});await p.goto('file://'+__dirname+'/'+h+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
 await p.screenshot({path:__dirname+'/../whop/'+h+'.png'});await p.close();}
await b.close();})();
