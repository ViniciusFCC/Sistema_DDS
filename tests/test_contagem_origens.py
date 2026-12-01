"""
Teste do contador por Origem (incremento 9, parte 9b, Task 13; roteiro de entrada do T11).
TC-ORG-001: na V4.4 de excel/ (aberta só para leitura, nunca salva), (a) cada nome `org_*` ou tem uma célula de entrada
correspondente nas células de entrada da V4.4, ou é uma das quatro exceções conhecidas (Origem de célula calculada ou de
metadado do .tir); (b) a soma das contagens por Origem = número de entradas com Origem; (c) nenhum texto fora da lista
`Origens` (00_README A43:A48), a não ser "(vazia)". As Origens são constantes de texto: não há recálculo.
Roda como script: uv run python -X utf8 tests/test_contagem_origens.py
"""
import os
import sys

import openpyxl

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "python"))
import aba_curva                     # noqa: E402  (células de entrada da V4.3, que a V4.4 reaproveita: viva.py)
import contagem_origens as co        # noqa: E402

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
V44 = os.path.join(RAIZ, "excel", "FSAE_EV_Suspension_Fase1_V4_4.xlsx")

results = []


def check(name, condition, detail=""):
    status = "PASS" if condition else "FAIL"
    results.append((name, status, detail))
    print(f"[{status}] {name}  {detail}")


# --- contar(): comportamento isolado, valores SINTÉTICOS -------------------------------------------------------------
c = co.contar({"a": "X", "b": "X", "c": None, "d": "", "e": "Y"})
unit_ok = c == {"X": 2, "Y": 1, co.VAZIA: 2}

# --- TC-ORG-001 --------------------------------------------------------------------------------------------------------
wb = openpyxl.load_workbook(V44)
entradas = aba_curva.celulas_de_entrada_v43()
lista = [wb["00_README"][f"A{r}"].value for r in range(43, 49)]
nomes_org = sorted(k for k in wb.defined_names if k.startswith("org_"))

triplas = co.celulas_com_origem(wb)
nomes_triplas = {t[2] for t in triplas}
fora = set(nomes_org) - nomes_triplas
a_ok = (all((aba, cel) in entradas for aba, cel, _ in triplas)
        and len(nomes_triplas) == len(triplas)
        and fora == co.ORIGENS_FORA_DAS_ENTRADAS
        and len(nomes_org) > 0)

valores = co.valores_de_origem(wb, triplas)
cont = co.contar(valores)
b_ok = sum(cont.values()) == len(triplas) == len(valores)

c_ok = all(k in lista or k == co.VAZIA for k in cont)

check("TC-ORG-001", unit_ok and a_ok and b_ok and c_ok,
      f"unit={unit_ok} a(entrada de cada org_*; fora={sorted(fora)})={a_ok} b(soma {sum(cont.values())} de {len(triplas)} "
      f"entradas)={b_ok} c(lista)={c_ok} contagem={cont}")

n_pass = sum(1 for _, s, _ in results if s == "PASS")
n_fail = len(results) - n_pass
print(f"{n_pass} PASS, {n_fail} FAIL, de {len(results)} testes")
sys.exit(1 if n_fail else 0)
