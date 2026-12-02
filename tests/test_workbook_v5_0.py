"""
Teste da V5.0 no motor de recálculo (incremento 9, parte 9c; EDR-076, EDR-044): TC-WB50-005 a 008, no padrão de
tests/test_workbook_v4_4.py (cujas funções de caso, leitura e ramos ele reaproveita).
Uso: uv run python -X utf8 tests/test_workbook_v5_0.py
Variáveis: DDS_V50=<arquivo> (a V5.0 sob teste; padrão excel/…V5_0.xlsx), DDS_CASOS50=<lista> (restringe os casos; o TC-WB50-008
fica PULADO), DDS_SEM_CACHE=1 (não usa o cache da V4.4), DDS_RECALC=excel|libreoffice.

Recalcula CÓPIAS no mesmo motor: a V4.4 da tag (`A`), a V5.0 só com o passe de estrutura (`B`) e a V5.0 completa mais a aba
`zz_COBERTURA` (`C`), as três com os mesmos valores escritos por nome (nomes que não existem numa das versões, como as chaves
h2v e h9v ou o valor real do setup, só entram onde existem). Nunca grava excel/ nem a viva. Casos (`casos()`): os 61 do
TC-WB44-005 (NOMINAL, P01 a P30, os dirigidos e os da cobertura; as chaves h2v e h9v saíram e não são perturbadas) mais os da
V5.0 (TR_*: parcela de tração; FI_*: fichas de meta; DIR_R_ZERO). Valores sintéticos de teste, não dados do carro.

TC-WB50-005 (passe de estrutura): B x A em todas as células, tolerância zero, fora as células que o passe muda de propósito
(textos, células esvaziadas, B48) e os dependentes delas. Cache da V4.4 (`build/cache-v44-<motor>/<caso>.json.gz`): chave =
SHA-256 da V4.4 + hash da alteração + versão do motor; guarda o SHA dos valores; adulteração é detectada (pré-checagem).
TC-WB50-006 (oráculo): K da planilha = `equilibrio_linear.parcela_tracao` (forma direta+rigidez, n_alfa = N_ALFA, no a_y da linha k)
com erro absoluto <= 1e-5 °/g; estado de cada ficha = `metas.estado_coerencia`; contagem por motivo, efeito no objetivo,
pontos e contador por Origem = os oráculos; casos dirigidos (CdA em texto, Crr < 0, ficha TBD sem setup).
TC-WB50-007 (fora dos catálogos): C x A fora do catálogo de fórmulas e do de dependentes por valor, valor idêntico; R inválido
dá N/A no efeito e nos pontos.
TC-WB50-008 (cobertura de ramos): cada lado de cada IF/IFERROR das fórmulas novas é verdadeiro em algum caso (família de linhas
repetidas conta junta); só os lados de NAO_COBERTOS ficam de fora. Só na rodada completa.
"Passou" = a V5.0 reproduz a V4.4 onde não muda e o oráculo onde muda; não é validação física.
"""
import gzip
import hashlib
import json
import math
import os
import re
import sys
import tempfile
import time
from pathlib import Path

import openpyxl
from openpyxl.worksheet.formula import ArrayFormula

import aba_equilibrio as ae
import aba_metas
import aba_tracao_v50 as tr
import caso_planilha as cpl
import contagem_origens as co
import dados_planilha as dp
import equilibrio_linear as el
import gerar_v5_0 as g
import metas
import nomes_v5_0 as n50
import raizes
import recalculo_planilha as rc
import test_workbook_v4_4 as t44

RAIZ = Path(__file__).resolve().parent.parent
TIR = RAIZ / "data" / "Hoosier_R25B_13x7_TTC_provisional.tir"
V44_ARQ = RAIZ / "excel" / "FSAE_EV_Suspension_Fase1_V4_4.xlsx"   # só leitura
ABA_COB = t44.ABA_COBERTURA
LIMITE_S = 1800.0    # por caso (o recálculo tem o próprio limite de 1800 s); acima disso, parar e avisar
TOL_K_GRAUS_G = 1e-5
PASTA_COB = RAIZ / "build" / "cobertura-v50-casos"
RELATORIO_COB = RAIZ / "build" / "cobertura-v50.md"
ROTULO = "valores sintéticos de teste (não são dados do carro)"
results = []
CHAVES_SAIRAM = frozenset(n50.REMOVIDOS_V50)

# Lados de ramo que nenhum caso alcança, com o motivo (família: aba, coluna ou célula, índice, tipo, lado). Preenchida depois da
# primeira rodada completa, com cada item justificado; ver `relatorio_cobertura`.
NAO_COBERTOS: dict[tuple, str] = {}


def check(name, cond, detail=""):
    results.append((name, "PASS" if cond else "FAIL"))
    print(f"[{'PASS' if cond else 'FAIL'}] {name}  {detail}")


def v50_caminho() -> Path:
    p = os.environ.get("DDS_V50", "").strip()
    return Path(p).resolve() if p else RAIZ / "excel" / "FSAE_EV_Suspension_Fase1_V5_0.xlsx"


# ---------------------------------------------------------------- cache da V4.4
def _sha_arquivo(p: Path) -> str:
    h = hashlib.sha256()
    with Path(p).open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def _canon(valores: dict) -> str:
    """Texto canônico dos valores {(aba, cel): valor}: a base do SHA dos valores."""
    return json.dumps(sorted(([a, c, v] for (a, c), v in valores.items()), key=lambda x: (x[0], x[1])),
                      ensure_ascii=False, separators=(",", ":"), default=repr)


def chave_cache(sha_v44: str, alt: dict, motor_versao: str) -> str:
    return hashlib.sha256(json.dumps([sha_v44, sorted(alt.items(), key=lambda x: x[0]), motor_versao],
                                     default=repr, ensure_ascii=False).encode()).hexdigest()


def cache_gravar(arq: Path, chave: str, valores: dict) -> None:
    arq.parent.mkdir(parents=True, exist_ok=True)
    corpo = _canon(valores)
    with gzip.open(arq, "wt", encoding="utf-8") as f:
        json.dump({"chave": chave, "sha_valores": hashlib.sha256(corpo.encode()).hexdigest(), "valores": json.loads(corpo)}, f)


def cache_ler(arq: Path, chave: str) -> dict | None:
    """Valores do cache se a chave bate e o SHA dos valores confere; adulterado ou de outra chave: None."""
    try:
        with gzip.open(arq, "rt", encoding="utf-8") as f:
            d = json.load(f)
        valores = {(a, c): v for a, c, v in d["valores"]}
        if d["chave"] != chave or hashlib.sha256(_canon(valores).encode()).hexdigest() != d["sha_valores"]:
            return None
        return valores
    except (OSError, ValueError, KeyError):
        return None


def pre_checagem_cache() -> bool:
    """Um cache com um valor mudado e a mesma chave tem de ser detectado e recusado (fora da contagem)."""
    ok = True
    with tempfile.TemporaryDirectory(prefix="dds_cache_") as d:
        arq = Path(d) / "x.json.gz"
        val = {("A", "B1"): 1.5, ("A", "B2"): "x", ("B", "C3"): True, ("B", "C4"): None}
        k = chave_cache("sha", {"n": 1}, "motor")
        cache_gravar(arq, k, val)
        ok &= cache_ler(arq, k) == val
        ok &= cache_ler(arq, chave_cache("sha", {"n": 2}, "motor")) is None            # outra alteração
        ok &= cache_ler(arq, chave_cache("sha", {"n": 1}, "motor2")) is None           # outro motor
        with gzip.open(arq, "rt", encoding="utf-8") as f:
            dado = json.load(f)
        dado["valores"][0][2] = 1.5000001                                              # adultera um valor, mantém a chave
        with gzip.open(arq, "wt", encoding="utf-8") as f:
            json.dump(dado, f)
        ok &= cache_ler(arq, k) is None
        ok &= cache_ler(Path(d) / "inexistente.json.gz", k) is None
    print(f"  [{'ok' if ok else 'FALHOU'}] cache: chave, motor e adulteração")
    return ok


# ---------------------------------------------------------------- casos
H9 = {"ent_16_chave_h9_tracao_na_traseira": 1, "ent_16_chave_h3_cos_delta_ref_na_frente": 1, "ent_16_cda": 0.9,
      "ent_16_rho_densidade_do_ar": 1.2, "ent_16_crr_resistencia_ao_rolamento": 0.015}
SATURA = {"ent_10_lmuy": 0.55, "ent_10_lmux": 0.55}          # grip menor: o eixo satura dentro da grade de 2 g
TR_BASE = {**SATURA, **H9}


def casos_base() -> list[tuple[str, dict]]:
    """Os casos do TC-WB44-005 sem as chaves h2v e h9v (que saíram): mesmas perturbações, mesmos sorteios."""
    numericos, listas, vals = t44._valores_v43()
    import random
    out = [("NOMINAL", {})]
    for i in range(1, t44.N_PERTURBADOS + 1):
        p = t44.perturbar(vals, numericos, listas, random.Random(t44.SEMENTE + i))
        out.append((f"P{i:02d}", {k: v for k, v in p.items() if k not in CHAVES_SAIRAM}))
    org = [n for n in listas if n.startswith("org_") and n not in CHAVES_SAIRAM]
    out.append(("DIR_ORIGENS_VAZIAS", {n: None for n in org}))
    out.append(("DIR_CHAVES_INVERTIDAS", {n: (1 - v) for n, v in vals.items()
                                          if "chave_h" in n and v in (0, 1) and n not in CHAVES_SAIRAM}))
    out.append(("DIR_NUMERICAS_VAZIAS", {n: None for n in numericos if n not in CHAVES_SAIRAM}))
    out.append(("DIR_DIREITA", {"ent_16_sentido_da_curva": "Direita"}))
    for nome, alt in t44.casos_dirigidos_cobertura(vals, listas):
        if nome != "DIR_CHAVE_H2V_VAZIA":
            out.append((nome, alt))
    return out


def casos_v50() -> list[tuple[str, dict]]:
    """Casos da V5.0 que não dependem de um estágio anterior (a parcela de tração e o R inválido)."""
    return [
        ("TR_BASE", dict(TR_BASE)),
        ("TR_DIREITA", {**TR_BASE, "ent_16_sentido_da_curva": "Direita"}),
        ("TR_PEQUENO", {**TR_BASE, "ent_16_cda": 0.1, "ent_16_crr_resistencia_ao_rolamento": 0.002}),
        ("TR_SEM_SATURACAO", dict(H9)),
        ("TR_CDA_TEXTO", {**TR_BASE, "ent_16_cda": "0,9"}),
        ("TR_CRR_NEGATIVO", {**TR_BASE, "ent_16_crr_resistencia_ao_rolamento": -0.01}),
        ("TR_ATRITO_EXCEDIDO", {**TR_BASE, "ent_16_cda": 60.0}),
        ("TR_TMIN", {**TR_BASE, "ent_24_tmin_da_prova_menor_tempo_corrigido": 5.0}),
        ("DIR_R_ZERO", {**TR_BASE, "ent_24_modo_do_raio_r": "Manual", "ent_24_r_manual": 0}),
        ("TR_RAIO_RENTE", {**TR_BASE, "ent_24_modo_do_raio_r": "Rente aos cones"}),
    ]


def casos_fichas(k: dict) -> list[tuple[str, dict]]:
    """Casos das fichas de meta (FI_*), montados com os valores `k` (coluna K da 03_TARGETS: o valor atual do modelo de cada
    ficha) de um estágio anterior: assim os alvos podem ser iguais, próximos ou diferentes dos resultados."""
    def c(i, col, v):
        return {f"ent_03_target_{i:03d}_{col}{4 + i}": v}

    def junta(*partes):
        out = {}
        for p in partes:
            out.update(p)
        return out
    num = lambda i: k[i] if isinstance(k.get(i), (int, float)) and not isinstance(k.get(i), bool) else 1.0
    A = junta(*(c(i, "h", "META") for i in (1, 2, 4, 5)), c(3, "h", "CONSEQUÊNCIA"), c(6, "h", "META"), c(7, "h", "CONSEQUÊNCIA"),
              c(1, "c", num(1)), c(2, "c", num(2) + 0.5), c(3, "c", num(3)), c(4, "c", num(4) + 1e-3), c(5, "c", num(5) + 1e-3),
              c(6, "c", num(6)), c(7, "c", "PUSH"),
              {f"ent_03_target_{i:03d}_v{4 + i}": f"peça {i}" for i in (1, 2, 3, 4, 5, 7)},
              c(4, "ad", 0.01), c(4, "ae", "EDR-001"), c(5, "ad", 0.01))
    B = dict(A)
    B.update(junta(c(4, "ad", -1.0), c(5, "ad", "abc"), c(2, "c", num(2) + 1e-12)))                       # dentro da tolerância numérica (1e-9 só nos TARGET-003 e 006)
    Cc = junta(*(c(i, "h", "META") for i in (1, 2, 4, 5)), c(3, "h", "CONSEQUÊNCIA"), c(6, "h", "CONSEQUÊNCIA"),
               c(7, "h", "CONSEQUÊNCIA"), c(1, "c", "TBD"), c(2, "c", num(2)), c(2, "v", "peça 2"))
    D = dict(A)
    D.update(junta(c(3, "m", "compromisso de teste"), c(3, "n", "EDR-001"), c(6, "m", "compromisso de teste"), c(6, "n", "EDR-1"),
             c(1, "m", "compromisso de teste"), c(1, "n", "EDR-001")))
    return [("FI_ESTADOS", A), ("FI_TOLERANCIAS", B), ("FI_TBD_SEM_SETUP", Cc), ("FI_COMPROMISSOS", D)]


# ---------------------------------------------------------------- recálculo e leitura
def _recalcular(motor: str, arq: Path) -> None:
    if motor == "excel":
        rc._excel_recalc(str(arq.resolve()), 1800)
    else:
        rc._libreoffice(str(arq.resolve()), 1800)


def aplica(origem: Path, alt: dict, destino: Path, *, cobertura: bool = False, nomes: set | None = None) -> Path:
    """Cópia de `origem` com as alterações por nome (só os que existem em `nomes`) e as chaves `aba!célula`; com `cobertura`,
    a aba zz_COBERTURA dos ramos novos."""
    alt = {k: v for k, v in alt.items() if "!" in k or nomes is None or k in nomes}
    wb = openpyxl.load_workbook(origem)
    try:
        for nome, valor in t44.so_nomes(alt).items():
            aba, cel = ae._destino(wb, nome)
            wb[aba][cel].value = valor
        t44.aplicar_celulas(wb, alt)
        if cobertura:
            montar_cobertura_v50(wb)
        wb.calculation.fullCalcOnLoad = True
        wb.save(destino)
    finally:
        wb.close()
    return destino


def so_valores(caminho: Path) -> dict:
    return t44.valores_recalculados(caminho)


def e_numero(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


# ---------------------------------------------------------------- ramos das fórmulas novas (TC-WB50-008)
def formulas_novas(cat: list[dict]) -> dict[tuple[str, str], str]:
    return {(x["aba"], x["cel"]): x["novo"] for x in cat if x["bloco"] not in ("B-CHAVE0", "B-TEXTOS")
            and isinstance(x["novo"], str) and x["novo"].startswith("=")}


def familia(aba: str, cel: str):
    """Chave da família de uma célula: as linhas repetidas das tabelas da 25_TRACAO (varredura e bisseção) contam como uma
    coluna; as demais células valem por si."""
    m = re.match(r"([A-Z]+)(\d+)", cel)
    col, lin = m.group(1), int(m.group(2))
    if aba == tr.ABA25:
        for w in tr.RODAS_T:
            for q, _ in tr.CASOS:
                r0 = tr.L25[("bloco", w, q)]
                if r0 + 12 <= lin < r0 + 12 + tr.M_VARREDURA + 3 + tr.N_BISSECAO:
                    return (aba, "tabela", col)
    return (aba, cel)


def ramos_novos(cat: list[dict]) -> list:
    out = []
    for (aba, cel), f in sorted(formulas_novas(cat).items()):
        out += t44.ramos(f, aba, cel)
    return out


def montar_cobertura_v50(wb) -> None:
    ws = wb.create_sheet(ABA_COB)
    for cel, (r, lado, f) in aba_cobertura_v50(wb).items():
        ws[cel] = f
        ws[f"A{cel[1:]}"] = f"{r.aba}!{r.cel} #{r.indice} {r.tipo}"


_CAT_COB: list[dict] = []


def aba_cobertura_v50(_wb=None) -> dict:
    out, linha = {}, 0
    for r in ramos_novos(_CAT_COB):
        if r.matriz:
            continue
        for col, (lado, _) in zip("BC", r.lados()):
            f = r.formula_lado(lado)
            if len(f) > t44.LIMITE_FORMULA:
                continue
            out[f"{col}{linha + 1}"] = (r, lado, f)
        linha += 1
    return out


def relatorio_cobertura(cob: dict, cobertos: set, parcial: bool, origem: str) -> list:
    fam_cobertos = {(familia(r.aba, r.cel), r.indice, lado) for cel, (r, lado, _) in cob.items() if cel in cobertos}
    todas = {}
    for cel, (r, lado, _) in cob.items():
        todas.setdefault((familia(r.aba, r.cel), r.indice, lado), r)
    desc = [(k, r) for k, r in todas.items() if k not in fam_cobertos]
    falta = [(k, r) for k, r in desc if (k[0], k[1], k[2]) not in NAO_COBERTOS]
    L = ["# Cobertura de ramos das fórmulas novas da V5.0 (TC-WB50-008)", "",
         f"Medição: {origem}; {ROTULO}.", "",
         f"- Lados medidos: {len(cob)} em {len(cob) // 2} ramos; famílias de lado: {len(todas)}; cobertas: "
         f"{len(todas) - len(desc)}; descobertas: {len(desc)} (aprovadas: {len(desc) - len(falta)}; fora da lista: {len(falta)}).",
         f"- Medição parcial: {'sim' if parcial else 'não'}.", "",
         "## Descobertas fora de NAO_COBERTOS (proposta)", "", "| família | índice | lado | tipo | condição |", "|---|---|---|---|---|"]
    for k, r in falta:
        L.append(f"| {k[0]} | {k[1]} | {k[2]} | {r.tipo} | `{r.condicao[:120]}` |")
    RELATORIO_COB.parent.mkdir(exist_ok=True)
    RELATORIO_COB.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    return falta


# ---------------------------------------------------------------- oráculos (TC-WB50-006)
def ler_resultado(caminho: Path) -> dict:
    wb = openpyxl.load_workbook(caminho, data_only=True)
    try:
        l25, l16 = wb[tr.ABA25], wb["16_EQUILIBRIO"]
        v = lambda ch, col="B": l25[f"{col}{tr.L25[ch]}"].value
        d = {"act": v("act"), "kk": v("kk"), "ay": v("ay"), "kdir": v("kdir"), "krig": v("krig"), "ktr": v("ktr"),
             "motivo": v("mot"), "k_total": l16["B181"].value, "k_g": l16["B183"].value, "k_mot": l16["B184"].value,
             "ay_lim": l16["B144"].value, "R": l16["B9"].value, "ver": l16["B142"].value,
             "dk_g": {k: l16[f"B{tr.L16[k]}"].value for k in ("dk_dir", "dk_rig", "dk_tr")},
             "k_lin0": wb["19_EQ_LINEAR"][f"{ae.COL19['kTot']}{ae.LINHA_TAB19}"].value}
        l03, l14, l24 = wb[aba_metas.ABA03], wb[aba_metas.ABA14], wb["24_CURVA"]
        d["dt"] = {r: (l03[f"AB{r}"].value, l03[f"AC{r}"].value) for r in aba_metas.LINHAS}
        d["ayn"] = wb["20_EQ_TROCA"][f"B{ae.LINHA20['ayn']}"].value
        d["painel"] = {k: l14[f"B{aba_metas.linha14_coe(k)}"].value for k in aba_metas.CHAVES14_COE}
        d["pts"] = {k: l24[f"B{__import__('aba_curva').linha_pts_v50(k)}"].value for k in ("tmin", "tmax", "p_atual", "p_neutro", "dp")}
        d["origens"] = {k: l14[f"B{__import__('aba_curva').LINHA14_ORG[k]}"].value
                        for k in __import__('aba_curva').CHAVES14_ORG}
        return d
    finally:
        wb.close()


def conferir_oraculo(nome: str, arq: Path, erros: list) -> dict:
    """Confere o recálculo `arq` (V5.0 completa) contra os oráculos; devolve contagens. Cada divergência vai a `erros`."""
    import aba_curva
    r = ler_resultado(arq)
    n = {"k": 0, "fichas": 0, "efeito": 0, "pontos": 0, "origens": 0}
    # K com a parcela de tração
    try:
        caso, formas = cpl.caso_da_planilha_v50(arq, TIR)
    except Exception as e:                         # o caso é inválido na planilha (N/A): o K tem de ser N/A
        caso = None
        if e_numero(r["k_total"]) and r["act"] == 1:
            erros.append(f"{nome}: caso inválido ({e}) mas o K da planilha é número")
    if r["act"] == 1 and e_numero(r["ay"]) and caso is not None:
        pt = el.parcela_tracao(caso, r["ay"], forma="direta+rigidez", formas=formas, n_alfa=ae.N_ALFA)
        graus = lambda x: math.degrees(x) * 9.81
        if pt.k_tracao is not None and e_numero(r["ktr"]):
            dif = abs(graus(pt.k_tracao) - graus(r["ktr"]))
            dif_dir = abs(graus(pt.k_direto) - graus(r["kdir"]))
            dif_rig = abs(graus(pt.k_rigidez) - graus(r["krig"]))
            pk = el.parcelas_k(caso, 0.0, formas=formas)
            dif_k = abs(graus(pk.k_total + pt.k_tracao) - graus(r["k_total"])) if pk.k_total is not None else None
            if max(dif, dif_dir, dif_rig, dif_k or 0.0) > TOL_K_GRAUS_G:
                erros.append(f"{nome}: K de tração difere do oráculo: Δ={dif:.2e} dir={dif_dir:.2e} rig={dif_rig:.2e} "
                             f"K={dif_k} °/g")
            n["k"] += 1
        elif pt.k_tracao is None and e_numero(r["ktr"]):
            erros.append(f"{nome}: a planilha deu número ({r['ktr']}) onde o oráculo deu N/A ({pt.motivo})")
        elif pt.k_tracao is not None and not e_numero(r["ktr"]):
            # limites declarados da planilha: Fx exigido <= 0, raiz de κ só pela varredura
            lim = pt.fx_r_N is not None and pt.fx_r_N <= 0
            if not lim:
                erros.append(f"{nome}: o oráculo deu número ({pt.k_tracao}) e a planilha N/A ({r['motivo']})")
    elif r["act"] != 1 and e_numero(r["k_total"]) and not e_numero(r["k_lin0"]):
        erros.append(f"{nome}: sem tração o K da planilha difere do K linear")
    elif r["act"] != 1 and e_numero(r["k_total"]) and r["k_total"] != r["k_lin0"]:
        erros.append(f"{nome}: sem tração (act={r['act']}) o K total ({r['k_total']}) não é o da 19_EQ_LINEAR ({r['k_lin0']})")
    # fichas
    fichas = aba_metas.fichas_da_planilha_v50(arq)
    wb = openpyxl.load_workbook(arq, data_only=True)
    try:
        textos = [wb[aba_metas.ABA03][f"O{rr}"].value for rr in aba_metas.LINHAS]
        resid = [wb[aba_metas.ABA03][f"Z{rr}"].value for rr in aba_metas.LINHAS]
    finally:
        wb.close()
    for f, txt, z in zip(fichas, textos, resid):
        esp_r = metas.residuo(f)
        if (esp_r is None) != (not e_numero(z)) or (esp_r is not None and abs(esp_r - z) > 1e-12):
            erros.append(f"{nome}: {f.target}: resíduo da planilha {z!r} != oráculo {esp_r!r}")
        esp = metas.texto_coerencia(f, fichas)
        if txt != esp:
            erros.append(f"{nome}: {f.target}: planilha {txt!r} != oráculo {esp!r}")
        n["fichas"] += 1
    esp_painel = metas.contagem_por_motivo(textos)
    chaves_painel = [m[0] for m in aba_metas.MOTIVOS_PAINEL]
    for i, rot in enumerate(chaves_painel):
        ch = rot.replace("NÃO AVALIÁVEL: ", "").replace("CONFLITO: ", "")
        ch = {"COERENTE": "COERENTE", "COMPROMISSO DECLARADO": "COMPROMISSO DECLARADO"}.get(rot, ch)
        esperado = esp_painel.get(ch, 0)
        if r["painel"][f"m{i}"] != esperado:
            erros.append(f"{nome}: painel '{rot}': planilha {r['painel'][f'm{i}']} != oráculo {esperado}")
    outros = sum(v for k, v in esp_painel.items()
                 if k not in {m[0].replace("NÃO AVALIÁVEL: ", "").replace("CONFLITO: ", "") for m in aba_metas.MOTIVOS_PAINEL})
    if r["painel"]["outros"] != outros or r["painel"]["total"] != len(fichas):
        erros.append(f"{nome}: painel outros/total {r['painel']['outros']}/{r['painel']['total']} != {outros}/{len(fichas)}")
    # efeito no objetivo e pontos
    if aba_metas.FICHAS_EQUILIBRIO:
        dt, dtp = metas.efeito_objetivo_s(r["R"], r["ay_lim"], r["ayn"])
        for rr in (7, 10, 11):
            s_pl, p_pl = r["dt"][rr]
            if dt is None:
                if s_pl != "N/A" or p_pl != "N/A":
                    erros.append(f"{nome}: efeito deveria ser N/A e é {s_pl!r}/{p_pl!r}")
            elif not (e_numero(s_pl) and abs(s_pl - dt) < 1e-9 and abs(p_pl - dtp) < 1e-7):
                erros.append(f"{nome}: efeito {s_pl!r}/{p_pl!r} != {dt}/{dtp}")
            n["efeito"] += 1
    reg = __import__("regulamento").ler()
    p1, p0, dp_ = metas.efeito_pontos(r["R"], r["ay_lim"], r["ayn"], r["pts"]["tmin"], a=reg["skidpad_pontos_coef_a"].valor,
                                      b=reg["skidpad_pontos_coef_b"].valor, fator_tmax=reg["skidpad_tmax_fator"].valor)
    pl = r["pts"]
    if dp_ is None:
        if pl["dp"] != "N/A":
            erros.append(f"{nome}: pontos deveriam ser N/A e são {pl['dp']!r}")
    elif not (e_numero(pl["dp"]) and abs(pl["dp"] - dp_) < 1e-9):
        erros.append(f"{nome}: Δ pontos {pl['dp']!r} != {dp_}")
    n["pontos"] += 1
    return n


def conferir_contador(nome: str, arq: Path, erros: list) -> None:
    import aba_curva
    wb = openpyxl.load_workbook(arq, data_only=True)
    try:
        triplas = co.celulas_com_origem(wb, aba_curva.celulas_de_entrada_v50())
        esp = co.contar(co.valores_de_origem(wb, triplas))
        pl = {k: wb["14_DASHBOARD"][f"B{lin}"].value for k, lin in aba_curva.LINHA14_ORG.items()}
        origens_lista = [wb["14_DASHBOARD"][f"A{aba_curva.LINHA14_ORG[f'o{i}']}"].value for i in range(aba_curva.N_ORIGENS_LISTA)]
    finally:
        wb.close()
    for i, o in enumerate(origens_lista):
        if pl[f"o{i}"] != esp.get(o, 0):
            erros.append(f"{nome}: contador '{o}': planilha {pl[f'o{i}']} != oráculo {esp.get(o, 0)}")
    if pl["vazia"] != esp.get(co.VAZIA, 0) or pl["total"] != sum(esp.values()):
        erros.append(f"{nome}: contador vazia/total {pl['vazia']}/{pl['total']} != {esp.get(co.VAZIA, 0)}/{sum(esp.values())}")


# ---------------------------------------------------------------- principal
def main():
    t_ini = time.perf_counter()
    motor, detalhe = rc.escolher()
    if motor is None:
        print(f"NÃO EXECUTÁVEL: nenhum motor de recálculo ({detalhe})")
        sys.exit(3)
    print(f"MOTOR: {motor} ({detalhe})")
    v50 = v50_caminho()
    print(f"V5.0 sob teste: {v50}; {ROTULO}")
    sem_cache = os.environ.get("DDS_SEM_CACHE", "").strip() not in ("", "0")
    sha_v44 = _sha_arquivo(V44_ARQ)
    pasta_cache = RAIZ / "build" / f"cache-v44-{motor}"
    versao_motor = detalhe.split(", PID")[0]

    nv = (t44.volateis(V44_ARQ), t44.volateis(v50))
    print(f"Pré-checagem (fora da contagem): funções voláteis V4.4 {nv[0]}, V5.0 {nv[1]}: {'OK' if nv == (0, 0) else 'FALHOU'}")
    if nv != (0, 0):
        sys.exit(2)
    with tempfile.TemporaryDirectory(prefix="dds_t50w_") as base:
        base = Path(base)
        # catálogos: o de fórmulas (do gerador, conferido pelo TC-WB50-002 contra a V5.0 de excel/) e o de dependentes por valor
        r_est = g.gerar(None, base / "estrutura.xlsx", so_estrutura=True)
        r_full = g.gerar(None, base / "completa_gerada.xlsx")
        cat = r_full["catalogo"]
        _CAT_COB.clear()
        _CAT_COB.extend(cat)
        cat_celulas = {(x["aba"], x["cel"]) for x in cat}
        # estrutura: células que mudam de valor de propósito (texto, vazias, B48) e dependentes
        sementes_est = {(x["aba"], x["cel"]) for x in r_est["catalogo"]
                        if not (isinstance(x["novo"], str) and x["novo"].startswith("=")) or (x["aba"], x["cel"]) == ("14_DASHBOARD", "B48")}
        forms_est, nomes_est = t44.formulas(base / "estrutura.xlsx")
        dep_est = t44.fecho_dependentes(forms_est, nomes_est, sementes_est)
        del forms_est
        excl_est = sementes_est | dep_est
        # física: dependentes das fórmulas existentes que os blocos de física alteram (menos o B-REGULAMENTO, que não muda valor)
        sementes_fis = {(x["aba"], x["cel"]) for x in cat if x["bloco"] not in ("B-CHAVE0", "B-TEXTOS", "B-REGULAMENTO")
                        and x["antes"] is not None}
        forms50, nomes50 = t44.formulas(v50)
        dep_fis = t44.fecho_dependentes(forms50, nomes50, sementes_fis)
        n_form = len(forms50)
        del forms50
        excl_fis = cat_celulas | dep_fis
        print(f"Catálogos: fórmulas {len(cat_celulas)}; estrutura: {len(sementes_est)} sementes e {len(dep_est)} dependentes; "
              f"física: {len(sementes_fis)} sementes e {len(dep_fis)} dependentes por valor")

        # casos
        base_casos = casos_base()
        extra = casos_v50()
        sub = [x.strip() for x in os.environ.get("DDS_CASOS50", "").split(",") if x.strip()]
        nomes_est_arq = set(openpyxl.load_workbook(base / "estrutura.xlsx", read_only=True).defined_names)
        nomes44 = set(openpyxl.load_workbook(V44_ARQ, read_only=True).defined_names)
        nomes50 = set(openpyxl.load_workbook(v50, read_only=True).defined_names)
        if os.environ.get("DDS_SO_COBERTURA", "").strip() not in ("", "0"):
            # só o TC-WB50-008, com os arquivos de casos da última rodada completa (sem recálculo)
            nomes_todos = [n for n, _ in base_casos + extra] + ["FI_ESTADOS", "FI_TOLERANCIAS", "FI_TBD_SEM_SETUP", "FI_COMPROMISSOS"]
            cob = aba_cobertura_v50()
            assin = t44.assinatura_layout(cob)
            cobertos, faltam = set(), []
            for nome in nomes_todos:
                arq = PASTA_COB / f"{nome}.json"
                dados = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else None
                if dados is None or dados["layout"] != assin:
                    faltam.append(nome)
                else:
                    cobertos |= set(dados["verdadeiros"])
            falta = relatorio_cobertura(cob, cobertos, bool(faltam), f"{len(nomes_todos)} caso(s) da última rodada, layout {assin}")
            check("TC-WB50-008", not falta and not faltam,
                  f"{len(cob)} lados, {len(cobertos & set(cob))} cobertos, {len(falta)} descoberto(s) fora de NAO_COBERTOS "
                  f"({len(NAO_COBERTOS)} aprovados); casos sem medição: {faltam}; relatório {RELATORIO_COB.relative_to(RAIZ)}")
            return
        # estágio das fichas: o valor atual do modelo (K) de cada ficha, no caso TR_BASE
        est1 = base / "estagio1.xlsx"
        aplica(v50, TR_BASE, est1, nomes=nomes50)
        _recalcular(motor, est1)
        wbk = openpyxl.load_workbook(est1, data_only=True)
        kfichas = {i: wbk[aba_metas.ABA03][f"K{4 + i}"].value for i in range(1, 8)}
        wbk.close()
        casos_f = casos_fichas({i: kfichas[i] for i in kfichas})
        lista = base_casos + extra + [(n, {**TR_BASE, **a}) for n, a in casos_f]
        if sub:
            desc = set(sub) - {n for n, _ in lista}
            if desc:
                raise ValueError(f"DDS_CASOS50 com caso desconhecido: {sorted(desc)}")
            lista = [c for c in lista if c[0] in sub]
        print(f"Casos: {len(lista)}; semente {t44.SEMENTE}; faixa ±{t44.FAIXA:.0%}")

        PASTA_COB.mkdir(parents=True, exist_ok=True)
        tempos, dif5, dif7, fora5, fora7, erros6, sem_efeito = [], 0, 0, [], [], [], []
        nominal = None
        cob_layout = None
        n_or = {"k": 0, "fichas": 0, "efeito": 0, "pontos": 0, "origens": 0}
        usou_cache = 0
        for nome, alt in lista:
            t0 = time.perf_counter()
            d = base / f"c_{nome}"
            d.mkdir()
            alt_44 = {k: v for k, v in alt.items() if k in nomes44 or "!" in k}
            # A: V4.4 (cache)
            arq_cache = pasta_cache / f"{nome}.json.gz"
            chave = chave_cache(sha_v44, alt_44, versao_motor)
            va = None if sem_cache else cache_ler(arq_cache, chave)
            if va is None:
                a = aplica(V44_ARQ, alt_44, d / "v44.xlsx", nomes=nomes44)
                _recalcular(motor, a)
                va = so_valores(a)
                cache_gravar(arq_cache, chave, va)
            else:
                usou_cache += 1
            # B: estrutura; C: completa + cobertura
            b = aplica(base / "estrutura.xlsx", alt, d / "est.xlsx", nomes=nomes_est_arq)
            cobertura_arq = aplica(v50, alt, d / "full.xlsx", cobertura=True, nomes=nomes50)
            _recalcular(motor, b)
            _recalcular(motor, cobertura_arq)
            vb = so_valores(b)
            cov = {}
            vc = t44.valores_recalculados(cobertura_arq, cov)
            (PASTA_COB / f"{nome}.json").write_text(json.dumps(
                {"layout": t44.assinatura_layout(aba_cobertura_v50()), "verdadeiros": sorted(c for c, v in cov.items() if v is True)}),
                encoding="utf-8")
            # TC-WB50-005
            ks = (set(va) | set(vb)) - excl_est
            d5 = [(k, va.get(k), vb.get(k)) for k in sorted(ks) if not t44.iguais_celula(va.get(k), vb.get(k))]
            # TC-WB50-007
            ks7 = (set(va) | set(vc)) - excl_fis
            d7 = [(k, va.get(k), vc.get(k)) for k in sorted(ks7) if not t44.iguais_celula(va.get(k), vc.get(k))]
            erros6_caso: list = []
            try:
                nn = conferir_oraculo(nome, cobertura_arq, erros6_caso)
                conferir_contador(nome, cobertura_arq, erros6_caso)
                nn["origens"] += 1
                for k in n_or:
                    n_or[k] += nn[k]
            except Exception as e:
                erros6_caso.append(f"{nome}: oráculo levantou {type(e).__name__}: {e}")
            erros6 += erros6_caso
            dt = time.perf_counter() - t0
            tempos.append((nome, dt))
            if nome == "NOMINAL":
                nominal = {k: v for k, v in va.items() if k not in excl_est}
            elif nominal is not None and nome.split("_")[0] in ("P",) or (nominal is not None and re.fullmatch(r"P\d\d", nome)):
                if not any(not t44.iguais_celula(va.get(k), nominal.get(k)) for k in (set(va) | set(nominal)) - excl_est):
                    sem_efeito.append(nome)
            print(f"CASO {nome}: motor {motor}, {dt:.1f} s, estrutura {len(ks)} células, física {len(ks7)} células, "
                  f"{len(d5)} dif. (005), {len(d7)} dif. (007), {len(erros6_caso)} erro(s) do oráculo (006); {ROTULO}")
            for k, x, y in d5[:10]:
                print(f"    DIF005 {k[0]}!{k[1]}: V4.4={x!r} estrutura={y!r}")
            for k, x, y in d7[:10]:
                print(f"    DIF007 {k[0]}!{k[1]}: V4.4={x!r} V5.0={y!r}")
            for e in erros6_caso[:5]:
                print("    ORÁCULO", e)
            dif5 += len(d5)
            dif7 += len(d7)
            if d5:
                fora5.append(nome)
            if d7:
                fora7.append(nome)
            if dt > LIMITE_S:
                print(f"PARE: {dt:.1f} s no caso {nome} passa do limite de {LIMITE_S:.0f} s.")
                break
        completo = len(tempos) == len(lista)
        check("TC-WB50-005", dif5 == 0 and completo and not sem_efeito,
              f"{len(tempos)} de {len(lista)} caso(s), {dif5} diferença(s) (estrutura x V4.4, tolerância zero)"
              + (f", casos com diferença: {fora5}" if fora5 else "") + (f", casos sem efeito: {sem_efeito}" if sem_efeito else "")
              + f"; cache da V4.4 usado em {usou_cache} caso(s)")
        check("TC-WB50-006", not erros6 and completo and n_or["k"] > 0,
              f"{n_or['k']} K de tração, {n_or['fichas']} fichas, {n_or['efeito']} efeitos, {n_or['pontos']} pontos e "
              f"{n_or['origens']} contadores conferidos contra os oráculos; {len(erros6)} divergência(s) {erros6[:3]}")
        check("TC-WB50-007", dif7 == 0 and completo,
              f"{len(tempos)} de {len(lista)} caso(s), {dif7} diferença(s) fora dos catálogos"
              + (f", casos com diferença: {fora7}" if fora7 else "") + f"; {n_form} fórmulas na V5.0")
        if sub:
            print(f"TC-WB50-008 PULADO: DDS_CASOS50 restringe os casos ({len(lista)}); a cobertura só vale na rodada completa")
        else:
            cob = aba_cobertura_v50()
            assin = t44.assinatura_layout(cob)
            cobertos, faltam = set(), []
            for nome, _ in lista:
                arq = PASTA_COB / f"{nome}.json"
                dados = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else None
                if dados is None or dados["layout"] != assin:
                    faltam.append(nome)
                else:
                    cobertos |= set(dados["verdadeiros"])
            falta = relatorio_cobertura(cob, cobertos, bool(faltam), f"{len(lista)} caso(s), layout {assin}")
            check("TC-WB50-008", not falta and not faltam,
                  f"{len(cob)} lados, {len(cobertos & set(cob))} cobertos, {len(falta)} descoberto(s) fora de NAO_COBERTOS "
                  f"({len(NAO_COBERTOS)} aprovados); casos sem medição: {faltam}; relatório {RELATORIO_COB.relative_to(RAIZ)}")
        t_caso = [t for _, t in tempos]
        print(f"Tempo por caso: média {sum(t_caso) / max(1, len(t_caso)):.1f} s, máximo {max(t_caso, default=0):.1f} s; "
              f"total {time.perf_counter() - t_ini:.0f} s")
        for nome, t in sorted(tempos, key=lambda x: -x[1])[:5]:
            print(f"  mais lentos: {nome} {t:.1f} s")


if __name__ == "__main__":
    ok_pre = pre_checagem_cache()
    print(f"Pré-checagem do cache (fora da contagem): {'OK' if ok_pre else 'FALHOU'}")
    if not ok_pre:
        sys.exit(2)
    main()
    n_pass = sum(1 for _, s in results if s == "PASS")
    n_fail = sum(1 for _, s in results if s == "FAIL")
    print("\n--- Resumo ---")
    print(f"{n_pass} PASS, {n_fail} FAIL, de {len(results)} testes")
    sys.exit(1 if n_fail else 0)
