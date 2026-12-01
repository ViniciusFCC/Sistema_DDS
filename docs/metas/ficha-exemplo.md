# Ficha-exemplo: os quatro estados da coerência (V5.0)

**DEMONSTRATIVA.** Esta página só mostra como a coerência da V5.0 lê uma ficha. O target de 0,55, a barra "B2" e os
resultados abaixo são inventados para o exemplo. Não são meta, setup nem resultado do T11. A meta real do TARGET-003
continua **TBD** ([TARGET-003.md](TARGET-003.md)).

Base: TARGET-003, distribuição de rigidez de rolagem λ_f, alavanca "distribuição de rolagem λ_f (barras)". As regras
estão em `python/metas.py` (`estado_coerencia`, regras da V5.0) e na spec do incremento 9 (§4.3, C4 a C6). A tolerância
do resíduo do λ_f é a medida no Task 10: 1e-9 ([tolerancia-residuo.md](../inc9/tolerancia-residuo.md)).

## A ficha de partida

| Campo | Valor (DEMONSTRATIVO) |
|---|---|
| Target | 0,55 |
| Papel | META |
| Ciclo de vida | APPROVED |
| Congelamento | F2 |
| Valor real do setup | barra dianteira B2 |
| Resultado com o setup | 0,55 (o modelo direto com a barra B2) |
| Resíduo | 0,55 − 0,55 = 0 |
| Custo do comportamento | vazio |
| Compromisso e EDR | vazios |

Estado: **COERENTE** (regras avaliadas: vocabulário, sobredeterminação, malha fechada e custo).

## Mudando um campo de cada vez

Cada linha parte da ficha acima e muda só o campo indicado.

| Passo | O que muda | Estado | Por quê |
|---|---|---|---|
| 1 | Target = TBD | NÃO AVALIÁVEL: meta sem valor ou papel (TBD) | sem target não há o que comparar. Esta regra vem antes da do setup: uma ficha TBD e sem setup mostra este motivo, e o painel a conta uma vez só. |
| 2 | Valor real do setup vazio | NÃO AVALIÁVEL: sem valor real do setup | o target existe, mas ninguém disse qual peça vai no carro, então a malha não fecha. |
| 3 | Resultado com o setup = 0,5426 | CONFLITO: resíduo da malha fechada | o resíduo é −0,0074, muito acima da tolerância numérica de 1e-9: a barra escolhida não dá o λ_f pedido. |
| 4 | Custo 0,3 m/s² com EDR-073 | COMPROMISSO DECLARADO | a malha fecha, mas o acerto tem um custo no comportamento, e um EDR o justifica. Sem o EDR, o estado seria CONFLITO: custo sem justificativa. |

O TC-COE-003 (`tests/test_coerencia.py`) confere os cinco estados desta página com `estado_coerencia`.

## Efeito no objetivo (informativo)

Nas fichas de equilíbrio, a V5.0 mostra também quanto o acerto atual muda o tempo do skidpad em relação ao acerto
neutro: t = 2π·√(R/a_y) (`metas.efeito_objetivo_s`). Com R = 9,125 m (provisório, 24_CURVA), 1,50 g no acerto atual e
1,45 g no neutro, Δt = −0,085 s (−1,68 %). O número é DEMONSTRATIVO, porque o R é provisório. Ele não muda o estado da
ficha. Sem um R utilizável, o Δt fica vazio, nunca um número calculado com R = 0.
