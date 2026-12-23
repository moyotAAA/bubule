const tones='f6f1dc c2b498 bbbbbe 797d7a 353840 15161c 98132f ff6700 424244-ff530c 45434e-bf1857 331b45-bc1556 382452 36214c-c4cf28 494744-fede09 ffeb36-171820 ffea26-182364 ffe11b c8c341 424345-c4d826 c2ce28-13131c aebd37-182765 155338 18283d 0e44ae 52718b c01263 a0baad-536c78 919674 32655a 00758b 98352b d09112'.split(' ').map(s=>s.split('-').map(x=>x.match(/../g).map(y=>parseInt(y,16))))
const bases=[]
function paint(el,i,c,img){
 const w=584,h=436
 el.width=w;el.height=h
 const ctx=el.getContext('2d')
 if(!bases[i]){
 ctx.drawImage(img,4+591*(i%3),4+443*Math.floor(i/3),w,h,0,0,w,h)
 bases[i]=ctx.getImageData(0,0,w,h)
 }
 const out=ctx.createImageData(w,h),d=out.data
 d.set(bases[i].data)
 const [main,second]=tones[c],step=[4,3,2.5,5,3][i]
 if(c!==7)for(let j=0;j<d.length;j+=4){
 const r=d[j],g=d[j+1],b=d[j+2],diff=r-b
 if(diff<9)continue
 const mask=Math.min(1,(diff-9)/Math.min(49,r*.6)),light=(r+.8*g-1.6*b)/315
 let mix=0
 if(second){
 const x=j/4%w,y=Math.floor(j/4/w),row=Math.floor(y/step)
 const u=((x/step+row*.5)%1)-.5,v=y/step-row-.5
 mix=Math.max(0,Math.min(1,(.158-u*u-v*v)*7))
 }
 for(let k=0;k<3;k++){
 const t=second?main[k]*(1-mix)+second[k]*mix:main[k]
 const val=t*Math.pow(Math.max(0,light),.72)+Math.max(0,light-.79)*43+b*.82
 d[j+k]=d[j+k]*(1-mask)+val*mask
 }
 }
 ctx.putImageData(out,0,0)
}
