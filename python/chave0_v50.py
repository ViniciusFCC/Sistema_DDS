"""Reescrita do bloco B-CHAVE0 da V5.0 (incremento 9): a forma única do Ackermann e do Fx exigido (a da V4.3, chave = 1).

Funções puras sobre o texto das fórmulas, usadas pelo `passe_estrutura` de `gerar_v5_0.py` e pela prévia
`tools/previa_v5_0.py` (que mostra ao usuário o que o passe faz). Regras (exatas com a chave em 1, o padrão da V4.4):
1. `AND(..., chave=1, ...)` perde o termo `chave=1`; um `AND(OR(...))` que sobra vira o próprio `OR(...)`.
2. `IF(chave=1, A, B)` vira `A` (entre parênteses quando o vizinho é um operador). O ramo B (forma da V4.2) sai.
3. Células feitas à mão: B11 e B12 da 24_CURVA ficam vazias, como B9:F10; B37 da 24_CURVA e B48 do 14_DASHBOARD ganham
   o texto novo.
"""
from __future__ import annotations

import hashlib
import re
from collections import Counter
from pathlib import Path

from openpyxl.formula.tokenizer import Tokenizer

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
