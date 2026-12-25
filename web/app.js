const {albums,info,demo}=portfolio
const main=document.querySelector('main')
const page=location.pathname.split('/').pop()||'index.html'
const album=albums.find(a=>a.url===page)
const dialog=document.querySelector('dialog')
function el(tag,parent,text=''){
  const node=document.createElement(tag)
  node.textContent=text
  parent.append(node)
  return node
}
function link(parent,url,text){
  const a=el('a',parent,text)
  a.href=url
  return a
}
function photo(parent,p,label,sizes='(max-width:700px) 94vw, 36vw',lazy=true){
  const img=el('img',parent)
  img.alt=label
  img.width=p.w
  img.height=p.h
  img.loading=lazy?'lazy':'eager'
  img.sizes=sizes
  img.srcset=p.widths.map(w=>src(p,w)+' '+w+'w').join(',')
  img.src=src(p,p.widths[0])
  return img
}
function src(p,w){return 'img/'+p.key+'-'+w+'.webp'}
function addDate(parent,{date}){
  if(!date)return
  if(date.length===9){
    el('span',parent,date.replace('-','–')).className='year-range'
    return
  }
  let label=date
  if(date.length>4){
    const full=date.length===10
    const day=full?date:date+'-01'
    label=new Date(day+'T12:00:00Z').toLocaleDateString('en-GB',{
      day:full?'numeric':undefined,month:'long',year:'numeric',timeZone:'UTC'
    })
  }
  el('time',parent,label).dateTime=date
}
const current=document.querySelector('nav a[href="'+(album?'collections.html':page)+'"]')
current.setAttribute('aria-current','page')
if(page!=='index.html')document.title=(album?.title||current.textContent)+' — Polina Kurdiuk'
if(demo)el('small',document.querySelector('header'),'Preview · AI sample images')
function batch(items,render){
  let count=0
  const more=el('button',main,'Load more')
  more.className='more'
  function append(){
    items.slice(count,count+24).forEach((item,i)=>render(item,count+i))
    count+=24
    more.hidden=count>=items.length
  }
  more.onclick=append
  append()
}
if(page==='index.html'){
  document.body.classList.add('home')
  document.querySelector('.brand').textContent='photography portfolio'
  const a=albums.find(item=>item.home.length)
  const anchor=link(el('section',main),info.homepage?'collections.html':a.url)
  anchor.setAttribute('aria-label',info.homepage?'View collections':'View '+a.title)
  photo(anchor,info.homepage||a.photos[a.home[0]],info.homepage?'Homepage photograph':a.title,'100vw',false).fetchPriority='high'
  const band=el('div',anchor.parentNode)
  band.className='signature'
  el('h1',band,'Polina Kurdiuk')
  const footer=el('footer',band)
  if(info.email)link(footer,'mailto:'+info.email,info.email)
  for(const address of (info.social||'').split(/\s+/).filter(Boolean)){
    if(!URL.canParse(address))continue
    const url=new URL(address)
    if(url.protocol!=='https:')continue
    const host=url.hostname.replace(/^www\./,'')
    link(footer,url.href,host==='instagram.com'?'Instagram':host)
  }
}else if(page==='collections.html'){
  const grid=el('div',main)
  grid.className='grid'
  batch(albums,(a,n)=>{
    const anchor=link(grid,a.url)
    photo(anchor,a.photos[a.cover],a.title,undefined,n>=3)
    const caption=el('div',anchor)
    el('span',caption,a.title)
    addDate(caption,a)
  })
}else if(album){
  el('h1',main,album.title)
  addDate(main,album)
  const gallery=el('div',main)
  gallery.className='gallery'
  batch(album.photos,(p,i)=>{
    const button=el('button',gallery)
    photo(button,p,album.title+' — '+(i+1))
    button.onclick=()=>show(album.photos,i)
  })
}else if(page==='about.html'){
  main.className='about'
  if(info.portrait)photo(el('button',main),info.portrait,'Polina Kurdiuk').parentNode.onclick=()=>show([info.portrait],0)
  else el('div',main,'Portrait pending').className='placeholder'
  const bio=el('article',main)
  el('h1',bio,'Polina Kurdiuk')
  el('p',bio,info.bio||'Biography and photography background pending.')

}
let list,index,start
const [closeButton,prev,next]=dialog.querySelectorAll('button')
function show(items,i){
  list=items
  index=(i+list.length)%list.length
  const p=list[index]
  const img=dialog.querySelector('img')
  img.src=src(p,p.widths.at(-1))
  img.alt=(album?.title||'Portrait')+' '+(index+1)
  dialog.querySelector('output').value=(index+1)+' / '+items.length
  prev.hidden=next.hidden=list.length===1
  if(!dialog.open)dialog.showModal()
}
closeButton.onclick=()=>dialog.close()
prev.onclick=()=>show(list,index-1)
next.onclick=()=>show(list,index+1)
dialog.onkeydown=e=>{
  if(e.key==='ArrowRight')next.click()
  if(e.key==='ArrowLeft')prev.click()
}
dialog.ontouchstart=e=>start=e.touches[0]
dialog.ontouchend=e=>{
  const t=e.changedTouches[0],dx=t.clientX-start.clientX
  if(Math.abs(dx)>Math.max(45,Math.abs(t.clientY-start.clientY)))show(list,index-Math.sign(dx))
}
