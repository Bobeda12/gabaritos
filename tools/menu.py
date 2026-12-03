"""Reescreve a lista MATERIAS do assets/menu.js a partir de tools/materias.json (na ordem do arquivo)."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ms = json.load(open(os.path.join(ROOT, 'tools', 'materias.json'), encoding='utf-8'))
js = open(os.path.join(ROOT, 'assets', 'menu.js'), encoding='utf-8').read()
bloco = 'window.MATERIAS = ' + json.dumps(ms, ensure_ascii=False, indent=2) + ';'
js, n = re.subn(r'window\.MATERIAS = \[.*?\n\];', lambda m: bloco, js, flags=re.S)
assert n == 1
open(os.path.join(ROOT, 'assets', 'menu.js'), 'w', encoding='utf-8').write(js)
print('menu:', ', '.join(m['aba'] + (' (bloqueada)' if m.get('libera') else '') for m in ms))
