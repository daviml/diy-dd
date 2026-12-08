# DIY DD — base Direct Drive com motor de hoverboard

Base Direct Drive caseira, **a mais barata possível, só para jogar**. Começa com o volante **Lotse R-GT** (provisório);
o volante AMR do repo [diy-wheel](https://github.com/daviml/diy-wheel) entra depois, na mesma base.

Status (05/12/2026): peças e 3D de viabilidade definidos, **nada comprado**. Falta confirmar o motor com a loja.

- Custo: [ORCAMENTO.md](ORCAMENTO.md) (≈ R$ 960 com o motor, sem ferragens e madeira)
- Cotações: [COTACAO_BRASIL.md](COTACAO_BRASIL.md) e [COTACAO_ALIEXPRESS.md](COTACAO_ALIEXPRESS.md)
- 3D de viabilidade: [`viewer/`](viewer/) — `python viewer/server.py` e abrir http://127.0.0.1:8766/

## Peças

| Bloco | Escolha | Por quê |
| --- | --- | --- |
| Motor | Hoverboard 6,5" pronto da **A Chave Virou** (Ø 136 × 55–58 mm, eixo fixo Ø 16 furado, tampa furada 6 × 70 mm) | 10–15 Nm de pico; eixo já furado para o encoder |
| Controladora | **ODESC V4.2** (clone ODrive 3.6) com firmware **FFBeast** | Caminho barato com documentação; grava por USB (DFU), sem ST-Link |
| Encoder | **MT6701** em modo A/B | Recomendado pelo FFBeast |
| Fonte | 24 V 20 A (colmeia), **fora da caixa**, na mesa à direita | FFBeast: 240–250 W já dá força média |
| Estrutura | Madeira de **20 mm** + 2 mancais **SK16** sobre calço de 13 mm, dentro de uma **caixa 12 × 12** | Furadeira e tico-tico bastam |
| Ventilação | 2 ventoinhas de PC **12 cm**: uma no teto soprando para dentro, outra por fora da parede de trás puxando o ar | 12 V: precisa de step-down 24 → 12 V (ou ventoinha de 24 V) |
| Fixação na mesa | **2 grampos em "C" de madeira** (2 camadas de 20 mm coladas), um de cada lado do motor, com manípulo estrela M8 + porca-garra + sapata com borracha | Sem furar a mesa; substitui barras M8, sarrafos e tocos (07/12) |
| Engate do volante | Disco do kit do encoder nos 6 furos de fábrica (Ø70) da tampa + **cubo curto do Vectra** (formato do Lowv curto, Ø82 × 45, já furado **6 × 64**) preso por 6 M5 no Ø67; Lotse direto na frente do cubo, como no carro | Furar o miolo estriado do cubo em Ø48 (suporte do ímã Ø44) e 6 furos Ø5,5 no Ø67 do fundo. Medir o fundo antes de furar |
| Botões do Lotse | Raspberry Pi Pico + cabo USB espiral | A mesma Pico vai para o AMR |

Alternativas de controladora descartadas (05/12/2026): placa do próprio hoverboard, VESC e B-G431B-ESC1 + SimpleFOC.

## Montagem (como está no 3D, 07/12/2026)

1. Base de madeira 236 × 140, retângulo que termina na borda da mesa. A base é o fundo da caixa e leva os 2 grampos nas pontas.
2. **Calço de 13 mm** sob os 2 SK16: o eixo fica a 60 mm do tampo, no centro da caixa, e o motor fica pendurado à frente da borda.
3. **Caixa 120 × 120 × 140** (80 × 80 × 120 por dentro; laterais de 14 cm, 08/12): 2 laterais, parede de trás com furo Ø76 e
   teto = ventoinha de 12 cm rente à frente (lado do motor) + 1 filete de 2 × 2 cm atrás, entre as 2 ventoinhas (sem tampa
   inteira; a ventoinha apoia no topo das laterais e sopra para dentro). Ventoinhas de 12 cm × 20 mm. A frente fica aberta e o próprio motor (Ø136) a cobre. Ventoinha de 12 cm por fora da parede de trás, puxando.
4. O **eixo fica parado** nos mancais; a **carcaça gira** e leva o cubo adaptador e o volante.
5. Encoder atrás: haste Ø 5 dentro do eixo furado Ø 6, girando com a tampa e levando o ímã; o MT6701 fica parado.
6. ODESC deitada no fundo da caixa, atrás do calço. Resistor de frenagem **dentro da caixa** (08/12), de lado numa chapa de
   alumínio 50 × 36 × 3 na lateral direita, com espaçadores de 8 mm, acima da ODESC. Fonte fora, na mesa à direita; + e − entram
   pela lateral direita. Chave gangorra mini (KCD1) na lateral direita, por fora, alinhada com o passa-cabo
   (furo 19 × 13 + rebaixo por dentro deixando 3 mm de pele). Ela corta a **fase da tomada** antes da fonte: o cabo de força
   chega na fonte, neutro e terra vão direto nos bornes, a fase vai até a chave pelo passa-cabo e volta no borne L. Desliga tudo
   (motor, ODESC e ventoinhas). Aguenta ~6 A em 250 V AC (a fonte puxa ~2,5 A em 220 V); não serve para os 24 V / 20 A. Sem botão de emergência (removido do projeto em 08/12).
7. Fixação: 2 grampos em "C" (|X| de 78 a 118, 10 mm do motor), perfil 175 × 150: braço sobre a base (topo a 60 mm do tampo),
   espinha de 40 mm à frente da borda, mandíbula entrando 90 mm sob o tampo com 25 mm de vão. Porca-garra M8 na mandíbula, manípulo
   estrela com fuso M8 (≥ 70 mm) 60 mm atrás da borda, sapata Ø32 de madeira + borracha. Cada grampo: 2 camadas cortadas no
   tico-tico, coladas, presas na base por 2 parafusos de madeira por baixo. Madeira a ~6 MPa com 600 N de aperto (conferência 7).
   O vão serve para tampo de até 41 mm. Parafusos dos mancais M5 × 45.

## Visualizador

`viewer/index.html` é paramétrico (Three.js 0.170 via CDN): as medidas ficam no objeto `P`, e as conferências de
folga, esforço e encaixe aparecem na tela e em `window.CONFERENCIAS`.

## Pontos em aberto

- **Altura do volante:** o aro fica ~85 mm abaixo da face de baixo do tampo (supondo tampo de 25 mm). Medir tampo e coxa.
- **Furos de fábrica da tampa (Ø70):** roscados ou passantes? Se passantes, as porcas do cubo ficam do lado de dentro, perto do estator.
- **ODESC:** medir (no 3D, 75 × 50 × 25); com mais de 80 de comprimento não cabe deitada na caixa.
- **1º mancal:** só 1 mm de sobra no eixo.
- **Resistor de frenagem:** 2 Ω (vem com a placa) × 12 Ω; a documentação do FFBeast não diz.
- Perguntar à A Chave Virou: preço, rosca e número de furos em 70 mm, espessura da tampa, eixo livre, faces planas,
  se fazem os furos de 64 mm, saída dos fios.

## Cuidados (não negociáveis)

- **Sem botão de emergência** (decisão de 08/12): encoder com mau contato faz a base disparar com torque total, então deixe a
  tomada da fonte ao alcance da mão nos primeiros testes.
- **Primeiro teste sem o volante**, torque baixo, longe do monitor.
- Resistor de frenagem parafusado em metal (chapa de alumínio dentro da caixa, sem encostar na madeira). Se o freio travar
  ligado, 24 V em 2 Ω dá ~288 W e ele passa de 150 °C: conferir a temperatura nas primeiras sessões.
- Nada além da controladora ligado na fonte do motor.
- Trava-rosca ou porca autotravante em tudo que gira.
- O Lotse tem 340 mm e é pesado: começar com o torque limitado.
