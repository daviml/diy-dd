# Progresso da montagem

**Leia também o registro completo da sessão de 24/12: [BANCADA-2026-12-24.md](BANCADA-2026-12-24.md)** (medidas, configuração salva, scripts).
Roteiro com desenhos: [index.html](index.html) (abrir no navegador). Este arquivo diz onde paramos e o que saiu diferente do roteiro.

## Situação em 24/12/2026

Fonte, LM2596, ventoinhas, ODESC, encoder e motor já funcionam, com o Odrive-Wheel gravado na placa. "Feito" abaixo é o que o Davi relatou na bancada; as fotos conferidas estão indicadas.

| Peça | Feito | Falta |
| --- | --- | --- |
| Tomada | A primeira medida em 24/12 deu 220 V, **sem terra**. A régua do desktop, medida depois, provavelmente **tem terra** e a fonte foi aterrada nela (passo 40) | DR de 30 mA continua recomendado |
| Fonte ROMAZ 24 V 20 A | Testes frios passaram em 24/12 (8 e 9 isolados da carcaça e do 4; 7 na carcaça; sem curto em 3-4 e 8-9); chavinha em 220. Ligada e regulada em 20 V. **Hoje está em 18 V**, porque o Davi mexeu de leve na regulagem sem querer; decidido deixar assim | Travar com esmalte. Subir só se faltar velocidade |
| LM2596 | 4 fios soldados: vermelhos em IN+ e OUT+, pretos em IN− e OUT−. Regulado em **10 V** (o Davi não quer as ventoinhas no máximo) | Travar o parafuso com esmalte |
| Ventoinhas Rise RM-BK-01-FB, 12 V | Polaridade achada pelo Molex (foto). As duas giram juntas em 10 V, sem a tensão cair | Emendas definitivas na caixa |
| Motor | Pesa igual com qualquer par de fios juntos; ACV 10 parecido nos 3 pares (~2 V). Ligado na ODESC e girou nos dois sentidos; fez força com o Odrive-Wheel. **Azul A, verde C, amarelo B: não trocar, a calibração depende disso** | O Davi preferiu não etiquetar: consultar as cores aqui |
| Encoder | 5 emendas soldadas (com o Z) e isoladas; cores conferidas e sem curto entre elas. Encaixado na ODESC: os 5 V se mantiveram | Pronto: 4096 por volta, lido pelo USB |
| Resistores | O de 2 Ω mede 2 e está isolado do corpo | O de 12 Ω (reserva) não foi medido |
| ODESC V4.2 24 V | Testes frios passaram; ligada em 10 V pelo LM2596: LED aceso, nada esquentou, 5 V e 3,3 V certos. Depois direto na fonte, sem erros; Odrive-Wheel gravado e calibrado | Partida automática, centro e mola salvos e testados. Faltam as ventoinhas |
| XT60 | Descartado em 24/12: o Davi não conseguiu soldar nele | Fio direto, sem emenda, do borne 3 ao + e do 4 ao − da ODESC |

## Onde paramos (26/12/2026)

A base está no case aberto, sem ventoinhas, no USB do desktop (Windows, **COM7**), com o volante montado. O ímã do encoder foi mexido em 26/12;
encoder recalibrado, centro remarcado e tudo conferido desligando e ligando a régua. **Ninguém andou no LMU depois disso.**

**Estes valores substituem os de 24/12 no resto dos documentos:**

| Salvo na placa | Valor |
| --- | --- |
| `encoder.config.phase_offset` | **2133** + 0,975809, sentido -1 (era 782) |
| `axis.zeroofs` (centro) | **290.654**, contagem 3307 (era 269.473, contagem 3066) |
| Partida | `startup_encoder_index_search=1` e `startup_closed_loop_control=1` |
| Mola / amortecedor | `axis.idlespring=180`, `axis.axisdamper=100` |
| Força | `axis.maxtorque=5`; a corrente em 5 A segura em ~2,6 Nm |
| Outros | `axis.range=900`, `axis.invert=0`, `axis.ffbinvert=0`; corte acima de 3,6 volta/s |

- **LMU:** `direct input.json` com força em **10%** e inversão **ligada** (só no jogo, nunca também na placa). Os 25% aprovados em 24/12
  foram com 2 Nm na placa; com 5 Nm equivalem a 10%. O jogo já deixou de salvar essa tela uma vez: conferir o valor.
- **Ao ligar a régua ela gira quase uma volta, arma e volta ao reto.** Volante quase reto antes e mãos fora. Com ~69° ou mais para um dos
  lados, o centro pode sair uma volta inteira errado.
- **Fios:** motor azul A, amarelo B, verde C. Encoder → cabinho: laranja-vermelho (5V), marrom-preto (GND), verde-azul (A), cinza-verde (B),
  amarelo-amarelo (Z). Não ligar a base com o encoder solto: ela arma sozinha.

### Para continuar, um passo de cada vez

1. O Davi abre o LMU com o volante quase reto, confere 10% e inversão ligada, escolhe treino sem carros e **para no box**.
2. Ligar a vigia em segundo plano (~9 min), antes de ele sair:
   `ferramentas/bancada/ow_vigia_windows.ps1 -Csv montagem/registros/<data>-lmu-10.csv`. Para encerrar antes, criar `<csv>.parar`.
   Enquanto ela roda, a COM7 fica ocupada. Ela solta o motor acima de 2 volta/s, com força para fora do centro ou com a placa acima de 60 °C.
3. Ele sai devagar e vira para os dois lados: tem que puxar **para o reto**. Se puxar para fora, soltar e desligar a régua.
4. Duas ou três voltas leves, sem bater. Olhar o resumo e o CSV; se estiver bom, subir de **5 em 5%**, com uma gravação por vez.

**Não testado:** o corte da vigia de verdade (só leitura e parada pelo arquivo, por 8 s) e uma batida com a força já corrigida.

**Falta:** ventoinhas com o LM2596 em 10 V **antes de subir a força**; esmalte nas regulagens da fonte e do LM2596; pedais (hoje no controle);
confirmar se o dissipador de alumínio da ODESC foi tirado; DR de 30 mA recomendado.

**Se o ímã, o sensor ou o suporte se mexer:** não ligar a base. Desligar a partida automática com os três fios do motor soltos, rodar
`ow_recalibra_windows.ps1` (move o motor, não salva), salvar com `ss` (reinicia e gira) e remarcar o centro com o volante reto: `zeroofs` = contagem ×
360 / 4096, depois `sys.save!`. Tudo que move o motor ou salva na placa espera o "pode" do Davi.

**Scripts Windows** em `ferramentas/bancada/`: `ow_vigia` (grava e corta), `ow_recalibra`, `ow_mola` e `ow_partida` (estes três movem o motor).
O `ow_partida` recusa rodar com a mola e o amortecedor salvos; zerar os dois só na memória antes.

O multímetro foi conferido nos 5 V e 3,3 V da ODESC, então os 20 V da fonte são confiáveis.

### 26/12/2026: o que aconteceu com o ímã

O Davi mexeu no ímã e religou os fios. A base achou o índice e armou sem erros, mas parou a 7,7° do centro, porque a calibração antiga
ainda rendia ~94%. Recalibrada: resposta 2182 de 2184,5, sem erros. A diferença de `phase_offset` só vale em múltiplos de 24° (um par
de polos), então sozinha ela **não** diz quanto o ímã girou. Com o volante reto, a posição deu 290,654° do índice, contra ~267,9° antes: o ímã
girou **~22,7°**, o que bate com a calibração (-1,3° + 24°).

- Depois do `ss`: achou o índice, armou e parou a -1,9° do centro antigo, no máximo 1,19 volta/s, sem erros.
- Depois do centro novo, religada na régua: parou reto (Davi), a -2,6°, sem erros, 18,4 V e 41 °C.
- Ímã: no máximo 2 mm do chip e até 0,3 mm desalinhado; recomendado 8 × 2,5 mm (ficha do MT6701). O dele está anotado como 6 × 2 mm.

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
  **Medidas antes de montar (24/12, no desktop):** fonte sem a placa, 19 V em DCV 50. Tensão de fuga entre o − da ODESC e o metal do USB do
  desktop ligado: 50 em ACV 250 (escala entendida pela conversa) e 20 em ACV 50. Caiu ao trocar de escala: indica fuga fraca, de alta
  impedância. Isso era com a fonte **sem** terra.
  O Davi vai montar primeiro com o case aberto e sem ventoinhas.
  **Decisões do Davi (24/12):** não vai comprar isolador USB nem etiquetar os fios do motor (consultar as cores no registro, seção 1).
  **Régua do desktop, medida em ACV 250:** ~220 entre os furos de fora e ~127 de cada um ao do meio: provavelmente tem terra (a qualidade
  não foi testada; as notas anteriores diziam tomada sem terra). Usar sempre esta régua.
  **Fonte aterrada em 24/12:** plugue de 3 pinos, azul do borne 7 ao pino do meio; os 4 testes de continuidade passaram. Com a fonte e o PC na
  mesma régua, a fuga caiu para ~1 V em ACV 10. **USB do desktop liberado**, encaixando e tirando o cabo só com tudo fora da tomada.
  **USB no desktop testado em 24/12:** só a ODESC na fonte, sem motor, encoder e resistor. O Windows reconheceu sem driver extra (controle de
  jogo e serial COM7). Lido: 18,4 V, sem erros, 36,9 °C, calibração salva intacta, partida automática desligada.
  **No case, tudo ligado (24/12), USB no desktop:** 18,4 V, sem erros, 33 °C, motor solto. Girado à mão 4 voltas e de volta: índice Z achado na
  primeira volta (a contagem zera nele), ~4 voltas medidas e retorno perto da marca. LM2596 e ventoinhas fora.
  **Motor armado no case por 20 s (24/12), pelo Windows** com `ferramentas/bancada/ow_mola_windows.ps1` (move o motor; não salva nada): sem erros,
  18,3 a 18,4 V, placa a 36,7 °C. Ninguém puxou o motor, então a mola ainda não foi sentida no case.
  **Mola no case por 40 s (24/12), com o Davi puxando:** de −91° a +122°, voltou para 2 a 6° do centro, pico de 2,4 A e 2,3 volta/s, 18,3 a
  18,4 V, placa a 37,7 °C, sem erros nem corte. Mola não salva, motor solto no fim. O Davi sentiu **liso**: compensação de cogging deixada de lado. Volante espera o **cubo**, que ainda não está pronto.
  **Partida automática, lida no código 1.1.4 (antes de testar):** `axis0.config.startup_encoder_index_search=1` e
  `axis0.config.startup_closed_loop_control=1`, salvos com `ss`. A cada ligada o motor gira sozinho num sentido só, a ~0,4 volta/s e 5 A, até o
  índice Z (até ~1 volta), e arma. Se não achar o índice, para após ~7 voltas e, pelo código, dá erro ao armar em vez de fazer força.
  Não centraliza: isso exige `axis.idlespring` maior que 0 (age quando não há força do jogo) e o centro capturado e salvo, já com o volante.
  **Ensaio passou (24/12)**, com `ferramentas/bancada/ow_partida_windows.ps1`: achou o índice em 1,8 s e 0,31 volta, armou 3 s sem força e
  sem se mexer, sem erros, placa a 37,4 °C.
  **SALVA na placa em 24/12:** depois do reinício achou o índice e armou sozinha (estado 8), sem erros; os outros 23 valores conferidos não
  mudaram. **Ao receber energia o motor gira sozinho, mesmo com o PC desligado:** mãos longe, e plugue fora para mexer na base.
  Para desfazer: as duas opções em 0 e `ss`. **Religada (24/12, 18:05):** girou, parou e
  armou sozinha, sem erros, 18,4 V, 38,5 °C. O PC ficou ligado; só a base foi religada. O centro ainda é um ponto qualquer: o Davi marca com o
  volante reto. Não tirar o plugue da fonte com o USB ligado ao PC em uso: ela perde o terra e a fuga volta; desligar pela chave.
- Passo 41: volante e jogo (16).
  **Centro (24/12):** com o volante relatado como reto, a placa leu 27,6° depois do índice Z (contagem 314, `axis.zeroofs` 0). Nada marcado.
  A busca ao ligar é sempre no sentido negativo: se o volante estiver mais de ~27° para esse lado, acha o índice anterior e o centro sai uma
  volta errado. Sugerido prender o cubo meia volta girado no motor (furos a cada 60°): fica a ~208° do índice, com folga nos dois lados.
  **Cubo girado (24/12):** reto na contagem -1030 (-90,5°), igual a 269,5° depois do índice anterior. Parece ter andado 2 furos (ou 4), não 3;
  serve: folga de ~90° para um lado e ~270° para o outro. Ao ligar perto do reto, a contagem do reto será +3066: por isso gravar
  `axis.zeroofs=269.473` e `sys.save!`, **não** `zeroenc` nesta posição. **Gravado** (38 escritas, 0 erros); continuou depois de religar.
  **Conferido com o volante montado:** saindo do reto, a busca andou cerca de 3/4 de volta e parou em -273,5°, então o reto dá -1,6°, sem
  volta errada.
  **Voltou sozinho ao centro** com mola 100 e amortecedor 150 (não salvos): de -273,5° a -13,6° em ~2,7 s, até 0,35 volta/s, pico de 0,8 A, sem
  erros. Parou 13,6° antes: o atrito vence a mola fraca. O amortecedor age também dentro do jogo; a mola, só sem força do jogo.
  **Teste com mola 180 e amortecedor 100:** de -95,9° a -2,6° em menos de 0,5 s, até 1,09 volta/s medida, pico de 0,6 A, sem passar do ponto
  nem erros. O reto a olho marca cerca de -2°, então parou praticamente reto.
  **Mola 180 e amortecedor 100 salvos na placa em 24/12** (38 escritas, 0 erros). Ao ligar, deve girar até o índice, armar e voltar rápido ao
  reto: mãos fora. **Conferido religando (18:20):** voltou sozinho e parou reto, em -2,2° (contagem 3041, prevista 3066), armado, sem erros,
  18,4 V, 38,3 °C. Eixo certo no Windows nos dois sentidos; o Davi não sente
  100% reto (atrito, deixado assim).
  **Primeiro teste no LMU (24/12), pedais no controle:** direção e força funcionaram; numa batida na parede o volante voltou com tudo e a placa
  soltou o motor. Lido: `controller.error` 1 = **sobrevelocidade** (corta acima de 3,6 volta/s: `vel_limit` 3 x 1,2), `axis0.error` 576,
  `error` 0, 18,35 V, 38 °C, calibração e centro intactos. A força
  do jogo estava em **25%** . `motor.error` 456340275 não decifrado; sumiu ao limpar com `sc` e não voltou. Rearmado sem erros.
  Sem gravação do momento.
  **Segundo teste, gravado (`registros/2026-12-24-lmu-teste.csv`): força do jogo INVERTIDA.** Com o volante fora do centro, em 92% das leituras
  empurrou para fora. Chegou a 3,84 volta/s e a placa soltou de novo por sobrevelocidade, com 18,2 V ou mais e 40 °C.
  O arquivo do LMU ainda dizia ~25% (2496 de 10000) e `Invert Force Feedback: false`. A porcentagem do jogo **não limitou** a força: pediu até
  3,8 Nm. Próximo: ligar a inversão **no LMU** (e não também `axis.ffbinvert`), 10%, e limitar a placa a 2 Nm antes de voltar à pista.
  **Feito em 24/12, por volta das 18:45:** a mudança pela tela do LMU não ficou salva; corrigida com o jogo fechado em `UserData/player/direct input.json` (inverter
  `true`, força 1000 = 10%), com cópia em `direct input.json.bak-20261224`. Placa com `maxtorque` 2, mola 255 e amortecedor 250, **não salvos**:
  ao religar voltam 5, 180 e 100. Rearmada sem erros. A mola não puxou (0 Nm a -35°): parece que a placa ainda considera a força do jogo ativa.

  **Sentido resolvido:** o LMU manteve o arquivo e o Davi sentiu puxar para o reto nos dois lados. Gravado em
  `registros/2026-12-24-lmu-invertido.csv` com `ow_vigia_windows.ps1` (solta o motor se disparar): 0,82 volta/s, 1,07 Nm e 1,3 A no máximo, 41 °C,
  sem erros nem corte. 10% ficou muito fraco; em **25%** ele sentiu melhor. **Decisão do Davi:** manter 5 Nm na
  placa e dosar no LMU. Os 2 Nm não foram salvos. 25% com 2 Nm equivale a **10% com 5 Nm**; o motor segue limitado a 5 A (~2,6 Nm). Para tirar: `axis.idlespring=0`, `axis.axisdamper=0` e `sys.save!`.

## Como ficou ligado

**Cabo de força:** 3 x 0,75 mm², plugue de 3 pinos. Preto no borne 8 e branco no 9 (as duas fases); **azul no 7 é o terra**, no pino do meio.

**Saída da fonte:** os dois fios de silicone são pretos. **Com fita = + (borne 3)**, sem fita = − (borne 4). Vão direto até a ODESC, sem XT60. O
LM2596 está **fora**; quando voltar, entra junto no + e no − dela.

**Ventoinhas:** preto **liso é o +12 V** (pino 1); preto **com faixa cinza é o −** (pino 2).

**Chavinha 110/220:** aparece "220V" nela, mas ela está encostada no lado em que a chapa diz 110V. Antes de ligar, empurrar para o
outro lado, ver se aparece 110V ou 115V, e voltar até aparecer 220V. Se não aparecer número, não ligar.

## Mudanças por causa da tomada sem terra

**Desde 24/12 a fonte está aterrada pela régua do desktop.** O que segue vale se ela for usada em tomada sem terra.

A fonte funciona sem terra, mas a carcaça de metal pode ficar com tensão se algo falhar. Recomendado: DR de 30 mA.

- Fonte sobre madeira seca, tampinha fechada, ninguém encosta na carcaça com o plugue na tomada.
- Ajustes da fonte e do LM2596 só com o plugue fora: girar um pouco, ligar, medir, repetir.
- Nunca ligar o borne 7 no neutro ou em uma fase.
- Antes de ligar o USB no notebook, medir a tensão de fuga entre a fonte e o notebook.

## Resistor de frenagem: 2 Ω

Em 24 V absorve até ~288 W em pulsos; o de 12 Ω, só ~48 W. É o do folheto da ODESC e do diagrama do FFBeast. Aguenta 50 W
contínuos: começar com a frenagem em 5% e acompanhar a temperatura. O de 12 Ω fica de reserva.
