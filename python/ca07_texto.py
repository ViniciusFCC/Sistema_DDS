"""
CA-07 por texto (incremento 9, Task 12): compara a planilha nova com a referência (V4.4 da tag v4.4) célula a célula,
pelo TEXTO (fórmula ou constante, openpyxl com data_only=False), e devolve as diferenças que não estão no catálogo
de mudanças. Independente do gerador: não importa gerar_v5_0 nem nenhum gerador.

Regras:
- compara toda célula que tem valor em qualquer das duas, em todas as abas de qualquer das duas; valor None contra
  não-None é diferença; aba que só existe de um lado dá uma diferença por célula;
- tipo conta: 1, 1.0 e TRUE são diferentes entre si (tolerância zero; comparação por (tipo, valor));
- nomes definidos, do nível da pasta de trabalho (`wb.defined_names`) e de escopo de aba (`ws.defined_names`). Cada
  diferença é `{aba: <aba do escopo ou "">, cel: "<nome>", ref: <attr_text na referência ou None>, nova: <attr_text
  na nova ou None>}`. Nos conjuntos `nomes_removidos` e `nomes_novos`, o nome de escopo de aba entra como "<aba>!<nome>":
    * nome só na referência e fora de `nomes_removidos`  -> diferença (nova = None);
    * nome só na nova e fora de `nomes_novos`            -> diferença (ref = None);
    * nome nas duas com destino (attr_text) diferente    -> sempre diferença; os conjuntos declarados só isentam
      nomes ausentes de um dos lados.
"""
import hashlib
import subprocess
from pathlib import Path

from openpyxl import load_workbook

RAIZ = Path(__file__).resolve().parent.parent


def _celulas(wb) -> dict:
    """{(aba, coordenada): valor} das células com valor."""
    out = {}
    for ws in wb.worksheets:
        for linha in ws.iter_rows():
            for c in linha:
                if c.value is not None:
                    out[(ws.title, c.coordinate)] = c.value
    return out


def _nomes(wb) -> dict:
    """{(aba, nome): attr_text}; aba = "" para nome da pasta de trabalho."""
    out = {("", n): dn.attr_text for n, dn in wb.defined_names.items()}
    for ws in wb.worksheets:
        for n, dn in ws.defined_names.items():
            out[(ws.title, n)] = dn.attr_text
    return out


def _chave(valor):
    """Chave de comparação que separa bool, int, float e str (1, 1.0 e True não se confundem)."""
    return (type(valor).__name__, valor)


def comparar(ref, nova, catalogo, nomes_removidos=frozenset(), nomes_novos=frozenset()) -> list[dict]:
    """Diferenças entre `ref` e `nova` fora do `catalogo` {(aba, célula)} e dos nomes declarados. Ver o docstring do módulo."""
    wb_r = load_workbook(ref, data_only=False)
    wb_n = load_workbook(nova, data_only=False)
    try:
        cr, cn = _celulas(wb_r), _celulas(wb_n)
        nr, nn = _nomes(wb_r), _nomes(wb_n)
    finally:
        wb_r.close()
        wb_n.close()
    catalogo = set(catalogo)
    difs = []
    for chave in sorted(set(cr) | set(cn)):
        if chave in catalogo:
            continue
        a, b = cr.get(chave), cn.get(chave)
        if _chave(a) != _chave(b):
            difs.append({"aba": chave[0], "cel": chave[1], "ref": a, "nova": b})
    for chave in sorted(set(nr) | set(nn)):
        aba, nome = chave
        id_decl = f"{aba}!{nome}" if aba else nome
        a, b = nr.get(chave), nn.get(chave)
        if a == b:
            continue
        if a is not None and b is None and id_decl in nomes_removidos:
            continue
        if a is None and b is not None and id_decl in nomes_novos:
            continue
        difs.append({"aba": aba, "cel": nome, "ref": a, "nova": b})
    return difs


def sha_blob(arquivo) -> str:
    """SHA-1 do arquivo como blob do Git (cabeçalho 'blob <tamanho>\0')."""
    dados = Path(arquivo).read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(dados) + dados).hexdigest()


def conferir_sha(arquivo, esperado: str) -> None:
    """Levanta ValueError se o SHA de blob do arquivo não for o esperado."""
    obtido = sha_blob(arquivo)
    if obtido != esperado:
        raise ValueError(f"SHA do blob diverge em {arquivo}: esperado {esperado}, obtido {obtido}")


def ler_ref_da_tag(tag: str, caminho: str, pasta) -> Path:
    """Extrai `caminho` da tag (`git show`, binário) para `pasta`, confere o SHA do blob com `git rev-parse` e devolve o arquivo."""
    esperado = subprocess.run(["git", "rev-parse", f"{tag}:{caminho}"], cwd=RAIZ, capture_output=True, text=True,
                              check=True).stdout.strip()
    destino = Path(pasta) / Path(caminho).name
    destino.write_bytes(subprocess.run(["git", "show", f"{tag}:{caminho}"], cwd=RAIZ, capture_output=True,
                                       check=True).stdout)
    conferir_sha(destino, esperado)
    return destino
