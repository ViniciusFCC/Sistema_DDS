"""Tolerância do resíduo da malha fechada, medida por refinamento (incremento 9, Task 10; spec C6; método do EDR-056).

Mede a resolução numérica do modelo direto das alavancas da 03_TARGETS no caso demonstrativo da V4.4 (o caso do pneu-1,
`data/casos/caso_pneu1_demonstrativo.json`, capturado da V4.4):
- λ_f (TARGET-003): fórmula fechada (SUS-208), sem grade; a "resolução" é a do ponto flutuante;
- K (TARGET-006, °/g): `equilibrio_linear.parcelas_k` com os passos das diferenças centrais (_H_ALFA_RIGIDEZ e
  _H_AY_DESLOCAMENTO) divididos por 2 e por 4;
- a_y de saturação (o que decide o veredito do TARGET-007): `equilibrio.analise_par` com o passo 0,05 g e n_alfa 25,
  ÷ 2 (0,025 g, 49) e ÷ 4 (0,0125 g, 97), a regra do EDR-056 (metade do passo, o dobro de pontos de α menos um). O caso
  da V4.4 não satura até 2 g, então esta medida usa o caso sintético da escada (500 kg, Ackermann 100 %, CdA 1,0, Crr
  0,015, R da linha central), rotulado.

A tolerância de cada grandeza é a maior variação |x(÷2) − x| e |x(÷4) − x|, com o piso de 1e-9 na unidade da grandeza.
Uso: `uv run tools/tolerancia_residuo.py`. Imprime em Markdown.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "python"))
sys.path.insert(0, str(RAIZ / "tools"))

import caso_pneu1 as cp  # noqa: E402
import equilibrio as eq  # noqa: E402
import equilibrio_linear as el  # noqa: E402
from suspension_model import G, roll_stiffness_distribution  # noqa: E402

PISO = 1e-9
AY_K_G = (0.0, 0.2, 0.4)


def n(x, casas=12) -> str:
    return "—" if x is None else f"{x:.{casas}g}".replace(".", ",")


def k_gpg(caso, ay, formas, div: float) -> float:
    h_a, h_y = el._H_ALFA_RIGIDEZ, el._H_AY_DESLOCAMENTO
    try:
        el._H_ALFA_RIGIDEZ, el._H_AY_DESLOCAMENTO = h_a / div, h_y / div
        return math.degrees(el.parcelas_k(caso, ay, formas=formas).k_total * G)
    finally:
        el._H_ALFA_RIGIDEZ, el._H_AY_DESLOCAMENTO = h_a, h_y


def main() -> int:
    cm = cp.caso_de_dados(cp.ler_caso(cp.CAMINHO_DEMONSTRATIVO), cp.familia_ttc())
    caso, formas = cm.caso, cm.formas
    L = ["# Medida (saída de tools/tolerancia_residuo.py)", "",
         f"Caso: o do pneu-1 (V4.4), formas {formas}. Valores demonstrativos, não do carro.", ""]
    # λ_f
    lam = roll_stiffness_distribution(caso.cfg.roll_stiffness_front, caso.cfg.roll_stiffness_rear)["lambda_f"]
    L += [f"λ_f = {lam!r} (fórmula fechada; sem grade: variação 0, tolerância = piso {PISO:g})", ""]
    # K
    L += ["| a_y (g) | K passo pedido (°/g) | K ÷2 | K ÷4 | máx. variação (°/g) |", "|---|---|---|---|---|"]
    var_k = 0.0
    for ay_g in AY_K_G:
        ks = [k_gpg(caso, ay_g * G, formas, d) for d in (1.0, 2.0, 4.0)]
        v = max(abs(ks[1] - ks[0]), abs(ks[2] - ks[0]))
        var_k = max(var_k, v)
        L.append(f"| {ay_g:.1f} | {n(ks[0])} | {n(ks[1])} | {n(ks[2])} | {n(v, 3)} |")
    L += ["", f"Tolerância do K: {n(max(var_k, PISO), 3)} °/g", ""]
    # a_y de saturação (caso sintético da escada)
    import estudo_k_tracao as ek
    c500 = next(c for nome, c in ek.casos() if "500 kg" in nome and "linha central" in nome)
    L += ["a_y de saturação no caso sintético da escada (500 kg, Ackermann 100 %, CdA 1,0, Crr 0,015, R da linha central; "
          "sintético, não é dado do carro):", "",
          "| grade | passo (g) | n_alfa | a_y_sat F (g) | a_y_sat R (g) | veredito |", "|---|---|---|---|---|---|"]
    res = []
    for nome, passo, na in (("pedida", 0.05, 25), ("÷2", 0.025, 49), ("÷4", 0.0125, 97)):
        r = eq.analise_par(c500, passo_g=passo, n_alfa=na, formas=eq.FORMAS_V43)
        sf = r.ay_sat_f / G if r.ay_sat_f is not None else None
        sr = r.ay_sat_r / G if r.ay_sat_r is not None else None
        res.append((sf, sr))
        L.append(f"| {nome} | {passo} | {na} | {n(sf)} | {n(sr)} | {r.veredito} |")
    var_ay = 0.0
    for i in (0, 1):
        for j in (1, 2):
            if res[0][i] is not None and res[j][i] is not None:
                var_ay = max(var_ay, abs(res[j][i] - res[0][i]))
    L += ["", f"Tolerância do a_y de saturação: {n(max(var_ay, PISO), 3)} g", ""]
    sys.stdout.write("\n".join(L) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
