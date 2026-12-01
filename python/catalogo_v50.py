"""Item do catálogo de células da V5.0 (`gerar_v5_0`), num módulo à parte para os módulos dos blocos (`aba_*`) o usarem
sem importar o gerador (que importa os blocos)."""
from __future__ import annotations

EDR_V50 = "EDR-076"


def item(aba: str, cel: str, antes, novo, bloco: str, motivo: str, edr: str = EDR_V50) -> dict:
    """{aba, cel, antes, novo, bloco, motivo, edr}; `antes` None = célula vazia na V4.4; `novo` None = esvaziada. Uma fórmula
    nova tem de tokenizar e ter os parênteses balanceados (ValueError)."""
    if isinstance(novo, str) and novo.startswith("="):
        from chave0_v50 import _valida
        _valida(novo)
    return {"aba": aba, "cel": cel, "antes": antes, "novo": novo, "bloco": bloco, "motivo": motivo, "edr": edr}


def copiar_estilo(ws, origem: str, destino: str) -> None:
    """Copia o estilo da célula `origem` para `destino` da mesma aba."""
    import copy
    ws[destino]._style = copy.copy(ws[origem]._style)


def mapa_nomes(wb) -> dict[tuple[str, str], str]:
    """(aba, célula) -> nome definido, para os nomes de célula única (o primeiro em ordem alfabética, se houver mais de um)."""
    import re
    ref = re.compile(r"^'?([^'!]+)'?!\$([A-Z]+)\$(\d+)$")
    out: dict[tuple[str, str], str] = {}
    for nome in sorted(wb.defined_names):
        m = ref.match(wb.defined_names[nome].attr_text)
        if m:
            out.setdefault((m.group(1), f"{m.group(2)}{m.group(3)}"), nome)
    return out


def ler_por_nome(mapa: dict, aba: str, cel: str) -> str:
    """Como ler a célula numa fórmula nova: o nome definido, se a célula tem um; senão o endereço absoluto (com a aba)."""
    nome = mapa.get((aba, cel))
    if nome:
        return nome
    import re
    col, lin = re.match(r"([A-Z]+)(\d+)", cel).groups()
    return f"'{aba}'!${col}${lin}"
