const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080},deviceScaleFactor:+process.argv[4]||1});
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(3000);await p.evaluate(()=>document.fonts.ready);
const ok=await p.evaluate(()=>document.fonts.check("40px 'Black Han Sans'"));console.log('font',ok);
await p.screenshot({path:process.argv[3]});await b.close();})();
