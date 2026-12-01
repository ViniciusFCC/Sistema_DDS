"""
Testes do módulo regulamento (regulamento 2027 como dado, incremento 9, Task 5).
TC-REG-001: o CSV data/regulamento.csv tem fonte completa em toda linha e as chaves batem com a nota de fontes.
TC-REG-002: ler() recusa chave repetida e valor numérico com vírgula decimal.
Roda como script: uv run python -X utf8 tests/test_regulamento.py
Os CSVs inválidos do TC-REG-002 são montados num diretório temporário; data/ não é tocado.
"""
import csv
import re
import tempfile
from pathlib import Path

import regulamento as rg

RAIZ = Path(__file__).resolve().parent.parent
NOTA = RAIZ / "docs" / "regulamento" / "fontes-2027.md"
CABECALHO = "chave,valor,unidade,documento,edicao,regra,pagina,status\n"
LINHA_OK = "k_a,15.25,m,Doc,V1,D.1,10,FINAL\n"

results = []


def check(name, condition, detail=""):
    status = "PASS" if condition else "FAIL"
    results.append((name, status, detail))
    print(f"[{status}] {name}  {detail}")


def chaves_da_nota(caminho):
    """Chaves = primeira coluna entre crases das linhas de tabela da seção '## Chaves' (até o próximo '## ')."""
    chaves, dentro = set(), False
    for linha in caminho.read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            dentro = linha.strip() == "## Chaves"
            continue
        if dentro:
            m = re.match(r"^\| `([a-z0-9_]+)` ", linha)
            if m:
                chaves.add(m.group(1))
    return chaves


def levanta_valueerror(conteudo):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "r.csv"
        p.write_text(conteudo, encoding="utf-8", newline="")
        try:
            rg.ler(p)
        except ValueError:
            return True
        return False


# --- TC-REG-001 ---------------------------------------------------------------------------------------------------
with open(rg.CSV, encoding="utf-8", newline="") as f:
    linhas = list(csv.DictReader(f))
chaves_csv = [l["chave"] for l in linhas]
campos_ok = all(l[c] and l[c].strip() for l in linhas for c in ("documento", "edicao", "regra", "pagina"))
status_ok = all(l["status"] in ("PROVISÓRIO", "FINAL") for l in linhas)
na_nota = chaves_da_nota(NOTA)
chaves_ok = set(chaves_csv) == na_nota and len(chaves_csv) == len(set(chaves_csv)) and len(na_nota) > 0
lidas = rg.ler()
ler_ok = set(lidas) == set(chaves_csv) and rg.valor("skidpad_diametro_interno_m") == lidas["skidpad_diametro_interno_m"].valor
check("TC-REG-001 CSV com fonte completa, status no vocabulário e chaves iguais às da nota",
      bool(linhas) and campos_ok and status_ok and chaves_ok and ler_ok,
      f"{len(linhas)} linhas; só no CSV={sorted(set(chaves_csv) - na_nota)}; só na nota={sorted(na_nota - set(chaves_csv))}")

# --- TC-REG-002 ---------------------------------------------------------------------------------------------------
repetida = levanta_valueerror(CABECALHO + LINHA_OK + LINHA_OK)
virgula = levanta_valueerror(CABECALHO + '"k_b","15,25",m,Doc,V1,D.1,10,FINAL\n')
nao_numerico = levanta_valueerror(CABECALHO + "k_c,abc,m,Doc,V1,D.1,10,FINAL\n")
status_ruim = levanta_valueerror(CABECALHO + "k_d,1.0,m,Doc,V1,D.1,10,RASCUNHO\n")
bom = not levanta_valueerror(CABECALHO + LINHA_OK + 'k_t,"texto, com vírgula",texto,Doc,V1,D.1,10,FINAL\n')
check("TC-REG-002 ler() recusa chave repetida e vírgula decimal (e aceita texto livre)",
      repetida and virgula and nao_numerico and status_ruim and bom,
      f"repetida={repetida}, vírgula={virgula}, não numérico={nao_numerico}, status={status_ruim}, válido aceito={bom}")

print("\n--- Resumo ---")
n_pass = sum(1 for _, s, _ in results if s == "PASS")
n_fail = sum(1 for _, s, _ in results if s == "FAIL")
print(f"{n_pass} PASS, {n_fail} FAIL, de {len(results)} testes")
if n_fail > 0:
    raise SystemExit(1)
