"""Build from dated directories. Only derivatives and web files enter _site."""
import datetime
import hashlib
import io
import json
import re
import shutil
import sys
from pathlib import Path
from PIL import Image, ImageOps, ImageCms

out = Path('_site')
public = '--publish' in sys.argv
folders = sorted((p for p in Path('photos').iterdir() if p.is_dir() and not p.name.startswith('.')), reverse=True)
demo = not folders
profile = Path('profile.json')
info = json.loads(profile.read_text()) if profile.exists() else {}
if public and (demo or not all(info.get(k) for k in ['bio','email','social']) or not Path('portrait.jpg').exists()):
    sys.exit('Publication blocked. Add real collections, portrait and profile in Manager first.')
if out.exists():
    shutil.rmtree(out)
shutil.copytree('web',out)
(out/'img').mkdir()

def render(path):
    key = hashlib.sha256(path.read_bytes()).hexdigest()[:24]
    with Image.open(path) as src:
        im = ImageOps.exif_transpose(src)
        icc = im.info.get('icc_profile')
        if icc:
            im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)),
                                           ImageCms.createProfile('sRGB'),outputMode='RGB')
        im = im.convert('RGB')
        im.info.clear()
        widths = sorted({min(im.width,w) for w in [360,800,1440,2560]})
        for w in widths:
            copy = im.resize((w,max(1,round(w*im.height/im.width))),Image.Resampling.LANCZOS)
            copy.save(out/f'img/{key}-{w}.webp',quality=88 if w>800 else 83)
        return dict(key=key,w=im.width,h=im.height,widths=widths)

albums = []
if demo:
    pics = [render(p) for p in sorted(Path('samples').glob('*.jpg'))]
    for i,title in enumerate(['In Passing','Adriatic','In Bloom','Afternoon','Movement','Val d’Orcia']):
        albums.append(dict(title=title,date=f'2025-0{6-i}-01',cover=0,home=[0] if i==5 else [],
                           photos=[pics[j] for j in (i,(i+4)%6,(i+2)%6)]))
else:
    selection = Path('home.json')
    featured = json.loads(selection.read_text()) if selection.exists() else {}
    for folder in folders:
        match = re.fullmatch(r'([1-9]\d{3}(?:-\d{4}|-\d{2}(?:-\d{2})?)?) (.+)',folder.name)
        prefix,title = match.groups() if match else ('',folder.name)
        config = folder/'layout.json'
        layout = json.loads(config.read_text()) if config.exists() else {}
        date = layout.get('date',prefix)
        title = layout.get('title',title)
        if date:
            try:
                if not re.fullmatch(r'[1-9]\d{3}(?:-\d{4}|-\d{2}(?:-\d{2})?)?',date):
                    raise ValueError
                if len(date)==9:
                    if date[:4]>=date[5:]:
                        raise ValueError
                else:
                    datetime.date.fromisoformat(date+{4:'-01-01',7:'-01',10:''}[len(date)])
            except ValueError:
                sys.exit(f'Check the collection date for {folder}')
        files = sorted([p.name for p in folder.iterdir() if not p.name.startswith('.') and
                        p.suffix.lower() in ('.jpg','.jpeg','.png','.webp')],key=str.casefold)
        if not files:
            sys.exit(f'No supported photos in {folder}')
        order = list(dict.fromkeys([f for f in layout.get('order',[]) if f in files]+files))
        cover = layout.get('cover')
        cover = order.index(cover) if cover in order else 0
        name = featured.get('name')
        home = [order.index(name)] if featured.get('folder') == folder.name and name in order else []
        albums.append(dict(title=title,date=date,source=folder.name,cover=cover,home=home,
                           photos=[render(folder/f) for f in order]))
def sort_date(album):
    value = album['date']
    return value[5:] if len(value)==9 else value

albums.sort(key=lambda a:a['title'].casefold())
albums.sort(key=sort_date,reverse=True)
if not any(a['home'] for a in albums):
    albums[0]['home']=[albums[0]['cover']]
if Path('homepage.jpg').is_file():
    info['homepage']=render(Path('homepage.jpg'))
if Path('portrait.jpg').exists():
    info['portrait']=render(Path('portrait.jpg'))
for a in albums:
    slug = re.sub('[^a-z0-9]+','-',a['title'].lower()).strip('-')
    source = a.pop('source',None)
    legacy = len(a['date'])==10 and (not source or source==a['date']+' '+a['title'])
    key = a['title'] if legacy else source
    prefix = a['date'] if legacy else 'collection'
    a['url'] = prefix+'-'+slug[:50]+'-'+hashlib.sha256(key.encode()).hexdigest()[:12 if not legacy else 8]+'.html'
for page in ['collections.html','about.html']+[a['url'] for a in albums]:
    shutil.copyfile(out/'index.html',out/page)
(out/'data.js').write_text('const portfolio = '+json.dumps(dict(albums=albums,info=info,demo=demo))+';')
size = sum(p.stat().st_size for p in out.rglob('*') if p.is_file())
print(f'{len(albums)} collections. Pages output {size/1e6:.2f} MB / 1000 MB')
if size>=800_000_000:
    print('::warning::Approaching GitHub Pages 1 GB limit')
if size>=1_000_000_000:
    sys.exit('Reduce archive size before deployment')
