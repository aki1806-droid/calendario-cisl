const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const L=JSON.parse(fs.readFileSync('ov.json'));
for(const [n,w,h] of L){const p=await b.newPage({viewport:{width:w,height:h}});await p.goto('file://'+process.cwd()+'/'+n.replace('.png','.html'));await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:n,omitBackground:true});await p.close();}
await b.close();})();
