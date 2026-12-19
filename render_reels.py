"""Uso: python3 render_reels.py arquivo.html saida.mp4 [duracao_s]
O HTML segue o modelo reels.html: um #v de 1080x1920 e uma função window.setT(t)."""
import sys, os, subprocess, tempfile, shutil
from playwright.sync_api import sync_playwright
html, out = os.path.abspath(sys.argv[1]), sys.argv[2]; dur = float(sys.argv[3]) if len(sys.argv) > 3 else 15; fps = 30
tmp = tempfile.mkdtemp()
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    pg.route("**/fonts.googleapis.com/**", lambda r: r.abort())
    pg.goto('file://' + html); pg.wait_for_timeout(500)
    for i in range(int(fps * dur)):
        pg.evaluate(f'setT({i/fps})')
        pg.screenshot(path=f'{tmp}/f{i:04d}.jpg', type='jpeg', quality=90, clip={'x': 0, 'y': 0, 'width': 1080, 'height': 1920})
    b.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(fps),'-i',f'{tmp}/f%04d.jpg','-f','lavfi','-i','anullsrc=channel_layout=stereo:sample_rate=44100',
                '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',out], check=True)
shutil.rmtree(tmp); print('ok', out)
