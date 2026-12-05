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
| Fonte | 24 V 20 A (colmeia), presa na base | FFBeast: 240–250 W já dá força média |
| Estrutura | Madeira de **20 mm** + 2 mancais **SK16** | Furadeira e tico-tico bastam |
| Fixação na mesa | 2 barras roscadas M8 + sarrafos sob o tampo + toco de apoio | A barra só trabalha em tração |
| Engate do volante | **Lotse parafusado direto na tampa do motor** (sem espaçador, sem flange) | Furar 6 × 64 mm na tampa, defasados 30° dos de 70 mm |
| Botões do Lotse | Raspberry Pi Pico + cabo USB espiral | A mesma Pico vai para o AMR |

Alternativas de controladora descartadas (05/12/2026): placa do próprio hoverboard, VESC e B-G431B-ESC1 + SimpleFOC.

## Montagem (como está no 3D)

1. Base de madeira 320 × 300 com recorte em "U" 156 × 50, avançando 50 mm além da borda da mesa.
2. **Sem calço:** os 2 SK16 vão direto na base; o eixo fica a 47 mm do tampo e o motor fica pendurado à frente da borda.
3. O **eixo fica parado** nos mancais; a **carcaça gira** e leva o volante, parafusado direto na tampa da frente.
4. Encoder atrás: haste Ø 5 dentro do eixo furado Ø 6, girando com a tampa e levando o ímã; o MT6701 fica parado.
5. Controladora, fonte, resistor de frenagem e botão de emergência presos na base.

## Visualizador

`viewer/index.html` é paramétrico (Three.js 0.170 via CDN): as medidas ficam no objeto `P`, e as conferências de
folga, esforço e encaixe aparecem na tela e em `window.CONFERENCIAS`.

## Pontos em aberto

- **Altura do volante:** o aro fica ~98 mm abaixo da face de baixo do tampo (supondo tampo de 25 mm). Medir tampo e coxa.
- **Atrás da tampa do motor:** espaço para as porcas dos 6 parafusos M5 do Lotse (perto do estator) e por onde saem as fases.
- **1º mancal:** só 1 mm de sobra no eixo.
- **Resistor de frenagem:** 2 Ω (vem com a placa) × 12 Ω; a documentação do FFBeast não diz.
- Perguntar à A Chave Virou: preço, rosca e número de furos em 70 mm, espessura da tampa, eixo livre, faces planas,
  se fazem os furos de 64 mm, saída dos fios.

## Cuidados (não negociáveis)

- **Botão de emergência** sempre: encoder com mau contato faz a base disparar com torque total.
- **Primeiro teste sem o volante**, torque baixo, longe do monitor.
- Resistor de frenagem parafusado em metal.
- Nada além da controladora ligado na fonte do motor.
- Trava-rosca ou porca autotravante em tudo que gira.
- O Lotse tem 340 mm e é pesado: começar com o torque limitado.
