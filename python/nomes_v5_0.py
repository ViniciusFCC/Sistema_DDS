"""Nomes da V5.0 (incremento 9, parte 9c, Task 16; EDR-076; regra de nomes do EDR-058).

`NOMES_V50` são os nomes novos, uma tupla literal por nome (como `nomes_v4_4.NOMES_V44`); `data/nomes_V5_0.csv` tem de ser
exatamente esta tabela (`conferir_tabela`). Cada nome novo aponta para uma célula criada por um bloco aprovado do
`gerar_v5_0.py` (a célula é vazia na V4.4 ou nova). `REMOVIDOS_V50` são os 8 nomes que saem com o bloco B-CHAVE0: os 6
das chaves h2v e h9v (24_CURVA B9 e B10: valor, Origem e Fonte) e os 2 das verificações das chaves (B11 e B12).

Regra do nome: `<papel>_<aba2>_<slug do rótulo da coluna A>`; papel `ent` (entrada digitada), `org` (Origem da entrada), `fte`
(Fonte da entrada) ou `res` (fórmula ou constante do gerador, que a equipe não digita). Os blocos de física acrescentam
as suas tuplas aqui (cada tupla traz o rótulo da coluna A, que é o texto exato da célula).
"""
from __future__ import annotations

from nomes_v4_0 import NOME_VALIDO, Nome, parece_referencia
from chave0_v50 import NOMES_REMOVIDOS

REMOVIDOS_V50: frozenset[str] = frozenset(NOMES_REMOVIDOS)

NOMES_V50: list[Nome] = []


def acrescentar(nomes: list[Nome]) -> None:
    """Usado pelos módulos dos blocos ao importar: acrescenta nomes novos à tabela (recusa repetido ou inválido)."""
    existentes = {n.nome for n in NOMES_V50}
    for n in nomes:
        if n.nome in existentes:
            raise ValueError(f"nome repetido na tabela da V5.0: {n.nome}")
        if not NOME_VALIDO.fullmatch(n.nome) or parece_referencia(n.nome):
            raise ValueError(f"nome inválido para o Excel: {n.nome!r}")
        existentes.add(n.nome)
        NOMES_V50.append(n)


def conferir_tabela(tabela: list) -> None:
    """A tabela (data/nomes_V5_0.csv) tem de ser exatamente `NOMES_V50`: o gerador cria os nomes a partir dela."""
    if list(tabela) != list(NOMES_V50):
        dif = sorted(n.nome for n in set(tabela) ^ set(NOMES_V50))[:5]
        raise ValueError(f"data/nomes_V5_0.csv difere de nomes_v5_0.NOMES_V50 (regrave com --saida): {dif}")
