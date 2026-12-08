# Miudeza para comprar em Uberlândia (base DD + Lotse)

> Montada em 08/12/2026 a partir do 3D (`viewer/index.html`), do README e do pedido da A Chave Virou.
> As peças principais já estão compradas (motor, encoder, SK16, ODESC, fonte, Pico, resistor, LM2596, XT60, botões).
> Preços são estimativa de loja física, sem pesquisa.

## Antes de ir: medir

- [ ] **Furação do Lotse** (círculo 64 ou 67 mm? diâmetro dos furos, furo central) → define o adaptador e os parafusos do volante.
- [ ] **Furos de 70 mm da tampa do motor:** roscados ou passantes, rosca (M5?), espessura da tampa, espaço atrás dela.
- [ ] **Tampo da mesa:** espessura e se tem saia/travessa sob a borda (o grampo aceita até 41 mm).
- [ ] **Furo do eixo (Ø6):** ver quanto sobra depois das 3 fases, para saber a grossura do cabo do encoder.
- [ ] Ver se você já tem: ferro de solda, multímetro, cola de madeira, broca escalonada.

## Ferragens (casa de parafusos)

| Qtd | Item | Para quê |
| :-: | --- | --- |
| 4 | Parafuso M5 × 45 + porca autotravante + 8 arruelas | 2 mancais SK16 na base (passando pelo calço) |
| 6 | Parafuso M5 (comprimento depois de medir a tampa) + porca autotravante + arruelas | Adaptador 70 → Lotse na tampa do motor |
| 6 | Parafuso M5 cabeça baixa (comprimento depois de medir o Lotse) + porca autotravante | Lotse no adaptador |
| 2 | Manípulo estrela com fuso M8, ≥ 70 mm | Aperto dos 2 grampos em "C" |
| 2 | Porca-garra M8 | Rosca do manípulo na mandíbula do grampo |
| 4 | Parafuso de madeira 4,0 × 40 | Grampos na base, por baixo |
| ~16 | Parafuso de madeira 3,5 × 40 | Montar a caixa (laterais, tampa, parede de trás) |
| 4 | Parafuso de madeira 3,5 × 30 (ou os da própria ventoinha) | Ventoinha 12 cm na parede de trás |
| 4 + 4 | Parafuso M3 × 10 + espaçador M3 de 10 mm (latão ou nylon) | ODESC no fundo da caixa |
| 2 + 2 | Parafuso M3 + espaçador M3 | LM2596 |
| 2 | Parafuso M4 × 10 + porca + arruela | Resistor de frenagem na cantoneira |
| 1 | Cantoneira de alumínio ou aço, ~10 cm | Dissipar o resistor (fica fora da caixa) |
| 1 | Trava-rosca média (azul, tipo Loctite 243) | Tudo que gira |

O **adaptador 70 → Lotse** (Ø90 × 12 no 3D) não é miudeza: depois de medir o Lotse, levar a um torneiro com as duas
furações (ou imprimir/usar o cubo do Lotse do Vectra só como gabarito).

## Madeira (madeireira)

- Tábua de **20 mm**, ~**30 cm × 1 m** (cambará ou o que estiver barato). O 3D usa ~0,11 m², mas os grampos são
  recortados no tico-tico e sobra bastante. Peças: base 236 × 135, 2 laterais, tampa e parede de trás da caixa,
  4 camadas dos grampos (perfil 175 × 150), 2 sapatas Ø32 e o calço de 13 mm dos mancais.
- Cola de madeira (PVA) para as 2 camadas de cada grampo.
- Borracha ou EVA de 3 mm, um retalho, para as sapatas.
- Lixa 80 e 120.
- Tinta preta fosca (spray ou esmalte à base d'água, ~1 lata/¼ de galão) para toda a madeira; pintar antes de montar a eletrônica.
- Broca chata (pá) de 14 mm ou serra-copo Ø14: furo do USB da ODESC (e do passa-cabo do 24 V) na lateral direita da caixa.

## Elétrica (loja de eletrônica)

| Qtd | Item | Para quê |
| :-: | --- | --- |
| 1 m + 1 m | Fio de silicone 14 AWG vermelho e preto | Fonte → ODESC (XT60) e resistor |
| 1 m | Fio 22–24 AWG, 2 cores (ou sobra de cabo de rede) | Bornes + e − da ODESC → LM2596 → 2 ventoinhas |
| ~1,5 m | Cabo do encoder, 4 vias, **fino o bastante para o eixo** (blindado se couber; senão cabo de rede, par trançado) | MT6701 → ODESC |
| 1,5–2 m | Cabo PP 3 × 1,0 mm² + plugue macho 10 A | Régua com chave → fonte (fase no L, neutro no N, terra no terra) |
| 1 | Régua (filtro de linha) com chave, **só se não tiver** | Liga/desliga tudo fora da caixa (a chave gangorra saiu do projeto em 08/12) |
| 1 | Cabo USB **de dados**, de marca boa, ≥ 2 m (conector A CONFERIR na placa: o diagrama do FFBeast mostra USB-C) | ODESC → PC, sai pelo furo Ø14 da lateral direita |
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
| ~2 m | Fio fino (o cabo de rede da lista acima serve) | Botões → Pico |
| 1 | Fita dupla face espessa (tipo VHB) ou 4 parafusos M2 | Fixar a Pico no Lotse |

## Estimativa

Sem ferro de solda e multímetro, algo entre **R$ 150 e R$ 250** (madeira ~R$ 40–80, ferragens ~R$ 50–80,
elétrica ~R$ 50–70, Lotse ~R$ 50–70). O torneiro do adaptador fica à parte.
