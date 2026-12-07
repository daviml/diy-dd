# Pá com degrau de 14 mm (borboleta do AMR no Lotse cortado)

`pa-degrau-14mm.stl`: uma pá. A do outro lado é a mesma peça espelhada em X no fatiador.
Gerada por `gerar_pa_degrau.py` a partir do STL original da pá do AMR (KODAI, uso pessoal).

- **Miolo reto:** a parte que parafusa na alavanca é igual à original (mesmos 2 rasgos M3, mesma face de apoio).
  Ele cobre a alavanca e o corpo da borboleta com folga (no CAD do AMR: X até 97, Z de −12 a 27).
- **Parte do dedo 14 mm para a frente:** todo o resto da pá avança 14 mm, ligado ao miolo por uma parede de 4 mm.
- **Por quê:** com o corpo da borboleta reto (como no AMR) apoiado na cunha sob o raio inclinado do Lotse, a pá
  original fica a ~47 mm do punho. No AMR ela fica a 32–35 mm. Com o degrau, a distância dos dedos esticados até a pá
  fica 32,9 mm (conta em `viewer/lotse-corte.html`).
- **Medidas do Lotse ainda são estimativas** (seção do aro, largura e espessura do raio). Conferir no volante antes
  de imprimir. Se mudar, ajustar `DEGRAU` no script e gerar de novo.

## Impressão (sugestão, não testada)
- PETG ou PLA+, 100 % de preenchimento. A original é alumínio de 4 mm, então impressa ela flexiona mais.
- Qualquer posição pede suporte: deitada com a face da frente na mesa, o miolo fica 14 mm no ar; deitada pelo miolo,
  a parte do dedo fica no ar.

Gerar de novo: `pip install trimesh manifold3d numpy` e `python pa-degrau/gerar_pa_degrau.py`.
