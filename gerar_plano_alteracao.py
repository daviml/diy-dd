"""Gera plano-alteracao-furos-rampas.png: passar da versão com grampos para a que fura a mesa (cortar as garras, 2 rampas, 2 furos). 28/12/2026.

Uso: python gerar_plano_alteracao.py   (precisa do matplotlib)
Medidas em mm, as mesmas do 3D (viewer/index.html: P.rampa e P.fix).
"""
import math
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle

# ---------------------------------------------------------------- medidas
COMP, ALT, LARG, CHAPA = 160, 20, 40, 20      # rampa: comprimento, altura na frente, largura; espessura da tábua
FURO_FRENTE, FURO_X, FURO_D = 90, 48, 10      # furos: distância da frente, meia distância entre eles, diâmetro
MEIA = 80                                     # meia largura da base (160 no total)
SERRA = 3                                     # folga do corte na diagonal
CALC_C, CALC_A = 24, 2                        # calcinho: comprimento e parte mais fina
TAMPO = 25                                    # só para o desenho
ANG = math.atan2(ALT, COMP)
PRETO, NOVO, MESA, GARRA = "#c9ced6", "#f2c48d", "#d9c3a5", "#f3b1a8"


def gira(p, a, ox=0, oy=0):
    c, s = math.cos(a), math.sin(a)
    return [(ox + (x - ox) * c - (y - oy) * s, oy + (x - ox) * s + (y - oy) * c) for x, y in p]


def poli(ax, p, cor, **k):
    ax.add_patch(Polygon(p, closed=True, fc=cor, ec=k.pop("ec", "#111"), lw=k.pop("lw", 1.8), **k))


def cota(ax, a, b, txt, dx=0, dy=0, fs=12, cor="#111"):
    ax.annotate("", xy=a, xytext=b, arrowprops=dict(arrowstyle="<->", color=cor, lw=1.4, shrinkA=0, shrinkB=0))
    ax.text((a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy, txt, ha="center", va="center", fontsize=fs, fontweight="bold", color=cor)


def painel(fig, r, titulo, xl, yl):
    ax = fig.add_axes(r)
    ax.set_title(titulo, fontsize=16, fontweight="bold", loc="left", pad=8)
    ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.axis("off")
    return ax


fig = plt.figure(figsize=(18, 23.5), dpi=110, facecolor="white")
fig.text(0.03, 0.978, "ALTERAÇÃO DA BASE DD: sem garras, com rampas e 2 parafusos na mesa", fontsize=23, fontweight="bold")
fig.text(0.03, 0.964, "Medidas em milímetros (10 mm = 1 cm). Nos desenhos de lado, o volante fica para a DIREITA.", fontsize=14, color="#333")

# ---------------------------------------------------------------- 1) corte das garras
ax = painel(fig, [0.03, 0.715, 0.42, 0.225], "1. CORTAR AS GARRAS (de lado)", (-60, 250), (-125, 135))
poli(ax, [(0, 0), (160, 0), (160, 120), (0, 120)], PRETO)
poli(ax, [(120, 0), (160, 0), (160, -105), (0, -105), (0, -65), (120, -65)], GARRA, hatch="//")
ax.plot([95, 190], [0, 0], color="#c00", lw=3, ls="--")
ax.text(80, 60, "lateral da caixa\n(fica)", ha="center", va="center", fontsize=14, fontweight="bold")
ax.text(80, -85, "garra (sai)", ha="center", va="center", fontsize=14, fontweight="bold", bbox=dict(fc="white", ec="none", pad=2))
ax.text(194, 0, "serrar aqui,\nrente ao\nfundo da base", ha="left", va="center", fontsize=12, color="#c00", fontweight="bold")
cota(ax, (120, -14), (160, -14), "40", dy=-9)
cota(ax, (-14, 0), (-14, 120), "120", dx=-16)
ax.text(52, -32, "vão da mesa", ha="center", va="center", fontsize=12, color="#8a3b00")

# ---------------------------------------------------------------- 2) triângulos
ax = painel(fig, [0.50, 0.715, 0.47, 0.225], "2. RAMPAS: 6 triângulos num retalho de 2 cm (170 x 80)", (-28, 205), (-42, 108))
poli(ax, [(-5, -3), (165, -3), (165, 77), (-5, 77)], "#fbf3e4", lw=1.2)
passo, n = ALT + SERRA + 2, 0
for i in range(3):
    y = i * passo
    t1 = [(0, y), (COMP, y), (COMP, y + ALT)]
    t2 = [(COMP, y + ALT + SERRA), (0, y + ALT + SERRA), (0, y + SERRA)]
    for t in (t1, t2):
        n += 1
        calc = n > 4
        poli(ax, t, "#cfe3f7" if calc else NOVO, lw=1.3)
        cx = COMP - 28 if t is t1 else 28
        cy = y + 7 if t is t1 else y + ALT + SERRA - 7
        ax.text(cx, cy, str(n), ha="center", va="center", fontsize=13, fontweight="bold")
    if i == 2:      # fatias dos calcinhos
        for a, b, lado in ((CALC_A * 8, CALC_A * 8 + CALC_C, 1), (COMP - CALC_A * 8 - CALC_C, COMP - CALC_A * 8, 2)):
            if lado == 1:
                q = [(a, y), (b, y), (b, y + b / 8), (a, y + a / 8)]
            else:
                q = [(a, y + ALT + SERRA), (b, y + ALT + SERRA), (b, y + SERRA + b / 8), (a, y + SERRA + a / 8)]
            poli(ax, q, "#2f6bff", lw=1)
cota(ax, (0, -12), (COMP, -12), "160", dy=-8)
cota(ax, (173, 0), (173, ALT), "20", dx=12)
ax.text(COMP / 2, 88, "1 a 4: cole de 2 em 2, lado a lado = 2 rampas de 160 x 40", ha="center", fontsize=12.5, fontweight="bold", color="#8a3b00")
ax.text(COMP / 2, 98, "5 e 6: só a fatia azul de cada um = 2 calcinhos em cunha (24 de comprimento, de 2 a 5 de altura)", ha="center", fontsize=11, color="#1b4fb0")
ax.text(COMP / 2, -34, "veio da madeira no comprimento", ha="center", fontsize=11.5, color="#333")

# ---------------------------------------------------------------- 3) por baixo da base
ax = painel(fig, [0.03, 0.43, 0.42, 0.25], "3. FURAR A BASE (vista por baixo, rampas já coladas)", (-150, 150), (-62, 192))
poli(ax, [(-MEIA, 0), (MEIA, 0), (MEIA, COMP), (-MEIA, COMP)], PRETO)
for s in (-1, 1):
    x0, x1 = sorted((s * 40, s * 80))
    poli(ax, [(x0, 0), (x1, 0), (x1, COMP), (x0, COMP)], NOVO)
    ax.plot([s * 60, s * 60], [0, COMP], color="#a36c30", lw=1)
    ax.add_patch(Circle((s * FURO_X, FURO_FRENTE), FURO_D / 2, fc="white", ec="#c00", lw=2.5))
    for d in (20, 60):
        ax.add_patch(Circle((s * 70, d), 3, fc="#555", ec="#111", lw=1))
ax.add_patch(Circle((0, -31), 0, fc="none"))
ax.text(0, -46, "FRENTE (motor e volante): lado de 20 mm da rampa", ha="center", fontsize=12.5, fontweight="bold")
ax.text(0, 172, "trás: lado de 0 mm", ha="center", fontsize=12, color="#333")
ax.text(0, 60, "fundo\nda caixa", ha="center", va="center", fontsize=12, color="#333")
cota(ax, (-94, 0), (-94, FURO_FRENTE), "90", dx=-14, cor="#c00")
ax.plot([-94, -FURO_X], [FURO_FRENTE] * 2, color="#c00", lw=1, ls=":")
cota(ax, (FURO_X, 118), (MEIA, 118), "32", dy=8, cor="#c00")
ax.plot([FURO_X] * 2, [FURO_FRENTE, 122], color="#c00", lw=1, ls=":")
cota(ax, (-FURO_X, 138), (FURO_X, 138), "96", dy=8, cor="#c00")
ax.plot([-FURO_X] * 2, [FURO_FRENTE, 142], color="#c00", lw=1, ls=":")
ax.plot([FURO_X] * 2, [122, 142], color="#c00", lw=1, ls=":")
cota(ax, (-MEIA, -14), (MEIA, -14), "160", dy=-10)
ax.text(90, FURO_FRENTE, "Ø10, sai no\nfundo do nicho", ha="left", va="center", fontsize=12, color="#c00", fontweight="bold")
ax.text(90, 40, "2 parafusos\n3,5 x 35 por\nrampa, a 20 e\n60 da frente", ha="left", va="center", fontsize=11, color="#333")

# ---------------------------------------------------------------- 4) mesa
ax = painel(fig, [0.50, 0.43, 0.47, 0.25], "4. FURAR A MESA (vista de cima)", (-190, 190), (-62, 192))
poli(ax, [(-170, 0), (170, 0), (170, 180), (-170, 180)], MESA)
poli(ax, [(-MEIA, 0), (MEIA, 0), (MEIA, COMP), (-MEIA, COMP)], "none", ls="--", lw=1.6)
ax.text(0, 128, "onde a base fica\n(160 x 160)", ha="center", va="center", fontsize=12, color="#444")
for s in (-1, 1):
    ax.add_patch(Circle((s * FURO_X, FURO_FRENTE), FURO_D / 2, fc="white", ec="#c00", lw=2.5))
cota(ax, (-108, 0), (-108, FURO_FRENTE), "90", dx=-15, cor="#c00")
ax.plot([-108, -FURO_X], [FURO_FRENTE] * 2, color="#c00", lw=1, ls=":")
cota(ax, (-FURO_X, 62), (FURO_X, 62), "96", dy=-9, cor="#c00")
for s in (-1, 1):
    ax.plot([s * FURO_X] * 2, [FURO_FRENTE, 58], color="#c00", lw=1, ls=":")
ax.text(92, FURO_FRENTE, "2 furos Ø10,\nretos", ha="left", va="center", fontsize=12, color="#c00", fontweight="bold")
ax.plot([-170, 170], [0, 0], color="#111", lw=4)
ax.text(0, -18, "borda da mesa (seu lado): a frente da rampa fica rente a ela", ha="center", fontsize=12.5, fontweight="bold")
ax.text(0, -38, "marque usando a própria base como gabarito, com os furos dela já prontos", ha="center", fontsize=11.5, color="#333")

# ---------------------------------------------------------------- 5) montado
ax = painel(fig, [0.03, 0.225, 0.94, 0.17], "5. COMO FICA (de lado, corte no parafuso; mesa desenhada com 25 mm)", (-330, 330), (-72, 172))
poli(ax, [(-330, -TAMPO), (0, -TAMPO), (0, 0), (-330, 0)], MESA)
R = lambda p: gira([(x - 0, y + 0) for x, y in p], ANG)          # referencial da base com a quina de baixo da frente da rampa em (0, 0)
b = lambda z, y: (z - 40, y + ALT)                               # (Z, Y) do 3D -> antes de girar; frente para a direita
g2 = lambda pts: [((x) * math.cos(ANG) - (y) * math.sin(ANG), (x) * math.sin(ANG) + (y) * math.cos(ANG)) for x, y in (b(z, yy) for z, yy in pts)]
poli(ax, g2([(-120, 0), (40, 0), (40, 120), (-120, 120)]), PRETO)
poli(ax, g2([(-64, 20), (0, 20), (0, 100), (-64, 100)]), "#eef1f5", lw=1.2)
poli(ax, g2([(45, -8), (100, -8), (100, 128), (45, 128)]), "#e3e6ea")
poli(ax, g2([(-120, 0), (40, 0), (40, -20)]), NOVO)
zt = -45.7
poli(ax, g2([(zt - 12, 20), (zt + 12, 20), (zt + 12, 22), (zt - 12, 25)]), "#2f6bff", lw=1)
topo = 45.0
ax.add_patch(Rectangle((-94, -TAMPO - 2), 8, topo + TAMPO + 2, fc="#8d949c", ec="#111", lw=1.2))
ax.add_patch(Rectangle((-101, 32.5), 22, 1.8, fc="#444", ec="#111", lw=0.8))
ax.add_patch(Rectangle((-102, -TAMPO - 2), 24, 2, fc="#444", ec="#111", lw=0.8))
ax.add_patch(Rectangle((-110, -TAMPO - 24), 40, 22, fc="#333", ec="#111", lw=1))
cx, cy = g2([(72, 60)])[0]
ax.text(cx, cy, "motor", ha="center", va="center", fontsize=12, fontweight="bold", rotation=math.degrees(ANG))
cx, cy = g2([(-32, 72)])[0]
ax.text(cx, cy, "nicho", ha="center", va="center", fontsize=12, color="#333", rotation=math.degrees(ANG))
ax.annotate("porca-garra M8 sobre o\ncalcinho em cunha\n(lado grosso para trás)", xy=(-100, 33), xytext=(-250, 80), fontsize=12, ha="center", va="center", arrowprops=dict(arrowstyle="->", lw=1.3))
ax.annotate("rampa", xy=(-140, 1.5), xytext=(-225, 28), fontsize=12, ha="center", va="center", arrowprops=dict(arrowstyle="->", lw=1.3))
ax.annotate("arruela larga M8 e o parafuso\n(manípulo antigo cortado, ou sextavado)", xy=(-70, -TAMPO - 14), xytext=(125, -45), fontsize=12, ha="center", va="center", arrowprops=dict(arrowstyle="->", lw=1.3))
cota(ax, (-90, -62), (0, -62), "90", dy=8, cor="#c00")
ax.text(118, 105, "inclina 7,1°\no centro do volante sobe ~4 cm\ne recua ~5 cm (a base entrou 4 cm na mesa)", ha="left", va="center", fontsize=12.5, fontweight="bold", color="#0b3d6b")
ax.text(118, 38, "COMPRIMENTO DO PARAFUSO M8\n= espessura do tampo + 38 a 51 mm\ntampo 15 a 20: M8 x 60   |   25 a 30: M8 x 70   |   40: M8 x 80", ha="left", va="center", fontsize=12.5, fontweight="bold", color="#c00")

# ---------------------------------------------------------------- 6) ordem
linhas = [
    "1. Tire a régua da tomada. Solte as garras, tire o volante e a ventoinha do teto e cubra a eletrônica (serragem e limalha).",
    "2. Veja até onde vão as rachaduras. Se alguma subir da linha de corte para a caixa, abra um pouco, ponha cola e prense até secar antes de serrar.",
    "3. Serre as 2 garras rentes ao fundo e lixe até a base assentar numa superfície plana sem balançar.",
    "4. Corte os 6 triângulos, cole de 2 em 2 e cole as rampas no fundo das laterais (lixe a tinta onde vai cola), com o lado de 20 mm no motor. 2 parafusos 3,5 x 35 em cada.",
    "5. Antes de furar, veja se nenhum parafuso que prende o fundo da caixa passa onde vai o furo Ø10. Se passar, tire ou mude ele de lugar.",
    "6. Base de cabeça para baixo: marque 90 e 32, fure Ø3 e depois Ø10, com a broca no esquadro da FACE DA RAMPA, até sair no nicho.",
    "7. Ponha a base na mesa, frente rente à borda, marque os 2 furos por dentro dos furos da base, tire a base e fure a mesa Ø10, reto, com um retalho por baixo para não lascar.",
    "8. No nicho: calcinho (furado Ø10) e porca-garra. Por baixo: parafuso com arruela larga. O aperto puxa a porca-garra para dentro da madeira.",
    "9. Antes de ligar, veja se o ímã e o sensor do encoder não se mexeram. Reaperte os 2 parafusos depois da primeira sessão.",
]
fig.text(0.03, 0.205, "6. ORDEM DE TRABALHO", fontsize=17, fontweight="bold")
y = 0.188
for l in linhas:
    fig.text(0.035, y, l, fontsize=12.3, color="#111"); y -= 0.0165
fig.text(0.035, y - 0.019, "O fundo da caixa deixa de encostar na mesa (fica no ar entre as rampas): confira se ele está bem colado e parafusado nas laterais, porque o motor passa a pendurar nele.", fontsize=12.3, color="#8a3b00", fontweight="bold")
fig.text(0.035, y - 0.002, "Tampo fino, de MDP ou oco: ponha uma ripa por baixo da mesa pegando os 2 parafusos (some a espessura dela no comprimento do parafuso).", fontsize=12.3, color="#8a3b00", fontweight="bold")

saida = os.path.join(os.path.dirname(os.path.abspath(__file__)), "plano-alteracao-furos-rampas.png")
fig.savefig(saida, facecolor="white")
print(saida)
