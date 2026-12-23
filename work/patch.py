from pathlib import Path
import base64
Path('outputs/Apercu/assets/nuances.js').write_text('window.ondeaBase="data:image/png;base64,'+base64.b64encode(Path('work/orange.png').read_bytes()).decode()+'";')
s=Path('work/oldpage').read_text()
s=s[:s.index('function choose')]+Path('work/shader.js').read_text()+Path('work/views').read_text()+s[s.index('function add()'):]
s=s.replace("const P=PRODUCTS", "const P=PRODUCTS").replace('<script>','<script src="SOURCEFILE"></script><script>')
s=s.replace("let selected=0","let selected=7").replace("body.innerHTML=''","{if(!dlg.open)body.innerHTML=''}")
s=s.replace("<div>'+pic(i)+'</span></div>",'<div><canvas class="cartPic" role="img"></canvas></div>').replace("Continuer mes achats</a>',true)}","Continuer mes achats</a>',true);document.querySelectorAll('.cartPic').forEach((el,j)=>preview(el,cart[j].i,cart[j].c))}")
s=s[:s.index('</script><style>#sample')]+'''</script><style>
#sample{width:53px;height:53px;background-size:2305% auto;border-radius:10px}
.cloth{display:flex;align-items:center;gap:14px;margin-top:18px}
.visual{position:sticky;top:0;align-self:start;background:var(--paper);z-index:1;padding-bottom:7px}
#render,#real,.cartPic{width:100%;aspect-ratio:584/436;height:auto;object-fit:contain;background:#f1f1f1;border-radius:14px}
#caption{display:block;font-size:12px}
.returnAI,select{border-radius:8px;padding:8px;border:1px solid #d5ccc1;background:transparent;color:inherit;font:inherit}
select{width:100%;padding:12px}.returnAI{font-size:12px;height:50px}
.close{z-index:3;position:sticky;top:0;float:right;margin:-28px -25px 0 0}
.detail{width:100%;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr)}
@media(max-width:740px){.detail{grid-template-columns:minmax(0,1fr);gap:5px}.visual{top:-35px;padding-top:12px}#render,#real{max-height:30dvh}.close{margin:-28px -12px 0 0;top:-28px}.cloth{margin-top:10px}#sample{width:38px;height:38px}.sw{margin:12px 3px}.detail h3{margin:6px 0 10px}.detail .wide{margin-top:12px}}
</style></body></html>'''
Path('work/page').write_text(s)
f=Path('work/build.py')
s=f.read_text()
if 'SOURCEFILE' not in s:s=s.replace("return s.replace('ASSETS'","return s.replace('SOURCEFILE',urls['nuances.js']).replace('ASSETS'")
f.write_text(s)
