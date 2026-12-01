# Tolerância do resíduo da malha fechada (incremento 9, Task 10)

A spec (§4.3 e C6) fixa o método: a tolerância do resíduo é a **resolução numérica do modelo direto**, medida por
refinamento da grade, como no EDR-056. Não é uma escolha de engenharia. A medida é de 2026-11-30, feita por
`tools/tolerancia_residuo.py`. A saída completa está em [tolerancia-residuo-dados.md](tolerancia-residuo-dados.md).

**Caso:** o demonstrativo da V4.4, isto é, o caso do pneu-1 (`data/casos/caso_pneu1_demonstrativo.json`, com o .tir de
12 psi e as formas v43). Os valores são demonstrativos, não do carro. A tolerância é a maior variação entre o resultado
na grade pedida e nas grades refinadas (passo ÷ 2 e ÷ 4), com piso de 1e-9 na unidade da grandeza.

## Resultado

| Grandeza (target) | Modelo direto | Grade e refinamento | Variação medida | Tolerância |
|---|---|---|---|---|
| λ_f (TARGET-003) | λ_f = K_φF/(K_φF + K_φR) (SUS-208), fórmula fechada | sem grade | 0 | 1e-9 (piso) |
| K em °/g (TARGET-006) | `parcelas_k` (diferenças centrais em α e em a_y) | passos `_H_ALFA_RIGIDEZ` e `_H_AY_DESLOCAMENTO` ÷ 2 e ÷ 4, em a_y = 0; 0,2; 0,4 g | até 3,45e-11 °/g | 1e-9 °/g (piso) |
| a_y de saturação (decide o veredito do TARGET-007) | `analise_par` | passo 0,05 g e n_alfa 25; ÷ 2 (0,025 g, 49); ÷ 4 (0,0125 g, 97) | 0,00267 g (eixo traseiro) | informativa, ver abaixo |

`metas.TOL_RESIDUO = {"TARGET-003": 1e-9, "TARGET-006": 1e-9}`. O TC-COE-001 confere que um resíduo dentro dessa tolerância
dá COERENTE e um 10 vezes maior dá CONFLITO.

**Por que o K fica no piso.** A variação do K com o passo não diminui de forma sistemática (passo ÷ 2: −0,136367295433;
÷ 4: −0,136367295471; pedido: −0,136367295468 °/g). Isso é o arredondamento do ponto flutuante, não o erro de
truncamento. As diferenças centrais com esses passos já estão abaixo do ruído, e 1e-9 °/g fica acima dele com folga.

**O a_y de saturação** não é o valor de nenhuma ficha. O TARGET-007 é o veredito, que é texto e compara exato. A
resolução do a_y de saturação já entra no próprio veredito (faixa do NEUTRO, EDR-056 item 2 e EDR-065 item 2). O caso da
V4.4 não satura até 2 g, então esta medida usa o caso sintético da escada (500 kg, Ackermann 100 %, CdA 1,0 m², Crr
0,015, R = 9,125 m), rotulado e só como ordem de grandeza.

## O que isso quer dizer para a equipe

Com uma tolerância numérica, o resíduo só cabe nela quando o valor real do setup reproduz o target até o ruído do
cálculo. Uma barra de catálogo que dá λ_f = 0,5426 para um target de 0,55 tem resíduo de −0,0074 e fica em **CONFLITO:
resíduo da malha fechada**. É isso que a spec pede (C6: tolerância medida, não escolhida), mas tem um efeito prático: com
hardware de catálogo, quase toda ficha vai mostrar CONFLITO até o target ser ajustado ao hardware. Isso vale também para
um target que já tem uma faixa aceita pela equipe. A pergunta sobre uma tolerância de projeto por ficha, com EDR, vai ao
passo do usuário (Task 15). Este estudo não a decide.
