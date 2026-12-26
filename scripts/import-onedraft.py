"""从受信任的 OneDraft 本地检出导入。仅执行其时长定义，保留独立的 overrides.json。"""
import ast, inspect, json, re, shutil, subprocess, sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
src = Path(sys.argv[1]).resolve() / 'motion'
pack = root / 'packs/onedraft'
def read(p):
    return json.loads(p.read_text())
def write(p, data):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')

def extract_durations():
    # 生成器包含 HTML/CSS/示例。只提取时长函数及它们的局部依赖。
    sys.path.insert(0, str(src / 'tools'))
    import render_motion as original
    original.duration_for('data-story', {'points': []})
    code = ['# Generated from OneDraft (MIT), see ../LICENSE. Do not edit.', 'import json, sys', 'rules = {}']
    for key, mod in sorted(sys.modules.copy().items()):
        if not key.startswith('_gen_'):
            continue
        tree = ast.parse(inspect.getsource(mod))
        functions = [f for f in tree.body if isinstance(f, ast.FunctionDef) and f.name.startswith('_') and f.name not in ('_strip','_defaults')]
        code += ['def register():']
        for f in functions:
            code += ['    ' + line for line in ast.unparse(f).splitlines()]
        items = [(n, '', spec) for n, spec in getattr(mod, 'L', {}).items()]
        items.extend((n, mode, spec) for n, modes in getattr(mod, 'MODES', {}).items() for mode,spec in modes.items())
        if key == '_gen_bo':
            code += ['    '+ast.unparse(a) for a in tree.body if isinstance(a,ast.Assign) and isinstance(a.value,ast.Lambda)]
        for n,mode,spec in items:
            fn = spec['dur']
            if key == '_gen_bo':
                defaults = inspect.getclosurevars(fn).nonlocals['dv']
                fn = fn.__defaults__[0]
            if fn.__name__ == '<lambda>':
                node, = [f for f in ast.walk(tree) if isinstance(f, ast.Lambda) and f.lineno == fn.__code__.co_firstlineno]
                expr = ast.unparse(node)
            else:
                expr = fn.__name__
            if key == '_gen_bo':
                expr = "lambda d, f=("+expr+"), dv="+repr(defaults)+": f({**dv, **{k:v for k,v in d.items() if v not in (None,'')}})"
            code.append(f'    rules[{(n,mode)!r}] = {expr}')
        code.append('register()')
    body = ast.parse(inspect.getsource(original.duration_for)).body[0].body
    early = [stmt for stmt in body if isinstance(stmt, (ast.If,ast.Assign)) and stmt.lineno < next(n.lineno for n in body if isinstance(n,ast.Try) and n is not body[0])]
    code.append('''
def duration_for(template, data):
    rule = rules.get((template, str(data.get('mode') or ''))) or rules.get((template, ''))
    if rule:
        return rule({k: json.loads(v) if isinstance(v, str) and v.strip().startswith(('[', '{')) else v for k,v in data.items()})''')
    for stmt in early:
        code.extend('    '+line for line in ast.unparse(stmt).splitlines())
    code += ['    raise ValueError(template)', "if __name__ == '__main__':", "    print(duration_for(sys.argv[1], json.load(sys.stdin)))"]
    target = pack / 'runtime/duration.py'
    target.write_text('\n'.join(code)+'\n')
    sys.path.insert(0, str(target.parent))
    import duration
    return original.duration_for, duration.duration_for

source_duration, duration = extract_durations()
catalog = read(src / 'catalog/layouts.json')
groups = {intent: row[0] for row in read(root/'catalog/categories.json') for intent in row[3]}
for origin, dest in [('templates/_shared','shared'),('vendor/fonts','fonts')]:
    shutil.copytree(src/origin, pack/dest, dirs_exist_ok=True)
for name in ['LICENSE','motion/THIRD_PARTY.md']:
    shutil.copy(src.parent/name, pack)
(pack/'styles').mkdir(exist_ok=True)
for style in catalog['styles']:
    shutil.copy(src/'styles'/(style['name']+'.css'),pack/'styles')
rev = subprocess.check_output(['git','-C',src,'rev-parse','HEAD'],text=True).strip()
write(pack/'pack.json',dict(id='onedraft',upstream='https://github.com/WebJeffery/onedraft',revision=rev,
  license='MIT',author='Rae Pam',styles=catalog['styles'], intents=catalog['intents']))
for item in catalog['layouts']:
    name = item['name']
    assert re.fullmatch('[a-z0-9-]+', name)
    dest = pack/'templates'/name
    dest.mkdir(parents=True,exist_ok=True)
    shutil.copy(src/'templates'/name/'template.html', dest)
    examples = []
    for path in item['examples'] or [f'motion/templates/{name}/example-apex.json']:
        file = src.parent/path
        assert file.resolve().is_relative_to((src/'templates'/name).resolve())
        data = read(file)
        if name=='screen-annotate':
            data.pop('source',None)
        path = 'examples/'+file.name
        write(dest/path,data)
        examples.append(path)
    if name=='screen-annotate':
        sample = read(dest/examples[0])
        sample.update(duration=5, annotations=[dict(sample['annotations'][0], **{'in':0.4,'out':4.9})])
        examples.insert(0,'examples/preview.json')
        write(dest/examples[0],sample)
    data = read(dest/examples[0])
    seconds = duration(name,data)
    assert seconds == source_duration(name,data), name
    params = []
    for var in item['vars']:
        v = data.get(var['id'],var['default'])
        kind = {list:'array',dict:'object',int:'number',float:'number',bool:'boolean'}.get(type(v),'text')
        params.append(dict(var,type=kind))
    write(dest/'manifest.json',dict(id='onedraft/'+name,engine='gsap-html',type='layout',entry='template.html',
        name={'zh':item['label'],'en':name.replace('-',' ').title()},category=groups[item['intents'][0]],
        intents=item['intents'],tags=item['intent_names'],tone=item['tone'],slot={'overlay':'over'}.get(item['slot'],item['slot']),
        description=item['when'],speech=item['example'],examples=examples,parameters=params,hidden=item['hidden_vars'],
        defaultStyle='botoffice',aspect='9x16' if name=='vertical-frame' else '16x9',seconds=seconds,license='MIT'))
print('Imported',len(catalog['layouts']),'layouts and',len(catalog['styles']),'styles at',rev)
