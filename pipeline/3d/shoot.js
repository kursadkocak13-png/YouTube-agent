// node shoot.js <plan.json> <outdir> <fps> <total> [start] [step]
const {chromium}=require('playwright'),fs=require('fs');
(async()=>{const [plan,out,fps,total,st,step]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const pg=await b.newPage({viewport:{width:720,height:1280}});pg.on('pageerror',e=>console.log('ERR',e.message));
 await pg.goto('http://localhost:8765/index.html#'+encodeURIComponent(fs.readFileSync(plan,'utf8')));await pg.waitForFunction('window.READY');
 const N=process.argv[8]?+process.argv[8]:Math.floor(+total*+fps),s0=+(st||0),sp=+(step||1);
 for(let i=s0;i<N;i+=sp){const d=await pg.evaluate(T=>{renderAt(T);return document.querySelector('canvas').toDataURL('image/jpeg',0.95)},i/+fps);
  fs.writeFileSync(`${out}/f${String(i).padStart(5,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'));if(i%100<sp)console.log(i,'/',N)}
 await b.close()})();
