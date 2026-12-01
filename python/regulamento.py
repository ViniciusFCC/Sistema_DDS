"""
Regulamento como dado (incremento 9, Task 5): lê data/regulamento.csv, onde cada valor traz documento, edição, regra,
página e status (PROVISÓRIO ou FINAL). Os números do regulamento moram só no CSV; o código pede por chave.
Convenção do CSV: ponto decimal; linhas com unidade "texto" guardam o valor como str; qualquer outra unidade exige float.
"""
import csv
from dataclasses import dataclass
from pathlib import Path

CSV = Path(__file__).resolve().parent.parent / "data" / "regulamento.csv"
STATUS = ("PROVISÓRIO", "FINAL")
_CAMPOS = ("chave", "valor", "unidade", "documento", "edicao", "regra", "pagina", "status")


@dataclass(frozen=True)
class Regra:
    chave: str
    valor: float | str
    unidade: str
    documento: str
    edicao: str
    regra: str
    pagina: str
    status: str


def _numero(chave, texto):
    if "," in texto:
        raise ValueError(f"{chave}: valor numérico com vírgula decimal ({texto!r}); use ponto")
    try:
        return float(texto)
    except ValueError:
        raise ValueError(f"{chave}: valor não numérico ({texto!r}) em linha que não é 'texto'") from None


def ler(caminho: Path = CSV) -> dict[str, Regra]:
    """Lê o CSV e devolve {chave: Regra}. ValueError em chave repetida, status fora do vocabulário, campo vazio,
    vírgula decimal ou valor não numérico."""
    regras: dict[str, Regra] = {}
    with open(caminho, encoding="utf-8", newline="") as f:
        leitor = csv.DictReader(f)
        if tuple(leitor.fieldnames or ()) != _CAMPOS:
            raise ValueError(f"cabeçalho inesperado em {caminho}: {leitor.fieldnames}")
        for linha in leitor:
            chave = (linha["chave"] or "").strip()
            if not chave:
                raise ValueError(f"linha {leitor.line_num}: chave vazia")
            if chave in regras:
                raise ValueError(f"chave repetida: {chave}")
            if any(linha[c] is None or not linha[c].strip() for c in _CAMPOS):
                raise ValueError(f"{chave}: campo vazio")
            if linha["status"] not in STATUS:
                raise ValueError(f"{chave}: status {linha['status']!r} fora de {STATUS}")
            valor = linha["valor"] if linha["unidade"] == "texto" else _numero(chave, linha["valor"].strip())
            regras[chave] = Regra(chave, valor, linha["unidade"], linha["documento"], linha["edicao"],
                                  linha["regra"], linha["pagina"], linha["status"])
    return regras


def valor(chave: str) -> float | str:
    """Valor da chave no CSV padrão (KeyError se não existir)."""
    return ler()[chave].valor
