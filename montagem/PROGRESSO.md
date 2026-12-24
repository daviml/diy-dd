# Progresso da montagem

Roteiro com desenhos: [index.html](index.html) (abrir no navegador). Este arquivo diz onde paramos e o que saiu diferente do roteiro.

## Situação em 24/12/2026

Nada foi ligado na tomada ainda. "Feito" abaixo é o que o Davi relatou na bancada; as fotos conferidas estão indicadas.

| Peça | Feito | Falta |
| --- | --- | --- |
| Tomada | Mede 220 V, **sem terra** | DR de 30 mA (ou terra) |
| Fonte ROMAZ 24 V 20 A | Etiqueta e bornes conferidos por foto | Confirmar a chavinha 110/220; 8 e 9 com a carcaça; cabo de força; regular em 23 V |
| LM2596 | 4 fios soldados: vermelhos em IN+ e OUT+, pretos em IN− e OUT− | Regular em 12 V **antes** de ligar as ventoinhas |
| Ventoinhas Rise RM-BK-01-FB, 12 V | Polaridade achada pelo Molex (foto) | Emendar nos fios da saída do LM2596 |
| Motor | Pesa igual com qualquer par de fios juntos; ACV 10 parecido nos 3 pares (~2 V) | Fios com o eixo em Ω X1K |
| Encoder | 4 emendas soldadas e isoladas | Ver se há curto entre emendas, antes de encaixar na ODESC |
| Resistores | Escolhido o de 2 Ω | Medir os dois |
| ODESC V4.2 24 V | Folheto e conectores conferidos por foto | Primeira energia em 12 V, pelo LM2596 |
| XT60 | — | Identificar as metades e soldar |

**Para continuar:** 2 pilhas AA no multímetro (as antigas vazaram; sem elas não funcionam Ω nem BUZZER, só tensão).
**Primeira medida:** Ω X1K, borne 8 com a carcaça da fonte, depois 9 com a carcaça. O ponteiro tem que ficar parado.

## Ligações que enganam

**Encoder → cabinho da ODESC** (não juntar cor com cor igual):

| Função | Encoder | Cabinho |
| --- | --- | --- |
| GND | marrom | preto |
| A | verde | azul |
| B | cinza | verde |
| 5 V | laranja | vermelho |
| Z, não usado | amarelo, isolado | amarelo, isolado |

O cabinho certo é o que tinha conector nas **duas** pontas. O outro de 5 vias (vermelho, amarelo, preto, verde, azul) é do SWD: na
porta do encoder, o vermelho cai no GND e o azul no 5V.

**Ventoinhas:** preto **liso é o +12 V** (pino 1); preto **com faixa cinza é o −** (pino 2).

**Chavinha 110/220:** aparece "220V" nela, mas ela está encostada no lado em que a chapa diz 110V. Antes de ligar, empurrar para o
outro lado, ver se aparece 110V ou 115V, e voltar até aparecer 220V. Se não aparecer número, não ligar.

## Mudanças por causa da tomada sem terra

A fonte funciona sem terra, mas a carcaça de metal pode ficar com tensão se algo falhar. Recomendado: DR de 30 mA.

- Fonte sobre madeira seca, tampinha fechada, ninguém encosta na carcaça com o plugue na tomada.
- Ajustes da fonte e do LM2596 só com o plugue fora: girar um pouco, ligar, medir, repetir.
- Fio terra do cabo preso no borne 7 mesmo assim. Nunca ligar o 7 no neutro ou na outra fase.
- Antes de ligar o USB no notebook, medir a tensão de fuga entre a fonte e o notebook.

## Resistor de frenagem: 2 Ω

Em 24 V absorve até ~288 W em pulsos; o de 12 Ω, só ~48 W. É o do folheto da ODESC e do diagrama do FFBeast. Aguenta 50 W
contínuos: começar com a frenagem em 5% e acompanhar a temperatura. O de 12 Ω fica de reserva.
