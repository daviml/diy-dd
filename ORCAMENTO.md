# Orçamento — base DD de hoverboard (versão mais barata)

> Fechado em **05/12/2026**, comparando o carrinho do AliExpress (preço + imposto estimado) com lojas do Brasil.
> Detalhes, links e alternativas: [COTACAO_ALIEXPRESS.md](COTACAO_ALIEXPRESS.md) e [COTACAO_BRASIL.md](COTACAO_BRASIL.md).
>
> Fora do plano por decisão do Davi: **parafusos, porcas e arruelas** (compra na cidade) e **espaçador** (o volante vai
> parafusado direto na tampa do motor).

## Resumo

| Grupo | Valor |
| --- | ---: |
| Controladora (AliExpress, com imposto) | ~R$ 350 |
| Compras no Brasil (6 itens) | ~R$ 203 |
| Resto no AliExpress (5 itens, com imposto) | ~R$ 103 |
| Motor da A Chave Virou (R$ 269,61 no Pix + frete, **a confirmar com a loja**) | ~R$ 305 |
| **Total sem ferragens e madeira** | **≈ R$ 960** |

Tudo no AliExpress, os mesmos 12 itens saíam por ~R$ 895; o mix dá ~R$ 656. A diferença vem quase toda da fonte.

## Onde comprar cada item

| # | Item | Onde | Preço | AliExpress com imposto |
| :-: | --- | --- | ---: | ---: |
| 1 | Controladora ODESC V4.2 24 V | AliExpress (Sequre), já no carrinho | ~R$ 350 | — |
| 2 | Encoder MT6701 com ímã | AliExpress | ~R$ 22 | no Brasil R$ 72 |
| 3 | Fonte 24 V 20 A (480 W, chave 110/220) | Mercado Livre, MAXWISH, frete grátis | R$ 71,43 | ~R$ 267 |
| 4 | Mancal SK16, kit com 2 | Mercado Livre, TPCID, frete grátis | R$ 33,52 | ~R$ 34 |
| 5 | Botão de emergência 22 mm 1NF | Mercado Livre, ELITEK, frete grátis | R$ 19,89 | ~R$ 24 |
| 6 | Conector XT60, par | AliExpress | ~R$ 14 | — |
| 7 | Haste de inox Ø 5 × 200 mm | AliExpress | ~R$ 19 | no Brasil R$ 32 |
| 8 | Cabo de silicone 14 AWG, 1 m vermelho + preto | AliExpress | ~R$ 28 | no Brasil R$ 46,90 |
| 9 | Cabo blindado 4 vias, 2 m | Mercado Livre, HS Automação | R$ 17,80 + frete | só com frete de R$ 33,66 |
| 10 | Ferro de solda 60 W com estanho (127 V) | Mercado Livre, Bomvink, frete grátis | R$ 24,80 | ~R$ 43 |
| 11 | Raspberry Pi Pico | AliExpress | ~R$ 20 | no Brasil R$ 26,99 |
| 12 | Cabo USB espiral 1,5 m, sem conector aviador | Mercado Livre, frete grátis | R$ 35,92 | ~R$ 40 (3 m, com aviador) |

A Pico e o cabo espiral (itens 11 e 12) já estavam no orçamento do volante AMR.

## Ressalvas

- **Fonte de R$ 71,43:** é marca genérica e o preço é baixo demais para 480 W de verdade. Para começar com força média
  serve (o FFBeast pede 240–250 W), mas não contar com os 20 A. Outras de 20 A no Brasil: R$ 106 a R$ 218.
- **Controladora:** a Amazon tem a mesma ODESC por R$ 308,49 já com imposto, mas o frete aparece como R$ 8,90 numa tela e
  R$ 62,46 em outra. Com o frete menor ganha do AliExpress por R$ 32; com o maior perde. Não há opção nacional barata.
- **Resistor de frenagem:** a foto do kit no AliExpress mostra um de 50 W 2 Ω; nenhum anúncio diz por escrito que vem.
- **MT6701:** os pinos A e B dividem com SDA e SCL; o modo depende de um jumper "IIC". Conferir ao chegar.
- **Encoder: fica o MT6701** (conferido na doc do FFBeast em 07/12/2026,
  [hardware_encoder](https://ffbeast.github.io/docs/en/hardware_encoder.html)):
  - O FFBeast **só lê encoder incremental A/B**. Não lê SPI nem I2C, e o pino Z não é usado.
  - Pede **1000 CPR ou mais** com o encoder direto no eixo. O MT6701 dá 4096 CPR, então atende.
  - **Upgrade documentado:** MT6825, com 16384 CPR (4× mais). Só vale se a placa vier com A/B nos pinos.
  - **MT6835:** não aparece na doc. Funcionaria só pela saída A/B, que precisa estar configurada no chip (o padrão
    vem por SPI). Só comprar se a loja garantir que a placa sai configurada em A/B para o FFBeast
    (a A Chave Virou vende suporte para ele, o kit `PRD0123`).
  - **Não servem:** TLE5012B (zona morta, a doc não recomenda) e os sensores Hall do próprio motor.
- **ODESC da Sequre e encoder:** a [doc do FFBeast](https://ffbeast.github.io/docs/en/hardware_controller.html) avisa
  que a versão da Sequre mudou o esquema e atrapalha a leitura do encoder; a correção é tirar alguns capacitores
  marcados numa foto da doc. A nossa ODESC V4.2 é da Sequre: **conferir na doc, ao chegar, se o aviso vale para a V4.2**.
- **Botão ELITEK:** falta confirmar qual variação é a 1NF.
- **Cabo espiral do Brasil** não tem o conector aviador. Para o Lotse não faz diferença; o AMR usa GX12 à parte.
- **Fretes não vistos:** cabo blindado. Fretes da Amazon foram calculados para São Paulo.
- **Motor:** preço e variação a confirmar com a loja. Perguntar também o espaço atrás da tampa para os parafusos do volante.
- Lojas que não abriram na pesquisa: Shopee (pede login) e achavevirou.com.br (o navegador embutido recusou).

## Fora do orçamento

- Parafusos, porcas, arruelas, 2 manípulos estrela com fuso M8 + 2 porcas-garra M8 (compra local).
- Madeira de 2 cm, ~0,11 m² (sobra).
- Licença paga do FFBeast (opcional).

## Comparação

| Opção | Preço |
| --- | ---: |
| Esta base (10–15 Nm de pico) | ≈ R$ 960 |
| PXN VD4 bundle (4 Nm) | R$ 3.246,99 (24/11/2026) |
| PXN VD10 só a base (10 Nm) | R$ 3.782,49 (24/11/2026) |
