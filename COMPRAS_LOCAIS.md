# Miudeza para comprar em Uberlândia (base DD + Lotse)

> Atualizada em 19/12/2026 (peças chegaram e foram medidas) a partir do 3D monobloco (`viewer/index.html`) e do `plano-corte-madeira.png`.
> As peças principais já estão compradas (motor, encoder, SK16, ODESC, fonte, Pico, resistor, LM2596, XT60, botões).
> Preços são estimativa de loja física, sem pesquisa.

## Opção furando a mesa (28/12/2026): 2 parafusos e rampas

Desenho e ordem de trabalho: [`plano-alteracao-furos-rampas.png`](plano-alteracao-furos-rampas.png). Nesta opção, os itens de grampo mais abaixo não são necessários.

| Qtd | Item | Observação |
| --- | --- | --- |
| 2 | Parafuso **M8**, comprimento = tampo + 38 a 51 mm | Tampo de 25: M8 × 70. O manípulo M8 × 100 das garras serve, cortado na esmerilhadeira |
| 2 | Porca-garra M8 (furo Ø10) | Reaproveitar as das garras |
| 2 | Arruela **larga** M8 (Ø24) | Por baixo da mesa |
| 4 | Parafuso de madeira 3,5 × 35 | 2 por rampa |
| 1 | Retalho de tábua de 20 mm, **170 × 80** | 4 triângulos das rampas + 2 calcinhos |

## Antes de ir: medir

- [ ] **Cubo curto do Vectra / Lotse:** espessura do **fundo** do cubo (os parafusos do motor só saem 10 mm), Ø do oco, e o círculo dos 6 furos do Lotse (esperado 64 mm).
- [ ] **Rosca dos 6 parafusos do motor:** o motor veio com 6 parafusos saindo **10 mm** do disco do encoder (Ø70), sem porcas. Testar uma porca M5 (ou levar o motor).
- [ ] **Tampo da mesa:** medir a **espessura** e ver se há saia/travessa sob a borda. Furando a mesa, ela define o comprimento dos 2 parafusos M8 (furos a 9 cm da borda); com os grampos, a boca de **65 mm** aceita até **50 mm** com sapata de 9 mm.
- [ ] Ver se você já tem: ferro de solda, multímetro, cola de madeira, broca escalonada, soquete canhão 8 mm (1/4" parede fina).

## Ferragens (casa de parafusos)

| Qtd | Item | Para quê |
| :-: | --- | --- |
| 4 | Parafuso M5 × **40** + porca autotravante (Nyloc) + 8 arruelas | 2 mancais na base (pé de 6 + calço 15 + base 20; rebaixo Ø14 × **12 mm** por baixo). Furos a 3,6 cm: marcar pela própria peça |
| 6 + 6 | Porca M5 autotravante e porca M5 comum (os parafusos já vieram no motor) | Cubo do Vectra nos 6 parafusos do motor: autotravante se o fundo do cubo tiver até 5 mm, comum + trava-rosca se tiver ~6 mm, rebaixo Ø10 se tiver mais |
| 6 | Parafuso Allen M5 × 16–20 cabeça abaulada | Lotse na frente do cubo (conferir se o cubo já tem rosca M5) |
| 2 | Manípulo estrela com fuso **M8 × 100 mm** | Aperto dos 2 grampos em "C" (cobre tampos de 15 mm até 50 mm) |
| 2 | Porca-garra M8 (**furo Ø10 mm**) | Rosca do manípulo na mandíbula do grampo |
| 6 | Parafuso de madeira **4,0 × 50** | Prender os 2 Grampos Internos (20 mm) nas laterais da Base (desviar de Z +31 e −2) |
| 12 | Parafuso de madeira **3,5 × 35** | Colar/travar os 2 Grampos Externos nos Internos (incluir 2 na mandíbula ao lado do fuso M8) |
| 8 | Parafuso de madeira **3,5 × 30** (ou 3,5 × 35) | Fixar as **2 ventoinhas 12 cm** (traseira + teto; fazer pré-furo Ø2 mm) |
| 2 | Parafuso de madeira **3,5 × 45** | Travar o filete do teto (120 × 20 × 20) pelas laterais externas |
| 4 | Parafuso soberbo fino **2,9 × 13** (ou 2,5 × 12) + arruelas de nylon | ODESC no fundo da caixa (**sem espaçador de 10 mm**, para alinhar o USB) |
| 2 + 2 | Parafuso madeira/plástico **2,5 × 16** + espaçador M3 de **5 mm** | LM2596 no nicho direito |
| 4 + 4 | Parafuso **M3 × 8** + porca M3 (**M4 não passa!**) | Resistor 50 W (deitado) na chapa de alumínio |
| 4 + 4 | Parafuso de madeira **3,0 × 20** + espaçador M3 de **8 mm** | Chapa de alumínio (58 × 36 × 3 mm) no nicho esquerdo |
| 1 | Chapa/retalho de alumínio **58 × 36 × 3 mm** | Dissipador do resistor deitado no nicho esquerdo |
| 1 | Grade metálica (grelha / finger guard) **120 mm** | Face interna da ventoinha traseira (protege os cabos da ODESC das pás) |
| 1 | Trava-rosca média (azul, tipo Loctite 243) | Tudo que gira |

## Madeira (madeireira)

- Tábua de **20 mm**, **30 cm × 0,90 m** (cambará, pinus tratado ou similar — com a boca de 65 mm para tampos até 5 cm, o grampo externo tem 225 × 160 mm e **não cabe mais em tábua de 20 cm**; em 30 cm permite cruzar o veio entre as 2 camadas, ver `plano-corte-madeira.png`).
- Retalho de compensado **15 mm** para o calço `60 × 51 × 15 mm` (o mancal real tem o furo a 25 mm da base) e as 2 sapatas `Ø32 × 6 mm`.
- Cola de madeira (PVA) para as 2 camadas de cada grampo.
- Borracha ou EVA de 3 mm, um retalho, para as sapatas.
- Lixa 80 e 120 (lixar ~0,5 mm no vão interno antes de pintar para as ventoinhas de 120 mm entrarem livres).
- Tinta preta fosca (spray ou esmalte à base d'água) para toda a madeira; pintar antes de montar a eletrônica.
- Brocas: **Ø8 mm** (acesso chave Allen do Mancal 1), **Ø10 mm** (porca-garra M8), **chata Ø14 mm** (passa-cabo 24 V em `Z = -74` e rebaixos M5) e **chata Ø16 mm** (furo USB da ODESC).

## Elétrica (loja de eletrônica)

| Qtd | Item | Para quê |
| :-: | --- | --- |
| — | **Já tem (19/12):** ~4 m de fio de silicone de ~5 mm externo (≈ 12 AWG, mais grosso que o 14 AWG pedido). Usa ~2,5 m | Fonte → XT60 → ODESC e resistor → AUX. Se for de uma cor só, marcar o + com fita vermelha nas duas pontas |
| — | **Já tem (19/12):** ~2 m de fio de ~2 mm externo. Usa ~1,5 m | Bornes + e − da ODESC → LM2596 → 2 ventoinhas |
| 1,5–2 m | Cabo PP 3 × 1,0 mm² + plugue macho 10 A (ou um cabo de força de PC velho, cortado na ponta da fonte) | Régua com chave → fonte (fase no L, neutro no N, terra no terra) |
| 1 | Régua (filtro de linha) com chave, **só se não tiver** | Liga/desliga tudo fora da caixa (a chave gangorra saiu do projeto em 08/12) |
| 1 | Cabo USB **de dados**, de marca boa, ≥ 2 m, **só se o que veio com a ODESC for curto** | ODESC → PC, sai pelo furo Ø16 da lateral direita |
| 1 | Kit de termorretrátil variado | Todas as emendas |
| 1 | Estanho 1 mm com fluxo (+ pasta de solda) | Solda |
| 1 | Kit de jumpers dupont fêmea-fêmea | Testes do encoder na bancada |
| 1 pct | Abraçadeiras de nylon pequenas | Organizar os fios |
| 1 | Fita isolante | — |
| — | Ferro de solda 60 W e multímetro, **só se você não tiver** | — |

## Para o Lotse

| Qtd | Item | Para quê |
| :-: | --- | --- |
| 1 | Cabo USB longo ou espiral (micro-USB na ponta da Pico) | Pico → PC (no ML tem espiral de 1,5 m por R$ 35,92) |
| 1 | Broca escalonada 4–20 mm | Furo de 16 mm dos 2 botões push no raio |
| ~2 m | Fio fino (sobra de cabo de rede serve; o fio de 2 mm não sobra para isso) | Botões → Pico |
| 1 | Fita dupla face espessa (tipo VHB) ou 4 parafusos M2 | Fixar a Pico no Lotse |

## Estimativa

Sem ferro de solda e multímetro, algo entre **R$ 150 e R$ 250** (madeira ~R$ 40–80, ferragens ~R$ 50–80,
elétrica ~R$ 40–60, Lotse ~R$ 50–70). Não há mais adaptador de torneiro: o cubo do Vectra é furado em casa.

Cabo do encoder não entra na lista: os 5 fios (A, B, Z, 5V, GND) já vêm pelo eixo, etiquetados, e chegam na ODESC (conferido em 19/12).
