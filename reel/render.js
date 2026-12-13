const {chromium}=require('playwright');const path=require('path');
(async()=>{const [,,html,out,fps,only]=process.argv;const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await p.goto('file://'+path.resolve(html));await p.waitForTimeout(300);
const F=+fps, N=20*F; const list=only?only.split(',').map(Number):[...Array(N).keys()];
for(const i of list){await p.evaluate(t=>render(t),only?i:i/F);
 await p.screenshot({path:`${out}/${only?'still_'+i:'f'+String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
await b.close();})();
