"""
Testes do módulo ca07_texto (CA-07 por texto contra a referência, incremento 9, Task 12).
Sem ID próprio: o Task 19 incorpora estes checks ao TC-WB50-002 e apaga este arquivo.
As planilhas são sintéticas (SINTÉTICO), montadas num diretório temporário; excel/ não é tocado.
Roda como script: uv run python -X utf8 tests/test_ca07_texto.py
"""
import subprocess
import tempfile
import zipfile
from pathlib import Path

from openpyxl import Workbook
from openpyxl.workbook.defined_name import DefinedName

import ca07_texto as ca

RAIZ = Path(__file__).resolve().parent.parent
results = []


def check(name, condition, detail=""):
    status = "PASS" if condition else "FAIL"
    results.append((name, status, detail))
    print(f"[{status}] {name}  {detail}")


def montar(caminho, abas, nomes=None, nomes_aba=None):
    """abas: {aba: {celula: valor}}; nomes: {nome: destino}. Grava e devolve o caminho."""
    wb = Workbook()
    wb.remove(wb.active)
    for aba, cels in abas.items():
        ws = wb.create_sheet(aba)
        for c, v in cels.items():
            ws[c] = v
    for n, destino in (nomes or {}).items():
        wb.defined_names[n] = DefinedName(n, attr_text=destino)
    for aba, nms in (nomes_aba or {}).items():
        for n, destino in nms.items():
            wb[aba].defined_names[n] = DefinedName(n, attr_text=destino)
    wb.save(caminho)
    return caminho


def com_decimal(origem, destino):
    """Cópia de `origem` em que o <v> inteiro das células vira decimal ('5' -> '5.0'): o openpyxl grava 5.0 como 5,
    então o arquivo é reescrito no XML para ter um float de verdade."""
    with zipfile.ZipFile(origem) as zi, zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as zo:
        for item in zi.infolist():
            dados = zi.read(item.filename)
            if item.filename.startswith("xl/worksheets/sheet"):
                dados = dados.replace(b"<v>1</v>", b"<v>1.0</v>").replace(b"<v>5</v>", b"<v>5.0</v>")
            zo.writestr(item, dados)
    return destino


BASE = {"A": {"A1": "x", "B2": "=SOMA(A1)", "C3": 5}, "B": {"A1": "y"}}

with tempfile.TemporaryDirectory() as tmp:
    t = Path(tmp)
    ref = montar(t / "ref.xlsx", BASE, {"n_a": "A!$A$1", "n_b": "A!$B$2"})

    # igual
    igual = montar(t / "igual.xlsx", BASE, {"n_a": "A!$A$1", "n_b": "A!$B$2"})
    check("CA07-texto: igual dá []", ca.comparar(ref, igual, set()) == [])

    # célula fora do catálogo (fórmula mudou)
    alt = {"A": {"A1": "x", "B2": "=SOMA(A1)+1", "C3": 5}, "B": {"A1": "y"}}
    nova = montar(t / "alt.xlsx", alt, {"n_a": "A!$A$1", "n_b": "A!$B$2"})
    d = ca.comparar(ref, nova, set())
    check("CA07-texto: célula fora do catálogo dá uma diferença",
          len(d) == 1 and d[0] == {"aba": "A", "cel": "B2", "ref": "=SOMA(A1)", "nova": "=SOMA(A1)+1"}, str(d))

    # célula no catálogo
    check("CA07-texto: célula no catálogo não dá diferença", ca.comparar(ref, nova, {("A", "B2")}) == [])

    # célula esvaziada conta (None vs valor)
    vaz = montar(t / "vaz.xlsx", {"A": {"A1": "x", "B2": "=SOMA(A1)"}, "B": {"A1": "y"}},
                 {"n_a": "A!$A$1", "n_b": "A!$B$2"})
    d = ca.comparar(ref, vaz, set())
    check("CA07-texto: célula que some dá uma diferença com nova None",
          len(d) == 1 and d[0]["cel"] == "C3" and d[0]["ref"] == 5 and d[0]["nova"] is None, str(d))

    # nome removido sem declaração
    sem = montar(t / "sem.xlsx", BASE, {"n_a": "A!$A$1"})
    d = ca.comparar(ref, sem, set())
    check("CA07-texto: nome removido sem declaração dá uma diferença",
          len(d) == 1 and d[0]["aba"] == "" and d[0]["cel"] == "n_b" and d[0]["ref"] == "A!$B$2"
          and d[0]["nova"] is None, str(d))
    check("CA07-texto: nome removido declarado não dá diferença",
          ca.comparar(ref, sem, set(), nomes_removidos={"n_b"}) == [])

    # nome novo
    com = montar(t / "com.xlsx", BASE, {"n_a": "A!$A$1", "n_b": "A!$B$2", "n_c": "A!$C$3"})
    d = ca.comparar(ref, com, set())
    check("CA07-texto: nome novo sem declaração dá uma diferença",
          len(d) == 1 and d[0]["cel"] == "n_c" and d[0]["ref"] is None and d[0]["nova"] == "A!$C$3", str(d))
    check("CA07-texto: nome novo declarado não dá diferença", ca.comparar(ref, com, set(), nomes_novos={"n_c"}) == [])

    # nome que mudou de destino
    mud = montar(t / "mud.xlsx", BASE, {"n_a": "A!$A$2", "n_b": "A!$B$2"})
    d = ca.comparar(ref, mud, set())
    check("CA07-texto: nome com destino alterado dá uma diferença",
          len(d) == 1 and d[0]["cel"] == "n_a" and d[0]["ref"] == "A!$A$1" and d[0]["nova"] == "A!$A$2", str(d))

    check("CA07-texto: nome com destino alterado e declarado como removido ou novo ainda dá diferença",
          len(ca.comparar(ref, mud, set(), nomes_removidos={"n_a"})) == 1
          and len(ca.comparar(ref, mud, set(), nomes_novos={"n_a"})) == 1)

    # tipo conta: 1 -> TRUE e 5 -> 5.0
    tr = montar(t / "tr.xlsx", {"A": {"A1": 1}}, None)
    bo = montar(t / "bo.xlsx", {"A": {"A1": True}}, None)
    fl = com_decimal(tr, t / "fl.xlsx")
    check("CA07-texto: 1 para TRUE dá diferença", len(ca.comparar(tr, bo, set())) == 1)
    check("CA07-texto: 1 para 1.0 dá diferença", len(ca.comparar(tr, fl, set())) == 1)
    c5 = montar(t / "c5.xlsx", {"A": {"A1": 5}}, None)
    c5f = com_decimal(c5, t / "c5f.xlsx")
    check("CA07-texto: 5 para 5.0 dá diferença", len(ca.comparar(c5, c5f, set())) == 1)
    check("CA07-texto: mesmo valor e mesmo tipo não dá diferença", ca.comparar(c5, c5, set()) == [])

    # nomes de escopo de aba
    ab_r = montar(t / "abr.xlsx", BASE, None, {"A": {"loc": "A!$A$1"}})
    ab_i = montar(t / "abi.xlsx", BASE, None, {"A": {"loc": "A!$A$1"}})
    ab_s = montar(t / "abs.xlsx", BASE, None, None)
    ab_m = montar(t / "abm.xlsx", BASE, None, {"A": {"loc": "A!$B$2"}})
    check("CA07-texto: nome de aba igual dá []", ca.comparar(ab_r, ab_i, set()) == [])
    d = ca.comparar(ab_r, ab_s, set())
    check("CA07-texto: nome de aba removido sem declaração dá uma diferença",
          len(d) == 1 and d[0]["aba"] == "A" and d[0]["cel"] == "loc" and d[0]["ref"] == "A!$A$1"
          and d[0]["nova"] is None, str(d))
    check("CA07-texto: nome de aba removido declarado como '<aba>!<nome>' não dá diferença",
          ca.comparar(ab_r, ab_s, set(), nomes_removidos={"A!loc"}) == [])
    check("CA07-texto: nome de aba novo sem declaração dá diferença e declarado não",
          len(ca.comparar(ab_s, ab_r, set())) == 1 and ca.comparar(ab_s, ab_r, set(), nomes_novos={"A!loc"}) == [])
    check("CA07-texto: nome de aba com destino alterado dá diferença mesmo declarado",
          len(ca.comparar(ab_r, ab_m, set(), nomes_removidos={"A!loc"}, nomes_novos={"A!loc"})) == 1)

    # aba nova: uma diferença por célula
    nab = dict(BASE)
    nab["C"] = {"A1": 1, "A2": 2, "B1": "=A1+A2"}
    nova = montar(t / "aba.xlsx", nab, {"n_a": "A!$A$1", "n_b": "A!$B$2"})
    d = ca.comparar(ref, nova, set())
    check("CA07-texto: aba nova dá uma diferença por célula",
          sorted((x["aba"], x["cel"]) for x in d) == [("C", "A1"), ("C", "A2"), ("C", "B1")]
          and all(x["ref"] is None for x in d), str(d))
    # aba removida
    d = ca.comparar(nova, ref, set())
    check("CA07-texto: aba removida dá uma diferença por célula",
          len(d) == 3 and all(x["nova"] is None for x in d), str(d))

    # tag
    caminho = "excel/FSAE_EV_Suspension_Fase1_V4_4.xlsx"
    p = ca.ler_ref_da_tag("v4.4", caminho, t)
    esperado = subprocess.run(["git", "rev-parse", f"v4.4:{caminho}"], cwd=RAIZ, capture_output=True, text=True,
                              check=True).stdout.strip()
    check("CA07-texto: ler_ref_da_tag extrai o arquivo e o SHA do blob confere",
          p.is_file() and p.parent == t and ca.sha_blob(p) == esperado, f"{p.name} {esperado[:10]}")
    check("CA07-texto: a referência da tag abre e compara igual a si mesma",
          ca.comparar(p, p, set()) == [])

    # adulterado
    adult = t / "adulterado.xlsx"
    adult.write_bytes(p.read_bytes() + b"x")
    try:
        ca.conferir_sha(adult, esperado)
        recusou = False
    except ValueError:
        recusou = True
    check("CA07-texto: arquivo adulterado é recusado", recusou)
    check("CA07-texto: arquivo íntegro passa em conferir_sha", ca.conferir_sha(p, esperado) is None)

print("\n--- Resumo ---")
n_pass = sum(1 for _, s, _ in results if s == "PASS")
n_fail = sum(1 for _, s, _ in results if s == "FAIL")
print(f"{n_pass} PASS, {n_fail} FAIL, de {len(results)} testes")
if n_fail > 0:
    raise SystemExit(1)
