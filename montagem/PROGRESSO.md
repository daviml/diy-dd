# Progresso da montagem

**Leia também o registro completo da sessão de 24/12: [BANCADA-2026-12-24.md](BANCADA-2026-12-24.md)** (medidas, configuração salva, scripts).
Roteiro com desenhos: [index.html](index.html) (abrir no navegador). Este arquivo diz onde paramos e o que saiu diferente do roteiro.

## Situação em 24/12/2026

Fonte, LM2596, ventoinhas, ODESC, encoder e motor já funcionam, com o Odrive-Wheel gravado na placa. "Feito" abaixo é o que o Davi relatou na bancada; as fotos conferidas estão indicadas.

| Peça | Feito | Falta |
| --- | --- | --- |
| Tomada | Medida de novo em 24/12: 220 V, **sem terra**. O Davi decidiu seguir sem terra | DR de 30 mA continua recomendado |
| Fonte ROMAZ 24 V 20 A | Testes frios passaram em 24/12 (8 e 9 isolados da carcaça e do 4; 7 na carcaça; sem curto em 3-4 e 8-9); chavinha em 220. Ligada e regulada em 20 V. **Hoje está em 18 V**, porque o Davi mexeu de leve na regulagem sem querer; decidido deixar assim | Travar com esmalte. Subir só se faltar velocidade |
| LM2596 | 4 fios soldados: vermelhos em IN+ e OUT+, pretos em IN− e OUT−. Regulado em **10 V** (o Davi não quer as ventoinhas no máximo) | Travar o parafuso com esmalte |
| Ventoinhas Rise RM-BK-01-FB, 12 V | Polaridade achada pelo Molex (foto). As duas giram juntas em 10 V, sem a tensão cair | Emendas definitivas na caixa |
| Motor | Pesa igual com qualquer par de fios juntos; ACV 10 parecido nos 3 pares (~2 V). Ligado na ODESC e girou nos dois sentidos; fez força com o Odrive-Wheel. **Azul A, verde C, amarelo B: não trocar, a calibração depende disso** | Foto e etiqueta nos fios |
| Encoder | 5 emendas soldadas (com o Z) e isoladas; cores conferidas e sem curto entre elas. Encaixado na ODESC: os 5 V se mantiveram | Pronto: 4096 por volta, lido pelo USB |
| Resistores | O de 2 Ω mede 2 e está isolado do corpo | O de 12 Ω (reserva) não foi medido |
| ODESC V4.2 24 V | Testes frios passaram; ligada em 10 V pelo LM2596: LED aceso, nada esquentou, 5 V e 3,3 V certos. Depois direto na fonte, sem erros; Odrive-Wheel gravado e calibrado | Partida automática |
| XT60 | Descartado em 24/12: o Davi não conseguiu soldar nele | Fio direto, sem emenda, do borne 3 ao + e do 4 ao − da ODESC |

**Para continuar:** passo 39, em "Próximos passos", logo abaixo.
O multímetro foi conferido nos 5 V e 3,3 V da ODESC, então os 20 V da fonte são confiáveis.

## Próximos passos

A numeração segue a conversa de 24/12 na bancada; os passos 1 a 38 estão feitos. Entre parênteses, o passo do [index.html](index.html).
Passar ao Davi **um passo de cada vez** e esperar o resultado.

### Passo 34: preparar o notebook (feito em 24/12, dfu-util 0.11)

Base fora da tomada, nada ligado no USB. Usar o notebook HP (Linux), não o desktop, que fica na tomada sem terra.

1. Carregar a bateria. Nos testes, o notebook fica **fora do carregador e sem outros cabos** (HDMI, rede, dock).
2. Na pasta `REPOS/diy-dd`, rodar uma vez: `sudo bash ferramentas/preparar-notebook.sh`

Certo: termina com "Pronto" e a versão do `dfu-util`.

### Passo 35: medir a tensão de fuga (feito em 24/12: 1 a 2 V em ACV 10)

Cabo USB ainda fora. A ODESC está nos 10 V do LM2596, com o encoder encaixado e sem motor.

1. Fonte fora da tomada: ponta preta do multímetro presa no **−** da ODESC. Chave em **ACV 250**.
2. Ligar a fonte. Encostar a vermelha no metal da entrada USB do notebook, por fora.
3. Menos de 40: afastar a ponta, passar para **ACV 50** e repetir. Menos de 8: o mesmo em **ACV 10**.
4. Desligar a régua e puxar o plugue.

Certo: em ACV 10, até uns 2 V. Se ficar alto em qualquer escala, não ligar o USB.

### Passo 36: USB e leitura do encoder (11) (feito em 24/12)

Volta lenta: 4114 contagens. 5 voltas rápidas e 5 de volta (até ~0,85 volta/s): parou em 4116, sem perder contagem. ODESC no USB como
ODrive 3.6-24V, 9,3 V na entrada, sem erros. O programa de fábrica está com cpr 8192 e 7 pares de polos: trocar para 4096 e 15 antes do giro.

1. Tudo desligado: encaixar o cabo USB-C na ODESC e no notebook. Marcar uma posição do motor com fita.
2. Ligar a fonte. O Claude roda `python3 ferramentas/dd.py achar`, depois `odrive info` e `odrive encoder`.
3. O Davi dá uma volta inteira devagar, depois umas rápidas, e para na mesma marca.

Certo: 4096 contagens por volta, e a marca volta ao mesmo número. Nunca soltar o − da placa com o USB ligado.

### Depois

- Passo 37 (feito em 24/12): fiação de potência (12), **sem XT60**, com a fonte em **20 V**, não nos 23 V do roteiro. ODESC já ligada direto na fonte, sem erros.
  A fonte passou de 20 para **18 V porque o Davi mexeu de leve na regulagem** (confirmado por ele; não foi defeito nem a chave 110/220; ver o registro, seção 2). Multímetro 18, ODESC 17,7, firme por 45 s.
  Travar o parafuso com esmalte e conferir a tensão a cada ligada: se ele for mexido para cima, passa dos 24 V da placa. Entre 3 e 4 da fonte
  o buzzer apita, mas são ~200 Ω, não curto. Motor e resistor de 2 Ω ligados; falta o LM2596 de volta.
- Passo 38 (feito em 24/12): primeiro giro (13). Motor: 0,225 Ω e 0,405 mH; 15 pares de polos confirmados; encoder alinhado sem erro.
  Girou a 0,3 volta/s nos dois sentidos com limite de 5 A: média 0,32 e 0,26, oscilando de 0,25 a 0,40 na ida (ganhos baixos, sem ajuste),
  ~0,5 A de média e 1 A de pico, 17,7 V firmes, placa a 36 °C. A configuração ficou só na memória da placa, não foi salva.
- Passo 39: programa do volante (14). O Davi escolheu testar primeiro o **Odrive-Wheel** (github.com/eagabriel/Odrive-Wheel); FFBeast é o plano B.
  Ordem: copiar o programa original, emendar o fio Z (amarelo com amarelo), gravar **só com o pode do Davi**, testar sem a compensação de
  cogging e depois com ela.
  **Entrar no modo de gravação:** com a placa em modo normal, `python3 ferramentas/modo_dfu.py dfu` (chama o enter_dfu_mode do programa de
  fábrica). Funcionou em 24/12; pelo botão BOOT ela nunca apareceu no USB, nem com RESET nem religando a energia.
  Se uma gravação falhar no meio, esse comando deixa de existir: aí o resgate é o SWD, com a Pico como gravador.
  **Programa original copiado** no repo privado `Davi`, em `PLANEJAMENTO/volante-dd/firmware/odesc-original-20261224-052914.bin` (1 MB).
  **Odrive-Wheel 1.1.4 baixado e conferido** (sha256 ca0e014f…) na mesma pasta, `odrive-wheel-v1.1.4.bin`.
  **GRAVADO na placa em 24/12 às 05:42**, conferido byte a byte; aparece no USB como volante com force feedback. `vbusdiv` já em 11 e salvo.
  Para voltar atrás: comando `sd` pela serial põe em modo de gravação, e aí é gravar a cópia do original.
  Ele vem para a placa de 56 V: na primeira ligada, **antes de tudo, `sys.vbusdiv=11`** (ODESC V4.2 de 24 V), salvar, reiniciar e conferir
  com os ~18 V. Sem isso ele lê ~30,6 V e bloqueia por tensão alta. Depois: resistor 2 Ω, corte em 23 V, 15 pares de polos, 0,517 Nm/A,
  5 A, encoder incremental de 4096 com índice Z, controle de torque e força baixa.
  Fio Z emendado (amarelo com amarelo) e **testado**: a placa achou o índice na primeira volta. Motor, resistor e encoder religados.
  **Calibrado no Odrive-Wheel e salvo na placa:** 0,218 Ω, 0,387 mH, phase_offset 782, sentido -1, 5 A, corte em 23 V. A cada ligada o motor
  precisa passar pelo índice Z (girar até uma volta) antes de ficar pronto.
  **Primeira força em 24/12:** mola de centro de ~0,8 Nm (maxtorque 5, idlespring 180, axisdamper 20, não salvos) puxou para o lado certo e
  parou a 1 a 6° do centro; pico de 2,1 A, placa a 36 °C, sem erros. Falta: impressão do Davi sobre o cogging e testar a compensação.
- Passo 40: montar na caixa (15).
- Passo 41: volante e jogo (16).

## Como ficou ligado

**Cabo de força:** 3 x 0,75 mm², plugue de 2 pinos. Preto no borne 8, branco no 9; azul não vai ao plugue, fica isolado. Borne 7 vazio.

**Saída da fonte:** os dois fios de silicone são pretos. **Com fita = + (borne 3)**, sem fita = − (borne 4). Vão direto até a ODESC, sem XT60. O
LM2596 está **fora**; quando voltar, entra junto no + e no − dela.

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
