"""Adiciona/atualiza uma matéria em tools/materias.json antes de outra (por pasta) e regera o menu.
Uso: python tools/add.py '<json da matéria>' <pasta_seguinte|fim>"""
import json, os, sys, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'tools', 'materias.json')
ms = json.load(open(P, encoding='utf-8'))
m = json.loads(sys.argv[1]); antes = sys.argv[2]
ms = [x for x in ms if x['pasta'] != m['pasta']]
i = next((k for k, x in enumerate(ms) if x['pasta'] == antes), len(ms))
ms.insert(i, m)
json.dump(ms, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
subprocess.run([sys.executable, '-I', os.path.join(ROOT, 'tools', 'menu.py')], check=True)
