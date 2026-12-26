# Generated from OneDraft (MIT), see ../LICENSE. Do not edit.
import json, sys
rules = {}
def register():
    def _n(d, k):
        v = d.get(k) or []
        return len(v) if isinstance(v, list) else 3
    rules[('venn', '')] = lambda d: round(0.9 + min(3, _n(d, 'sets')) * 0.55 + 0.7 + (0.6 if d.get('note') else 0) + 2.2, 2)
    rules[('quadrant', '')] = lambda d: round(1.7 + _n(d, 'items') * 0.35 + 0.4 + (0.6 if d.get('note') else 0) + 2.2, 2)
    rules[('logic-tree', '')] = lambda d: round(1.25 + sum((0.7 + len((b or {}).get('children') or []) * 0.15 for b in (d.get('branches') or [])[:4])) + 0.2 + (0.6 if d.get('note') else 0) + 2.2, 2)
    rules[('cycle', '')] = lambda d: round(1.2 + min(6, _n(d, 'steps')) * 0.3 * (1 + max(1, min(2, int(d.get('loops') or 1)))) + (0.6 if d.get('note') else 0) + 2.0, 2)
    rules[('fishbone', '')] = lambda d: round(1.6 + min(6, _n(d, 'causes')) * 0.55 + 0.3 + (0.6 if d.get('note') else 0) + 2.2, 2)
    rules[('radar', '')] = lambda d: round((3.0 if any(((a or {}).get('b') is not None for a in d.get('axes') or [])) else 2.3) + (0.6 if d.get('note') else 0) + 2.4, 2)
register()
def register():
    def _n(d, k, dflt=3):
        v = d.get(k)
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except Exception:
                return dflt
        return len(v) if isinstance(v, list) else dflt
    rules[('spy-titles', '')] = lambda d: round(4.6 + len(d.get('title') or '') * 0.05 + 1.8, 2)
    rules[('text-flash-cuts', '')] = lambda d: round(0.15 + _n(d, 'words', 4) * (max(0.3, float(d.get('hold') or 0.55)) + 0.04) + 2.4, 2)
    rules[('game-show', '')] = lambda d: round(0.9 + 1.4 + (_n(d, 'items', 5) - 1) * max(0.35, float(d.get('beat') or 0.6)) + 0.7 + 2.2, 2)
    rules[('caption-news', '')] = lambda d: round(0.5 + _n(d, 'lines', 3) * 1.6 + 2.0, 2)
    rules[('news-package', '')] = lambda d: round(0.9 + _n(d, 'items', 4) * 0.12 + 4.5, 2)
    rules[('newsreel', '')] = lambda d: round(0.3 + _n(d, 'cards', 3) * (max(1, float(d.get('hold') or 1.8)) + 0.35) + 1.2, 2)
    rules[('kino-montage', '')] = lambda d: round(0.9 + _n(d, 'lines', 2) * 0.35 + 0.2 + 1.3 + 2.0, 2)
    rules[('city-symphony', '')] = lambda d: round(0.5 + _n(d, 'cells', 12) * max(0.12, float(d.get('beat') or 0.25)) + 0.5 + 0.9 + 2.2, 2)
    rules[('countdown', '')] = lambda d: round(0.5 + min(9, _n(d, 'panels', 9)) * 1.0 + 2.6, 2)
register()
def register():
    def _l(d, k):
        v = d.get(k)
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except Exception:
                return []
        return v if isinstance(v, list) else []
    rules[('pen-plotter', '')] = lambda d: round(0.9 + sum((0.3 + 1.2 + len(s.get('values') or []) * 0.18 + 0.3 for s in _l(d, 'series')[:3])) + 0.9 + (0.5 if d.get('note') else 0) + 2.0, 2)
    rules[('one-line', '')] = lambda d: round(0.5 + 1.1 * max(2, len(_l(d, 'steps'))) + 0.6 + 2.2, 2)
    rules[('desktop-flythrough', '')] = lambda d: round(1.2 + (max(1, len(_l(d, 'apps'))) - 1) * 1.3 + 1 + 2.0, 2)
    rules[('living-screencast', '')] = lambda d: round(1.0 + len(_l(d, 'steps')) * 1.6 + 2.0, 2)
    rules[('security-xray', '')] = lambda d: round(0.8 + sum((1.5 + (2.0 if x.get('flag') else 0.9) for x in _l(d, 'items')[:5])) + 1.0, 2)
    rules[('thermal-camera', '')] = lambda d: round(0.8 + len(_l(d, 'spots')[:5]) * 0.7 + 2.4, 2)
    rules[('teardown', '')] = lambda d: round(2.3 + len(_l(d, 'layers')[:6]) * 0.25 + 2.3 + 1.8, 2)
    rules[('precise-mechanism', '')] = lambda d: round(0.6 + len(_l(d, 'parts')[:5]) * 0.3 + 4.5, 2)
    rules[('assembly-line', '')] = lambda d: round(1.3 + len(_l(d, 'stations')[:5]) * 1.3 + 0.6 + 1.8, 2)
    rules[('instruction-manual', '')] = lambda d: round(0.6 + (len(_l(d, 'steps')[:9]) + (1 if d.get('last') else 0)) * 0.45 + 2.0, 2)
register()
def register():
    def _l(d, k):
        v = d.get(k)
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except Exception:
                return []
        return v if isinstance(v, list) else []
    rules[('transit-map', '')] = lambda d: round(0.6 + max(1, len(_l(d, 'lines'))) * 2.2 * 0.7 + 2.2 * 0.3 + 2.2, 2)
    rules[('map-explainer', '')] = lambda d: round(0.4 + len(_l(d, 'levels')[:5]) * 1.3 + 2.4, 2)
    rules[('satellite-briefing', '')] = lambda d: 7.0
    rules[('lidar-survey', '')] = lambda d: round(1.5 + 3.2 + 2.4, 2)
    rules[('data-stripes', '')] = lambda d: round(2.6 + len(_l(d, 'notes')[:3]) * 1.0 + 2.0, 2)
    rules[('data-blocks', '')] = lambda d: round(0.6 + len(_l(d, 'labels')) * 0.45 + 2.6, 2)
    rules[('spreadsheet', '')] = lambda d: round(0.8 + len(_l(d, 'rows')) * 0.35 + 0.6 + 1.1 + len(_l(d, 'highlight')) * 0.25 + 0.3 + 2.2, 2)
    rules[('pictogram-count', '')] = lambda d: round(0.4 + max(10, min(200, int(d.get('count') or 100))) * min(0.04, 2.2 / max(10, min(200, int(d.get('count') or 100)))) + 1.0 + max(0, int(d.get('hl') or 0)) * 0.2 + 2.2, 2)
    rules[('flow-field', '')] = lambda d: 6.6
    rules[('agent-sim', '')] = lambda d: round(0.8 + max(3, min(12, int(d.get('steps') or 12))) * 0.45 + 2.2, 2)
register()
def register():
    def _l(d, k):
        v = d.get(k)
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except Exception:
                return []
        return v if isinstance(v, list) else []
    rules[('archive-lighttable', '')] = lambda d: round(0.5 + len(_l(d, 'docs')[:4]) * 0.2 + 0.3 + max(1, min(len(_l(d, 'docs')[:4]), int(d.get('target') or 3))) * 1.0 + 1.1 + 1.8, 2)
    rules[('briefing-board', '')] = lambda d: round(0.8 + len(_l(d, 'options')[:4]) * 0.15 + len(_l(d, 'criteria')[:5]) * (0.5 + len(_l(d, 'options')[:4]) * 0.12) + 2.6, 2)
    rules[('radar-scan', '')] = lambda d: round(0.5 + 2.0 * 2 + 1.6, 2)
    rules[('evidence-timeline', '')] = lambda d: round(0.8 + len(_l(d, 'events')[:6]) * 0.55 + 0.3 + 1.3 + 2.0, 2)
    rules[('telestrator', '')] = lambda d: round(1.1 + len(_l(d, 'marks')[:6]) * 0.9 + 2.0, 2)
    rules[('cutaway', '')] = lambda d: round(1.3 + 0.7 + len(_l(d, 'parts')[:6]) * 0.4 + 2.0, 2)
    rules[('iso-journey', '')] = lambda d: round(0.8 + len(_l(d, 'steps')[:7]) * 0.25 + (len(_l(d, 'steps')[:7]) - 1) * 0.7 + 1.8, 2)
    rules[('long-pan', '')] = lambda d: round(0.6 + 1.6 * max(1, len(_l(d, 'marks')[:6])) + 0.8 + 1.6, 2)
    rules[('microgame', '')] = lambda d: round(0.2 + sum((max(0.6, 1.4 * 0.82 ** i) + 0.02 for i in range(len(_l(d, 'levels')[:6])))) + (2.02 if d.get('boss') else 0) + 2.0, 2)
register()
def register():
    def _l(d, k):
        v = d.get(k)
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except Exception:
                return []
        return v if isinstance(v, list) else []
    rules[('anime-dash', '')] = lambda d: round(0.7 + len(_l(d, 'lines')[:3]) * 0.5 + 2.4, 2)
    rules[('boil-list', '')] = lambda d: round(0.6 + len(_l(d, 'items')[:6]) * 0.4 + 2.8, 2)
    rules[('sticker-swap', '')] = lambda d: round(0.8 + len(_l(d, 'owners')[:5]) * 1.5 + 2.0, 2)
    rules[('variety-pop', '')] = lambda d: round(0.2 + len(_l(d, 'words')[:4]) * 0.7 + 2.0, 2)
    rules[('pastel-picks', '')] = lambda d: round(0.5 + len(_l(d, 'items')[:6]) * 0.25 + 2.6, 2)
    rules[('manga-moment', '')] = lambda d: round(0.3 + (len(_l(d, 'panels')[:6]) + (1 if d.get('final') else 0)) * 0.7 + 1.8, 2)
    rules[('retro-lesson', '')] = lambda d: round(1.2 + 0.6 + len(_l(d, 'points')[:4]) * 0.7 + 2.0, 2)
    rules[('rubber-sign', '')] = lambda d: 4.6
    rules[('portal-worlds', '')] = lambda d: round(0.9 + (len(_l(d, 'worlds')[:5]) + (1 if d.get('final') else 0)) * 1.4 + 1.2, 2)
    rules[('sticker-slap', '')] = lambda d: round(0.7 + len(_l(d, 'stickers')[:6]) * 0.45 + 2.2, 2)
register()
def register():
    def _l(d, k):
        v = d.get(k)
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except Exception:
                return []
        return v if isinstance(v, list) else []
    rules[('brick-stack', '')] = lambda d: round(0.5 + len(_l(d, 'blocks')[:7]) * 0.45 + 2.2, 2)
    rules[('glass-hero', '')] = lambda d: round(1.2 + len(_l(d, 'features')[:6]) * 0.25 + 2.6, 2)
    rules[('iso-crowd', '')] = lambda d: round(1.0 + len(_l(d, 'people')[:8]) * 0.35 + 2.2, 2)
    rules[('popup-book', '')] = lambda d: round(0.9 + len(_l(d, 'layers')[:5]) * 0.45 + 2.4, 2)
    rules[('soft-icons', '')] = lambda d: round(0.6 + len(_l(d, 'items')[:6]) * 0.5 + 2.4, 2)
    rules[('tilt-shift', '')] = lambda d: round(0.5 + len(_l(d, 'spots')[:6]) * 1.0 + 1 + 1.6, 2)
    rules[('pixel-quest', '')] = lambda d: round(0.8 + len(_l(d, 'stages')[:6]) * 0.1 + (len(_l(d, 'stages')[:6]) - 1) * 0.8 + 2.0, 2)
    rules[('aurora-quote', '')] = lambda d: 5.5
    rules[('firefly-text', '')] = lambda d: 5.6
    rules[('liquid-morph', '')] = lambda d: round(0.3 + len(_l(d, 'words')[:5]) * (0.8 + max(0.6, float(d.get('hold') or 1))) + 1.4, 2)
    rules[('synthwave-title', '')] = lambda d: 5.0
register()
def register():
    def _l(d, k):
        v = d.get(k)
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except Exception:
                return []
        return v if isinstance(v, list) else []
    rules[('gilded-initial', '')] = lambda d: round(2.4 + min(4, len(d.get('text') or '') * 0.06) + 1.8, 2)
    rules[('ink-bloom', '')] = lambda d: round(1.0 + len(d.get('text') or '') * 0.22 + 2.4, 2)
    rules[('origami-fold', '')] = lambda d: round(0.8 + len(_l(d, 'steps')[:4]) * 1.3 + 0.8 + 1.8, 2)
    rules[('shadow-play', '')] = lambda d: round(0.8 + len(_l(d, 'scenes')[:4]) * 2.6 + 0.4, 2)
    rules[('stained-window', '')] = lambda d: round(0.8 + len(_l(d, 'panes')[:6]) * 0.45 + 2.6, 2)
    rules[('ukiyo-scroll', '')] = lambda d: round(1.9 + len(_l(d, 'lines')[:4]) * 0.45 + 2.0, 2)
    rules[('pencil-hatch', '')] = lambda d: round(0.5 + len(_l(d, 'parts')[:5]) * 1.2 + 1.8, 2)
    rules[('crayon-page', '')] = lambda d: round(3.3 + len(_l(d, 'lines')[:3]) * 1.3 + 1.8, 2)
    rules[('impasto-strokes', '')] = lambda d: 5.0
register()
def register():
    def _l(d, k):
        v = d.get(k)
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except Exception:
                return []
        return v if isinstance(v, list) else []
    rules[('chalk-board', '')] = lambda d: round(0.7 + len(d.get('title') or '') / 10 + sum((len(x) / 14 + 0.15 for x in _l(d, 'lines')[:5])) + 0.7 + len(d.get('note') or '') / 12 + 2.2, 2)
    rules[('tablet-sketch', '')] = lambda d: round(0.5 + len(d.get('title') or '') / 12 + 0.3 + sum((0.8 + len(x) / 14 + 0.6 for x in _l(d, 'nodes')[:5])) + 2.0, 2)
    rules[('marker-words', '')] = lambda d: round(0.3 + sum((len(w) / 6 + 0.5 for w in _l(d, 'words')[:4])) + 0.4 + len(d.get('note') or '') / 14 + 1.8, 2)
    rules[('math-derive', '')] = lambda d: round(0.5 + sum((0.6 + max(0.4, len(str((x or ['', ''])[1])) * 0.05) for x in _l(d, 'steps')[:5])) + 0.8 + 1.8, 2)
    rules[('sketchnote-map', '')] = lambda d: round(1.1 + len(_l(d, 'branches')[:6]) * 0.45 + 2.2, 2)
    rules[('stick-teacher', '')] = lambda d: round(0.4 + len(d.get('title') or '') / 12 + sum((0.3 + len(x) / 12 + 0.4 for x in _l(d, 'items')[:5])) + 1.8, 2)
    rules[('pen-wash', '')] = lambda d: 6.0
    rules[('whiteboard-flow', '')] = lambda d: round(0.4 + len(d.get('title') or '') / 10 + 0.3 + sum((1.0 + len(x) / 12 + 0.7 for x in _l(d, 'steps')[:5])) + 1.8, 2)
register()
def register():
    def _l(d, k):
        v = d.get(k)
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except Exception:
                return []
        return v if isinstance(v, list) else []
    rules[('pixel-rpg', '')] = lambda d: round(max(0.6 + sum((len(x) / 16 + 0.7 for x in _l(d, 'lines')[:3])), 3.0 + len(_l(d, 'stats')[:4]) * 0.2 + 1.0) + 2.0, 2)
    rules[('microscope-zoom', '')] = lambda d: round(0.3 + len(_l(d, 'levels')[:4]) * 1.8 + 2.4, 2)
    rules[('scope-wave', '')] = lambda d: round(0.4 + len(_l(d, 'states')[:4]) * 2 + 0.8, 2)
    rules[('case-file', '')] = lambda d: round(1.1 + len('档案：' + (d.get('subject') or '')) / 10 + 0.5 + sum((0.25 + len(f.get('v') or '') / 16 for f in _l(d, 'fields')[:5])) + 0.6 + 1.8, 2)
    rules[('pop-wall', '')] = lambda d: 5.2
    rules[('riso-layers', '')] = lambda d: 6.0
    rules[('travel-poster', '')] = lambda d: 4.6
    rules[('woodcut-carve', '')] = lambda d: 6.4
register()
def register():
    def _l(d, k):
        v = d.get(k)
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except Exception:
                return []
        return v if isinstance(v, list) else []
    rules[('scale-zoom', '')] = lambda d: round(0.3 + len(_l(d, 'stops')[:6]) * 1.5 + 1.2, 2)
    rules[('shape-morph', '')] = lambda d: round(0.5 + len(_l(d, 'steps')[:5]) * 1.4 + 1.6, 2)
    rules[('silhouette-beat', '')] = lambda d: round(0.5 + 16 * 0.45 + 0.8, 2)
    rules[('hud-lock', '')] = lambda d: round(1.9 + sum((0.25 + len(r.get('v') or '') / 18 for r in _l(d, 'readouts')[:5])) + 2.0, 2)
    rules[('dither-print', '')] = lambda d: 5.6
    rules[('office-helper', '')] = lambda d: 9.0
    rules[('vhs-tape', '')] = lambda d: 6.6
    rules[('double-exposure', '')] = lambda d: round(0.8 + len(_l(d, 'words')[:4]) * 1.4 + 1.8, 2)
    rules[('scratch-film', '')] = lambda d: 6.2
register()
def register():
    def _l(d, k):
        v = d.get(k)
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except Exception:
                return []
        return v if isinstance(v, list) else []
    rules[('collage-card', '')] = lambda d: 3.6
    rules[('ransom-title', '')] = lambda d: round(0.3 + len(str(d.get('word') or 'STYLE')[:8]) * 0.16 + len(_l(d, 'tags')[:3]) * 0.25 + len(_l(d, 'note')[:3]) * 0.3 + 2.4, 2)
register()
def register():
    rules[('terminal', '')] = lambda d: round((1.0 if d.get('title') else 0.3) + 0.7 + sum((max(0.4, len(x.get('text', '')) * 0.05) + 0.35 if x.get('type') == 'in' else 0.55 for x in d['lines'])) + 2.2, 2)
    rules[('assembly-steps', '')] = lambda d: round(1.3 + len(d['steps']) * 1.0 + 0.4 + 2.0, 2)
    rules[('route-map', '')] = lambda d: round(1.2 + 0.8 * (len(d['stations']) - 1) + 0.3 + 1.0 + 2.0, 2)
    rules[('receipt', '')] = lambda d: round(0.8 + 0.3 + 0.3 + len(d['items']) * 0.45 + 0.9 + (0.6 if d.get('footer') else 0) + 2.4, 2)
    rules[('exploded', '')] = lambda d: round(1.9 + len(d['parts']) * 0.7 + 0.6 + 2.2, 2)
    rules[('split-flap', '')] = lambda d: round(0.8 + (len(str(d.get('value', ''))) - 1) * 0.12 + (6 + (len(str(d.get('value', ''))) - 1) * 2) * 0.07 + 0.6 + 2.5, 2)
    rules[('detective-board', '')] = lambda d: round(1.2 + len(d['clues']) * 0.82 + 0.4 + 0.6 + 2.3, 2)
    rules[('option-wall', '')] = lambda d: round(1.3 + sum((0.8 + len(o.get('points', [])) * 0.3 for o in d['options'])) + (1.0 if int(d.get('winner', 0) or 0) else 0) + 2.2, 2)
    rules[('quest-list', '')] = lambda d: round(1.4 + len(d['quests']) * 0.5 + 0.2 + min(len(d['quests']), int(d.get('done', 0) or 0)) * 0.5 + 2.2, 2)
register()
def register():
    rules[('breaking-news', '')] = lambda d: round(1.9 + max(4, len(d.get('points', [])) * 2.2) + 0.3, 2)
    rules[('museum-exhibit', '')] = lambda d: round(1.1 + len(d['items']) * 0.9 + 0.5 + 2.2, 2)
    rules[('pictogram-beats', '')] = lambda d: round(0.3 + len(d['beats']) * 0.75 + 0.1 + 0.4 + 1.0 + 2.0, 2)
    rules[('isometric-stack', '')] = lambda d: round(1.1 + len(d['layers']) * 0.7 + 0.5 + 2.2, 2)
    rules[('before-after', '')] = lambda d: round(1.0 + 1.5 + 1.3 + 2.5, 2)
    rules[('data-story', '')] = lambda d: round(1.4 + 0.45 * (len(d['points']) - 1) + 0.6 + 2.6, 2)
    rules[('trailer', '')] = lambda d: round(0.5 + len(d['lines']) * 1.1 + 0.1 + 1.2 + 2.2, 2)
    rules[('mood-forecast', '')] = lambda d: round(1.1 + len(d['days']) * 0.55 + 0.6 + 2.4, 2)
    rules[('scoreboard', '')] = lambda d: round(2.0 + 0.5 + 3.0, 2)
    rules[('comic-panels', '')] = lambda d: round(0.3 + len(d['panels']) * 1.1 + (0.4 if d.get('boom') else 0) + 2.2, 2)
    rules[('proof-steps', '')] = lambda d: round(1.1 + len(d['steps']) * 0.9 + 0.2 + 0.9 + 2.4, 2)
register()
def register():
    rules[('chat-thread', '')] = lambda d: round(0.9 + 0.6 + sum((1.5 if m.get('from') != 'me' else 0.75 for m in d['messages'])) + 2.0, 2)
    rules[('notif-stack', '')] = lambda d: round(0.7 + len(d['items']) * 0.55 + 0.1 + 1.6 + (0.6 if d.get('punch') else 0) + 1.8, 2)
    rules[('ui-morph', '')] = lambda d: round(1.0 + len(d['states']) * 1.6 + 1.2, 2)
    rules[('recipe', '')] = lambda d: round(1.3 + len(d['items']) * 0.9 + (1.0 if d.get('result') else 0) + 2.2, 2)
    rules[('kinetic-quote', '')] = lambda d: round(0.5 + len(d['lines']) * 0.75 + 0.3 + 0.6 + len(d.get('keywords') or []) * 0.35 + 2.2, 2)
    rules[('funnel', '')] = lambda d: round(1.0 + len(d['stages']) * 0.8 + (0.7 if d.get('note') else 0) + 2.2, 2)
    rules[('browser-demo', '')] = lambda d: round(0.9 + 0.8 + 0.75 + 0.3 + min(1.4, len(d['query']) * 0.09) + 0.7 + len(d['results']) * 0.15 + 0.65 + 1.8, 2)
    rules[('sketch-to-real', '')] = lambda d: round(1.0 + 3 * 1.7 + 1.6, 2)
    rules[('xray-reveal', '')] = lambda d: round(1.0 + 1.0 + 3.3 + 2.0, 2)
    rules[('hero-stat', '')] = lambda d: round(0.6 + 1.4 + len(str(d['number'])) * 0.12 + 1.0 + 2.0, 2)
    rules[('frame-break', '')] = lambda d: round(2.0 + 0.8 + (0.4 if d.get('sub') else 0) + 2.0, 2)
register()
def register():
    def _cur(d):
        st = d.get('stations') or []
        try:
            c = int(d.get('current', 1))
        except Exception:
            c = 1
        c = max(1, min(len(st) or 1, c))
        s = st[c - 1] if st else {}
        return s if isinstance(s, dict) else {'name': s}
    rules[('station-path', '')] = lambda d: round(1.0 + 1.0 + 0.18 * 1 + 0.5 + (0.45 if d.get('desc') or _cur(d).get('desc') else 0) + 2.2, 2)
    rules[('ab-split', '')] = lambda d: round(1.6 + max(1.0, float(d.get('hold') or 6)) + (1.2 if d.get('winner') in ('left', 'right') else 0) + 0.6, 2)
    rules[('score-gauge', '')] = lambda d: round(2.3 + 1.2 + 0.4 + (0.5 if d.get('sub') else 0) + 2.0, 2)
register()
def register():
    rules[('camera-journey', '')] = lambda d: round(0.2 + 0.9 + len(d['scenes']) * max(0.8, float(d.get('hold') or 1.8)) + (len(d['scenes']) - 1) * 1.1 + 0.4, 2)
    rules[('tape-title', '')] = lambda d: round(1.2 + (0.4 if d.get('sub') else 0) + 2.2, 2)
    rules[('color-wipe', '')] = lambda d: round(0.4 + max(0.4, float(d.get('hold') or 1.0)) + 0.5, 2)
register()
def register():
    rules[('agenda-flash', '')] = lambda d: round(0.1 + len(d['items']) * max(0.6, float(d.get('per') or 1.2)) + 0.4, 2)
    rules[('side-tags', '')] = lambda d: round(0.35 + len(d['tags']) * max(0.2, float(d.get('gap') or 0.7)) + max(0.5, float(d.get('hold') or 2.5)), 2)
register()
def register():
    rules[('frame-question', '')] = lambda d: round(0.5 + sum((len(s) * 0.045 + 0.15 for s in d.get('lines') or [])) + len(d.get('question', '')) * 0.06 + max(0.5, float(d.get('hold') or 2.5)), 2)
    rules[('dual-stat', '')] = lambda d: round(0.2 + (min(3, len(d['items'])) - 1) * 0.25 + 1.4 + max(0.5, float(d.get('hold') or 2.5)), 2)
    rules[('collage-title', '')] = lambda d: round(0.2 + len([c for c in d.get('text', '') if c.strip()]) * 0.12 + 0.2 + (0.5 if d.get('sub') else 0) + len((d.get('notes') or [])[:2]) * 0.35 + 0.5 + 2.2, 2)
register()
def register():
    def _l(d, k):
        v = d.get(k)
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except Exception:
                v = []
        return v if isinstance(v, list) else []
    def _f(d, k, dv):
        try:
            return float(d.get(k) or dv)
        except Exception:
            return dv
    def _progress_dur(d):
        (ch, ds) = (_l(d, 'chapters'), _l(d, 'durations'))
        try:
            ds = [float(x) for x in ds]
        except Exception:
            ds = []
        if ch and len(ds) == len(ch) and all((x > 0 for x in ds)):
            return round(sum(ds), 2)
        return round(2.0 * max(1, len(ch)), 2)
    rules[('text-flash-cuts', 'relay')] = lambda d: round(0.15 + max(1, len(_l(d, 'words')[:6])) * (0.47 + max(0.45, _f(d, 'hold', 0.55))) + 0.8, 2)
    rules[('sticker-slap', 'brush')] = lambda d: round(0.2 + 0.3 + max(0.5, _f(d, 'hold', 1.6)) + 0.2, 2)
    rules[('cycle', 'orbit')] = lambda d: round(1.0 + len(_l(d, 'steps')[:6]) * 0.45 + 0.5 + 1.6, 2)
    rules[('chapter-bar', 'progress')] = lambda d: _progress_dur(d)
register()
def register():
    rules[('term-chain', '')] = lambda d: round(0.45 + len((d.get('tags') or [])[:4]) * 0.2 + 0.2 if d.get('tags') else 0.15 + (min(4, max(1, len(d.get('cards') or []))) - 1) * (0.5 if len(d.get('cards') or []) <= 2 else 0.3) + 0.3, 2) + max(0.3, float(d.get('hold') or 1.2))
register()
def register():
    rules[('prompt-form', '')] = lambda d: round(0.6 + sum((len(r.get('text', '')) * 0.055 + 0.5 for r in (d.get('rows') or [])[:5])) + (0.3 if d.get('result') else 0) + max(0.5, float(d.get('hold') or 2.0)), 2)
    rules[('multi-cursor', '')] = lambda d: round(0.6 + sum((len(s) * 0.075 + 0.4 for s in d.get('lines') or [])) + 0.5 * len(d.get('marks') or []) + max(0.5, float(d.get('hold') or 1.5)), 2)
register()
def register():
    H = lambda d, base: round(base + float(d.get('hold') or 1.5), 2)
    n = lambda d, k: len(d.get(k) or [])
    rules[('bo-title', '')] = lambda d, f=(lambda d: H(d, 2.4)), dv={'title': '我的 AI 同事们', 'sub': '一人公司 · 第 12 期', 'hat': 'red', 'hold': '1.5'}: f({**dv, **{k:v for k,v in d.items() if v not in (None,'')}})
    rules[('bo-chapter', '')] = lambda d, f=(lambda d: H(d, 2.0)), dv={'tag': 'CHAPTER 01', 'title': '一个群，\\n三家 Agent', 'desc': '方案、写码、复查，交给同一个群接力完成', 'hat': 'yellow', 'hold': '1.5'}: f({**dv, **{k:v for k,v in d.items() if v not in (None,'')}})
    rules[('bo-window', '')] = lambda d, f=(lambda d: H(d, 1.0 + n(d, 'members') * 0.12 + n(d, 'messages') * 0.45 + 1.0)), dv={'tag': '设置 → 群聊', 'window': 'BotOffice · 群聊', 'members': [{'name': 'Claude', 'role': '策划', 'color': 'pink'}, {'name': 'Codex', 'role': '写码', 'color': 'mint'}, {'name': 'Grok', 'role': '复查', 'color': 'sky'}, {'name': '小黑', 'role': '剪辑', 'color': 'yellow'}], 'messages': [{'name': 'Claude', 'text': '先拆成三步：界面、接口、测试。', 'color': 'pink'}, {'name': 'Codex', 'text': '界面写好了，接口跑通。', 'color': 'mint'}, {'name': 'Grok', 'text': '复查：第 12 行按钮太挤，其余没问题。', 'color': 'sky'}], 'button': '发给群 →', 'hold': '1.5'}: f({**dv, **{k:v for k,v in d.items() if v not in (None,'')}})
    rules[('bo-evidence', '')] = lambda d, f=(lambda d: H(d, 2.3 + n(d, 'cards') * 0.25)), dv={'title': '大家怎么用', 'cards': [{'name': '示例用户 A', 'handle': '@sample_1', 'quote': '“排队的任务回家前就跑完了。”', 'tag': '出门后用手机看进度', 'color': 'pink'}, {'name': '示例用户 B', 'handle': '@sample_2', 'quote': '“三家 Agent 在一个群里接力。”', 'tag': '一个群处理三个仓库', 'color': 'sky'}, {'name': '示例用户 C', 'handle': '@sample_3', 'quote': '“谁在等我回话，点一下就知道。”', 'tag': '工位卡一眼看谁卡住', 'color': 'mint'}], 'hold': '1.5'}: f({**dv, **{k:v for k,v in d.items() if v not in (None,'')}})
    rules[('bo-branch', '')] = lambda d, f=(lambda d: H(d, 2.0 + n(d, 'branches') * 0.2)), dv={'title': '一个仓库，两个工作区', 'root': {'title': 'main', 'desc': '同一个仓库', 'color': 'yellow'}, 'branches': [{'title': 'notes-ui', 'desc': '界面任务 · 独立目录', 'color': 'mint'}, {'title': 'notes-docs', 'desc': '文档任务 · 独立目录', 'color': 'pink'}], 'hold': '1.5'}: f({**dv, **{k:v for k,v in d.items() if v not in (None,'')}})
    rules[('bo-sticky', '')] = lambda d, f=(lambda d: H(d, 2.1)), dv={'title': '把意见写在代码旁边', 'window': 'diff · style.css', 'code': ['.toolbar {', '  display: flex;', '  gap: 4px;', '  padding: 8px 12px;', '}', '- .btn { margin: 0 2px; }', '+ .btn { margin: 0 12px; }'], 'note': '按钮太挤', 'note_sub': '第 12 行，间距改 12px', 'hold': '1.5'}: f({**dv, **{k:v for k,v in d.items() if v not in (None,'')}})
    rules[('bo-badge', '')] = lambda d, f=(lambda d: H(d, 2.6)), dv={'title': '新同事\\n报到', 'desc': '每个 Bot 一张工牌：部门、职责、工时，一眼看清', 'dept': 'CR', 'name': '选题编辑', 'duty': '每天早上交 3 个选题', 'id': 'CR-07', 'hours': '9:00–18:00', 'level': 'Lv.3', 'avatar': '>_', 'button': '招聘 · 1 金币', 'hold': '1.5'}: f({**dv, **{k:v for k,v in d.items() if v not in (None,'')}})
    rules[('bo-flow', '')] = lambda d, f=(lambda d: H(d, 1.2 + n(d, 'steps') * 0.75 + 0.6)), dv={'title': '一条视频的流水线', 'steps': [{'title': '选题', 'desc': '对标库挑一条'}, {'title': '文案', 'desc': '导演稿 + 口播'}, {'title': '剪辑', 'desc': '自动出剪映草稿'}, {'title': '发布', 'desc': '标题 / 封面 / 话题'}], 'summary': '选题 → 文案 → 剪辑 → 发布，一个群接力', 'hold': '1.5'}: f({**dv, **{k:v for k,v in d.items() if v not in (None,'')}})
    rules[('bo-compare', '')] = lambda d, f=(lambda d: H(d, 2.0 + n(d, 'rows') * 0.24)), dv={'title': '用之前 vs 用之后', 'left': '之前', 'right': '之后', 'rows': [{'label': '写一条文案', 'a': '6h', 'b': '1h', 'pa': 75, 'pb': 12}, {'label': '剪一条视频', 'a': '8h', 'b': '2h', 'pa': 100, 'pb': 25}, {'label': '每周更新', 'a': '1 条', 'b': '4 条', 'pa': 15, 'pb': 60}], 'hold': '1.5'}: f({**dv, **{k:v for k,v in d.items() if v not in (None,'')}})
    rules[('bo-checklist', '')] = lambda d, f=(lambda d: H(d, 1.4 + n(d, 'items') * 0.48)), dv={'title': '上线前 5 件事', 'items': ['封面大字不超过 12 个', '开头 3 秒说结果', '字幕全部校对', '置顶评论写好', '发布时间定在晚 8 点'], 'stamp': '全部\\n搞定', 'hold': '1.5'}: f({**dv, **{k:v for k,v in d.items() if v not in (None,'')}})
    rules[('bo-fan', '')] = lambda d, f=(lambda d: H(d, 2.7)), dv={'title': '我常用的 4 个工具', 'tools': [{'name': 'Claude', 'desc': '写稿 · 拆解', 'color': 'pink'}, {'name': '剪映', 'desc': '剪辑 · 字幕', 'color': 'yellow'}, {'name': 'Obsidian', 'desc': '笔记 · 素材', 'color': 'lilac'}, {'name': 'BotOffice', 'desc': '让它们一起干活', 'color': 'red'}], 'hold': '1.5'}: f({**dv, **{k:v for k,v in d.items() if v not in (None,'')}})
    rules[('bo-phone', '')] = lambda d, f=(lambda d: H(d, 1.4 + n(d, 'items') * 0.45)), dv={'title': '你不在的时候', 'desc': '同事们一直在干活，\\n回来看一眼就知道进度', 'items': [{'name': 'Codex', 'text': '接口跑通，等你看一眼', 'time': '02:14', 'color': 'mint'}, {'name': 'Claude', 'text': '选题写好 3 个', 'time': '07:30', 'color': 'pink'}, {'name': 'Grok', 'text': '复查完了，2 处要改', 'time': '08:05', 'color': 'sky'}, {'name': '小黑', 'text': '草稿已推到剪映', 'time': '08:40', 'color': 'yellow'}], 'hold': '1.5'}: f({**dv, **{k:v for k,v in d.items() if v not in (None,'')}})
    rules[('bo-timeline', '')] = lambda d, f=(lambda d: H(d, 1.2 + n(d, 'events') * 0.25)), dv={'title': '跟着老板过一天', 'events': [{'time': '09:00', 'text': '大家坐好了', 'color': 'white'}, {'time': '11:00', 'text': '招一位新同事', 'color': 'pink'}, {'time': '14:00', 'text': '群里接力干活', 'color': 'sky'}, {'time': '17:00', 'text': '看白板谁卡住', 'color': 'mint'}, {'time': '23:00', 'text': '下班，办公室还亮', 'color': 'night'}], 'hold': '1.5'}: f({**dv, **{k:v for k,v in d.items() if v not in (None,'')}})
    rules[('bo-cycle', '')] = lambda d, f=(lambda d: H(d, 1.6 + n(d, 'items') * 0.3)), dv={'title': '越用越顺手', 'desc': '每次复盘都写进它的记忆，\\n下次少说一遍', 'center': '记忆', 'items': ['做', '复盘', '写进记忆', '下次更快'], 'hold': '1.5'}: f({**dv, **{k:v for k,v in d.items() if v not in (None,'')}})
    rules[('bo-quote', '')] = lambda d, f=(lambda d: H(d, 2.2)), dv={'quote': '你不是一个人在创业', 'mark': '创业', 'by': '—— 有一盏灯，一直为你亮着', 'tag': '今日金句', 'hold': '2.0'}: f({**dv, **{k:v for k,v in d.items() if v not in (None,'')}})
    rules[('bo-outro', '')] = lambda d, f=(lambda d: H(d, 2.4)), dv={'line': '人下班了，', 'line2': '办公室还亮着', 'sub': '下期见 · 你的账号名', 'hold': '1.5'}: f({**dv, **{k:v for k,v in d.items() if v not in (None,'')}})
register()

def duration_for(template, data):
    rule = rules.get((template, str(data.get('mode') or ''))) or rules.get((template, ''))
    if rule:
        return rule({k: json.loads(v) if isinstance(v, str) and v.strip().startswith(('[', '{')) else v for k,v in data.items()})
    if template == 'workflow-flow':
        nodes = data['nodes'] if isinstance(data['nodes'], list) else json.loads(data['nodes'])
        return round(1.2 + len(nodes) * 1.0 + 0.2 + 0.6 + 1.2, 2)
    if template == 'vertical-frame':
        return float(data.get('duration', 2.0))
    if template == 'screen-annotate':
        return float(data['duration'])
    L = lambda v: v if isinstance(v, (list, dict)) else json.loads(v)
    if template == 'numbered-list':
        n = len(L(data['items']))
        hi = int(data.get('highlight', 0) or 0)
        return round(1.3 + n * 0.9 + (0.9 if hi else 0) + 1.8, 2)
    if template == 'compare-card':
        (nl, nr) = (len(L(data['left']).get('points', [])), len(L(data['right']).get('points', [])))
        return round(1.3 + 0.6 + nl * 0.45 + 0.6 + 0.6 + nr * 0.45 + (0.8 if data.get('winner') else 0) + (0.8 if data.get('verdict') else 0) + 1.8, 2)
    if template == 'quote-card':
        q = data.get('quote', '')
        lines = max(1, -(-len(q) // 10))
        return round(0.95 + lines * 0.45 + len(L(data.get('marks', '[]'))) * 0.35 + 0.6 + 3.0, 2)
    if template == 'definition-card':
        return round(2.3 + len(L(data.get('marks', '[]'))) * 0.35 + (0.6 if data.get('example') else 0) + 3.0, 2)
    if template == 'framework':
        n = len(L(data['items']))
        base = 1.9 if data.get('mode') == 'quadrant' else 1.3
        return round(base + n * 0.8 + (0.8 if int(data.get('highlight', 0) or 0) else 0) + 2.2, 2)
    if template == 'timeline':
        n = len(L(data['events']))
        return round(1.5 + n * 0.8 + (0.8 if int(data.get('highlight', 0) or 0) else 0) + 2.0, 2)
    if template == 'data-bar':
        if data.get('mode') == 'big':
            return 5.5
        return round(1.3 + len(L(data['bars'])) * 0.55 + 0.6 + 2.2, 2)
    if template == 'tool-card':
        return round(2.8 + len(L(data.get('features', '[]'))) * 0.45 + 2.8, 2)
    if template == 'news-headline':
        return round(2.5 + len(L(data.get('points', '[]'))) * 0.45 + 3.0, 2)
    if template == 'recap':
        return round(1.6 + len(L(data['items'])) * 0.7 + (2.2 if data.get('cta') else 0.6) + 1.2, 2)
    if template == 'series-open':
        return round(0.6 + len(L(data.get('tools', '[]'))) * 0.35 + 2.4, 2)
    if template == 'chapter-bar':
        return 1.0
    if template == 'guide-card':
        return round(0.55 + float(data.get('hold', 3)) + 0.5, 2)
    if template == 'pain-solution':
        sol = L(data.get('solution', '{}'))
        return round(1.8 + len(L(data['pains'])) * 0.7 + 0.9 + len(sol.get('points', [])) * 0.4 + 2.5, 2)
    if template == 'brand-outro':
        return 3.0
    raise ValueError(template)
if __name__ == '__main__':
    print(duration_for(sys.argv[1], json.load(sys.stdin)))
