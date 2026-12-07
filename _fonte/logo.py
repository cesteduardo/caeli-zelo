"""Logo Caeli: símbolo (C em arco fino + ponto dourado) e CAELI em Inter Light convertido em curvas."""
import math, sys, pathlib
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SRC = '/home/eduardo/.local/share/fonts/google-fonts/inter/Inter[opsz,wght].ttf'

def instancia(w, opsz=32):
    f = TTFont(SRC)
    return instantiateVariableFont(f, {'wght': w, 'opsz': opsz})

def texto(font, s, tracking_em, altura_cap):
    """devolve (path d, largura) com a altura de maiúscula = altura_cap, base em y=0"""
    gs = font.getGlyphSet(); cmap = font.getBestCmap(); upm = font['head'].unitsPerEm
    cap = font['OS/2'].sCapHeight
    k = altura_cap / cap
    x = 0; partes = []
    for i, ch in enumerate(s):
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        tp = TransformPen(pen, (k, 0, 0, -k, x, 0))
        gs[g].draw(tp)
        partes.append(pen.getCommands())
        x += gs[g].width * k
        if i < len(s) - 1: x += tracking_em * upm * k
    return ' '.join(partes), x

def arco(cx, cy, r, a1, a2):
    """arco de a1 a a2 (graus, sentido matemático, y para cima), passando pelo lado longo"""
    p = lambda a: (cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)))
    x1, y1 = p(a1); x2, y2 = p(a2)
    grande = 1 if (a2 - a1) % 360 > 180 else 0
    return f'M{x1:.2f} {y1:.2f}A{r} {r} 0 {grande} 0 {x2:.2f} {y2:.2f}'

# símbolo em 100x100: abertura centrada a 25° (para cima e à direita), 68° de vão
GAP_C, GAP = 25, 68
R = 38
def simbolo(traco=4.2, ponto=6.2, cor='currentColor', dourado='#D1A541', dx=0, dy=0):
    a1 = GAP_C + GAP / 2; a2 = GAP_C - GAP / 2 + 360
    d = arco(50 + dx, 50 + dy, R, a1, a2)
    px = 50 + dx + R * math.cos(math.radians(GAP_C)); py = 50 + dy - R * math.sin(math.radians(GAP_C))
    return (f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{traco}" stroke-linecap="round"/>'
            f'<circle cx="{px:.2f}" cy="{py:.2f}" r="{ponto}" fill="{dourado}"/>')

leve = instancia(300)
regular = instancia(450, 14)

# lockup horizontal: símbolo 100 de altura, CAELI com maiúscula de 34
cap = 31
d_nome, w_nome = texto(leve, 'CAELI', 0.2, cap)
gx = 100 + 26  # começo do nome
alt = 100
def horizontal(cor='currentColor', dourado='#D1A541'):
    W = gx + w_nome + 2
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="4 6 {W - 4:.1f} 88" role="img" aria-label="Caeli">'
            f'{simbolo(4.6, 6.4, cor, dourado)}'
            f'<path transform="translate({gx} {50 + cap / 2:.2f})" d="{d_nome}" fill="{cor}"/></svg>')

# vertical: símbolo em cima, CAELI e linha fina com ODONTOLOGIA · ESTÉTICA
cap_v = 26
d_v, w_v = texto(leve, 'CAELI', 0.24, cap_v)
cap_t = 7.2
d_t, w_t = texto(regular, 'ODONTOLOGIA · ESTÉTICA', 0.24, cap_t)
def vertical(cor='currentColor', dourado='#D1A541'):
    W = max(w_v, w_t, 100) + 20
    cx = W / 2
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.1f} 196" role="img" aria-label="Caeli Odontologia e Estética">'
            f'<g transform="translate({cx - 50:.2f} 0)">{simbolo(3.6, 5.6, cor, dourado)}</g>'
            f'<path transform="translate({cx - w_v / 2:.2f} {108 + cap_v + 22:.2f})" d="{d_v}" fill="{cor}"/>'
            f'<path transform="translate({cx - w_t / 2:.2f} {108 + cap_v + 22 + 22 + cap_t:.2f})" d="{d_t}" fill="{cor}" opacity=".72"/></svg>')

def so_simbolo(cor='currentColor', dourado='#D1A541', traco=4.6):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="4 4 92 92" role="img" aria-label="Caeli">{simbolo(traco, 6.4, cor, dourado)}</svg>'

def favicon(fundo, cor, dourado):
    # quadrado arredondado; traço mais grosso para ler em 16 px
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="24" fill="{fundo}"/>'
            f'<g transform="translate(50 50) scale(.78) translate(-50 -50)">{simbolo(7.2, 9, cor, dourado)}</g></svg>')

arquivos = {
    'caeli-logo.svg': horizontal(),
    'caeli-logo-cacau.svg': horizontal('#4D3F32'),
    'caeli-logo-branco.svg': horizontal('#FFFFFF'),
    'caeli-logo-vertical.svg': vertical('#4D3F32'),
    'caeli-logo-vertical-branco.svg': vertical('#FFFFFF'),
    'caeli-simbolo.svg': so_simbolo('#4D3F32'),
    'favicon-cacau.svg': favicon('#4D3F32', '#F4EFE8', '#D1A541'),
    'favicon-azul.svg': favicon('#3E5A70', '#F1F5F8', '#D1A541'),
}
for n, s in arquivos.items():
    (OUT / n).write_text(s, encoding='utf-8')
# trechos para colar inline no HTML (currentColor; o dourado vem de var(--ouro))
(OUT / 'inline-horizontal.txt').write_text(horizontal('currentColor', 'var(--ouro, #D1A541)'), encoding='utf-8')
(OUT / 'inline-vertical.txt').write_text(vertical('currentColor', 'var(--ouro, #D1A541)'), encoding='utf-8')
print('ok', round(w_nome, 1), round(w_v, 1), round(w_t, 1))
