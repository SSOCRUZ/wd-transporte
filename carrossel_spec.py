"""Uso: python3 carrossel_spec.py spec.json pasta_saida
spec: {"capa": {"kicker","titulo","sub"}, "dicas": [{"titulo","texto"}...], "cta": {"titulo","texto"}, "nome": "prefixo-dos-arquivos"}"""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carrossel import cover, tip, cta, render
from PIL import Image
spec = json.load(open(sys.argv[1], encoding='utf-8')); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
n = 2 + len(spec['dicas'])
slides = [cover(spec['capa']['kicker'], spec['capa']['titulo'], spec['capa']['sub'], n)]
slides += [tip(str(i+1), d['titulo'], d['texto'], i+2, n) for i, d in enumerate(spec['dicas'])]
slides += [cta(spec['cta']['titulo'], spec['cta']['texto'], n, n)]
render(slides, out)
for i in range(1, n+1):
    Image.open(f'{out}/slide-{i}.png').convert('RGB').save(f"{out}/{spec['nome']}-{i}.jpg", quality=92)
    os.remove(f'{out}/slide-{i}.png')
print('ok', n, 'slides')
