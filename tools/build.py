import json,datetime
from PIL import Image
d=json.load(open('/home/user/mobile_src/raw.json'))
songs={}
for s in d['songs']:
  pages=[]
  for p in s.get('pages',[]):
    im=Image.open('/home/user/mahanaim-praise/img/%s.jpg'%p['a']);pages.append({'a':p['a'],'w':im.width,'h':im.height,'n':p.get('n') or []})
  songs[s['id']]={'id':s['id'],'title':s.get('title',''),'artist':s.get('artist',''),'key':s.get('key',''),'lyrics':s.get('lyrics',''),'pages':pages}
contis=[{k:c.get(k,'') for k in('id','date','service','title','status')}|{'items':c.get('items',[])} for c in d['contis']]
contis.sort(key=lambda c:c['date'])
json.dump({'v':datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y-%m-%d %H:%M'),'songs':songs,'contis':contis},open('/home/user/mahanaim-praise/data.json','w'),ensure_ascii=False,separators=(',',':'))
