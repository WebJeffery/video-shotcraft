import { chromium } from 'playwright'
import { spawn, execFileSync } from 'node:child_process'
import { once } from 'node:events'
import { readFileSync, existsSync, mkdirSync, readdirSync, renameSync, writeFileSync } from 'node:fs'
import { resolve, dirname, join } from 'node:path'
import { createHash } from 'node:crypto'
import { parseArgs } from 'node:util'

const base = resolve(import.meta.dirname,'..')
const read = p => readFileSync(join(base,p),'utf8')
const json = p => JSON.parse(read(p))
const {positionals:[command,...ids],values:args} = parseArgs({allowPositionals:true,options:{
  data:{type:'string'}, output:{type:'string'}, style:{type:'string'}, aspect:{type:'string'},
  jobs:{type:'string'}, changed:{type:'boolean'}, dir:{type:'string'}
}})
const overrides = json('overrides.json')
const templates = readdirSync(join(base,'templates')).filter(n=>/^[a-z0-9-]+$/.test(n)).map(n=> {
  const m = json('templates/'+n+'/manifest.json')
  return {...m,...overrides[m.id],slug:n}
})
const styles = json('pack.json').styles
const ffmpeg = process.env.FFMPEG || 'ffmpeg'
const batch = ['batch','preview'].includes(command)
const sizes = {'16x9':[1920,1080], '9x16':[1080,1920], '3x4':[1080,1440]}
const gsap = 'node_modules/gsap/dist/gsap.min.js'
const dir = resolve(args.dir || join(base,'out'))
const fingerprint = createHash('sha256')
for (const p of ['runtime/motion.mjs','runtime/duration.py','shared/base.css','shared/ink.js',gsap,...readdirSync(join(base,'fonts'),{recursive:true}).filter(x=>/\.(css|woff2?)$/.test(x)).sort().map(x=>'fonts/'+x)]) {
  fingerprint.update(readFileSync(join(base,p)))
}
const runtimeHash = fingerprint.digest('hex')

async function render(browser,m) {
  const path = 'templates/'+m.slug+'/'
  const style = args.style || m.defaultStyle
  const aspect = args.aspect || m.aspect
  if (!styles.some(s=>s.name===style) || !Object.hasOwn(sizes,aspect)) throw Error('Unknown style or aspect')
  const [width,height] = sizes[aspect]
  const data = args.data ? JSON.parse(readFileSync(args.data,'utf8')) : json(path+m.examples[0])
  const seconds = Number(execFileSync('python3',['-B',join(base,'runtime/duration.py'),m.slug],{input:JSON.stringify(data)}))
  if (!(seconds>0 && seconds<=600)) throw Error('Invalid duration')
  const html = read(path+m.entry).replaceAll('__W__',String(width)).replaceAll('__H__',String(height)).replaceAll('__DUR__',String(seconds))
  const css = read('styles/'+style+'.css')
  const hash = createHash('sha256').update(runtimeHash+html+css+JSON.stringify([data,m.posterAt])).digest('hex')
  const target = batch ? join(dir,m.slug+'.mp4') : resolve(args.output || join(dir,m.slug+'.mp4'))
  const info = join(dir,m.slug+'.json')
  const poster = join(dir,m.slug+'.webp')
  if (batch && args.changed && existsSync(info) && existsSync(target) && existsSync(poster) && JSON.parse(readFileSync(info)).hash===hash) return
  mkdirSync(dirname(target),{recursive:true})
  for (const [k,v] of Object.entries(data)) {
    if (k !== 'canvas' && v && typeof v==='object') data[k]=JSON.stringify(v)
    else if (['hold','highlight','current'].includes(k)) data[k]=String(v)
  }
  if (batch && (!data.bg || data.bg==='green')) data.bg='paper'
  const page = await browser.newPage({viewport:{width,height},deviceScaleFactor:batch ? .5 : 1, serviceWorkers:'block'})
  const errors = []
  page.on('pageerror',e=>errors.push(e.message))
  const bodies = new Map([['/index.html',html],['/vars.js','window.__OC_VARS = '+JSON.stringify(data)+';'],
    ['/style.css',css],['/base.css',read('shared/base.css')],['/ink.js',read('shared/ink.js')],['/gsap.min.js',read(gsap)]])
  await page.route('**/*',route=>{
    const {origin,pathname:p}=new URL(route.request().url())
    if (origin!=='https://motion.invalid') return route.abort()
    if (bodies.has(p)) return route.fulfill({body:bodies.get(p),contentType:p.endsWith('.js')?'text/javascript':p.endsWith('.css')?'text/css':'text/html; charset=utf-8'})
    if (/^\/fonts\/(files\/)?[\w.-]+\.(css|woff2?)$/.test(p)) return route.fulfill({path:join(base,p)})
    return route.abort()
  })
  let encoder
  try {
    await page.goto('https://motion.invalid/index.html')
    if(errors.length) throw Error(errors.join(', '))
    await page.evaluate(async()=>{
      await document.fonts.ready
      if(!window.__timelines?.root) throw Error('Missing timeline')
      window.__timelines.root.pause(0)
    })
    if (batch && m.slug==='ab-split') {
      // Actual exports leave the chroma key intact for the user's own footage.
      await page.evaluate(()=>{
        for(const [index,pane] of document.querySelectorAll('.ab-scr').entries()) {
          if (pane.children.length) continue
          const good=index===0
          Object.assign(pane.style,{
            display:'grid',placeContent:'center',justifyItems:'center',
            background:good?'#203c36':'#f1efeb',color:good?'#fffdf6':'#68635d',
            padding:'0 70px',boxSizing:'border-box',fontSize:good?'64px':'34px',
            fontWeight:good?'900':'500',lineHeight:'1.55'
          })
          if(good){
            const kicker=document.createElement('div')
            kicker.textContent='01   /   START SMALL'
            Object.assign(kicker.style,{color:'#f8d468',font:'bold 25px monospace',letterSpacing:'3px'})
            const headline=document.createElement('div')
            headline.textContent='先做两分钟'
            pane.append(kicker,headline)
          }else{
            pane.textContent='当你觉得任务太大时，可以试着把任务拆成更小的部分，先做两分钟，再决定接下来要做什么。'
          }
        }
      })
    }
    const cdp=await page.context().newCDPSession(page)
    const temp=target+'.partial.mp4'
    const fps=batch?24:30
    const frames=Math.ceil(seconds*fps)
    encoder=spawn(ffmpeg,['-loglevel','error','-y','-f','image2pipe','-framerate',String(fps),'-i','pipe:0','-an','-c:v','libx264','-threads','2','-pix_fmt','yuv420p','-preset','veryfast','-crf',batch?'23':'16','-movflags','+faststart',temp],{stdio:['pipe','ignore','inherit']})
    let failure
    encoder.stdin.on('error',e=>{failure=e})
    const closed=once(encoder,'close')
    closed.catch(e=>{failure=e})
    for(let i=0;i<frames;i++){
      if(failure) throw failure
      await page.evaluate(async t=>{window.__timelines.root.seek(t,false); await document.fonts.ready},i/fps)
      const {data:image}=await cdp.send('Page.captureScreenshot',batch?{format:'jpeg',quality:90}:{format:'png'})
      if(!encoder.stdin.write(Buffer.from(image,'base64'))) await once(encoder.stdin,'drain')
    }
    encoder.stdin.end()
    if((await closed)[0]!==0 || errors.length) throw Error('Render failed '+errors.join(', '))
    renameSync(temp,target)
    if(batch) {
      execFileSync(ffmpeg,['-loglevel','error','-y','-ss',String(seconds*(m.posterAt??.72)),'-i',target,'-frames:v','1','-c:v','libwebp','-quality','85',poster])
      if (!existsSync(poster)) throw Error('No poster')
      writeFileSync(info,JSON.stringify({hash,seconds:frames/fps,style,aspect,frames,fps}))
    }
    console.log(m.slug,frames,seconds,'s',target)
  } finally {encoder?.kill(); await page.close()}
}
const selected = ids.length ? ids.map(id=>{
  const m=templates.find(x=>x.id===id||x.slug===id)
  if(!m) throw Error('Unknown template '+id)
  return m
}) : templates
if(command==='info') console.log(JSON.stringify(selected,null,2))
else if(command==='styles') console.log(styles)
else if(['batch','render','preview'].includes(command) && (command==='batch' || selected.length===1)){
  if (batch && (args.style || args.aspect || args.data) && !args.dir) throw Error('Set --dir for custom previews')
  const browser=await chromium.launch({channel:'chromium'})
  async function worker(){
    while(selected.length) {
      const m=selected.shift()
      try { await render(browser,m) } catch(e){console.error('FAILED',m.slug,e);process.exitCode=1}
    }
  }
  try {await Promise.all(Array.from({length:Math.min(6,Math.max(1,Number(args.jobs)||3))},worker))}
  finally {await browser.close()}
} else throw Error('Use info, styles, preview <id>, render <id> or batch [ids]')
