"""
Contador por Origem (incremento 9, parte 9b, TC-ORG-001): quantas entradas da planilha estão em cada Origem.

Serve para acompanhar a entrada dos dados do T11: cada dado novo troca "? A confirmar" ou "Dado de outro carro" por
"Dado do T11", e a contagem mostra quanto falta. Lê só os nomes definidos `org_*` (célula de Origem de cada entrada) e o
texto das células; nada é recalculado nem salvo.

Entrada de cada `org_*`: a célula de valor da mesma linha (coluna B), conferida contra o conjunto de células de entrada
da planilha (`aba_curva.celulas_de_entrada_v43()`, que a V4.4 reaproveita em `viva.py`). Na 10_TIRE, a Origem da linha 84
cobre o bloco B86:B175, e a entrada é a própria célula I84.
"""

from __future__ import annotations

import re

VAZIA = "(vazia)"

# Nomes `org_*` cuja célula não é entrada com Origem na V4.4: o teste exige exatamente este conjunto, para que um nome
# novo fora das entradas apareça como falha em vez de entrar na contagem sem ninguém ver.
ORIGENS_FORA_DAS_ENTRADAS = frozenset({
    "org_16_raio_do_skidpad_r",   # E9 é fórmula (pior origem do R da 24_CURVA), não escolha de quem preenche
    "org_10_sistema_de_eixos_do_arquivo_declarado_sa",   # metadado do .tir: a coluna I está vazia e não tem Origem
    "org_10_lado_da_roda_l_esquerda_r_direita",          # idem
    "org_10_epsilon_guarda_de_divisao_por_zero_em_bx",   # I176 traz uma nota de implementação, não uma Origem
})

_REF = re.compile(r"'?([^'!]+)'?!\$([A-Z]+)\$(\d+)$")


def _alvo(nome_definido) -> tuple[str, str, int]:
    m = _REF.match(nome_definido.attr_text)
    if m is None:
        raise ValueError(f"nome definido sem célula única: {nome_definido.attr_text}")
    return m.group(1), m.group(2), int(m.group(3))


def _celulas_de_entrada() -> set[tuple[str, str]]:
    from aba_curva import celulas_de_entrada_v43
    return celulas_de_entrada_v43()


def celulas_com_origem(wb, entradas: set[tuple[str, str]] | None = None) -> list[tuple[str, str, str]]:
    """(aba, célula de entrada, nome da célula de Origem) de cada entrada com Origem da planilha `wb`, ordenado pelo nome.
    `entradas` é o conjunto de células de entrada da versão (padrão: o da V4.3 e V4.4; a V5.0 passa
    `aba_curva.celulas_de_entrada_v50()`)."""
    if entradas is None:
        entradas = _celulas_de_entrada()
    saida = []
    for nome in sorted(k for k in wb.defined_names if k.startswith("org_")):
        aba, col, lin = _alvo(wb.defined_names[nome])
        if (aba, f"{col}{lin}") not in entradas:
            continue                                   # Origem de célula calculada ou de metadado: fora do contador
        entrada = f"B{lin}" if (aba, f"B{lin}") in entradas else f"{col}{lin}"
        saida.append((aba, entrada, nome))
    return saida


def valores_de_origem(wb, triplas: list[tuple[str, str, str]] | None = None) -> dict[str, object]:
    """Nome da célula de Origem -> texto que está nela (None se vazia)."""
    if triplas is None:
        triplas = celulas_com_origem(wb)
    out = {}
    for _, _, nome in triplas:
        aba, col, lin = _alvo(wb.defined_names[nome])
        out[nome] = wb[aba][f"{col}{lin}"].value
    return out


def contar(valores: dict[str, object]) -> dict[str, int]:
    """Quantas entradas há em cada Origem. Chave = texto da Origem; vazio ou None contam em "(vazia)"."""
    out: dict[str, int] = {}
    for v in valores.values():
        chave = v.strip() if isinstance(v, str) and v.strip() else VAZIA
        out[chave] = out.get(chave, 0) + 1
    return out


if __name__ == "__main__":
    import sys

    import openpyxl
    caminho = sys.argv[1] if len(sys.argv) > 1 else "excel/FSAE_EV_Suspension_Fase1_V4_4.xlsx"
    planilha = openpyxl.load_workbook(caminho)
    cont = contar(valores_de_origem(planilha))
    for k, n in sorted(cont.items(), key=lambda kv: -kv[1]):
        print(f"{n:4d}  {k}")
    print(f"{sum(cont.values()):4d}  total")
