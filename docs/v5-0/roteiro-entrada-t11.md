# Roteiro de entrada dos dados do T11

Este roteiro diz em que ordem, onde e com que Origem e Fonte os dados do T11 entram na planilha viva. Não traz nenhum
valor do carro: o T11 ainda não tem dados, e valor sem fonte fica "? A confirmar".

## Regras que valem para todo grupo

- A planilha só se escreve nas células de entrada: coluna B (valor), E (Origem) e F (Fonte). O resto é fórmula.
- Origem a escolher na lista da célula E:
  - **● Dado do T11**: medido no T11 ou tirado de documento do projeto T11 (CAD, ficha, medição). É o destino de todo dado.
  - **◐ Dado de outro carro (TX, T09)**: valor de carro anterior. É o que está hoje; sai da célula quando o dado do T11 chega.
  - **◐ Provisório (.tir TTC)**: coeficiente do arquivo de pneu de ensaio TTC, enquanto não há dado do pneu usado.
  - **○ Estimativa**: valor calculado ou tirado da literatura, com a hipótese escrita na Fonte.
  - **○ Arbitrário / demonstrativo**: marcador de posição para a planilha funcionar. Nunca fica quando há dado.
  - **? A confirmar**: há valor, mas a origem dele não está registrada.
- Fonte (coluna F): documento e versão ou data, com o local dentro dele (por exemplo, "CAD do T11, revisão tal, tabela de
  hardpoints"). Para medição: quem mediu, quando e com que instrumento. Sem fonte, a Origem continua "? A confirmar".
- Ao trocar um dado, confira a unidade da coluna C antes de digitar (muitas entradas estão em m, mas há in, mm, deg/mm).
- Depois de cada grupo, rode o contador (`uv run python -X utf8 python/contagem_origens.py <planilha>`) para ver
  quantas entradas já estão em "● Dado do T11".

## 1. Massa e geometria

| Aba | O que entra | Unidade | Onde obter | Origem / Fonte |
|---|---|---|---|---|
| 05_VEHICLE | Wheelbase (L), Front Track (t_F), Rear Track (t_R), altura do CG (total), Ground Plane Z | m | CAD do T11 (entre-eixos, bitolas e CG calculado no CAD); Ground Plane Z é o deslocamento entre a origem do CAD e o solo | Dado do T11; Fonte: arquivo e revisão do CAD |
| 05_VEHICLE | Massa medida sem piloto, massa do piloto, fração de peso no eixo dianteiro (f), massas não suspensas dianteira e traseira | kg (f sem unidade) | Pesagem do carro (balanças por roda); massa não suspensa pela soma do CAD ou pesagem do conjunto | Dado do T11 se medido ou do CAD; Estimativa se for hipótese (escrever na Fonte) |
| 05_VEHICLE | Razão h_ns / raio do pneu dianteiro e traseiro | sem unidade | Altura do CG não suspenso no CAD dividida pelo raio do pneu | Estimativa até haver o CAD do conjunto não suspenso |
| 06_SUSPENSION | Roll Center dianteiro e traseiro (RH estático) | m | CAD ou cálculo da geometria no estático | Dado do T11; Fonte: CAD e revisão |
| 07_KINEMATICS | Alturas e posições dos centros instantâneos (IC lateral e frontal), camber gain, toe gain, roll steer, curso útil disponível | m, deg/mm, °/°, mm | Análise cinemática do CAD (Python `kinematics_model`) ou do software de geometria da equipe | Dado do T11 se vier do CAD do T11; Estimativa se for hipótese |
| 07_KINEMATICS | Direção: ângulo externo de esterço, ângulo interno, braço de direção, curso da cremalheira, Steering Ratio (06 B44) | °, m, m/volta | Geometria da direção no CAD e ficha da cremalheira | Dado do T11 com a ficha ou o CAD na Fonte |
| 24_CURVA | Diâmetros do círculo interno e externo (skidpad) | m | Regulamento da prova (já em "Dado do T11" na V4.4); só muda se o regulamento mudar | Dado do T11; Fonte: regulamento e versão |
| 11_DESIGN | Frequência-alvo dianteira e traseira, lambda_f alvo | Hz, sem unidade | Metas do projeto (decisão da equipe, não medida) | Estimativa, com a meta escrita na Fonte |

## 2. Pneu

| Aba | O que entra | Unidade | Onde obter | Origem / Fonte |
|---|---|---|---|---|
| 05_VEHICLE | Diâmetro do pneu dianteiro e traseiro | in | Ficha do pneu (dimensão nominal) ou medição do pneu montado | Dado do T11; Fonte: ficha ou medição |
| 06_SUSPENSION | Rigidez vertical do pneu dianteiro e traseiro (K_T) | N/m | Ficha do pneu ou ensaio; na falta, o valor do arquivo de ensaio | Provisório (.tir TTC) enquanto vier do ensaio; Dado do T11 se for da ficha do pneu usado |
| 24_CURVA | Meia largura do pneu | m | Ficha do pneu (largura) dividida por 2, ou medição | Dado do T11 com a ficha; Provisório (.tir TTC) enquanto vier do .tir |
| 10_TIRE | Coeficientes do arquivo `.tir` (bloco com a Origem na linha 84), eixos, lado da roda, caso de verificação | vários, conforme o arquivo | Arquivo `.tir` do pneu usado (ajuste do TTC ou do fabricante). Não editar à mão: trocar o arquivo e a Fonte | Provisório (.tir TTC) até haver o `.tir` do pneu usado no T11 |

## 3. Mola e barra

| Aba | O que entra | Unidade | Onde obter | Origem / Fonte |
|---|---|---|---|---|
| 06_SUSPENSION | Spring Rate dianteiro e traseiro | N/m | Ficha da mola (confira na Fonte se a taxa é da mola ou da roda; a planilha usa a Motion Ratio ao lado) | Dado do T11; Fonte: ficha ou ensaio de compressão |
| 06_SUSPENSION | Motion Ratio dianteiro e traseiro (roda/mola) | sem unidade | CAD, medindo o curso da roda e o da mola | Dado do T11; Fonte: CAD e revisão |
| 06_SUSPENSION | K_ARB dianteiro e traseiro | N*m/rad | Ficha da barra ou ensaio de torção | Dado do T11; Fonte: ficha ou ensaio |
| 06_SUSPENSION | Front Brake Force Fraction (FB_f), Rear Traction Force Fraction (TF_r) | sem unidade | Projeto do freio e da tração (distribuição) | Estimativa até haver o projeto fechado |

## 4. Aero

| Aba | O que entra | Unidade | Onde obter | Origem / Fonte |
|---|---|---|---|---|
| 08_VEHICLE_STATE | Downforce total, Aero Balance (fração dianteira) | N, sem unidade | Simulação (CFD) ou ensaio do pacote aero; na falta, estimativa | Estimativa com a premissa na Fonte; Dado do T11 só com CFD ou ensaio do T11 |
| 16_EQUILIBRIO | CzA, densidade do ar (ρ) | m², kg/m³ | CFD ou ensaio (CzA); condição do dia da prova (ρ) | Dado do T11 para CzA; Estimativa para ρ |

**CdA e Crr** (arrasto aerodinâmico e resistência ao rolamento): na V4.4 já existem como entradas da 16_EQUILIBRIO
(CdA, linha 13, em m²; Crr, linha 14, sem unidade), em "? A confirmar", e só valem com a hipótese h9 ligada. As entradas
próprias para CdA e Crr chegam na V5.0 e os valores continuam a confirmar: CdA vem do CFD ou do ensaio do aero, Crr do
ensaio de rolamento do pneu. Até lá, deixe "? A confirmar".
