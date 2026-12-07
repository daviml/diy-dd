#!/usr/bin/env python3
"""Pá com degrau para usar o mecanismo de borboleta do AMR (KODAI) no Lotse R-GT cortado.

Parte do STL original da pá do AMR (chapa de 4 mm). O miolo que parafusa na alavanca fica igual
(mesmos furos, mesma face de apoio); todo o resto da pá (onde o dedo encosta) avança DEGRAU mm
para a frente (rumo ao piloto), ligado ao miolo por uma parede de PAREDE mm.

Por quê: com o corpo da borboleta reto (como no AMR) apoiado no raio inclinado do Lotse, a pá original
fica a ~47 mm do punho; no AMR ela fica a 32-35 mm. Avançando 14 mm, fica igual (conta no visualizador
viewer/lotse-corte.html).

Referencial: o do STL da pá (X = para fora, Y = espessura, +Y = para trás / rumo ao motor, Z = cima).
No CAD do AMR a pá entra em (89,326; 54,5; 9,476). Ali a alavanca vai até X = 95 e Z = -6,5..19,6,
e o corpo até X = 86,7 e Z = -8,8..23,6 (medido nos STL) -> o miolo reto cobre isso com folga.

Uso:  pip install trimesh manifold3d numpy
      python pa-degrau/gerar_pa_degrau.py [caminho do "AMR Paddle.stl"]
Saída: pa-degrau/pa-degrau-14mm.stl (uma pá; a do outro lado é a mesma espelhada em X).
"""
import os
import sys

import numpy as np
import trimesh

DEGRAU = 14.0   # mm que a parte do dedo avança
PAREDE = 4.0    # espessura da parede do degrau
OFF = np.array([89.326, 54.5, 9.476])           # posição da pá no CAD do AMR
# miolo reto (no CAD do AMR): cobre a alavanca (X <= 95, Z -6,5..19,6) e o corpo (Z -8,8..23,6) com folga
MIOLO_X_MAX = 97.0
MIOLO_Z = (-12.0, 27.0)

AQUI = os.path.dirname(os.path.abspath(__file__))
ORIGEM = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, "..", "viewer", "models", "AMR_Paddle.stl")


def caixa(x0, x1, y0, y1, z0, z1):
    b = trimesh.creation.box(extents=[x1 - x0, y1 - y0, z1 - z0])
    b.apply_translation([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2])
    return b


def main():
    pa = trimesh.load(ORIGEM, force="mesh")
    pa.merge_vertices()
    assert pa.is_watertight, "STL da pá não é fechado"
    (x0, y0, z0), (x1, y1, z1) = pa.bounds
    esp = y1 - y0
    # miolo em coordenadas locais da pá
    mx = MIOLO_X_MAX - OFF[0]
    mz0, mz1 = MIOLO_Z[0] - OFF[2], MIOLO_Z[1] - OFF[2]
    grande = 500
    miolo_cx = caixa(-grande, mx, -grande, grande, mz0, mz1)

    miolo = trimesh.boolean.intersection([pa, miolo_cx], engine="manifold")
    resto = trimesh.boolean.difference([pa, miolo_cx], engine="manifold")
    resto.apply_translation([0, -DEGRAU, 0])

    # parede: anel de PAREDE mm em volta do miolo, recortado no contorno da pá e esticado de y0-DEGRAU a y1
    prisma = pa.copy()
    prisma.apply_translation([0, -y0, 0])
    prisma.apply_scale([1, (esp + DEGRAU) / esp, 1])
    prisma.apply_translation([0, y0 - DEGRAU, 0])
    anel = trimesh.boolean.difference([
        caixa(-grande, mx + PAREDE, -grande, grande, mz0 - PAREDE, mz1 + PAREDE),
        caixa(-grande, mx - 0.5, -grande, grande, mz0 + 0.5, mz1 - 0.5),   # 0,5 mm de sobreposição com o miolo
    ], engine="manifold")
    parede = trimesh.boolean.intersection([prisma, anel], engine="manifold")

    nova = trimesh.boolean.union([miolo, resto, parede], engine="manifold")
    assert nova.is_watertight and nova.body_count == 1, "resultado não é uma peça única fechada"
    saida = os.path.join(AQUI, f"pa-degrau-{DEGRAU:g}mm.stl")
    nova.export(saida)
    print(f"original: {pa.bounds.round(1).tolist()}  volume {pa.volume:.0f} mm³")
    print(f"nova:     {nova.bounds.round(1).tolist()}  volume {nova.volume:.0f} mm³  fechada={nova.is_watertight}")
    print("salvo em", saida)


if __name__ == "__main__":
    main()
