import os
import sys, json
from playwright.sync_api import sync_playwright
NAVY='#0E2A47'; OR='#F26B1D'; SAND='#F6F3EE'
logo = lambda c='#fff': f'''<div style="display:flex;align-items:center;gap:12px"><div style="display:flex;flex-direction:column;gap:5px;align-items:flex-end"><span style="display:block;width:30px;height:7px;background:{OR};transform:skewX(-24deg)"></span><span style="display:block;width:20px;height:7px;background:{OR};transform:skewX(-24deg)"></span><span style="display:block;width:12px;height:7px;background:{OR};transform:skewX(-24deg)"></span></div><span style="font-weight:900;font-style:italic;font-size:44px;line-height:.85;color:{c}">WD</span><span style="font-family:'Barlow Condensed';font-weight:700;font-size:24px;letter-spacing:6px;color:{c}">TRANSPORTE</span></div>'''
CSS = "html,body{margin:0}*{box-sizing:border-box}.s{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:'Archivo',sans-serif;padding:90px 84px;display:flex;flex-direction:column}"
def cover(kicker, title, sub, n):
    return f'''<div class="s" style="background:{NAVY};color:#fff;justify-content:space-between">{logo()}
<div style="display:flex;flex-direction:column;gap:30px"><span style="font-family:'Barlow Condensed';font-weight:700;font-size:34px;letter-spacing:5px;color:{OR}">{kicker}</span>
<h1 style="margin:0;font-weight:900;font-size:112px;line-height:.98;letter-spacing:-3px">{title}</h1>
<p style="margin:0;font-size:38px;line-height:1.35;color:#DCE3EA">{sub}</p></div>
<div style="display:flex;justify-content:space-between;align-items:center;font-size:28px;color:#C9D2DD"><span>Arraste para o lado →</span><span>1/{n}</span></div>
<div style="position:absolute;right:-60px;top:330px;display:flex;flex-direction:column;gap:26px;align-items:flex-end;opacity:.95"><span style="width:300px;height:48px;background:{OR};transform:skewX(-24deg)"></span><span style="width:200px;height:48px;background:{OR};transform:skewX(-24deg)"></span><span style="width:110px;height:48px;background:{OR};transform:skewX(-24deg)"></span></div></div>'''
def tip(num, title, body, i, n):
    return f'''<div class="s" style="background:{SAND};color:{NAVY};justify-content:space-between">{logo(NAVY)}
<div style="display:flex;flex-direction:column;gap:34px"><span style="font-weight:900;font-size:200px;line-height:.8;color:{OR};letter-spacing:-6px">{num}</span>
<h2 style="margin:0;font-weight:900;font-size:86px;line-height:1.02;letter-spacing:-2px">{title}</h2>
<p style="margin:0;font-size:40px;line-height:1.4;color:#3A4250">{body}</p></div>
<div style="display:flex;justify-content:space-between;font-size:28px;color:#3A4250"><span>@transportewd</span><span>{i}/{n}</span></div></div>'''
def cta(title, body, i, n):
    return f'''<div class="s" style="background:{OR};color:{NAVY};justify-content:space-between;padding:0">
<div style="height:560px;background:url(caminhao.jpg) center/cover"></div>
<div style="padding:60px 84px 90px;display:flex;flex-direction:column;gap:28px;flex:1;justify-content:space-between">
<div style="display:flex;flex-direction:column;gap:24px"><h2 style="margin:0;font-weight:900;font-size:84px;line-height:1;letter-spacing:-2px">{title}</h2>
<p style="margin:0;font-size:38px;line-height:1.35">{body}</p></div>
<div style="display:flex;justify-content:space-between;align-items:center"><span style="background:#1F8A4C;color:#fff;font-weight:800;font-size:36px;padding:22px 34px;border-radius:20px">WhatsApp (62) 99386-2219</span><span style="font-size:28px">{i}/{n}</span></div></div></div>'''
def render(slides, outdir):
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
        pg.route("**/fonts.googleapis.com/**", lambda r: r.abort())
        for k,html in enumerate(slides,1):
            open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'_s.html'),'w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{html}</body></html>')
            pg.goto('file://'+os.path.join(os.path.dirname(os.path.abspath(__file__)),'_s.html')); pg.wait_for_timeout(250)
            pg.screenshot(path=f'{outdir}/slide-{k}.png', clip={'x':0,'y':0,'width':1080,'height':1350})
        b.close()
if __name__=='__main__':
    n=5
    slides=[cover('COMPROU NA OLX?','4 cuidados antes de buscar o seu móvel','Do anúncio até a sua sala, sem dor de cabeça.',n),
            tip('1','Meça o móvel e a porta','Largura, altura e profundidade. Confira também portas, corredor e elevador da sua casa.',2,n),
            tip('2','Combine tudo com o vendedor','Dia, horário, endereço completo e quem ajuda a carregar na hora da retirada.',3,n),
            tip('3','Teste antes de pagar','Geladeira ligada, gavetas abrindo, portas alinhadas. Depois de levado, fica difícil voltar.',4,n),
            cta('Não tem como buscar? A WD busca.','Retiramos na casa do vendedor e entregamos na sua, em baú fechado. Goiânia e região, 24 horas.',5,n)]
    render(slides,'/home/claude/wd-insta/s01')
