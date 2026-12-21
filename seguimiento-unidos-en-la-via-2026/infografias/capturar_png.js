const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const dir=process.argv[2];const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:Number(process.argv[3]||1)});
for(const f of fs.readdirSync(dir).filter(x=>x.endsWith('.html'))){await pg.goto('file://'+path.join(dir,f),{waitUntil:'networkidle'});await pg.evaluate(()=>document.fonts.ready);
const r=await pg.evaluate(()=>[document.querySelector('.body').getBoundingClientRect().bottom,document.querySelector('.foot').getBoundingClientRect().top,getComputedStyle(document.body).fontFamily,document.fonts.check('900 20px Nunito')]);console.log(f,r);
await pg.screenshot({path:path.join(dir,f.replace('.html','.png'))});}
await b.close();})();
