"""Pré-visualização do bloco B-CHAVE0 da V5.0 (incremento 9, Task 15), sem gerar a planilha.

Lê a V4.4 de `excel/` (só leitura: o SHA-256 é conferido antes e depois; nada é salvo) e aplica a cada fórmula que lê as
chaves h2v (24_CURVA B9) e h9v (24_CURVA B10) a reescrita para a forma única, a da V4.3 (chave = 1). As funções
`forma_unica`, `NOVAS_B_CHAVE0` e `CELULAS_LIMPAS` são o rascunho do que o `passe_estrutura` da 9c (Task 17) vai aplicar.

Regras da reescrita (exatas quando a chave vale 1, o padrão da V4.4):
1. `AND(..., chave=1, ...)` perde o termo `chave=1` (AND(x, VERDADEIRO, y) = AND(x, y)). Um `AND(OR(...))` que sobra
   com um argumento só vira o próprio `OR(...)`.
2. `IF(chave=1, A, B)` vira `A` (entre parênteses quando o vizinho é um operador). O ramo B (forma da V4.2) sai.
3. Células feitas à mão: B11 e B12 da 24_CURVA (verificações das chaves) ficam vazias, como B9:F10; B37 da 24_CURVA e
   B48 do 14_DASHBOARD ganham o texto novo em `NOVAS_B_CHAVE0`. As linhas não são apagadas, para nenhum endereço mudar.

A conferência de valor (zero diferença contra a V4.4 com as chaves em 1) é o TC-WB50-005, na 9c; aqui a ferramenta só
confere a forma: nenhuma fórmula reescrita ainda cita uma chave, toda fórmula nova passa pelo `Tokenizer` do openpyxl, e
o número de usos por regra fecha com o número de citações das chaves.

Uso: uv run python -X utf8 tools/previa_v5_0.py [--saida docs/inc9/previa-b-chave0.md]
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl
from openpyxl.formula.tokenizer import Tokenizer

RAIZ = Path(__file__).resolve().parents[1]
V44 = RAIZ / "excel" / "FSAE_EV_Suspension_Fase1_V4_4.xlsx"

CHAVE_H2V = "ent_24_chave_h2v_forma_do_ackermann"
CHAVE_H9V = "ent_24_chave_h9v_forma_do_fx_exigido"
CHAVES = (CHAVE_H2V, CHAVE_H9V)

# Os 8 nomes que saem: os 6 das chaves (C3 da spec) e os 2 das verificações das chaves, que perdem o objeto.
NOMES_REMOVIDOS = (
    "ent_24_chave_h2v_forma_do_ackermann", "org_24_chave_h2v_forma_do_ackermann", "fte_24_chave_h2v_forma_do_ackermann",
    "ent_24_chave_h9v_forma_do_fx_exigido", "org_24_chave_h9v_forma_do_fx_exigido", "fte_24_chave_h9v_forma_do_fx_exigido",
    "res_24_verificacao_chave_h2v_deve_ser_0_ou_1", "res_24_verificacao_chave_h9v_deve_ser_0_ou_1",
)
# Células que ficam vazias (valor, unidade, EDR, Origem e Fonte das chaves; rótulo e fórmula das verificações).
CELULAS_LIMPAS = tuple(("24_CURVA", f"{c}{r}") for r in (9, 10, 11, 12) for c in "ABCDEF")

NOVAS_B_CHAVE0 = {
    ("24_CURVA", "B37"): ('=IF(res_24_verificacao_fator_da_faixa_do_neutro<>"-",res_24_verificacao_fator_da_faixa_do_neutro,'
                         'res_24_verificacao_geometria_do_centro_da_curva)'),
}
# B48 do 14_DASHBOARD: troca só o IF interno das chaves por um texto fixo; o resto (o R usado) não muda.
TEXTO_B48 = ('"Ackermann com o centro da curva no eixo traseiro e Fx por arrasto induzido (forma única desde a V5.0, '
             'EDR-076; as chaves h2v e h9v da V4.3 saíram)"')
ROTULO_A48 = "Formas de Ackermann e Fx (24_CURVA)"


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def _fecha(f: str, i: int) -> int:
    """Índice do ')' que fecha o '(' em f[i], pulando textos entre aspas."""
    nivel, j, aspas = 0, i, False
    while j < len(f):
        ch = f[j]
        if ch == '"':
            aspas = not aspas
        elif not aspas:
            if ch == "(":
                nivel += 1
            elif ch == ")":
                nivel -= 1
                if nivel == 0:
                    return j
        j += 1
    raise ValueError(f"parêntese sem par em {f[:80]}")


def _args(f: str, i: int, j: int) -> list[str]:
    """Argumentos de nível 1 entre f[i] = '(' e f[j] = ')'."""
    out, nivel, aspas, ini = [], 0, False, i + 1
    for k in range(i + 1, j):
        ch = f[k]
        if ch == '"':
            aspas = not aspas
        elif not aspas:
            if ch == "(":
                nivel += 1
            elif ch == ")":
                nivel -= 1
            elif ch == "," and nivel == 0:
                out.append(f[ini:k])
                ini = k + 1
    out.append(f[ini:j])
    return out


def _termo_chave(a: str) -> bool:
    return a.strip() in (f"{CHAVE_H2V}=1", f"{CHAVE_H9V}=1")


def forma_unica(f: str, uso: Counter | None = None) -> str:
    """Reescreve a fórmula f para a forma única (chaves em 1). `uso` conta as regras aplicadas."""
    uso = uso if uso is not None else Counter()
    # Regra 1: termos chave=1 dentro de AND(...), do mais interno para fora (reinicia a busca a cada troca).
    while True:
        feito = False
        for m in re.finditer(r"AND\(", f):
            i = m.end() - 1
            j = _fecha(f, i)
            args = _args(f, i, j)
            resto = [a for a in args if not _termo_chave(a)]
            if len(resto) == len(args):
                continue
            uso["AND sem o termo da chave"] += len(args) - len(resto)
            if not resto:
                novo = "TRUE"
            elif len(resto) == 1 and resto[0].strip().startswith("OR("):
                novo = resto[0]
                uso["AND de um só OR desfeito"] += 1
            else:
                novo = "AND(" + ",".join(resto) + ")"
            f = f[:m.start()] + novo + f[j + 1:]
            feito = True
            break
        if not feito:
            break
    # Regra 2: IF(chave=1, A, B) -> A.
    while True:
        m = re.search(r"IF\((" + "|".join(CHAVES) + r")=1,", f)
        if not m:
            break
        i = m.start() + 2
        j = _fecha(f, i)
        args = _args(f, i, j)
        if len(args) != 3:
            raise ValueError(f"IF da chave com {len(args)} argumentos: {f[:120]}")
        a = args[1]
        antes = f[m.start() - 1] if m.start() > 0 else "="
        depois = f[j + 1] if j + 1 < len(f) else ")"
        # Sem parênteses só quando o IF é um argumento inteiro ou a fórmula inteira: antes "=", "(" ou ",", e depois ")"
        # ou ",". Qualquer operador vizinho (inclusive +, −, & e comparações) pede parênteses se A tiver operador
        # (revisão do PR #47: "IF(c,a>b,0)+1" não pode virar "a>b+1").
        solto = (antes in "(," or (antes == "=" and m.start() <= 1)) and depois in "),"
        precisa = not solto and re.search(r"[+\-*/&^<>=]", a)
        f = f[:m.start()] + (f"({a})" if precisa else a) + f[j + 1:]
        uso["IF da chave pelo ramo 1"] += 1
    return f


# Autoteste da reescrita (revisão do PR #47): textos com aspas, COUNTIF, AND aninhado, precedência e as duas chaves.
# Roda antes de cada prévia; a prova de valor contra o Excel é o TC-WB50-005, na 9c.
_H2, _H9 = CHAVE_H2V, CHAVE_H9V
CASOS_AUTOTESTE = (
    (f'=IF({_H9}=1,"a,b)",C1)', '="a,b)"'),
    (f'=IF({_H9}=1,"diz ""oi)""",C1)', '="diz ""oi)"""'),
    (f'=COUNTIF(A1:A9,"<>"&B1)+IF({_H9}=1,1,0)', '=COUNTIF(A1:A9,"<>"&B1)+1'),
    (f'=IF(AND(COUNTIF(A1:A9,"x")>0,{_H9}=1),1,2)', '=IF(AND(COUNTIF(A1:A9,"x")>0),1,2)'),
    (f'=AND(AND({_H9}=1,X1),Y1)', '=AND(AND(X1),Y1)'),
    (f'=IF(AND({_H9}=1),1,2)', '=IF(TRUE,1,2)'),
    (f'=AND({_H9}=1,OR(A1,B1))*2', '=OR(A1,B1)*2'),
    (f'=IF({_H9}=1,"a"&"b","c")+1', '=("a"&"b")+1'),
    (f'=IF({_H9}=1,A1>B1,0)+1', '=(A1>B1)+1'),
    (f'=X1=IF({_H9}=1,A1=B1,0)', '=X1=(A1=B1)'),
    (f'=IF({_H2}=1,IF({_H9}=1,A1,B1),C1)', '=A1'),
    (f'=IF({_H9}=1,A1+B1,0)', '=A1+B1'),
    (f'=SUM(IF({_H9}=1,A1+B1,0),C1)', '=SUM(A1+B1,C1)'),
)


def autoteste() -> list[str]:
    """Falhas da reescrita nos casos dirigidos (lista vazia = tudo certo)."""
    falhas = []
    for entrada, esperado in CASOS_AUTOTESTE:
        uso: Counter = Counter()
        saida = forma_unica(entrada, uso)
        citacoes = sum(entrada.count(c) for c in CHAVES)
        regras = uso["AND sem o termo da chave"] + uso["IF da chave pelo ramo 1"]
        if saida != esperado or regras != citacoes:
            falhas.append(f"{entrada} -> {saida} (esperado {esperado}; regras {regras}, citações {citacoes})")
    try:
        forma_unica(f"=IF({_H9}=1,1)")
        falhas.append("IF da chave com 2 argumentos não levantou ValueError")
    except ValueError:
        pass
    return falhas


def _b48(f: str) -> str:
    m = re.search(r"IF\(AND\(" + CHAVE_H2V + "=1," + CHAVE_H9V + r"=1\),", f)
    if not m:
        raise ValueError("B48: o IF das chaves não foi achado")
    j = _fecha(f, m.start() + 2)
    return f[:m.start()] + TEXTO_B48 + f[j + 1:]


def _valida(f: str) -> None:
    Tokenizer(f)  # levanta erro se a fórmula não tokeniza
    if f.count("(") != f.count(")"):
        raise ValueError(f"parênteses desbalanceados: {f[:120]}")


def previa(caminho: Path = V44) -> dict:
    h0 = sha256(caminho)
    wb = openpyxl.load_workbook(caminho, data_only=False)
    nomes = {nm: dn.attr_text for nm, dn in wb.defined_names.items()}
    formulas: dict[tuple[str, str], str] = {}
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and c.value.startswith("="):
                    formulas[(ws.title, c.coordinate)] = c.value
    textos = {k: wb[k[0]][k[1]].value for k in CELULAS_LIMPAS}
    rotulo_a48 = wb["14_DASHBOARD"]["A48"].value
    chaves_v44 = (wb["24_CURVA"]["B9"].value, wb["24_CURVA"]["B10"].value)
    wb.close()
    # A reescrita IF(chave=1, A, B) -> A só preserva o valor com as chaves em 1 (revisão do PR #47).
    if any(v != 1 for v in chaves_v44):
        raise SystemExit(f"ERRO: as chaves da V4.4 (24_CURVA B9 e B10) valem {chaves_v44}, não 1; a forma única não "
                         "reproduziria a V4.4")
    if sha256(caminho) != h0:
        raise SystemExit("ERRO: a V4.4 mudou durante a leitura")

    citacoes = sum(f.count(k) for f in formulas.values() for k in CHAVES)
    uso: Counter = Counter()
    mudadas: dict[tuple[str, str], tuple[str, str]] = {}
    for k, f in formulas.items():
        if not any(c in f for c in CHAVES):
            continue
        if k in CELULAS_LIMPAS:
            mudadas[k] = (f, "")
            uso["célula esvaziada (verificação)"] += sum(f.count(c) for c in CHAVES)
            continue
        if k == ("14_DASHBOARD", "B48"):
            novo = _b48(f)
            uso["B48: texto fixo no lugar do IF das chaves"] += sum(f.count(c) for c in CHAVES)
        else:
            novo = forma_unica(f, uso)
        if any(c in novo for c in CHAVES):
            raise ValueError(f"{k}: a chave continua na fórmula nova")
        _valida(novo)
        mudadas[k] = (f, novo)
    for k, novo in NOVAS_B_CHAVE0.items():
        _valida(novo)
        mudadas[k] = (formulas[k], novo)
    for k in CELULAS_LIMPAS:
        if k not in mudadas and textos[k] is not None:
            mudadas[k] = (str(textos[k]), "")
    # Cada citação das chaves cai em exatamente uma regra ("AND de um só OR desfeito" não é citação; revisão do PR #47).
    soma = sum(v for k, v in uso.items() if k != "AND de um só OR desfeito")
    if soma != citacoes:
        raise SystemExit(f"ERRO: as regras somam {soma} usos para {citacoes} citações das chaves")

    # Dependências: nomes que a V4.4 lê e que deixam de ser lidos depois da reescrita.
    depois = {k: (mudadas[k][1] if k in mudadas else f) for k, f in formulas.items()}

    def lidos(fs):
        cont = Counter()
        for f in fs:
            for t in set(re.findall(r"\b[a-z]{3}_\d+[a-z]?_\w+", f)):
                cont[t] += 1
        return cont

    antes_l, depois_l = lidos(formulas.values()), lidos(depois.values())
    orfaos = sorted(n for n in antes_l if n in nomes and n not in NOMES_REMOVIDOS and depois_l.get(n, 0) == 0)
    return {"sha": h0, "citacoes": citacoes, "uso": uso, "mudadas": mudadas, "orfaos": orfaos,
            "lidos_antes": antes_l, "nomes": nomes, "rotulo_a48": rotulo_a48}


def _grupos(mudadas):
    g = defaultdict(list)
    for (aba, cel), (a, n) in mudadas.items():
        col = re.match(r"[A-Z]+", cel).group(0)
        g[(aba, col)].append((int(cel[len(col):]), a, n))
    return g


def markdown(r: dict) -> str:
    md = []
    w = md.append
    w("# Prévia do bloco B-CHAVE0 da V5.0 (gerada, não editar à mão)")
    w("")
    w(f"Gerada por `tools/previa_v5_0.py` a partir de `excel/FSAE_EV_Suspension_Fase1_V4_4.xlsx` (SHA-256 `{r['sha']}`, "
      "só lida). Nenhuma planilha foi gerada; o passe de estrutura da 9c aplica estas mesmas funções.")
    w("")
    n_f = sum(1 for a, n in r["mudadas"].values() if a.startswith("="))
    w(f"- Fórmulas da V4.4 que citam as chaves: {n_f - len(NOVAS_B_CHAVE0)} (mais a B37 da 24_CURVA, que lê as "
      f"verificações). Citações das chaves: {r['citacoes']}.")
    w("- Usos de cada regra (cada citação da chave cai em exatamente uma):")
    for k, v in sorted(r["uso"].items()):
        w(f"  - {k}: {v}")
    w(f"- Nomes que saem ({len(NOMES_REMOVIDOS)}): " + ", ".join(f"`{n}`" for n in NOMES_REMOVIDOS))
    w("- Nomes que deixam de ser lidos por alguma fórmula: " +
      (", ".join(f"`{n}` (lido por {r['lidos_antes'][n]} fórmulas na V4.4)" for n in r["orfaos"]) or "nenhum"))
    w(f"- 14_DASHBOARD A48 (rótulo): `{r['rotulo_a48']}` → `{ROTULO_A48}`")
    w("")
    w("## Células feitas à mão (texto anterior e novo completos)")
    w("")
    g = _grupos(r["mudadas"])
    for (aba, col), itens in sorted(g.items()):
        if aba.startswith(("17_", "18_", "19_", "20")):
            continue
        for lin, a, n in sorted(itens):
            w(f"### {aba}!{col}{lin}")
            w("")
            w("Anterior:")
            w("")
            w("```text\n" + a + "\n```")
            w("")
            w("Nova:" if n else "Nova: (vazia)")
            if n:
                w("")
                w("```text\n" + n + "\n```")
            w("")
    w("## Grades (17_EQ_PAR, 18_EQ_PAR_FINA, 19_EQ_LINEAR, 20a a 20d_TROCA)")
    w("")
    w("Uma linha por coluna: as células da coluna seguem o mesmo modelo (o número da linha muda). O exemplo completo vem "
      "logo abaixo da tabela, um por modelo de reescrita.")
    w("")
    w("| Aba | Coluna | Células | Linhas | Citações da chave por célula |")
    w("|---|---|---|---|---|")
    exemplos = {}
    for (aba, col), itens in sorted(g.items()):
        if not aba.startswith(("17_", "18_", "19_", "20")):
            continue
        lins = [x[0] for x in itens]
        cit = Counter(sum(a.count(c) for c in CHAVES) for _, a, _ in itens)
        w(f"| {aba} | {col} | {len(itens)} | {min(lins)} a {max(lins)} | "
          + ", ".join(f"{k} ({v})" for k, v in sorted(cit.items())) + " |")
        a, n = itens[0][1], itens[0][2]
        assinatura = (a.count("IF(" + CHAVE_H9V), a.count("AND(" + CHAVE_H9V), "," + CHAVE_H9V + "=1" in a)
        exemplos.setdefault(assinatura, (f"{aba}!{col}{itens[0][0]}", a, n))
    w("")
    for cel, a, n in exemplos.values():
        w(f"### Exemplo: {cel}")
        w("")
        w("```text\nAnterior: " + a + "\nNova:     " + n + "\n```")
        w("")
    return "\n".join(md) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--saida", type=Path, default=RAIZ / "docs" / "inc9" / "previa-b-chave0.md")
    a = ap.parse_args()
    falhas = autoteste()
    if falhas:
        print("ERRO no autoteste da reescrita:\n  " + "\n  ".join(falhas), file=sys.stderr)
        return 1
    print(f"autoteste da reescrita: {len(CASOS_AUTOTESTE) + 1} casos OK")
    if not V44.exists():
        print(f"RECUSADO: falta {V44}", file=sys.stderr)
        return 2
    r = previa()
    a.saida.write_text(markdown(r), encoding="utf-8", newline="\n")
    print(f"fórmulas mudadas: {len(r['mudadas'])}; citações: {r['citacoes']}; usos: {dict(r['uso'])}; "
          f"órfãos: {r['orfaos']}")
    print(f"relatório: {a.saida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
