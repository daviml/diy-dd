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

A base está no case aberto, com as duas ventoinhas (desde 26/12, 18:20), no USB do desktop (Windows, **COM7**), com o volante montado. O ímã do encoder foi mexido em 26/12;
encoder recalibrado, centro remarcado e tudo conferido desligando e ligando a régua. **Já andou no LMU depois disso** (seções de 26/12 abaixo).

**Estes valores substituem os de 24/12 no resto dos documentos:**

| Salvo na placa | Valor |
| --- | --- |
| `encoder.config.phase_offset` | **2133** + 0,975809, sentido -1 (era 782) |
| `axis.zeroofs` (centro) | **290.654**, contagem 3307 (era 269.473, contagem 3066) |
| Partida | `startup_encoder_index_search=1` e `startup_closed_loop_control=1` |
| Mola / amortecedor | `axis.idlespring=180`, `axis.axisdamper=35` (era 50; gravado em 02/01/2027, ainda sem andar) |
| Força | `axis.maxtorque=7.5`; corrente em **15 A** (~7,5 Nm) desde 26/12, 23h25 |
| Outros | `axis.range=900`, `axis.invert=0`, `axis.ffbinvert=0`; corte acima de **3 volta/s** desde 26/12, 22h30 (era 2) |

- **LMU:** `direct input.json` com força em **75%**, sensibilidade 1,2, torque mínimo 0,02, filtro 0 e inversão **ligada** (só no jogo, nunca também na placa). Os 25% aprovados em 24/12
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

**Falta:** conferir os parafusos do cubo e do volante antes dos 10 A; esmalte nas regulagens da fonte e do LM2596; pedais (hoje no controle);
confirmar se o dissipador de alumínio da ODESC foi tirado; DR de 30 mA recomendado.

**Se o ímã, o sensor ou o suporte se mexer:** não ligar a base. Desligar a partida automática com os três fios do motor soltos, rodar
`ow_recalibra_windows.ps1` (move o motor, não salva), salvar com `ss` (reinicia e gira) e remarcar o centro com o volante reto: `zeroofs` = contagem ×
360 / 4096, depois `sys.save!`. Tudo que move o motor ou salva na placa espera o "pode" do Davi.

**Scripts Windows** em `ferramentas/bancada/`: `ow_olho` (para corrida, desde 27/12: só lê, grava e avisa no fone com `-Voz`; **não corta**), `ow_vigia` (grava e corta), `ow_recalibra`, `ow_mola` e `ow_partida` (estes três movem o motor).
O `ow_partida` recusa rodar com a mola e o amortecedor salvos; zerar os dois só na memória antes.

O multímetro foi conferido nos 5 V e 3,3 V da ODESC, então os 20 V da fonte são confiáveis.

### 26/12/2026, 15:27 a 15:41: primeira volta no LMU depois do ímã

Gravação: `registros/2026-12-26-lmu-10.csv` (14 min). Máximos: 0,93 volta/s, 4,84 Nm pedidos, 4,71 A, 18,3 a 18,5 V, placa a 40,4 °C, sem erros da placa.

- **A vigia soltou o motor aos 855 s ("força para fora"), e tudo indica alarme falso.** O volante voltava de -249° para o reto a ~0,9 volta/s e a
  força freava esse movimento; não estava disparando. É a primeira vez que o corte agiu de verdade, e ele funcionou.
- A regra "para fora do centro" confunde rodada ou volante voltando rápido com força invertida: corrigida no mesmo dia, passa a ignorar força contra o
  movimento. Nas três gravações o alarme falso some, mas a força invertida de 24/12 só seria pega pelo corte de 2 volta/s (~1 s depois).
- **A força no LMU não ficou em 10%:** o arquivo mostrava 24,5% às 15:40 e 40,4% às 15:42, já com o motor solto
  (horário em que o jogo salvou; a troca pode ter sido antes). O Davi achou 25% fraco e quer testar 40%. De 780 a 849 s, 95% da força
  ficou até 1,26 Nm e 99% até 1,51; se isso era com 24,5%, em 40% daria ~2,1 e ~2,5, perto do teto de ~2,6 Nm (5 A).
- Os pedais SimJack aparecem no LMU como outro dispositivo.

### 26/12/2026, 15:46: LMU em 40%

`registros/2026-12-26-lmu-40.csv` (148 s): sem erros nem corte, até 1,75 volta/s, 4,95 A, 18,0 a 18,5 V, placa a 40,2 °C. Com força acima de 0,2 Nm:
mediana 0,79 Nm, 95% até 1,85; só 0,7% passou do teto de ~2,6 Nm. O Davi achou bom, mas ainda mais fraco que um G29.
Resistor (AUX) lido na placa: ativado, 2 Ω, armado, sem erro. A saída em si ainda não foi provada.

### 26/12/2026, 15:59: segunda gravação em 40%

`registros/2026-12-26-lmu-40b.csv` (10 min): até 1,59 volta/s, 5,34 A, placa a 41 °C, sem erros da placa. **A vigia soltou o motor aos 632 s, outro provável
alarme falso:** volante parado a ~30° com 0,5 a 0,8 Nm para fora, depois de várias voltas rápidas. **Decisão do Davi:** só cortar por força
para fora com o volante girando para fora (já no script; nenhum corte falso nas cinco gravações). Força invertida com o volante parado não é mais
cortada; seguem os cortes de 2 volta/s e 60 °C. Rearmado em seguida, com o LMU em **50%** (posto pelo Davi): `registros/2026-12-26-lmu-50.csv`.

### 26/12/2026, 16:15: 50% ainda sem teste de verdade

Quase 9 min gravados, com pouca força (até 2,29 Nm), sem corte e a 41 °C. O Davi desligou a base no fim. **Retomar aqui:** ligar com o volante quase reto e mãos
fora (arma sozinha, sem vigia), conferir a placa, começar outra gravação e dar umas 5 voltas em 50%. Para ficar mais forte que isso, subir o limite de 5 A, só
depois das ventoinhas e do teste do resistor (AUX).

### 26/12/2026, 16:15 a 16:25: LMU sem o volante

- O LMU perdeu a direção no `direct input.json` (só freio e acelerador em `Input`). Momento e causa desconhecidos. O certo é **Steer Left = id 1 e Steer Right = id 0**;
  refeita pela tela, ele gravou 15 e 14 e não criou a força (`Failed to create ffb effect`). Corrigido no arquivo com o jogo fechado; cópia em `.bak-20261226-1620`.
- O Davi tirou e pôs o USB, e o Windows passou a ver "dispositivo desconhecido". Voltou religando só a base na chave. **Não tirar o USB com a base ligada.**
- Religada com o LMU aberto, ela armou mas **não voltou ao centro** (parada a -245°, sem força), nem ao fechar o jogo. Religar com o LMU **fechado**, sem girar o
  volante à mão, resolveu: parou a 2,6° do reto. **Ordem certa: base primeiro, LMU depois.**

### 26/12/2026, fim da tarde: 50% aprovado, teste em 7 A

- **50% com 5 A:** o Davi achou "tudo perfeito". `registros/2026-12-26-lmu-50b.csv` (6,6 min): sem corte nem erro, até 1,38 volta/s, placa a 41 °C; com força acima
  de 0,2 Nm, mediana 1,07 Nm, 95% até 2,46 e 3,8% acima do teto de ~2,6 Nm.
- **Com o pode dele, `current_lim` foi de 5 para 7 A (~3,6 Nm) só na memória:** ao religar volta a 5. Combinado LMU em **65%**. Gravação:
  `registros/2026-12-26-lmu-65-7A.csv`. Para salvar ou passar disso: ventoinhas e resistor testado antes. O motor não tem sensor de temperatura: conferir com a mão.

**Resultado em 7 A (3,5 min):** sem corte nem erro, pico de 7,23 A, placa a 41 °C; o Davi achou o motor frio e a força ainda fraca. **Os 65% não
valeram:** o arquivo do LMU seguia em 50,4%, e a mediana (1,17 Nm) e os 95% (2,56) quase não mudaram. Próximo: 70% em 7 A, conferindo se o jogo salvou.
O Lotse tem Ø 340 mm: a mesma força no motor chega menor na mão que num volante pequeno. Os ~12 Nm de pico do motor não foram medidos; pela constante
suposta (0,517 Nm/A) pediriam ~23 A.

**70% em 7 A** (`registros/2026-12-26-lmu-70-7A.csv`, 5 min, valor conferido no arquivo do LMU): mediana 1,55 Nm, 95% até 3,46, 4% acima do teto de ~3,6 Nm;
pico de 7,67 A, ~3,5 A RMS por minuto, 17,9 a 18,5 V, placa a 41 °C, sem erros. **Aos 309 s a vigia soltou o motor por velocidade (2 volta/s), e desta vez o
corte foi correto:** o motor levou o volante de 10° a 244° em ~0,45 s, quando o Davi capotou o carro de propósito, para testar. Ele parou a ~366°, uma volta inteira fora do centro,
**parecendo reto**: voltar essa volta à mão antes de rearmar.

**O Davi gostou dos 70% em 7 A e quer mais, no limite seguro.** Plano sugerido por mim, sem decisão dele: ventoinhas e resistor testados → **10 A (~5 Nm)** com LMU
em ~90%; depois, no máximo **~15 A (~8 Nm)**, só com a força medida (0,517 Nm/A é suposto), o calor do motor conferido e o corte de velocidade revisto. O resistor
segue frio, o que é esperado (~4 J por parada), e não prova o AUX.

### 26/12/2026, 18:20: ventoinhas instaladas

LM2596 ligado no + e no − da ODESC e as duas ventoinhas girando (relato do Davi). Falta ele dizer quanto deu a saída do LM2596 (esperado 10 V) e travar a
regulagem. Placa parada e armada: **36 °C**, contra 39 a 41 °C hoje sem ventoinhas; não se sabe há quanto tempo estava ligada, então falta comparar andando.
Religada em 5 A, a 0,4° do centro, sem erros, 18,4 V. Próximo: resistor/AUX.

**Resistor/AUX APROVADO em 26/12.** Com o motor solto, a rampa `config.dc_bus_overvoltage_ramp_start/end` em 18/24 V, só na memória, ligou o resistor a ~6,6%
por 60 s: ~0,6 A e 11 W calculados, sem erros, placa a 36 °C. O Davi mediu **1,2 V** nele (esperado 1,2) e ele ficou **morno**. Rampa desligada e valores
de volta (59,92). Próximo: parafusos do cubo e do volante com a base desligada, depois 10 A só na memória e 90% no LMU.

**26/12, ~18:40: 10 A (~5 Nm) só na memória,** com o pode do Davi, depois de ele conferir os parafusos (firmes; trava-rosca não confirmada). Combinado LMU em
**90%**, conferindo se salvou. Gravação: `registros/2026-12-26-lmu-90-10A.csv`. Ao religar a base volta a 5 A.

**Resultado em 10 A e 90%** (90% conferido no arquivo): 12,5 min gravados, uns 4 andando; 95% da força até 3,73 Nm, 1% no teto de 5; pico de 10,2 A; 18,0 a
18,5 V; **placa a 36,4 °C no máximo** (41 °C em 7 A sem ventoinhas); sem erros. **Aos 753 s a vigia cortou por velocidade (2,12 volta/s, chegou a 2,63):** o volante estava
a ~-380°, com 5 Nm empurrando para o centro (provável batente virtual do jogo), escapou e girou até +483°. Sentido da força certo. Depois do corte o motor não freia
mais e o volante segue girando no embalo: avaliar mais amortecimento antes de salvar 10 A.

**10 A e 90% aprovados pelo Davi ("ficou bom").** `registros/2026-12-26-lmu-90-10Ab.csv` (5,4 min, ~4 andando): sem corte nem erro, até 0,99 volta/s; mediana 1,95 Nm,
95% até 4,36, 1,4% no teto de 5; ~4,3 a 4,8 A RMS por minuto; 18,2 a 18,5 V; placa a 36,7 °C. **Não salvo.** Falta para salvar: motor conferido com a mão;
trava-rosca no cubo; corte de velocidade da própria placa mais baixo (hoje 3,6 volta/s; sem a vigia, só ele protege); confirmar os 10 V do LM2596 e
travar as regulagens. Para salvar o limite: `ss` (reinicia e o volante gira).

**SALVO na placa em 26/12, 19h, com o pode do Davi:** `current_lim` **10** (~5 Nm) e corte de velocidade em **2 volta/s** (`vel_limit` 2 x `vel_limit_tolerance` 1; era
3 x 1,2). Reiniciou, achou o índice, armou e parou a -2,5° do reto, sem erros; os outros 25 valores de configuração conferidos não mudaram. **O corte da placa ainda não foi testado:**
baixar para ~0,3 volta/s só na memória, girar à mão, ver se solta, limpar com `sc` e voltar para 2. Ao cortar, a placa fica em erro até limpar ou religar.

**Retomar aqui:** 1) testar esse corte; 2) sentir o calor do motor depois de andar; 3) trava-rosca no cubo; 4) medir a saída do LM2596 (10 V) e travar as regulagens.
Ligar sempre a base primeiro, com o LMU fechado, volante quase reto e mãos fora.

### 26/12/2026, 21:45 a 22:10: refino no LMU, corte testado e 12 A

- **LMU (salvo no `direct input.json`, cópia `.bak-20261226-refino`):** força 90 → **100%**, sensibilidade do torque 1,0 → **1,3**, torque mínimo 0 → **0,02**, filtro 0.
- **Base, só na memória:** `axis.axisdamper` 100 → **50**. Ao religar volta a 100.
- `registros/2026-12-26-lmu-refino-10A.csv` (13 min, ~7 com força, 10 A) contra `lmu-90-10Ab`, mediana por ângulo: até 3° 0,10 → 0,91 Nm; 3 a 8° 0,41 → 0,58;
  15 a 30° 2,70 → 2,76; 30 a 60° 2,58 → 3,60. Teto em 2,8% do tempo, até 1,59 volta/s, placa a 37,7 °C, sem corte nem erro. Voltas não idênticas.
  O Davi achou que melhorou, com o motor "gelado".
- **Corte de velocidade da placa APROVADO:** com `vel_limit` 0,3 só na memória e o volante girado à mão, soltou a 0,303 volta/s. Erros 576 / 456340275 / 1, os mesmos
  de 24/12; sumiram com `sc`. Limite de volta em 2.
- **12 A e `axis.maxtorque=6` só na memória,** a pedido do Davi; rearmado a 1,1° do centro, sem erros. Ao religar volta a 10 A, 5 Nm e amortecimento 100.
  Gravação: `registros/2026-12-26-lmu-100-12A.csv`. Para subir a força, mudar sempre os dois: corrente e `maxtorque`.

**Resultado em 12 A (22h04 a 22h11, ~4 min com força): a placa cortou por velocidade aos 434,8 s, corte correto.** No reto, o volante passou a oscilar sozinho, ~3 a 5 vezes
por segundo, crescendo de ±3° a ±28° em ~1,5 s, com a força no teto de 6 Nm. Outros 8 s com oscilação nesta gravação, nenhum nas duas de 10 A. Provável causa: ganho demais
perto do centro (12 A + sensibilidade 1,3 + torque mínimo 0,02) com amortecimento 50; não separado qual pesa mais. Teto em 13,7% do tempo, mediana 4,2 Nm, 8 a 9 A RMS por
minuto (5 a 6 em 10 A), placa a 39 °C. **O volante parou a 360,4°, uma volta inteira fora, parecendo reto:** voltar à mão e conferir a posição antes de rearmar.
Sugerido: amortecimento 100 e torque mínimo 0 antes de tentar 12 A de novo.

**Lado da posição (26/12, testado à mão com o motor solto):** girar para a **esquerda** diminui a posição; +360° se desfaz com uma volta para a esquerda.

**15 A para experimentar (decisão do Davi; no dia a dia deve ficar 12 A):** `current_lim` 15 e `axis.maxtorque` 7,5, só na memória, amortecimento mantido em **50** por ele.
Torque mínimo do LMU mantido em **0,02**, a pedido dele; força 100% e sensibilidade 1,3 seguem. Rearmado a 7,2° do centro, sem erros. Gravação: `registros/2026-12-26-lmu-100-15A.csv`.
Corte em 2 volta/s no teste. **O Davi quer mais margem**, para não perder a força numa batida em corrida: avaliar 3 volta/s (placa e vigia) depois deste teste.
`enable_torque_mode_vel_limit` está em 0; ligar com o `vel_gain` atual (0,566) limitaria a força a ~1,1 Nm mesmo parado, então não ligar assim.

**Resultado em 15 A (22h20 a 22h29, ~5 min com força):** sem corte nem erro, até 1,18 volta/s, pico de 14,97 A, 7 a 9,4 A RMS por minuto, 18,3 a 18,6 V, **placa a 39,1 °C no máximo**
(igual aos 39,0 em 12 A). Mediana 4,0 Nm, 95% até 7,3, teto em 4,5% do tempo. 8 s com o volante trocando de lado rápido perto do centro (até ~18 a 23° de ponta a ponta em 3 deles), sem crescer
até disparar. **Decisão do Davi: ficar em 12 A com amortecimento 50 e gravar na placa.** Baixado para 12 A e 6 Nm na memória; falta gravar (`sys.save!` e `ss`) com o LMU fechado.

**GRAVADO na placa em 26/12, ~22h30, com o pode do Davi:** 12 A, `axis.maxtorque` 6, `axis.axisdamper` 50 e corte em **3 volta/s** (escolha dele, para não perder a força em batida). `sys.save!` (38 escritas,
0 erros) e `ss`; reiniciou, armou e parou a -0,7° do reto, sem erros, e os valores conferidos não mudaram. A vigia também passou a cortar em 3. O corte foi testado em 0,3 e não em 3.
**Em aberto:** o volante ainda pode balançar no reto com a mão leve (disparou assim em 12 A às 22h11). Se voltar, subir o amortecimento para ~75; depois, tirar o torque mínimo.

**LMU em 90% e sensibilidade 1,2 (26/12, 22h35), para sair do teto e ganhar detalhe.** Ainda sem andar. Cópia do anterior: `.bak-20261226-3-antes90`. Gravação: `registros/2026-12-26-lmu-90-12A.csv`.

**Compensação de cogging LIGADA e gravada na placa (02/01/2027, sem volante).** Mapa de 3600 pontos (`cogging/mapa-2.txt`, ±0,15 Nm; atrito ~0,22 Nm), medido por `ow_cogging_windows.ps1` e calculado por `cog_mapa.py`. No giro lento com controle frouxo, a tremida caiu de ~0,91° para ~0,21° (~0,27° depois de religar) e a variação de velocidade de ~50% para ~22–25%. A corrente tem sinal contrário ao da posição (`direction` -1). Configuração de antes: `cogging/antes-2027-01-02.txt`. Desligar: `w axis0.controller.config.anticogging.pre_calibrated 0` com o motor solto, e `ss`. Mexeu no encoder, no ímã ou no motor: medir de novo.
**Atenção ao ligar:** no `ss` sem volante a placa cortou por velocidade (576 / 456340275 / 1) aos 3,3 s, logo ao armar. Causa provável: a mola puxando o motor leve, com amortecimento 35 (era 50). **Partida com o volante montado: passou uma vez** (02/01/2027, amortecimento 35): armou sem erro e parou a -1,8° do centro. Se um dia cortar ao ligar, voltar a 50.

Histórico, antes de ligar: Pelo código e pela documentação da v1.1.4, ela soma um mapa de 3600 pontos que precisa ser medido antes, com o **volante desmontado** e o motor girando
sozinho. Caminhos: captura pelo configurador oficial (`tools/odrive-wheel.html`, Controller → Anticogging, opções avançadas da aba Debug; ~80 s a 7,5 RPM nos dois sentidos, antes o Auto-tune PI) ou a calibração
nativa (3 a 10 min). Guardar os valores atuais antes, porque o Auto-tune muda `vel_gain` e `vel_integrator_gain`. É experimental.

**15 A com LMU em 75% (26/12, ~22h55), a pedido do Davi:** `current_lim` 15 e `axis.maxtorque` 7,5 **só na memória** (na placa seguem 12 A e 6 Nm); LMU 90 → 75%, sensibilidade 1,2. Ideia: mesma força média
(7,5 × 75% ≈ 5,6 Nm contra 6 × 90% = 5,4) com mais folga para os picos. Gravação: `registros/2026-12-26-lmu-75-15A.csv`; comparar o teto com `lmu-90-12A`. **Se a base for religada, volta a 12 A e o LMU em 75% fica fraco:**
usar 90% com 12 A.

**GRAVADO na placa em 26/12, ~23h25, a pedido do Davi, que ia desligar o PC:** 15 A, `axis.maxtorque` 7,5, amortecimento 50, corte em 3 volta/s. `sys.save!` (38 escritas, 0 erros) e `ss`; armou a 5,1° do reto, sem erros,
valores conferidos iguais. LMU em 75%, sensibilidade 1,2, torque mínimo 0,02, filtro 0. Em `lmu-75-15A.csv` a base ficou parada os 30 min; andou pela primeira vez em 27/12 (abaixo).
- Referência, `lmu-90-12A.csv` (12 A, 90%, ~4 min andando): teto 3,6% (era 13,7% com 100%), mediana 3,1 Nm, 2 s de balanço, até 2,2 volta/s sem cortar, placa a 37,1 °C.
- Para voltar: 12 A, `axis.maxtorque` 6 e LMU em 90%.

**ANDADA em 27/12, 00h55 a 01h37: 15 A com LMU em 75%, classificação e corrida inteira de Mustang no Bahrain Outer (~40 min).** Gravações: `registros/2026-12-27-corrida-0055.csv` e `-0125.csv`.
- **Sem erro, sem corte e sem soltar o motor.** Placa a **37,4 °C no máximo**, 18,1 a 18,6 V, pico de 14,8 A, 5 a 6 A RMS por minuto andando (7 a 9,4 em 15 A com 100%).
- **Teto quase sumiu:** 97% do limite ou mais em 0,2% do tempo com força, contra 4,2% em `lmu-90-12A` e 5,7% em `lmu-100-15A` (mesma conta nas três). Mediana 1,4 a 1,9 Nm e 95% até 5,1 a 5,2,
  abaixo dos 3,1 da referência, mas a pista é outra.
- **Quase cortou numa rodada:** 2,95 volta/s aos 924 s (rodada da curva 1, volta 4), contra o corte de 3; acima de 2 por ~0,2 s. Fora isso, até 1,34. O corte em 3 segue sem disparar de verdade.
- **27/12, entre 01h37 e 01h48: a placa cortou por velocidade no LMU, primeiro corte real em 3 volta/s.** Foi numa batida ou rodada (relato do Davi), sem gravação do momento. **Decisão dele: manter os ajustes como estão.** Erros 576 / 456340275 / 1, calibração intacta, 18,4 V, placa a 36 °C.
  Parou a 3,9° do reto, sem volta inteira fora. A pedido do Davi, limpo com `sc` e rearmado com o LMU aberto: 8 s armado, sem erros, com o jogo ainda sem pedir força.
- **27/12, ~10h12: segundo corte real em 3 volta/s, agora gravado** (`registros/2026-12-27-corrida-0952.csv`, aos 1187,6 s; M4 no Bahrain Outer, volta 5 da corrida, setor 3). Em ~0,4 s o pedido de força do jogo foi de -7,3 a +7,5 Nm (teto) e o volante passou de -2,33 a +3,08 volta/s. Erros 576 / 456340275 / 1, 18,4 V, placa a 37 °C. **Parou a 482° do centro**, com o jogo ainda pedindo 7,5 Nm: não rearmar assim. Causa no jogo (batida ou rodada) a confirmar com o Davi. Ele voltou o volante à mão (uma volta para a esquerda) até 0°; com o pode dele, `sc` e rearmada a -0,3°: 8 s armada, 0 Nm pedidos, sem erros, 15 A.
- **Retomar aqui:** ouvir do Davi se a força agradou e se o motor esquentou na mão (não tem sensor); analisar o balanço no reto, que não foi medido nestas gravações. Depois: cogging (volante desmontado) e trava-rosca no cubo.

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
