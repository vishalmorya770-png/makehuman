// node render.js s1 1600x900 fromFrame toFrame out.mp4   (24 fps)
const m=require('./shot.js'),{spawn}=require('child_process'),fs=require('fs');(async()=>{const [,,s,wh,a,z,out,sz]=process.argv;const F=24;const [w,h]=wh.split('x').map(Number);const {p,b,s:sv}=await m.open(`film.html?s=${s}&w=${wh}`,w,h);const tmp=out.replace('.mp4','.part.mp4');
const f=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate',''+F,'-c:v','mjpeg','-i','-','-vf',`scale=${sz||'1920:1080'}:flags=lanczos,eq=gamma=1.10:saturation=1.10:contrast=1.03,noise=alls=2:allf=t,format=yuv420p`,'-c:v','libx264','-preset','veryfast','-crf','17','-g','48','-threads','1',tmp],{stdio:['pipe','inherit','inherit']});
for(let i=+a;i<+z;i++){const d=await p.evaluate(t=>snap(t,.95),i/F+.0005);if(!f.stdin.write(Buffer.from(d,'base64')))await new Promise(r=>f.stdin.once('drain',r))}
f.stdin.end();await new Promise(r=>f.on('close',r));fs.renameSync(tmp,out);await b.close();sv.close()})();
