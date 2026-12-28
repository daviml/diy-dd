# DIY DD — base Direct Drive com motor de hoverboard

Base Direct Drive caseira, **a mais barata possível, só para jogar**. Começa com o volante **Lotse R-GT** (provisório);
o volante AMR do repo [diy-wheel](https://github.com/daviml/diy-wheel) entra depois, na mesma base.

## Duas opções de fixação na mesa

O 3D tem as duas, num botão no alto do painel da direita (ou `?fixacao=grampos` / `?fixacao=parafusos` no endereço):

| | Grampos (original) | Furando a mesa (28/12/2026) |
| --- | --- | --- |
| Mesa | Sem furos | 2 furos Ø10, a 90 mm da borda e 96 mm entre centros |
| Como prende | Garras de madeira em "C" com manípulo M8 e sapata | 2 parafusos M8 por baixo, com porca-garra dentro da caixa |
| Inclinação | Reta, eixo a 60 mm do tampo | 7,1° com 2 rampas; o centro do volante sobe ~42 mm |
| Posição | Caixa passa 40 mm da borda | Frente rente à borda; volante ~5 cm mais longe do piloto |
| Desenho | [`plano-corte-madeira.png`](plano-corte-madeira.png) | [`plano-alteracao-furos-rampas.png`](plano-alteracao-furos-rampas.png) (a partir da base com grampos) |
| Situação | Montada e usada; **as garras racharam** em 28/12 | Escolhida para a base do Davi; ainda não cortada |

Status (19/12/2026): **todas as peças chegaram** e foram medidas; o 3D (monobloco de 160 mm, 10–16/12) está com as medidas reais. Falta a miudeza local ([COMPRAS_LOCAIS.md](COMPRAS_LOCAIS.md)), a madeira e medir o cubo do Vectra, o Lotse e o tampo. As seções abaixo ainda descrevem a caixa de 08/12 em alguns pontos: o 3D é a referência.

- Custo: [ORCAMENTO.md](ORCAMENTO.md) (≈ R$ 960 com o motor, sem ferragens e madeira)
- Cotações: [COTACAO_BRASIL.md](COTACAO_BRASIL.md) e [COTACAO_ALIEXPRESS.md](COTACAO_ALIEXPRESS.md)
- 3D de viabilidade: [`viewer/`](viewer/) — `python viewer/server.py` e abrir http://127.0.0.1:8766/

## Peças

| Bloco | Escolha | Por quê |
| --- | --- | --- |
| Motor | Hoverboard 6,5" pronto da **A Chave Virou** (Ø 136 × 55–58 mm, eixo fixo Ø 16 furado, tampa furada 6 × 70 mm) | 10–15 Nm de pico; eixo já furado para o encoder |
| Controladora | **ODESC V4.2** (clone ODrive 3.6) com firmware **FFBeast** | Caminho barato com documentação; grava por USB (DFU), sem ST-Link |
| Encoder | **MT6701** em modo A/B | Recomendado pelo FFBeast |
| Fonte | 24 V 20 A, chapa lisa, **200 × 110 × 50** (anúncio; conferir ao chegar), **fora da caixa**, na mesa à direita, 9 bornes virados para o piloto | FFBeast: 240–250 W já dá força média |
| Estrutura | Madeira de **20 mm** + 2 mancais **SK16** sobre calço de 15 mm, dentro de uma **caixa 12 × 12** | Furadeira e tico-tico bastam; **toda a madeira pintada de preto** (08/12) |
| Ventilação | 2 ventoinhas de PC **12 cm**: uma no teto soprando para dentro, outra por fora da parede de trás puxando o ar | 12 V pelo **LM2596** (já comprado) ligado nos bornes + e − da ODESC, na lateral esquerda por dentro |
| Fixação na mesa | Duas opções: **grampos em "C" de madeira** ou **2 parafusos M8 atravessando o tampo + 2 rampas** | Os grampos não furam a mesa, mas racharam; ver a tabela acima |
| Engate do volante | Disco do kit do encoder nos 6 furos de fábrica (Ø70) da tampa + **cubo curto do Vectra** (formato do Lowv curto, Ø82 × 45, já furado **6 × 64**) preso com porcas nos **6 parafusos M5 que já saem 10 mm do disco** (Ø70, vieram montados no motor); Lotse direto na frente do cubo, como no carro | Furar o miolo estriado do cubo em Ø48 (suporte do ímã Ø44) e 6 furos Ø5,5 no Ø70 do fundo. Fundo até 5 mm: porca autotravante; ~6 mm: porca comum + trava-rosca; mais que isso: rebaixo Ø10 |
| Botões do Lotse | Raspberry Pi Pico + cabo USB espiral | A mesma Pico vai para o AMR |

Alternativas de controladora descartadas (05/12/2026): placa do próprio hoverboard, VESC e B-G431B-ESC1 + SimpleFOC.

## Montagem (como está no 3D, 08/12/2026)

1. Base de madeira 80 × 140 (fundo da caixa), presa entre as 2 laterais de 40 mm (160 mm no total).
2. **Calço de 15 mm** sob os 2 SK16 (mancal medido: centro do furo a 25 mm, pé de 45 × 6, furos a 36 mm): o eixo fica a 60 mm do fundo da base, no centro da caixa, e o motor fica pendurado à frente da borda.
3. **Caixa 120 × 120 × 140** (80 × 80 × 120 por dentro; laterais de 14 cm, 08/12): 2 laterais, parede de trás com furo Ø76 e
   teto = ventoinha de 12 cm rente à frente (lado do motor) + 1 filete de 2 × 2 cm atrás, entre as 2 ventoinhas (sem tampa
   inteira; a ventoinha apoia no topo das laterais e sopra para dentro). Ventoinhas de 12 cm × 20 mm. A frente fica aberta e o próprio motor (Ø136) a cobre. Ventoinha de 12 cm por fora da parede de trás, puxando.
4. O **eixo fica parado** nos mancais; a **carcaça gira** e leva o cubo adaptador e o volante.
5. Encoder na **ponta da frente** do eixo (kit da A Chave Virou): o MT6701 fica parado numa bucha encaixada no furo Ø6 do eixo,
   e o ímã gira junto, num suporte Ø44 parafusado no disco do kit. Os 4 fios do MT6701 (5 V, GND, A, B) voltam por dentro do eixo
   e saem pela **ponta de trás** do eixo, de onde o cabo desce ao JST da ODESC. As 3 fases (e os 5 fios Hall, que ficam isolados) saem no vão entre os mancais.
6. **ODESC** (63 × 58 × 30 pela ficha) deitada no fundo da caixa, centrada, 2 mm atrás do calço, com a **borda dos 5 bornes
   (A, C, B, +, −) para trás**. Sobram só ~4 mm até a parede de trás: os fios entram por trás nos bornes fazendo a curva dentro do
   furo Ø76 da parede (20 mm de madeira); os 5 bornes caem dentro da corda do furo com ~6 mm de sobra (conferência 13). AUX
   (resistor) na borda esquerda, no canto de trás; JST do encoder na borda da frente, canto esquerdo; USB na borda direita, perto da
   frente, saindo por um **furo Ø14** na lateral direita. Resistor de frenagem **dentro da caixa** (08/12), de lado numa chapa de
   alumínio 50 × 36 × 3 na lateral direita, com espaçadores de 8 mm, logo acima da ODESC (Y 50 a 100: encosta no plano da
   ventoinha do teto, sem folga). **LM2596** na lateral esquerda por dentro, acima das fases, alimentando as 2 ventoinhas.
   Fonte (200 × 110 × 50, comprimento para trás) fora, na mesa à direita, com os 9 bornes na face curta da frente; + e − passam por um **par XT60** na mesa, por fora da lateral direita e pelo furo da lateral
   direita (Y 60, Z −108). Liga/desliga numa **régua (filtro de linha) com chave** atrás da fonte: a chave gangorra saiu do projeto
   (08/12) porque a tomada de 220 V daqui é fase + fase (chave de 1 polo não desenergiza), o terminal dela ficava a ~3 mm da chapa
   do resistor, e assim nenhum fio de rede entra na caixa de madeira. Sem botão de emergência (removido do projeto em 08/12).
7. Fixação, opção **furando a mesa** (28/12): laterais com o fundo reto, sem garras, sobre 2 rampas de 160 × 40 (20 mm na frente e 0 atrás), coladas e
   parafusadas. **2 furos Ø10 na mesa a 90 mm da borda e 96 mm entre centros**, retos; na base, 90 mm da frente (na face da rampa) e 32 mm da face de
   fora, saindo no fundo do nicho. A frente da rampa fica rente à borda da mesa (`mesa.avancoBase` = 0; aceita até 40). Porca-garra M8 sobre um
   calcinho em cunha, para assentar paralela à mesa. **Comprimento do parafuso = tampo + 38 a 51 mm** (tampo de 25: M8 × 70).
8. Fixação, opção **grampos**: as laterais descem 40 mm à frente da borda e entram 120 mm sob o tampo, com boca de 65 mm. Porca-garra M8 na mandíbula,
   manípulo estrela com fuso M8 × 100 a 60 mm da borda, sapata Ø32 de madeira + borracha. Cada lateral são 2 camadas de 20 mm coladas.
   Nas duas opções, parafusos dos mancais M5 × 40.

## Fiação

Fonte: [diagrama oficial do FFBeast para a ODESC V4.2](https://ffbeast.github.io/assets/images/wiring/ODESC42.jpg).
**Ligar pelo nome impresso na placa, nunca pela cor do fio.** Passo a passo com testes: [montagem/index.html](montagem/index.html). Onde paramos: [montagem/PROGRESSO.md](montagem/PROGRESSO.md).

> **Corrigido em 23/12/2026 pelas fotos das peças reais.** Bornes da fonte, de frente e com o LED verde à esquerda:
> **1, 2, 3 = +V · 4, 5, 6 = −V · 7 = terra · 8 = N · 9 = L** (igual ao gravado na chapa e aos números da tampinha). A versão
> anterior trazia a ordem do anúncio, que é a inversa: seguir aquela ordem poria a rede elétrica na saída de 24 V.

| Fio | Cor no 3D | De | Para | Bitola |
| --- | --- | --- | --- | --- |
| Fases A, C, B | azul, verde, amarelo | Motor (saem do eixo entre os mancais) | Bornes A, C, B da ODESC, por trás | Fios do próprio motor |
| Hall (5 fios finos) | toco com capa preta | Motor | **Nada**: isolar um a um com termorretrátil | — |
| Encoder (GND, A, B, 5V) | **marrom (GND), verde (A), cinza (B), laranja (5 V)**, amarelo (Z, isolado) — etiqueta do cabo | MT6701 (por dentro do eixo) | Cabinho de 5 vias da ODESC com conector nas 2 pontas: **preto (GND), azul (A), verde (B), amarelo (Z), vermelho (5V)** | Fios do próprio encoder + cabinho SH1.0 |
| +24 V / 0 V | vermelho / preto | Bornes 3 (+V) e 4 (−V) da fonte | Par XT60 → passa-cabo → bornes + e − da ODESC | 14 AWG |
| Resistor de frenagem | 2 brancos | Terminais do resistor | AUX da ODESC (sem polaridade) | 14 AWG |
| Entrada do LM2596 | vermelho / preto finos | Bornes + e − da ODESC (junto com o 24 V) | IN+ / IN− do LM2596 | 22–24 AWG |
| Ventoinhas 12 V | 2 pares vermelho / preto | OUT+ / OUT− do LM2596 | Ventoinha do teto e ventoinha de trás | 22–24 AWG |
| Rede | cinza (marrom, azul, verde) | Régua com chave | Bornes 9 (L), 8 (N) e 7 (terra) da fonte | PP 3 × 1,0 mm² |
| USB | preto | ODESC (furo Ø14 da lateral direita) | PC | Cabo de dados de marca boa, ≥ 2 m |
| Botão das 3h do Lotse | amarelo + preto | 2 terminais do botão | Pico: GP0 (pino 1) e GND (pino 3) | 24–26 AWG (cabo de rede serve) |
| Botão das 9h do Lotse | verde + preto | 2 terminais do botão | Pico: GP1 (pino 2) e GND (pino 3) | 24–26 AWG |

## Falar com a ODESC pelo notebook (Linux)

`ferramentas/dd.py` acha a placa no USB, lê o encoder, copia o programa original, grava e configura o FFBeast. Rodar antes, uma vez:
`sudo bash ferramentas/preparar-notebook.sh`. O arquivo do FFBeast (RC.26.1.1, do site oficial) fica em `ferramentas/firmware/`,
fora do git. Em 23/12/2026 a ferramenta só foi testada sem a placa.

## Visualizador

`viewer/index.html` é paramétrico (Three.js 0.170 via CDN): as medidas ficam no objeto `P`, e as conferências de
folga, esforço e encaixe aparecem na tela e em `window.CONFERENCIAS`.

## Pontos em aberto

- **Altura do volante:** o aro fica ~42 mm abaixo da face de baixo do tampo com as rampas e ~85 com os grampos, supondo tampo de 25 mm. Medir o tampo.
- **Fundo da caixa no ar (só com as rampas):** ele não encosta mais na mesa; o motor pendura na cola e nos parafusos que o prendem às laterais.
- **Fundo do cubo do Vectra:** medir a espessura (os parafusos do motor só saem 10 mm) e o oco.
- **ODESC:** a ficha diz 63 × 58 × 30 (com dissipador e bornes); medir, e conferir o passo dos 5 bornes (no 3D, 9 mm) e o
  conector USB (o diagrama desenha USB-C). Com 30 de altura, o resistor fica sem folga embaixo da ventoinha do teto.
- **1º mancal:** só 1 mm de sobra de madeira sob o pé; eixo medido 50 mm (precisa de 48).
- **Resistor de frenagem:** decidido em 24/12, começar com o de 2 Ω ([motivo](montagem/PROGRESSO.md)). O diagrama do FFBeast para a ODESC desenha o de 50 W 2 Ω que vem
  com a placa, mas é desenho, não recomendação escrita.
- Perguntar à A Chave Virou: preço, rosca e número de furos em 70 mm, espessura da tampa, eixo livre, faces planas,
  se fazem os furos de 64 mm, saída dos fios.

## Cuidados (não negociáveis)

- **Sem botão de emergência** (decisão de 08/12): encoder com mau contato faz a base disparar com torque total, então deixe a
  chave da régua ao alcance da mão nos primeiros testes.
- Acertar o **seletor 110/220** da fonte (chavinha vermelha na lateral direita) antes de ligar. Regular o trimpot da fonte
  (ao lado do LED verde) para **no máximo 24,0 V** (a ODESC de 24 V
  trabalha de 8 a 24 V) e o do LM2596 para **12 V antes** de ligar as ventoinhas.
- Isolar os **5 fios Hall** do motor um a um (não são ligados). Ligar tudo pelo nome impresso na placa, nunca pela cor do fio;
  a fonte do Davi tem 9 bornes, com o LED à esquerda: 3 × +V, 3 × −V, terra, N, L.
- **Primeiro teste sem o volante**, torque baixo, longe do monitor.
- Resistor de frenagem parafusado em metal (chapa de alumínio dentro da caixa, sem encostar na madeira). Se o freio travar
  ligado, 24 V em 2 Ω dá ~288 W e ele passa de 150 °C: conferir a temperatura nas primeiras sessões.
- Nada além da controladora ligado na fonte do motor (exceção: o LM2596 das ventoinhas, que aguenta até 40 V na entrada).
- Trava-rosca ou porca autotravante em tudo que gira.
- O Lotse tem 340 mm e é pesado: começar com o torque limitado.
