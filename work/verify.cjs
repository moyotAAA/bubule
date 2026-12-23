const fs=require('fs'),{loadImage,createCanvas}=require('@napi-rs/canvas'),assert=require('assert')
eval(fs.readFileSync('work/shader.js','utf8')+`
loadImage('work/orange.png').then(img=>{
 const board=createCanvas(8*146,20*109),ctx=board.getContext('2d'),el=createCanvas(584,436)
 for(let i=0;i<5;i++){
 let results=new Set()
 for(let c=0;c<32;c++){
 paint(el,i,c,img)
 let pixels=el.getContext('2d').getImageData(0,0,584,436).data
 results.add(require('crypto').createHash('sha256').update(pixels).digest('hex'))
 ctx.drawImage(el,146*(c%8),109*(4*i+Math.floor(c/8)),146,109)
 }
 assert.equal(results.size,32)
 }
 fs.writeFileSync('work/check.jpg',board.toBuffer('image/jpeg',85))
 console.log('160 OK')
})`)
