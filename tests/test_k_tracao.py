"""
Testes da parcela de tração no K (incremento 9, Task 8; estudo docs/inc9/estudo-k-tracao.md; EDR-072 proposto).
TC-KTR-001: sinais das parcelas. TC-KTR-002: vazio = K da V4.4. TC-KTR-003: ponto de avaliação (secante) e Fx da v43.
Roda como script: uv run python -X utf8 tests/test_k_tracao.py
O veículo, CdA = 0,9 m², Crr = 0,015, ρ = 1,2 kg/m³ e R = 9,125 m são SINTÉTICOS DE TESTE: não são dado do carro.
"""

import dataclasses
import math
import os

import equilibrio as eq
import equilibrio_linear as el
import tire_model as tm
from suspension_model import G, VehicleConfig

HERE = os.path.dirname(os.path.abspath(__file__))
TIR = os.path.join(HERE, "..", "data", "Hoosier_R25B_13x7_TTC_provisional.tir")
results = []


def check(name, condition, detail=""):
    status = "PASS" if condition else "FAIL"
    results.append((name, status, detail))
    print(f"[{status}] {name}  {detail}")


ds = tm.load_dataset(TIR, source_axis_system="ISO_TYDEX")
V43 = eq.FORMAS_V43

# Veículo de teste (cópia de tests/test_equilibrio_linear.py::veiculo_base; números plausíveis, NÃO é setup real).
cfg = VehicleConfig(
    mass_total=250.0, cg_height=0.300, wheelbase=1.550, track_front=1.200, track_rear=1.150,
    cg_to_front=0.837, cg_to_rear=0.713, unsprung_mass_front=15.0, unsprung_mass_rear=18.0,
    unsprung_cg_height_front=0.230, unsprung_cg_height_rear=0.230, roll_center_front=0.030,
    roll_center_rear=0.050, roll_stiffness_front=20826.4, roll_stiffness_rear=26450.0,
)
SEM = eq.CasoEquilibrio(cfg=cfg, ds=ds, raio_m=9.125)                       # sintético de teste: sem CdA e Crr
COM = dataclasses.replace(SEM, rho_kg_m3=1.2, cda_m2=0.9, crr=0.015)        # sintético de teste (RWD)
A_BAIXO, A_ALTO = 0.1 * G, 1.2 * G


def _txt(p):
    return (f"fx_r={p.fx_r_N} fx_f={p.fx_f_N} k_dir={p.k_direto} k_rig={p.k_rigidez} k_tr={p.k_tracao} "
            f"forma={p.forma!r} motivo={p.motivo!r}")


# ---------------- TC-KTR-001 : sinais ----------------
p_d = el.parcela_tracao(COM, A_ALTO, forma="direta")
p_r = el.parcela_tracao(COM, A_ALTO, forma="direta+rigidez")
ok_001 = (p_d.k_direto is not None and p_d.k_direto > 0.0 and p_d.k_rigidez is None
          and p_d.k_tracao == p_d.k_direto and p_d.motivo is None
          and p_r.k_rigidez is not None and p_r.k_rigidez < 0.0 and p_r.k_direto == p_d.k_direto
          and p_r.k_tracao is not None and math.isclose(p_r.k_tracao, p_r.k_direto + p_r.k_rigidez, rel_tol=0,
                                                         abs_tol=1e-15)
          and p_d.fx_f_N == -0.015 * el._pesos_eixo(COM)[0])

# Valor da parcela direta recalculado à parte: (W_r·Fx_r/C_r² − W_f·Fx_f/C_f²)/G (pega C no lugar de C², falta do /G ou
# W trocados, que o sinal sozinho não pega; revisão do PR #47).
W_f, W_r = el._pesos_eixo(COM)
a0, _ = el._alfa_operacao(COM, formas=V43)
fz_a, gam_a = eq.cargas(COM, A_ALTO), eq.camber(COM, A_ALTO)
c_f = el._rigidez_eixo(COM, "F", fz_a, gam_a, a0[0], formas=V43)[0]
c_r = el._rigidez_eixo(COM, "R", fz_a, gam_a, a0[1], formas=V43)[0]
k_dir_ref = (W_r * p_d.fx_r_N / c_r ** 2 - W_f * p_d.fx_f_N / c_f ** 2) / G
ok_valor = math.isclose(p_d.k_direto, k_dir_ref, rel_tol=1e-12)

# Continuidade: com o Fx exigido forçado a 0, a parcela de rigidez é exatamente 0 (a base é a rigidez com Fx = 0, não a
# de κ = 0; os offsets do PAC2002 dão Fx ≠ 0 em κ = 0; revisão do PR #47).
_fx_original = eq.fx_exigido_traseira
try:
    eq.fx_exigido_traseira = lambda *a, **k: 0.0
    p_zero = [el.parcela_tracao(COM, a, forma="direta+rigidez") for a in (0.0, A_BAIXO, A_ALTO)]
finally:
    eq.fx_exigido_traseira = _fx_original
ok_cont = all(p.k_rigidez == 0.0 and p.fx_r_N == 0.0 for p in p_zero)

# K com parcela faltando: Fx acima do atrito (CdA absurdo, só para forçar o caso) dá K None com motivo, nunca um K
# parcial (spec §6).
ABSURDO = dataclasses.replace(COM, cda_m2=40.0)
k_abs, _, p_abs = el.k_com_tracao(ABSURDO, A_ALTO, forma="direta+rigidez")
ok_none = k_abs is None and p_abs.k_tracao is None and bool(p_abs.motivo)
ok_001 = ok_001 and ok_valor and ok_cont and ok_none
check("TC-KTR-001: RWD sintético (CdA 0,9, Crr 0,015) em 1,2 g: k_direto > 0 (eq. 6-67, termo 3) e igual à conta "
      "refeita à parte, k_rigidez < 0 na forma com rigidez, k_tracao = soma; Fx_f = −Crr·W_f; Fx = 0 dá k_rigidez = 0 "
      "(0; 0,1; 1,2 g); Fx acima do atrito dá K None com motivo", ok_001,
      f"direta: {_txt(p_d)} | rigidez: {_txt(p_r)} | k_dir_ref={k_dir_ref} | Fx=0: "
      f"{[p.k_rigidez for p in p_zero]} | absurdo: k={k_abs} motivo={p_abs.motivo!r}")

# ---------------- TC-KTR-002 : vazio = K da V4.4 ----------------
ok_002, det_002 = True, []
for forma in ("direta", "direta+rigidez"):
    for a in (0.0, A_BAIXO, A_ALTO):
        k, pk, pt = el.k_com_tracao(SEM, a, forma=forma)
        ref = el.parcelas_k(SEM, a, formas=V43).k_total
        ok = (ref is not None and k == ref and pk.k_total == ref and pt.k_tracao == 0.0
              and pt.motivo == "sem CdA e Crr: parcela de tração não avaliada" and pt.motivo == el.MOTIVO_SEM_TRACAO)
        ok_002 = ok_002 and ok
        det_002.append(f"{forma}@{a / G:.1f}g: k={k} ref={ref} ok={ok}")
try:
    el.parcela_tracao(SEM, A_BAIXO, forma="outra")
    forma_ruim = False
except ValueError:
    forma_ruim = True
check("TC-KTR-002: sem CdA e Crr, k_com_tracao(...)[0] == parcelas_k(..., formas=FORMAS_V43).k_total exatamente, "
      "k_tracao = 0.0 e o motivo do texto; forma inválida dá ValueError", ok_002 and forma_ruim,
      "; ".join(det_002) + f"; forma inválida→ValueError={forma_ruim}")

# ---------------- TC-KTR-003 : ponto de avaliação ----------------
pb = el.parcela_tracao(COM, A_BAIXO, forma="direta+rigidez")
pa = el.parcela_tracao(COM, A_ALTO, forma="direta+rigidez")
fx_b = eq.fx_exigido_traseira(COM, A_BAIXO, formas=V43)
fx_a = eq.fx_exigido_traseira(COM, A_ALTO, formas=V43)
k_a, pk_a, pt_a = el.k_com_tracao(COM, A_ALTO, forma="direta+rigidez")
ok_003 = (pb.fx_r_N == fx_b and pa.fx_r_N == fx_a and fx_a > fx_b and pb.k_tracao != pa.k_tracao
          and pb.ay_ms2 == A_BAIXO and pa.ay_ms2 == A_ALTO
          and k_a is not None and math.isclose(k_a, pk_a.k_total + pt_a.k_tracao, rel_tol=0, abs_tol=1e-15)
          and pt_a.k_tracao == pa.k_tracao)
check("TC-KTR-003: parcela secante no a_y pedido: 0,1 g ≠ 1,2 g, Fx traseiro = fx_exigido_traseira(..., FORMAS_V43) "
      "exatamente, k_com_tracao = parcelas_k + k_tracao", ok_003,
      f"0,1 g: {_txt(pb)} | 1,2 g: {_txt(pa)} | fx_v43: {fx_b} / {fx_a}; K total 1,2 g = {k_a}")

# ---------------- Resumo ----------------
print("\n--- Resumo ---")
n_pass = sum(1 for _, s, _ in results if s == "PASS")
n_fail = sum(1 for _, s, _ in results if s == "FAIL")
print(f"{n_pass} PASS, {n_fail} FAIL, de {len(results)} testes")
if n_fail > 0:
    raise SystemExit(1)
