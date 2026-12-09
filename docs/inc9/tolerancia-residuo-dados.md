# Medida (saída de tools/tolerancia_residuo.py)

Caso: o do pneu-1 (V4.4), formas Formas(ackermann='v43', fx='v43'). Valores demonstrativos, não do carro.

λ_f = 0.5426239008800149 (fórmula fechada; sem grade: variação 0, tolerância = piso 1e-09)

| a_y (g) | K passo pedido (°/g) | K ÷2 | K ÷4 | máx. variação (°/g) |
|---|---|---|---|---|
| 0.0 | -0,136367295468 | -0,136367295433 | -0,136367295471 | 3,45e-11 |
| 0.2 | -0,138269186307 | -0,138269186284 | -0,138269186319 | 2,36e-11 |
| 0.4 | -0,124524138931 | -0,124524138902 | -0,124524138938 | 2,91e-11 |

Tolerância do K: 1e-09 °/g

a_y de saturação no caso sintético da escada (500 kg, Ackermann 100 %, CdA 1,0, Crr 0,015, R da linha central; sintético, não é dado do carro):

| grade | passo (g) | n_alfa | a_y_sat F (g) | a_y_sat R (g) | veredito |
|---|---|---|---|---|---|
| pedida | 0.05 | 25 | 1,71512807991 | 1,65763394062 | LOOSE |
| ÷2 | 0.025 | 49 | 1,71513963722 | 1,65975946217 | LOOSE |
| ÷4 | 0.0125 | 97 | 1,71518803957 | 1,66030840306 | LOOSE |

Tolerância do a_y de saturação: 0,00267 g

