const fs=require('fs'),assert=require('node:assert')
const els={},localStorage={},document={querySelector:s=>els[s]??={classList:{toggle(){}},style:{},showModal(){this.open=true}},querySelectorAll:()=>[]}
eval(fs.readFileSync('outputs/Apercu/index.html','utf8').split('<script>')[1].split('</script>')[0]+
`assert.equal(C.length,32);assert.equal(P.length,5);for(let p of P)for(let f of p[6].split(' '))assert(fs.existsSync('outputs/Apercu/'+A[f+'.jpg']));for(let i=0;i<5;i++){product(i);choose(7);add();change(0,1);assert(body.innerHTML.includes(money(P[i][2]*2)));pay();assert($('#status').textContent.includes('désactivé'));change(0,-2);assert.equal(cart.length,0)}; console.log('ok')`)
