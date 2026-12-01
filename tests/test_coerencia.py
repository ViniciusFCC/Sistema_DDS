"""
Testes da coerência completa no oráculo das metas (incremento 9, Task 9; spec §4.3 e C4; EDR-073 proposto).
TC-COE-001: malha fechada. TC-COE-002: custo. TC-COE-003: motivos, precedência, contagem e a ficha-exemplo
(docs/metas/ficha-exemplo.md). TC-COE-004: efeito no objetivo (Δt do skidpad).
Roda como script: uv run python -X utf8 tests/test_coerencia.py
Todos os valores das fichas são DEMONSTRATIVOS de teste: não são metas nem setup do carro.
"""

import math

import metas

results = []


def check(name, condition, detail=""):
    status = "PASS" if condition else "FAIL"
    results.append((name, status, detail))
    print(f"[{status}] {name}  {detail}")


PO = "○ Estimativa"
TOL = 0.005   # tolerância explícita dos testes de regra (DEMONSTRATIVA); TC-COE-001 (b) usa a medida, TOL_RESIDUO


def F(target="TARGET-003", **kw):
    """Ficha completa de teste (Papel META, Target 0,55, APPROVED, F2), sem setup, custo e compromisso."""
    base = dict(target=target, valor=0.55, papel="META", ciclo="APPROVED", congelamento="F2", compromisso=None,
                edr=None, pior_origem=PO)
    base.update(kw)
    return metas.Ficha(**base)


def est(f, tol=TOL):
    return metas.estado_coerencia(f, [f], tol=tol)


# ---------------- TC-COE-001 : malha fechada ----------------
sem_setup = est(F())
dentro = est(F(valor_setup="barra B2", resultado_com_setup=0.553))
fora = est(F(valor_setup="barra B2", resultado_com_setup=0.57))
borda = est(F(valor_setup="barra B2", resultado_com_setup=0.5549))
setup_tbd = est(F(valor_setup="TBD", resultado_com_setup=0.55))
sem_resultado = est(F(valor_setup="barra B2", resultado_com_setup=None))
res_na = est(F(valor_setup="barra B2", resultado_com_setup="N/A: sem mola no catálogo"))
texto_ok = est(F("TARGET-007", valor="PUSH", valor_setup="barra B2", resultado_com_setup="PUSH"))
texto_ruim = est(F("TARGET-007", valor="PUSH", valor_setup="barra B2", resultado_com_setup="LOOSE"))
res = metas.residuo(F(valor_setup="barra B2", resultado_com_setup=0.57))
# (b) a tolerância medida (Task 10): dentro de TOL_RESIDUO["TARGET-003"] é COERENTE; 10× fora é CONFLITO
t003 = metas.TOL_RESIDUO.get("TARGET-003")
med_ok = (t003 is not None and t003 > 0.0
          and metas.estado_coerencia(F(valor_setup="b", resultado_com_setup=0.55 + 0.5 * t003),
                                     [F()])[0] == "COERENTE"
          and metas.estado_coerencia(F(valor_setup="b", resultado_com_setup=0.55 + 10 * t003), [F()])
          == ("CONFLITO", metas.MOTIVO_RESIDUO))
ok_001 = (sem_setup == ("NÃO AVALIÁVEL", metas.MOTIVO_SEM_SETUP) and setup_tbd == sem_setup
          and dentro == ("COERENTE", metas.MOTIVO_COERENTE_V50) and borda[0] == "COERENTE"
          and fora == ("CONFLITO", metas.MOTIVO_RESIDUO)
          and sem_resultado == ("NÃO AVALIÁVEL", metas.MOTIVO_SEM_RESULTADO) and res_na == sem_resultado
          and texto_ok[0] == "COERENTE" and texto_ruim == ("CONFLITO", metas.MOTIVO_RESIDUO)
          and res is not None and math.isclose(res, 0.02, abs_tol=1e-12) and metas.residuo(F()) is None and med_ok)
check("TC-COE-001: sem setup = NÃO AVALIÁVEL (sem valor real do setup); resíduo dentro de tol = COERENTE; fora = "
      "CONFLITO (resíduo da malha fechada); setup sem resultado do modelo (vazio ou N/A) = NÃO AVALIÁVEL; veredito por "
      "texto exato; e a tolerância medida (TOL_RESIDUO) decide",
      ok_001, f"sem={sem_setup} dentro={dentro} fora={fora} borda={borda} tbd={setup_tbd} sem_res={sem_resultado} "
              f"res_na={res_na} txt={texto_ok}/{texto_ruim} res={res} TOL_RESIDUO[003]={t003} med_ok={med_ok}")

# ---------------- TC-COE-002 : custo ----------------
base_ok = dict(valor_setup="barra B2", resultado_com_setup=0.55)
c_sem = est(F(**base_ok, custo_ms2=0.3))
c_com = est(F(**base_ok, custo_ms2=0.3, edr="EDR-073"))
c_fmt = est(F(**base_ok, custo_ms2=0.3, edr="edr-73"))
c_zero = est(F(**base_ok, custo_ms2=0.0))
c_neg = est(F(**base_ok, custo_ms2=-0.2))
c_txt = est(F(**base_ok, custo_ms2="0,3"))
ok_002 = (c_sem == ("CONFLITO", metas.MOTIVO_CUSTO) and c_com == ("COMPROMISSO DECLARADO", "")
          and c_fmt == ("CONFLITO", metas.MOTIVO_CUSTO)
          and c_zero == c_neg == ("COERENTE", metas.MOTIVO_COERENTE_V50)
          and c_txt == ("COERENTE", metas.MOTIVO_COERENTE_SEM_CUSTO))
check("TC-COE-002: custo > 0 sem EDR = CONFLITO (custo sem justificativa); com EDR-ddd = COMPROMISSO DECLARADO; "
      "custo ≤ 0 ou texto não muda o estado (texto: motivo diz custo sem número)", ok_002,
      f"sem={c_sem} com={c_com} fmt={c_fmt} zero={c_zero} neg={c_neg} txt={c_txt}")

# ---------------- TC-COE-003 : motivos, precedência, contagem e ficha-exemplo ----------------
tbd_sem = est(F(valor="TBD"))                                           # TBD e sem setup ao mesmo tempo
papel_tbd = est(F(papel="TBD", valor_setup="barra B2", resultado_com_setup=0.9))
fichas = [F("TARGET-001", valor="TBD"), F("TARGET-002", valor="TBD"), F("TARGET-003"),
          F("TARGET-004", **base_ok), F("TARGET-005", **base_ok, custo_ms2=0.3)]
textos = [metas.texto_coerencia(f, fichas, tol=TOL) for f in fichas]
cont = metas.contagem_por_motivo(textos)
# v42 continua como era (a regra nova só existe na V5.0)
v42 = metas.estado_coerencia(F(), [F()], regras="v42")
try:
    metas.estado_coerencia(F(), [F()], regras="v51")
    regra_ruim = False
except ValueError:
    regra_ruim = True
# Ficha-exemplo (docs/metas/ficha-exemplo.md): TARGET-003, λ_f, DEMONSTRATIVA; um campo muda por estado.
EX = dict(target="TARGET-003", valor=0.55, papel="META", ciclo="APPROVED", congelamento="F2", compromisso=None, edr=None,
          pior_origem="○ Estimativa", valor_setup="barra dianteira B2 (DEMONSTRATIVO)", resultado_com_setup=0.55,
          custo_ms2=None)
# a ficha-exemplo usa a tolerância medida (metas.TOL_RESIDUO, Task 10)
passos = [
    ("0. ficha completa", {}, ("COERENTE", metas.MOTIVO_COERENTE_V50)),
    ("1. Target = TBD", {"valor": "TBD"}, ("NÃO AVALIÁVEL", metas.MOTIVO_TBD)),
    ("2. sem setup", {"valor_setup": None}, ("NÃO AVALIÁVEL", metas.MOTIVO_SEM_SETUP)),
    ("3. resultado 0,5426", {"resultado_com_setup": 0.5426}, ("CONFLITO", metas.MOTIVO_RESIDUO)),
    ("4. custo 0,3 com EDR", {"custo_ms2": 0.3, "edr": "EDR-073"}, ("COMPROMISSO DECLARADO", "")),
]
ex_ok, ex_det = True, []
for nome, muda, esperado in passos:
    f = metas.Ficha(**{**EX, **muda})
    obtido = metas.estado_coerencia(f, [f])
    ex_ok = ex_ok and obtido == esperado
    ex_det.append(f"{nome}: {obtido}")
ok_003 = (tbd_sem == ("NÃO AVALIÁVEL", metas.MOTIVO_TBD) and papel_tbd == ("NÃO AVALIÁVEL", metas.MOTIVO_TBD)
          and cont == {metas.MOTIVO_TBD: 2, metas.MOTIVO_SEM_SETUP: 1, "COERENTE": 1, metas.MOTIVO_CUSTO: 1}
          and sum(cont.values()) == len(fichas)
          and v42 == ("COERENTE", metas.MOTIVO_COERENTE) and regra_ruim and ex_ok
          and metas.MOTIVO_TBD == "meta sem valor ou papel (TBD)")
check("TC-COE-003: TBD e sem setup dá o motivo do TBD (precedência); contagem_por_motivo conta cada ficha uma vez; "
      "regras='v42' mantém a cadeia antiga; os quatro estados da ficha-exemplo", ok_003,
      f"tbd_sem={tbd_sem} papel_tbd={papel_tbd} cont={cont} v42={v42} regra_ruim={regra_ruim} | " + "; ".join(ex_det))

# ---------------- TC-COE-004 : efeito no objetivo ----------------
G_ = 9.81
R = 9.125
dt, pct = metas.efeito_objetivo_s(R, 1.5 * G_, 1.45 * G_)
t1, t0 = 2 * math.pi * math.sqrt(R / (1.5 * G_)), 2 * math.pi * math.sqrt(R / (1.45 * G_))
invalidos = [metas.efeito_objetivo_s(0.0, 1.5 * G_, 1.45 * G_), metas.efeito_objetivo_s(None, 1.5 * G_, 1.45 * G_),
             metas.efeito_objetivo_s("", 1.5 * G_, 1.45 * G_), metas.efeito_objetivo_s(R, 0.0, 1.45 * G_),
             metas.efeito_objetivo_s(R, 1.5 * G_, 0.0), metas.efeito_objetivo_s("9,125", 1.5 * G_, 1.45 * G_),
             metas.efeito_objetivo_s(True, 1.5 * G_, 1.45 * G_), metas.efeito_objetivo_s(-R, 1.5 * G_, 1.45 * G_)]
ok_004 = (dt is not None and round(dt, 6) == round(t1 - t0, 6) and dt < 0.0
          and round(pct, 6) == round(100 * (t1 - t0) / t0, 6)
          and all(x == (None, None) for x in invalidos))
check("TC-COE-004: R = 9,125 m, a_y 1,5 g e 1,45 g dá o Δt de t = 2π·√(R/a_y), com 6 casas (e o %); R = 0, vazio, "
      "texto, bool ou a_y = 0 dá (None, None)", ok_004, f"Δt={dt} s ({pct} %); esperado {t1 - t0} s; inválidos={invalidos}")

# ---------------- Resumo ----------------
print("\n--- Resumo ---")
n_pass = sum(1 for _, s, _ in results if s == "PASS")
n_fail = sum(1 for _, s, _ in results if s == "FAIL")
print(f"{n_pass} PASS, {n_fail} FAIL, de {len(results)} testes")
if n_fail > 0:
    raise SystemExit(1)
