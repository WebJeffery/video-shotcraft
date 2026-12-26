import { spawnSync } from 'node:child_process'
import { readFileSync } from 'node:fs'
import { resolve } from 'node:path'

const base = resolve(import.meta.dirname, '..')
const {styles} = JSON.parse(readFileSync(resolve(base, 'pack.json')))
for(const {name} of styles){
  const result = spawnSync(process.execPath, ['runtime/motion.mjs','batch','data-story','--changed','--style',name,'--dir','out/styles/'+name],{cwd:base,stdio:'inherit'})
  if(result.status!==0) throw Error('Style render failed: '+name)
}
