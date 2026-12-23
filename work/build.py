from pathlib import Path
import json,csv,zipfile
out=Path('outputs')
a=out/'Apercu'
p=[
['Canapé 1 place','solo',899,'112 × 105 × 72 cm','Un dossier qui se prolonge en accoudoirs pour créer un coin lecture à soi.',30,'5194 9749 31c1'],
['Canapé 2 places','duo',1190,'190 × 108 × 76 cm','Une assise à partager, avec un dossier bas qui laisse la vue dégagée.',7,'8f77 cc70 1820 0622'],
['Canapé 3 places','trio',1350,'240 × 108 × 76 cm','Deux mètres quarante de courbes pour se retrouver à trois ou s’allonger de tout son long.',1,'6f79 020f 8794 579c 6324 1f86'],
['Petit pouf','petit-pouf',329,'80 × 80 × 36 cm','Un repose-pieds arrondi à glisser devant le canapé. Osez le contraste ou jouez le ton sur ton.',26,'020f 5194 a5a6 8a2d'],
['Pouf long','pouf-long',849,'Longueur 180 cm · profondeur et hauteur à confirmer','Un grand repose-pieds qui suit la ligne du canapé, pour étendre les jambes à deux.',3,'716f']]
names='Ivoire|Lin|Perle|Gris fumé|Anthracite|Noir|Grenat|Mandarine|Orange et graphite|Rose et graphite|Rose et prune|Aubergine|Anis et violet|Or et graphite|Citron et noir|Citron et marine|Citron|Pistache|Anis et graphite|Anis et noir|Olive et marine|Sapin|Marine|Cobalt|Denim|Framboise|Brume|Sauge|Pin|Paon|Brique|Ocre'.split('|')
coords=[(1050,290),(150,640),(145,290),(150,470),(145,820),(140,1000),(1460,630),(1190,635),(1320,630),(1470,810),(1470,990),(1600,810),(1340,990),(1190,805),(1060,810),(570,640),(1050,465),(700,640),(1060,990),(700,990),(565,810),(560,990),(1610,990),(280,990),(285,640),(1600,630),(480,380),(430,640),(420,820),(420,995),(1380,380),(1050,640)]
colors=[[f'RB-{j:02} · {n}',*xy] for j,(n,xy) in enumerate(zip(names,coords),1)]
with open(out/'Catalogue.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f)
 w.writerow('Handle,Title,Body (HTML),Vendor,Published,Option1 Name,Option1 Value,Variant SKU,Variant Price,Variant Requires Shipping,Variant Taxable,Variant Fulfillment Service,Variant Inventory Policy,Status'.split(','))
 for t,h,r,d,b,c,g in p:
  for i,(name,x,y) in enumerate(colors):
   w.writerow(['ondea-'+h,*([t,b+' '+d,'Ondéa','FALSE','Coloris'] if not i else ['']*5),name,h.upper()+'-'+name[:5],r,'TRUE','TRUE','manual','deny','draft' if not i else ''])
s=Path('work/page').read_text().replace('PRODUCTS',json.dumps(p,ensure_ascii=False)).replace('COLORS',json.dumps(colors,ensure_ascii=False))
assets=list((a/'assets').iterdir())
def page(live):
 urls={f.name:("{{ '"+f.name+"' | asset_url }}" if live else 'assets/'+f.name) for f in assets}
 data=[]
 for _,h,*_ in p:
  data.append("""{% assign item = all_products['ondea-"""+h+"""'] %}[{% for v in item.variants %}[{{ v.option1 | slice: 0, 5 | json }},{{ v.id | json }},{{ v.price }},{{ v.available }}]{% unless forloop.last %},{% endunless %}{% endfor %}]""")
 return s.replace('SOURCEFILE',urls['nuances.js']).replace('ASSETS',json.dumps(urls)).replace('LIVE','['+','.join(data)+']' if live else 'null').replace('HEADSHOP','{{ content_for_header }}' if live else '').replace('BODYSHOP','{{ content_for_layout }}' if live else '').replace('POLICIES',"""{% for policy in shop.policies %}{% if policy.body != blank %}<a href="{{ policy.url }}">{{ policy.title | escape }}</a>{% endif %}{% endfor %}<a href="mailto:{{ shop.email | escape }}">Contact</a>""" if live else '').replace('DIRECT', '{{ product.handle | json }}' if live else 'null')
(a/'index.html').write_text(page(False))
with zipfile.ZipFile(out/'Ondea.zip','w',8) as z:
 for f in assets:z.write(f,'assets/'+f.name)
 z.writestr('layout/theme.liquid',page(True))
 for t in ['index','product','collection','list-collections','cart','search','404','page','blog','article','password']:
  z.writestr('templates/'+t+'.liquid',{'page':'<article>{{ page.content }}</article>','404':'<article>Page introuvable</article>','password':"{% form 'storefront_password' %}{{ form.errors | default_errors }}<input type='password' name='password'><button>Entrer</button>{% endform %}"}.get(t,'{% comment %}Ondéa{% endcomment %}'))
 z.writestr('config/settings_schema.json','[]')
 z.writestr('config/settings_data.json','{"current":{}}')
 z.writestr('locales/fr.default.json','{}')
