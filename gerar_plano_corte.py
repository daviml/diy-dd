"""Gera plano-corte-madeira.png: plano de corte da base DD (monobloco) numa tábua de 20 x 300 x 1000 mm.

Uso: python gerar_plano_corte.py
Medidas em mm. As formas vêm do 3D (viewer/index.html, revisão 16/12 + medidas reais de 19/12).
"""
import math
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle

# ---------------------------------------------------------------- peças (x para a direita = frente/volante, y para baixo)
# A: camada de FORA do grampo (160 x 225)
A = [(0, 0), (160, 0), (160, 225), (0, 225), (0, 185), (120, 185), (120, 120), (0, 120)]   # sem chanfro (19/12): tudo reto
# B: camada de DENTRO do grampo = lateral da caixa, com o nicho em "U" (160 x 205)
B = [(20, 0), (56, 0), (56, 80), (120, 80), (120, 0), (160, 0), (160, 205), (0, 205), (0, 165), (120, 165), (120, 100), (20, 100)]
COR = {"A": "#f2c48d", "B": "#a9cdf0", "C": "#b5e0b5", "D": "#e3bdf0", "sobra": "#eeeeee"}
TABUA = (1000, 300)
SERRA = 5   # folga entre peças para a serra


def gira(p, alt):
    """Deita a peça (90 graus): o que era altura vira comprimento na tábua."""
    return [(alt - y, x) for x, y in p]


def desloca(p, dx, dy):
    return [(x + dx, y + dy) for x, y in p]


def cota_arestas(ax, p, fs=11, dist=9, pular=()):
    """Escreve o comprimento de cada aresta, do lado de fora da peça."""
    n = len(p)
    area2 = sum(p[i][0] * p[(i + 1) % n][1] - p[(i + 1) % n][0] * p[i][1] for i in range(n))
    for i in range(n):
        if i in pular:
            continue
        (x0, y0), (x1, y1) = p[i], p[(i + 1) % n]
        L = math.hypot(x1 - x0, y1 - y0)
        nx, ny = (y1 - y0) / L, -(x1 - x0) / L
        if area2 < 0:
            nx, ny = -nx, -ny
        ax.text((x0 + x1) / 2 + nx * dist, (y0 + y1) / 2 + ny * dist, f"{L:.0f}", ha="center", va="center",
                fontsize=fs, fontweight="bold", color="#111")


def painel_peca(ax, p, cor, titulo, sub, notas):
    ax.add_patch(Polygon(p, closed=True, fc=cor, ec="#111", lw=2))
    cota_arestas(ax, p)
    for (x, y, t, kw) in notas:
        ax.text(x, y, t, ha="center", va="center", **kw)
    ax.set_xlim(-45, 205); ax.set_ylim(262, -40); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title(titulo + "\n" + sub, fontsize=15, fontweight="bold", loc="left", pad=6)


fig = plt.figure(figsize=(18, 21), dpi=110, facecolor="white")
fig.suptitle("PLANO DE CORTE - base DD (tábua de 2 x 30 x 100 cm)", fontsize=24, fontweight="bold", x=0.03, y=0.985, ha="left")
fig.text(0.03, 0.962, "Todas as medidas em milímetros (10 mm = 1 cm). Os números em volta de cada peça são o comprimento de cada lado.",
         fontsize=14, color="#333")

# ---------------------------------------------------------------- 1) tábua
ax = fig.add_axes([0.03, 0.675, 0.94, 0.265])
ax.set_title("1. ONDE RISCAR CADA PEÇA NA TÁBUA", fontsize=17, fontweight="bold", loc="left")
W, H = TABUA
ax.add_patch(Rectangle((0, 0), W, H, fc="#fbf3e4", ec="#111", lw=2.5))
for yv in range(15, H, 15):
    ax.plot([0, W], [yv, yv], color="#e9dcc3", lw=0.6, zorder=0)

xA1, xA2 = SERRA, SERRA + 160 + SERRA
xB1 = xA2 + 160 + SERRA
xB2 = xB1 + 205 + SERRA
xFim = xB2 + 205
pecas = [
    ("A", desloca(A, xA1, SERRA), "A1", (xA1 + 62, 62)),
    ("A", desloca(A, xA2, SERRA), "A2", (xA2 + 62, 62)),
    ("B", desloca(gira(B, 205), xB1, SERRA), "B1", (xB1 + 60, 148)),
    ("B", desloca(gira(B, 205), xB2, SERRA), "B2", (xB2 + 60, 148)),
]
for tipo, pol, nome, (tx, ty) in pecas:
    ax.add_patch(Polygon(pol, closed=True, fc=COR[tipo], ec="#111", lw=1.8))
    ax.text(tx, ty, nome, ha="center", va="center", fontsize=22, fontweight="bold")
yC = SERRA + 160 + SERRA
ax.add_patch(Rectangle((xB1, yC), 140, 80, fc=COR["C"], ec="#111", lw=1.8))
ax.text(xB1 + 70, yC + 40, "C\n140 x 80", ha="center", va="center", fontsize=15, fontweight="bold")
xD = xB1 + 140 + SERRA
ax.add_patch(Rectangle((xD, yC), 120, 20, fc=COR["D"], ec="#111", lw=1.8))
ax.text(xD + 60, yC + 10, "D  120 x 20", ha="center", va="center", fontsize=12, fontweight="bold")
ax.add_patch(Rectangle((xFim + SERRA, 0), W - xFim - SERRA, H, fc=COR["sobra"], ec="#888", lw=1, ls="--"))
ax.text((xFim + SERRA + W) / 2, H / 2, f"SOBRA\n{W - xFim - SERRA:.0f} x 300\n(reserva se errar\num corte)", ha="center", va="center", fontsize=14, color="#555")

# cotas da tábua: marcas ao longo do comprimento
marcas = [0, xA1 + 160, xA2 + 160, xB1 + 205, xFim, W]
ax.plot([0, W], [H + 22, H + 22], color="#111", lw=1.2)
for m in marcas:
    ax.plot([m, m], [H + 14, H + 30], color="#111", lw=1.2)
    ax.text(m, H + 44, f"{m:.0f}", ha="center", va="center", fontsize=12, fontweight="bold")
ax.text(W / 2, H + 66, "distância desde a ponta esquerda da tábua (inclui 5 mm de folga para a serra entre as peças)   -   o veio da madeira corre neste sentido  >>>",
        ha="center", va="center", fontsize=12, color="#333")
ax.plot([-22, -22], [0, H], color="#111", lw=1.2)
for m in (0, H):
    ax.plot([-30, -14], [m, m], color="#111", lw=1.2)
ax.text(-40, H / 2, "300", rotation=90, ha="center", va="center", fontsize=13, fontweight="bold")
ax.text(xA1 + 80, 252, "A1 e A2: em pé", ha="center", fontsize=12, color="#333")
ax.text(xA2 + 80, 252, "(225 de altura)", ha="center", fontsize=12, color="#333")
ax.text(xB1 + 280, yC + 62, "B1 e B2: DEITADAS\n(205 no comprimento da tábua)", ha="left", va="center", fontsize=12, color="#333")
ax.set_xlim(-60, W + 15); ax.set_ylim(H + 80, -12); ax.set_aspect("equal"); ax.axis("off")

# ---------------------------------------------------------------- 2) peças com medidas
fig.text(0.03, 0.648, "2. MEDIDAS DE CADA PEÇA (desenhadas em pé, como ficam montadas; o volante fica para a DIREITA)",
         fontsize=17, fontweight="bold")
axA = fig.add_axes([0.02, 0.275, 0.33, 0.33])
cz = dict(fontsize=11, color="#333")
painel_peca(axA, A, COR["A"], "PEÇA A - cortar 2", "camada de FORA do grampo (160 x 225)", [
    (70, 60, "braço de cima\n160 x 120", dict(fontsize=13, fontweight="bold")),
    (55, 152, "BOCA 120 x 65\n(aqui entra o\ntampo da mesa)", dict(fontsize=12, color="#8a3b00", fontweight="bold")),
    (95, 215, "mandíbula (40 de altura)", cz),
])
axA.plot([60, 60], [185, 225], color="#c00", lw=2, ls="--")
axA.text(60, 240, "furo Ø10 de baixo para cima,\na 60 da ponta esquerda\n(só depois de colar A + B)", ha="center", va="top", fontsize=10.5, color="#c00")

axB = fig.add_axes([0.35, 0.275, 0.33, 0.33])
painel_peca(axB, B, COR["B"], "PEÇA B - cortar 2", "camada de DENTRO = lateral da caixa (160 x 205)", [
    (88, 40, "NICHO\n64 x 80\n(aberto\nem cima)", dict(fontsize=11.5, color="#0b3d6b", fontweight="bold")),
    (38, 50, "pilar\nde\ntrás", cz), (140, 50, "pilar\nda\nfrente", cz),
    (60, 132, "BOCA 120 x 65\n(tampo da mesa)", dict(fontsize=12, color="#8a3b00", fontweight="bold")),
    (95, 195, "mandíbula (40 de altura)", cz),
    (-22, 30, "recuo de 20\n(lugar da\nventoinha\nde trás)", dict(fontsize=9.5, color="#555")),
])
axB.add_patch(Rectangle((0, 0), 20, 100, fc="none", ec="#999", lw=1, ls=":"))
axB.plot([60, 60], [165, 205], color="#c00", lw=2, ls="--")
axB.text(60, 220, "mesmo furo Ø10\n(atravessa A + B juntas)", ha="center", va="top", fontsize=10.5, color="#c00")

axC = fig.add_axes([0.69, 0.275, 0.29, 0.33])
axC.axis("off"); axC.set_xlim(0, 200); axC.set_ylim(250, 0); axC.set_aspect("equal")
axC.set_title("PEÇAS RETAS\n ", fontsize=15, fontweight="bold", loc="left", pad=6)
axC.add_patch(Rectangle((10, 10), 140, 80, fc=COR["C"], ec="#111", lw=2))
axC.text(80, 50, "C - cortar 1\nBASE (fundo da caixa)\n140 x 80", ha="center", va="center", fontsize=13, fontweight="bold")
axC.add_patch(Rectangle((10, 110), 120, 20, fc=COR["D"], ec="#111", lw=2))
axC.text(70, 120, "D - cortar 1   120 x 20", ha="center", va="center", fontsize=11.5, fontweight="bold")
axC.text(10, 142, "FILETE do teto (fica 20 x 20 x 120)", fontsize=11.5, va="center")
axC.text(10, 172, "FORA DESTA TÁBUA (retalhos):", fontsize=13, fontweight="bold", va="center")
axC.add_patch(Rectangle((10, 184), 60, 51, fc="#ffe08a", ec="#111", lw=2))
axC.text(40, 209, "CALÇO\n60 x 51\nesp. 15", ha="center", va="center", fontsize=11, fontweight="bold")
for cx in (100, 140):
    axC.add_patch(plt.Circle((cx, 205), 16, fc="#d8d8d8", ec="#111", lw=2))
axC.text(120, 232, "2 sapatas Ø32, esp. 6", ha="center", va="center", fontsize=11)
axC.text(165, 205, "compensado\nde 15 (calço)\ne retalho fino\n(sapatas)", ha="left", va="center", fontsize=10, color="#333")

# ---------------------------------------------------------------- 3) passo a passo
passos = [
    ("3. ORDEM DE TRABALHO", [
        "1. Risque na tábua pelas distâncias do desenho 1 e corte as 4 peças grandes separadas (cortes retos, de cima a baixo).",
        "2. Em cada peça, risque a forma pelo desenho 2 e recorte a boca e o nicho no tico-tico. Faça as duas A iguais e as duas B iguais",
        "    (corte uma, use de molde para riscar a outra).",
        "3. Cole A1 + B1 e A2 + B2 (cola de madeira), alinhando a boca, a mandíbula e a frente (lado direito do desenho). Uma B vira espelhada:",
        "    a peça A fica sempre do lado de FORA. A peça A sobra 20 mm acima da B: é onde encaixa a ventoinha do teto.",
        "4. Depois de seco: fure Ø10 na mandíbula (porca-garra M8) e reforce com 2 parafusos 3,5 x 35 ao lado do furo.",
        "5. Parafuse a BASE (C) entre as duas peças B (parafusos 4,0 x 50), com a face de baixo na linha de cima da boca: é ela que deita no tampo.",
        "6. Lixe e pinte de preto antes de montar a eletrônica.",
    ]),
    ("FUROS (depois de colar)", [
        "Lateral direita: Ø16 para o cabo USB da ODESC.        Pilar de trás, direita: Ø14 para o passa-cabo do 24 V.",
        "Pilar da frente, direita: Ø8 para a chave Allen do 1º mancal.        Mandíbulas: Ø10 (porca-garra M8).",
        "Base, por baixo: 4 rebaixos Ø14 x 12 para as porcas M5 dos mancais (marque os 4 furos usando o próprio mancal de gabarito).",
        "A posição exata desses furos está no 3D (viewer); fure com as peças na mão, conferindo com a eletrônica no lugar.",
    ]),
]
y = 0.25
for titulo, linhas in passos:
    fig.text(0.03, y, titulo, fontsize=17, fontweight="bold"); y -= 0.02
    for l in linhas:
        fig.text(0.035, y, l, fontsize=12.5, color="#111"); y -= 0.0158
    y -= 0.008

saida = os.path.join(os.path.dirname(os.path.abspath(__file__)), "plano-corte-madeira.png")
fig.savefig(saida, facecolor="white")
print(saida)
