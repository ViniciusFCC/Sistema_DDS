"""Estudo da parcela de tração no gradiente de subesterço K (incremento 9, Task 7; spec §4.2 e C2).

Caso sintético, não é dado do carro. Parte do caso do pneu-1 (`data/casos/caso_pneu1_demonstrativo.json`, EDR-075), que é
o caso da V4.4 com o .tir de 12 psi do TTC Round 6, e liga a tração na traseira (hipótese 9) com os mesmos valores
sintéticos do caso da escada (`tools/relatorio_escada.py`, CASO_SINTETICO): ρ = 1,2 kg/m³, CdA = 1,0 m², Crr = 0,015.
Há dois casos: o do pneu-1 com a tração ligada (massa 316,5 kg, nenhum eixo satura até 2 g) e o mesmo caso com a massa
de 500 kg e o Ackermann exato da escada, que satura. Cada um roda nos dois R provisórios do skidpad (`python/skidpad.py`:
linha central e rente aos cones).

Para cada a_y o estudo mostra:
- os termos do Fx traseiro exigido na forma v43 (`equilibrio.fx_exigido_traseira`, réplica contínua): arrasto
  aerodinâmico, resistência ao rolamento e arrasto induzido, e o Fx dianteiro −Crr·W_f (C2);
- a parcela direta do Gillespie (eq. 6-67, termo 3): ΔK_direto = (W_r·F_xr/C_r² − W_f·F_xf/C_f²)/G, em rad/(m/s²);
- a parcela de rigidez: a perda de C_α do eixo traseiro com o κ que dá o Fx de cada roda (peso combinado G_yκ do PAC2002,
  `tire_model.combined_forces`), ΔK_rigidez = −W_r·(1/C_r' − 1/C_r)/G; a dianteira (κ < 0 do rolamento) sai à parte, só
  como informação;
- a referência do Python completo: o MMM acoplado (`mmm.trim`, Newton 2-D com rotação por β, Fx por balanço e o pneu
  combinado do PAC2002, ou a elipse), com e sem a tração, e ΔK_secante = Δδ/a_y.

Uso: `uv run tools/estudo_k_tracao.py [--saida docs/inc9/estudo-k-tracao-dados.md]`. Sem `--saida`, imprime.
Exige os .tir do TTC Round 6 (`caso_pneu1.achar_ttc`).
"""
from __future__ import annotations

import argparse
import math
import sys
from dataclasses import replace
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "python"))

import caso_pneu1 as cp  # noqa: E402
import equilibrio as eq  # noqa: E402
import equilibrio_linear as el  # noqa: E402
import mmm  # noqa: E402
import skidpad as sk  # noqa: E402
from suspension_model import G  # noqa: E402
from tire_model import wheel_forces  # noqa: E402

V43 = eq.FORMAS_V43
ROTULO = "caso sintético, não é dado do carro"
# (campo, valor, unidade, por quê). Os três primeiros são os da escada (tools/relatorio_escada.py, CASO_SINTETICO).
TRACAO_SINTETICA = (
    ("rho_kg_m3", 1.2, "kg/m³", "densidade do ar, ordem de grandeza (o mesmo da escada)"),
    ("cda_m2", 1.0, "m²", "ordem de grandeza de um monoposto de Fórmula SAE (o mesmo da escada); a confirmar"),
    ("crr", 0.015, "-", "ordem de grandeza de pneu de competição em asfalto (o mesmo da escada); a confirmar"),
)
SATURA_SINTETICO = (
    ("mass_total", 500.0, "kg", "faz um eixo saturar antes de 2 g (o mesmo da escada)"),
    ("ackermann_pct", 100.0, "%", "Ackermann exato (o mesmo da escada)"),
)
AY_G = (0.05, 0.5, 1.0, 1.5)


def n(x, casas: int = 3) -> str:
    if x is None:
        return "—"
    return f"{x:.{casas}f}".replace(".", ",").replace("-", "−")


def gpg(k_rad_ms2) -> str:
    """K em °/g (rad/(m/s²) × G × 180/π), 4 casas."""
    return "—" if k_rad_ms2 is None else n(math.degrees(k_rad_ms2 * G), 4)


def casos() -> list[tuple[str, eq.CasoEquilibrio]]:
    """(nome, caso) para os dois casos × dois R. Os valores sintéticos entram só aqui."""
    cm = cp.caso_de_dados(cp.ler_caso(cp.CAMINHO_DEMONSTRATIVO), cp.familia_ttc())
    base = cm.caso
    cfg = base.cfg
    meia = sk.meia_largura_do_tir(base.ds)
    saida = []
    for metodo in ("linha_central", "rente_aos_cones"):
        R, motivo = sk.raio(metodo, d_int=sk.D_INTERNO_M, d_ext=sk.D_EXTERNO_M, L=cfg.wheelbase, b=cfg.cg_to_rear,
                            t_f=cfg.track_front, t_r=cfg.track_rear, meia_largura=meia, r_manual=None)
        if R is None:
            raise ValueError(f"sem R para {metodo}: {motivo}")
        c1 = replace(base, raio_m=R, **{k: v for k, v, *_ in TRACAO_SINTETICA})
        c2 = replace(c1, cfg=replace(cfg, mass_total=500.0), ackermann_pct=100.0)
        saida.append((f"pneu-1 + tração, R = {n(R, 3)} m ({metodo.replace('_', ' ')})", c1))
        saida.append((f"pneu-1 + tração + 500 kg + Ackermann 100 %, R = {n(R, 3)} m ({metodo.replace('_', ' ')})", c2))
    return saida


def sem_tracao(caso: eq.CasoEquilibrio) -> eq.CasoEquilibrio:
    return replace(caso, cda_m2=None, crr=None)


def termos_fx(caso: eq.CasoEquilibrio, ay: float) -> dict:
    """Termos do Fx traseiro exigido v43 [N] e o Fx dianteiro −Crr·W_f [N]."""
    total = eq.fx_exigido_traseira(caso, ay, formas=V43)
    if isinstance(total, str):
        return {"motivo": total}
    aero = 0.5 * caso.rho_kg_m3 * caso.cda_m2 * abs(ay) * caso.raio_m
    rol = caso.crr * caso.cfg.mass_total * G
    w_f, _ = el._pesos_eixo(caso)
    return {"total": total, "aero": aero, "rol": rol, "induzido": total - aero - rol, "fx_f": -caso.crr * w_f}


def _fy_eixo_kappa(caso, eixo: str, fz_u: dict, gam_u: dict, alfa_ref: float, kappas: dict) -> float:
    """Σ Fy do eixo [N, ISO] com κ por roda (réplica de equilibrio.fy_eixo_limitado com κ ≠ 0)."""
    rodas = eq._rodas(eixo)
    dal = eq.deriva_total(caso, formas=V43)
    soma = sum(wheel_forces(caso.ds, c, fz_u[c], alfa_ref + dal[c], gam_u[c], kappas[c])[1] for c in rodas)
    return soma * eq._cos_dianteira(caso, rodas)


def rigidez_com_fx(caso, eixo: str, ay: float, alfa_0: float, fx_eixo: float) -> tuple[float, float, dict]:
    """(C com Fx = 0, C' com Fx, κ por roda) do eixo [N/rad] em α_ref = alfa_0, com Fz e γ de a_y (limitados, EDR-056).

    κ de cada roda: o que dá Fx = fx_eixo/2 no α da roda (mmm._kappa_para_fx; diferencial aberto). C' é a derivada
    central em α_ref com κ fixo (o passo de equilibrio_linear._rigidez_eixo).
    """
    rodas = eq._rodas(eixo)
    fz_u, gam_u, _ = eq.entrada_limitada(caso, rodas, eq.cargas(caso, ay), eq.camber(caso, ay))
    dal = eq.deriva_total(caso, formas=V43)
    kap = {c: mmm._kappa_para_fx(caso, c, fz_u[c], alfa_0 + dal[c], gam_u[c], fx_eixo / 2.0) for c in rodas}
    # Base: o κ que dá Fx = 0, e não κ = 0 (os offsets do PAC2002 dão Fx ≠ 0 em κ = 0); assim a parcela vai a zero com o
    # Fx (revisão do PR #47; o oráculo equilibrio_linear.parcela_tracao usa a mesma base).
    kap0 = {c: mmm._kappa_para_fx(caso, c, fz_u[c], alfa_0 + dal[c], gam_u[c], 0.0) for c in rodas}
    h = el._H_ALFA_RIGIDEZ

    def c_de(k):
        return -(_fy_eixo_kappa(caso, eixo, fz_u, gam_u, alfa_0 + h, k)
                 - _fy_eixo_kappa(caso, eixo, fz_u, gam_u, alfa_0 - h, k)) / (2.0 * h)
    return c_de(kap0), c_de(kap), kap


def parcelas(caso: eq.CasoEquilibrio, ay: float) -> dict:
    """ΔK_direto (por eixo), ΔK_rigidez (traseira; dianteira à parte) e o Fx, em rad/(m/s²)."""
    fx = termos_fx(caso, ay)
    if "motivo" in fx:
        return fx
    w_f, w_r = el._pesos_eixo(caso)
    alfa_0, motivo = el._alfa_operacao(caso, formas=V43)
    if alfa_0 is None:
        return {"motivo": motivo}
    c_r, c_r_fx, kap_r = rigidez_com_fx(caso, "R", ay, alfa_0[1], fx["total"])
    c_f, c_f_fx, kap_f = rigidez_com_fx(caso, "F", ay, alfa_0[0], fx["fx_f"])
    d_r = w_r * fx["total"] / c_r ** 2 / G
    d_f = -w_f * fx["fx_f"] / c_f ** 2 / G
    rig_r = -w_r * (1.0 / c_r_fx - 1.0 / c_r) / G
    rig_f = w_f * (1.0 / c_f_fx - 1.0 / c_f) / G
    return {**fx, "C_f": c_f, "C_r": c_r, "C_r_fx": c_r_fx, "C_f_fx": c_f_fx, "kappa_r": kap_r, "kappa_f": kap_f,
            "dir_r": d_r, "dir_f": d_f, "direto": d_r + d_f, "rig_r": rig_r, "rig_f": rig_f,
            "W_f": w_f, "W_r": w_r}


HIP_PAC = mmm.Hipoteses(alfa="eixo_traseiro", fx_exigido="balanco", tracao="pac2002")
HIP_ELI = mmm.Hipoteses(alfa="eixo_traseiro", fx_exigido="balanco", tracao="elipse")


def python_completo(caso: eq.CasoEquilibrio, ay: float) -> dict:
    """Δδ/a_y do MMM acoplado [rad/(m/s²)] com e sem a tração, no pneu combinado (pac2002) e na elipse."""
    t0 = mmm.trim(sem_tracao(caso), HIP_PAC, ay)
    saida = {}
    for nome, hip in (("pac2002", HIP_PAC), ("elipse", HIP_ELI)):
        t1 = mmm.trim(caso, hip, ay)
        if not (t0.convergiu and t1.convergiu):
            saida[nome] = None
            saida[nome + "_motivo"] = t1.motivo if not t1.convergiu else t0.motivo
            continue
        saida[nome] = (t1.delta_rad - t0.delta_rad) / ay
    return saida


def conferencia_pneu1(caso: eq.CasoEquilibrio, ay: float) -> tuple[float, float, float]:
    """(induzido da v43, D_1ª ordem do pneu-1, D roda a roda do pneu-1) [N] no mesmo caso e a_y.

    As duas últimas são as contas de `sensibilidade_pneu.arrasto_induzido` (pneu-1, EDR-075), refeitas num ponto só:
    D_1ª ordem = Σ_eixo F_y exigida·|α_ref| com os α de `angulos_necessarios`; D = Σ_i −F_y,i·sen α_i (Milliken §2.9).
    """
    import sensibilidade_pneu as sp
    fx = termos_fx(caso, ay)
    alfas = el.angulos_necessarios(caso, ay, formas=V43)
    d_1 = sum(f * abs(a) for f, a in zip(eq.forca_exigida(caso, ay), alfas))
    d = sum(-fy * math.sin(a) for a, fy in sp.forcas_por_roda(caso, ay, alfas, formas=V43).values())
    return fx["induzido"], d_1, d


def saturacao(caso: eq.CasoEquilibrio) -> eq.ResultadoPar:
    return eq.analise_par(caso, formas=V43)


def relatorio() -> list[str]:
    L = [f"Dados do estudo da parcela de tração no K ({ROTULO}). Gerado por `tools/estudo_k_tracao.py`.", ""]
    L += ["Valores sintéticos (nenhum é do carro):", ""]
    for k, v, u, pq in TRACAO_SINTETICA + SATURA_SINTETICO:
        L.append(f"- `{k}` = {n(v, 3)} {u}: {pq}")
    L.append("")
    for nome, caso in casos():
        res = saturacao(caso)
        sat = (f"a_y_sat F = {n(res.ay_sat_f / G if res.ay_sat_f else None, 4)} g, a_y_sat R = "
               f"{n(res.ay_sat_r / G if res.ay_sat_r else None, 4)} g, veredito {res.veredito}")
        L += [f"## {nome}", "", f"Saturação (analise_par, formas v43, grade padrão): {sat}.", ""]
        ays = list(AY_G)
        if res.ay_lim is not None:
            ays.append(round(res.ay_lim / G, 4) - 0.05)
        L.append("| a_y (g) | Fx_r (N) | aero | rolamento | induzido | Fx_f (N) | C_r (kN/rad) | κ_RL | κ_RR | "
                 "ΔC_r/C_r | ΔK dir. R (°/g) | ΔK dir. F (°/g) | ΔK rig. R (°/g) | ΔK rig. F (°/g, info) | "
                 "(i) direta | (ii) dir.+rig. | MMM pac2002 Δδ/a_y | MMM elipse Δδ/a_y |")
        L.append("|" + "---|" * 18)
        for ay_g in ays:
            ay = ay_g * G
            p = parcelas(caso, ay)
            if "motivo" in p:
                L.append(f"| {n(ay_g, 3)} | {p['motivo']} |" + " |" * 16)
                continue
            py = python_completo(caso, ay)
            L.append(f"| {n(ay_g, 3)} | {n(p['total'], 1)} | {n(p['aero'], 1)} | {n(p['rol'], 1)} | "
                     f"{n(p['induzido'], 1)} | {n(p['fx_f'], 1)} | {n(p['C_r'] / 1000, 2)} | "
                     f"{n(p['kappa_r']['RL'], 5)} | {n(p['kappa_r']['RR'], 5)} | "
                     f"{n(p['C_r_fx'] / p['C_r'] - 1, 5)} | {gpg(p['dir_r'])} | {gpg(p['dir_f'])} | "
                     f"{gpg(p['rig_r'])} | {gpg(p['rig_f'])} | {gpg(p['direto'])} | "
                     f"{gpg(p['direto'] + p['rig_r'])} | {gpg(py['pac2002'])} | {gpg(py['elipse'])} |")
        L += ["", "K do oráculo (parcelas_k, formas v43, sem tração) e conferência do arrasto induzido contra o pneu-1:", "",
              "| a_y (g) | K v43 (°/g) | induzido v43 (N) | D 1ª ordem pneu-1 (N) | D roda a roda pneu-1 (N) | "
              "v43 − 1ª ordem (N) | D/induzido |", "|" + "---|" * 7]
        for ay_g in ays:
            ay = ay_g * G
            k = el.parcelas_k(caso, ay, formas=V43).k_total
            ind, d_1, d = conferencia_pneu1(caso, ay)
            razao = d / ind if ind else None
            L.append(f"| {n(ay_g, 3)} | {gpg(k)} | {n(ind, 4)} | {n(d_1, 4)} | {n(d, 4)} | {n(ind - d_1, 6)} | "
                     f"{n(razao, 5)} |")
        L.append("")
    return L


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--saida", type=Path, default=None)
    a = ap.parse_args()
    txt = "\n".join(relatorio()) + "\n"
    if a.saida is None:
        sys.stdout.write(txt)
    else:
        a.saida.parent.mkdir(parents=True, exist_ok=True)
        a.saida.write_text(txt, encoding="utf-8", newline="\n")
        print(f"gravado: {a.saida}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
