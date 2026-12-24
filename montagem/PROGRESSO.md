# Progresso da montagem

Roteiro com desenhos: [index.html](index.html) (abrir no navegador). Este arquivo diz onde paramos e o que saiu diferente do roteiro.

## Situação em 24/12/2026

Fonte, LM2596, ventoinhas e ODESC (em 10 V) já funcionam; encoder e motor ainda não receberam energia. "Feito" abaixo é o que o Davi relatou na bancada; as fotos conferidas estão indicadas.

| Peça | Feito | Falta |
| --- | --- | --- |
| Tomada | Medida de novo em 24/12: 220 V, **sem terra**. O Davi decidiu seguir sem terra | DR de 30 mA continua recomendado |
| Fonte ROMAZ 24 V 20 A | Testes frios passaram em 24/12 (8 e 9 isolados da carcaça e do 4; 7 na carcaça; sem curto em 3-4 e 8-9); chavinha em 220. Ligada e regulada em **20 V**, firme por 2 min | Subir para 23 V só se faltar velocidade ou o FFBeast reclamar de tensão baixa |
| LM2596 | 4 fios soldados: vermelhos em IN+ e OUT+, pretos em IN− e OUT−. Regulado em **10 V** (o Davi não quer as ventoinhas no máximo) | Travar o parafuso com esmalte |
| Ventoinhas Rise RM-BK-01-FB, 12 V | Polaridade achada pelo Molex (foto). As duas giram juntas em 10 V, sem a tensão cair | Emendas definitivas na caixa |
| Motor | Pesa igual com qualquer par de fios juntos; ACV 10 parecido nos 3 pares (~2 V) | Ligar na ODESC (fios já testados: isolados do eixo) |
| Encoder | 4 emendas soldadas e isoladas; cores conferidas e sem curto entre elas. Encaixado na ODESC: os 5 V se mantiveram | Ler a contagem pelo USB |
| Resistores | O de 2 Ω mede 2 e está isolado do corpo | O de 12 Ω (reserva) não foi medido |
| ODESC V4.2 24 V | Testes frios passaram; ligada em 10 V pelo LM2596: LED aceso, nada esquentou, 5 V e 3,3 V certos | Tensão de fuga, USB, depois os 20 V |
| XT60 | — | Identificar as metades e soldar |

**Para continuar:** no notebook HP (Linux), na bateria e sem outros cabos; **não usar o desktop**, que fica na tomada sem terra.
Rodar `ferramentas/preparar-notebook.sh` se ainda não rodou. Com a ODESC em 10 V, medir a tensão de fuga entre o − da ODESC e o metal
do USB do notebook (ACV 250, depois 50, depois 10; até uns 2 V está bom). Só então ligar o USB e ler o encoder.
O multímetro foi conferido nos 5 V e 3,3 V da ODESC, então os 20 V da fonte são confiáveis.

**Cabo de força:** 3 x 0,75 mm², plugue de 2 pinos. Preto no borne 8, branco no 9; azul não vai ao plugue, fica isolado. Borne 7 vazio.

**Saída da fonte:** os dois fios de silicone são pretos. **Com fita = + (borne 3)**, sem fita = − (borne 4). Vão até a ODESC, e o
LM2596 entra junto no + e no − dela.

**Ventoinhas:** preto **liso é o +12 V** (pino 1); preto **com faixa cinza é o −** (pino 2).

**Chavinha 110/220:** aparece "220V" nela, mas ela está encostada no lado em que a chapa diz 110V. Antes de ligar, empurrar para o
outro lado, ver se aparece 110V ou 115V, e voltar até aparecer 220V. Se não aparecer número, não ligar.

## Mudanças por causa da tomada sem terra

A fonte funciona sem terra, mas a carcaça de metal pode ficar com tensão se algo falhar. Recomendado: DR de 30 mA.

- Fonte sobre madeira seca, tampinha fechada, ninguém encosta na carcaça com o plugue na tomada.
- Ajustes da fonte e do LM2596 só com o plugue fora: girar um pouco, ligar, medir, repetir.
- O cabo não tem pino terra, então o borne 7 fica vazio. Nunca ligar o 7 no neutro ou na outra fase.
- Antes de ligar o USB no notebook, medir a tensão de fuga entre a fonte e o notebook.

## Resistor de frenagem: 2 Ω

Em 24 V absorve até ~288 W em pulsos; o de 12 Ω, só ~48 W. É o do folheto da ODESC e do diagrama do FFBeast. Aguenta 50 W
contínuos: começar com a frenagem em 5% e acompanhar a temperatura. O de 12 Ω fica de reserva.
