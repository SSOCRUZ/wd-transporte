# Kit de posts diários da WD Transporte

Ramo `instagram` do repositório SSOCRUZ/wd-transporte (o site fica no ramo `main`).

## Marca
- Cores: azul-marinho #0E2A47, laranja #F26B1D, laranja escuro #B4470B, areia #F6F3EE, verde do WhatsApp #1F8A4C.
- Fontes: Archivo (títulos 900) e Barlow Condensed 700 (rótulos em caixa alta). Ficam em `fonts/` (licença OFL). Antes de gerar: `mkdir -p ~/.fonts && cp fonts/*.ttf ~/.fonts/ && fc-cache -f`.
- Dependências: `pip install playwright pillow --break-system-packages && python3 -m playwright install chromium` e ffmpeg.
- Logo: três barras laranja inclinadas + "WD" itálico + "TRANSPORTE".
- WhatsApp (62) 99386-2219 · Instagram @transportewd · site https://ssocruz.github.io/wd-transporte/

## Carrossel (1080 × 1350)
1. Escreva `semanas/sNN/carrossel.json` no formato de `carrossel_spec.py` (capa, 3 a 5 dicas, CTA, nome).
2. `python3 carrossel_spec.py semanas/sNN/carrossel.json semanas/sNN` gera os JPGs.
3. Confira cada slide olhando a imagem: capa promete o número de dicas que existe, nada cortado.

## Post único (1080 × 1350, uma imagem)
1. Escreva `semanas/sNN/<nome>.json` com nome, estilo (escuro, foto ou claro), kicker, titulo, sub e, no estilo claro, numero (opcional).
2. `python3 post_unico.py semanas/sNN/<nome>.json semanas/sNN` gera `<nome>.jpg`.
3. Título curto (até umas 6 palavras): ele é o post. Confira se nada encosta nas faixas laranja do estilo escuro.

## Reels (1080 × 1920, 15 s, sem música)
1. Copie `reels.html` para `semanas/sNN/reels.html` e troque só os textos das 5 cenas (e a foto, se o Weliton mandar outra). Mantenha as margens: nada de texto acima de 250 px nem abaixo de 1500 px.
2. Copie `caminhao.jpg` para a mesma pasta.
3. `python3 render_reels.py semanas/sNN/reels.html semanas/sNN/reels.mp4 15`.
4. Confira quadros em 1,5 s, 5 s, 9 s, 12 s e 14 s.

## Legendas
`semanas/sNN/legendas.md`: gancho na 1ª linha, corpo curto, cidades, 24 h, WhatsApp, 6 a 8 hashtags locais.

## Publicação
Pelo vidIQ (conta Instagram @transportewd): enviar mídia, criar o rascunho com publishAt e mostrar à Silvana. Só publicar depois que ela aprovar no chat.
