const fs=require('fs'),assert=require('assert'),{loadImage,createCanvas}=require('@napi-rs/canvas')
const window={},els={},localStorage={},document={querySelector:s=>els[s]??={classList:{toggle(){}},style:{},setAttribute(){},showModal(){this.open=true}},querySelectorAll:()=>[]}
global.window=window
require('../outputs/Apercu/assets/nuances.js')
loadImage('work/orange.png').then(img=>{
const Image=function(){return img}
const canvas=els['#render']=createCanvas(584,436)
canvas.setAttribute=(k,v)=>canvas.label=v
canvas.isConnected=true
eval(fs.readFileSync('outputs/Apercu/index.html','utf8').split('<script>')[1].split('</script>')[0].replace('source.src=window.ondeaBase','').replace('source.complete&&source.naturalWidth','true')+
`palette();assert(canvas.label.includes("Mandarine"));for(let i=0;i<5;i++){product(i);photo({firstChild:{src:'test'}});assert(canvas.hidden);choose(7);assert(!canvas.hidden);assert(canvas.label===P[i][0]+' · RB-08 · Mandarine');add();change(0,1);assert(body.innerHTML.includes(money(P[i][2]*2)));assert(body.innerHTML.includes('Mandarine'));change(0,-2)};console.log('OK')`)
})
