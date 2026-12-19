"""Post único (uma imagem, 1080x1350) da WD Transporte.
Uso: python3 post_unico.py spec.json pasta_saida
spec: {"nome": "prefixo", "kicker": "TEXTO CURTO", "titulo": "Frase principal", "sub": "Uma linha de apoio",
       "estilo": "escuro" | "foto" | "claro"}
- escuro: fundo azul-marinho com as faixas laranja (frases, avisos, datas)
- foto: foto do caminhão em cima, texto no laranja embaixo (serviço, baú fechado)
- claro: fundo areia, número grande opcional em "numero" (dica rápida)
Sai: <pasta>/<nome>.jpg"""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carrossel import logo, render, NAVY, OR, SAND
from PIL import Image

ZAP = '<span style="background:#1F8A4C;color:#fff;font-weight:800;font-size:36px;padding:22px 34px;border-radius:20px">WhatsApp (62) 99386-2219</span>'


def escuro(k, t, s):
    return f'''<div class="s" style="background:{NAVY};color:#fff;justify-content:space-between">{logo()}
<div style="display:flex;flex-direction:column;gap:30px;max-width:820px"><span style="font-family:'Barlow Condensed';font-weight:700;font-size:34px;letter-spacing:5px;color:{OR}">{k}</span>
<h1 style="margin:0;font-weight:900;font-size:110px;line-height:.98;letter-spacing:-3px">{t}</h1>
<p style="margin:0;font-size:38px;line-height:1.35;color:#DCE3EA">{s}</p></div>
<div style="display:flex;justify-content:space-between;align-items:center">{ZAP}<span style="font-size:28px;color:#C9D2DD">@transportewd</span></div>
<div style="position:absolute;right:-60px;top:330px;display:flex;flex-direction:column;gap:26px;align-items:flex-end;opacity:.95"><span style="width:300px;height:48px;background:{OR};transform:skewX(-24deg)"></span><span style="width:200px;height:48px;background:{OR};transform:skewX(-24deg)"></span><span style="width:110px;height:48px;background:{OR};transform:skewX(-24deg)"></span></div></div>'''


def foto(k, t, s):
    return f'''<div class="s" style="background:{OR};color:{NAVY};padding:0">
<div style="height:600px;background:linear-gradient(rgba(14,42,71,.85),rgba(14,42,71,0) 40%),url(caminhao.jpg) center/cover;position:relative"><div style="position:absolute;left:84px;top:70px">{logo()}</div></div>
<div style="padding:56px 84px 90px;display:flex;flex-direction:column;flex:1;justify-content:space-between">
<div style="display:flex;flex-direction:column;gap:22px"><span style="font-family:'Barlow Condensed';font-weight:700;font-size:32px;letter-spacing:5px">{k}</span>
<h1 style="margin:0;font-weight:900;font-size:88px;line-height:1;letter-spacing:-2px">{t}</h1>
<p style="margin:0;font-size:36px;line-height:1.35">{s}</p></div>
<div style="display:flex;justify-content:space-between;align-items:center">{ZAP}<span style="font-size:28px">@transportewd</span></div></div></div>'''


def claro(k, t, s, numero=''):
    num = f'<span style="font-weight:900;font-size:200px;line-height:.8;color:{OR};letter-spacing:-6px">{numero}</span>' if numero else ''
    return f'''<div class="s" style="background:{SAND};color:{NAVY};justify-content:space-between">{logo(NAVY)}
<div style="display:flex;flex-direction:column;gap:30px">{num}<span style="font-family:'Barlow Condensed';font-weight:700;font-size:34px;letter-spacing:5px;color:#B4470B">{k}</span>
<h1 style="margin:0;font-weight:900;font-size:96px;line-height:1;letter-spacing:-2px">{t}</h1>
<p style="margin:0;font-size:40px;line-height:1.4;color:#3A4250">{s}</p></div>
<div style="display:flex;justify-content:space-between;align-items:center">{ZAP}<span style="font-size:28px;color:#3A4250">@transportewd</span></div></div>'''


if __name__ == '__main__':
    spec = json.load(open(sys.argv[1], encoding='utf-8')); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    estilo = spec.get('estilo', 'escuro')
    if estilo == 'foto':
        html = foto(spec['kicker'], spec['titulo'], spec['sub'])
    elif estilo == 'claro':
        html = claro(spec['kicker'], spec['titulo'], spec['sub'], spec.get('numero', ''))
    else:
        html = escuro(spec['kicker'], spec['titulo'], spec['sub'])
    render([html], out)
    Image.open(f'{out}/slide-1.png').convert('RGB').save(f"{out}/{spec['nome']}.jpg", quality=92)
    os.remove(f'{out}/slide-1.png')
    print('ok', f"{out}/{spec['nome']}.jpg")
