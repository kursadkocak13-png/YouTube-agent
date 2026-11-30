// node prev.js <plan.json> <outdir> <t1,t2,...>
const {chromium}=require('playwright'),fs=require('fs');
(async()=>{const [plan,out,ts]=process.argv.slice(2);const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const pg=await b.newPage({viewport:{width:720,height:1280}});pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('http://localhost:8765/index.html#'+encodeURIComponent(fs.readFileSync(plan,'utf8')));await pg.waitForFunction('window.READY',null,{timeout:60000});
fs.mkdirSync(out,{recursive:true});
for(const T of ts.split(',').map(Number)){const i=Math.round(T*30);const d=await pg.evaluate(T=>{renderAt(T);return document.querySelector('canvas').toDataURL('image/jpeg',0.95)},i/30);
fs.writeFileSync(out+'/f'+String(i).padStart(5,'0')+'.jpg',Buffer.from(d.split(',')[1],'base64'))}
await b.close()})();
