import assert from 'node:assert/strict'
import { readFileSync, readdirSync, mkdirSync, writeFileSync } from 'node:fs'
import { resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

const root = resolve(import.meta.dirname, '..')
const read = name => JSON.parse(readFileSync(resolve(root, name), 'utf8'))
const slug = /^[a-z0-9]+(?:-[a-z0-9]+)*$/
const unique = keys => assert.equal(new Set(keys).size, keys.length, 'Duplicate keys: '+keys.filter((k,i)=>keys.indexOf(k)!==i))

export function catalog() {
  const categories = read('catalog/categories.json')
  unique(categories.map(row=>row[0]))
  unique(categories.flatMap(row=>row[3]))
  const { cards } = read('gallery/api/library.json')
  const shots = cards.flatMap(card=>card.styles.map(style=>({
    id:'shotcraft/'+style.key, type:'shot', engine:'remotion', category:card.category,
    card:card.name, name:style.label, description:style.description || card.summary, tags:card.tags
  })))
  const layouts = [], packs = []
  for (const dir of readdirSync(resolve(root,'packs'),{withFileTypes:true}).filter(d=>d.isDirectory())) {
    const pack = dir.name
    assert.match(pack,slug)
    const base = 'packs/'+pack+'/'
    const metadata = read(base+'pack.json')
    assert.equal(metadata.id, pack)
    packs.push(metadata)
    unique(metadata.styles.map(s=>s.name))
    for (const s of metadata.styles) {
      assert.match(s.name,slug)
      assert.ok(readFileSync(resolve(root,base,'styles',s.name+'.css')).length)
    }
    const overrides = read(base+'overrides.json')
    const templates = readdirSync(resolve(root, base,'templates')).filter(s=>slug.test(s)).sort()
    for (const name of templates) {
      const path = base+'templates/'+name+'/'
      const raw = read(path+'manifest.json')
      const m = {...raw,...overrides[raw.id]}
      assert.equal(m.id,pack+'/'+name)
      assert.ok(m.name.zh && m.name.en && m.description && m.license && m.seconds>0 && m.examples.length,m.id)
      assert.ok(categories.some(([key])=>key===m.category), m.id)
      assert.ok(metadata.styles.some(s=>s.name===m.defaultStyle),m.id)
      assert.ok(m.intents.every(i=>categories.some(row=>row[3].includes(i))),m.id)
      assert.ok(['16x9','9x16','3x4'].includes(m.aspect),m.id)
      assert.equal(m.entry,'template.html')
      assert.ok(readFileSync(resolve(root,path,m.entry),'utf8').includes('__timelines'),m.id)
      unique(m.parameters.map(p=>p.id))
      for (const ex of m.examples) {
        assert.match(ex,/^examples\/[\w.-]+\.json$/)
        assert.ok(read(path+ex))
      }
      layouts.push({...m,path})
    }
    for (const key of Object.keys(overrides)) assert.ok(layouts.some(m=>m.id===key),key)
  }
  unique([...shots,...layouts].map(m=>m.id))
  return {version:2,categories,packs,shots,layouts}
}
if (process.argv[1]===fileURLToPath(import.meta.url)) {
  const index=catalog()
  const entries = [...index.shots,...index.layouts]
  const search = entries.map(m=>({id:m.id,category:m.category,engine:m.engine,name:m.name,description:m.description,tags:m.tags}))
  const [cmd='validate', ...terms]=process.argv.slice(2)
  if(cmd==='build') {
    const dir=resolve(root,'catalog/generated')
    mkdirSync(dir,{recursive:true})
    for(const [name,data] of Object.entries({library:index,search})) writeFileSync(resolve(dir,name+'.json'),JSON.stringify(data)+'\n')
  } else if(cmd==='search') {
    for (const row of search.filter(r=>terms.every(q=>JSON.stringify(r).toLowerCase().includes(q.toLowerCase()))))
      console.log(row.id, row.name.zh || row.name, row.category)
  } else if(cmd!=='validate') throw Error('Expected build, search or validate')
  console.log(index.shots.length+' shots, '+index.layouts.length+' layouts, '+index.layouts.reduce((n,m)=>n+m.examples.length,0)+' examples')
}
