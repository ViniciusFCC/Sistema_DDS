"""Gera a planilha V5.0 (incremento 9, parte 9c; EDR-076) a partir da V4.4 da tag v4.4.

Uso:
    uv run python -X utf8 python/gerar_v5_0.py [--v44 ARQ] [--saida build/FSAE_EV_Suspension_Fase1_V5_0.xlsx]
                                               [--so-estrutura] [--registro docs/registro-de-versoes-V5_0-celulas.md]

Sem --v44, o arquivo da tag v4.4 é extraído (git show, binário) para uma pasta temporária: nunca se usa a V4.4 da árvore
nem a viva do Drive. A saída nunca fica em excel/ nem por cima da origem: a recusa vem antes de abrir qualquer arquivo; a
cópia para excel/ é um commit próprio.

Dois passes (C1 da spec do inc. 9), cada mudança num **bloco** com nome (um bloco recusado no passo do usuário sai sem
derrubar os outros):
- `passe_estrutura`: B-CHAVE0 (retirada das chaves h2v e h9v; a forma única é a da V4.3) e B-TEXTOS. Nenhum valor muda: a
  saída, com `--so-estrutura`, é conferida com tolerância zero contra a V4.4 (TC-WB50-005);
- `passe_fisica`: B-K-TRACAO, B-COERENCIA, B-ORIGENS e B-REGULAMENTO (valores novos, entradas novas vazias).
Cada passe devolve o catálogo `[{aba, cel, antes, novo, bloco, motivo, edr}]`. O gerador emite também o catálogo de
dependentes por valor (`dependentes`): as células alcançáveis das alteradas pelo grafo de precedentes.
"""
from __future__ import annotations

import argparse
import copy
import subprocess
import sys
import tempfile
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

import openpyxl
from openpyxl.workbook.defined_name import DefinedName

import aba_curva
import aba_metas
import aba_tracao_v50
import chave0_v50 as c0
import nomes_v5_0
from nomes_v4_0 import escrever_tabela, ler_tabela
from raizes import referencias

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
PASTA_EXCEL = RAIZ / "excel"
SAIDA_PADRAO = RAIZ / "build" / "FSAE_EV_Suspension_Fase1_V5_0.xlsx"
SAIDA_ESTRUTURA = RAIZ / "build" / "FSAE_EV_Suspension_Fase1_V5_0_estrutura.xlsx"
CSV_NOMES = RAIZ / "data" / "nomes_V5_0.csv"
TAG_V44 = "v4.4"
CAMINHO_V44 = "excel/FSAE_EV_Suspension_Fase1_V4_4.xlsx"
REGISTRO = "docs/registro-de-versoes-V5_0-celulas.md"
LINHA_CHANGELOG = 25
EDR = "EDR-076"


@dataclass(frozen=True)
class Bloco:
    """Uma mudança independente da V5.0. `aplicar(wb)` altera o workbook em memória e devolve o catálogo da mudança."""
    nome: str
    passe: str                                  # "estrutura" | "fisica"
    aplicar: Callable[[openpyxl.Workbook], list[dict]]


def _item(aba, cel, antes, novo, bloco, motivo, edr=EDR) -> dict:
    return {"aba": aba, "cel": cel, "antes": antes, "novo": novo, "bloco": bloco, "motivo": motivo, "edr": edr}


# ---------------------------------------------------------------------------------------------------------------------
# Extração e recusa
# ---------------------------------------------------------------------------------------------------------------------
def extrair_v44(pasta: Path) -> Path:
    """Arquivo da tag v4.4 numa pasta (binário, `git show`); nunca a V4.4 da árvore nem a viva. Confere o SHA do blob da
    tag contra o do arquivo extraído (ValueError se divergir)."""
    destino = Path(pasta) / "V4_4_tag.xlsx"
    dados = subprocess.run(["git", "show", f"{TAG_V44}:{CAMINHO_V44}"], cwd=RAIZ, capture_output=True, check=True).stdout
    destino.write_bytes(dados)
    blob = subprocess.run(["git", "rev-parse", f"{TAG_V44}:{CAMINHO_V44}"], cwd=RAIZ, capture_output=True, check=True,
                          text=True).stdout.strip()
    calc = subprocess.run(["git", "hash-object", str(destino)], cwd=RAIZ, capture_output=True, check=True,
                          text=True).stdout.strip()
    if blob != calc:
        raise ValueError(f"a V4.4 extraída da tag ({calc}) não é o blob da tag {TAG_V44} ({blob})")
    return destino


def _recusar(caminho_v44: Path, saida: Path) -> None:
    """Recusa saída dentro de excel/ ou igual à origem. Só compara caminhos: não abre nenhum arquivo."""
    s = saida.resolve()
    if s == Path(caminho_v44).resolve():
        raise SystemExit(f"saída igual à origem: recusado ({saida})")
    if s.parent == PASTA_EXCEL.resolve() or PASTA_EXCEL.resolve() in s.parents:
        raise SystemExit(f"saída em excel/ recusada ({saida}): gere em build/ ou numa pasta temporária; a cópia "
                         "para excel/ é um passo à parte, num commit próprio")


# ---------------------------------------------------------------------------------------------------------------------
# Bloco B-CHAVE0
# ---------------------------------------------------------------------------------------------------------------------
MOTIVO_CHAVE0 = "B-CHAVE0: forma única do Ackermann e do Fx exigido (a da V4.3); a chave sai"


def _tirar_validacoes(ws, celulas: set[str]) -> None:
    """Tira `celulas` das validações de dados da aba (a lista 0/1 das chaves e a lista das Origens de B9, B10, E9 e E10); a
    validação que ficar sem célula sai."""
    from openpyxl.worksheet.cell_range import MultiCellRange
    mantidas = []
    for dv in ws.data_validations.dataValidation:
        resto = [str(r) for r in dv.sqref.ranges if not (r.min_col == r.max_col and r.min_row == r.max_row
                                                           and r.coord in celulas)]
        if resto:
            dv.sqref = MultiCellRange(" ".join(resto))
            mantidas.append(dv)
    ws.data_validations.dataValidation = mantidas


def bloco_chave0(wb) -> list[dict]:
    """Retira as chaves h2v e h9v (24_CURVA B9 e B10): reescreve toda fórmula que as lê para a forma única, esvazia as
    linhas 9 a 12 da 24_CURVA (A a F), tira a chave da B37 e troca o IF das chaves da B48 do 14_DASHBOARD por um texto.
    Só vale com as chaves em 1 (o padrão da V4.4): com outro valor, levanta ValueError. Remove os 8 nomes."""
    ws24 = wb["24_CURVA"]
    if (ws24["B9"].value, ws24["B10"].value) != (1, 1):
        raise ValueError(f"as chaves da V4.4 (24_CURVA B9 e B10) valem {(ws24['B9'].value, ws24['B10'].value)}, não 1: "
                         "a forma única não reproduziria a V4.4")
    cat: list[dict] = []
    limpas = set(c0.CELULAS_LIMPAS)
    uso: Counter = Counter()
    for ws in wb.worksheets:
        for lin in ws.iter_rows():
            for c in lin:
                v = c.value
                if not (isinstance(v, str) and v.startswith("=")) or not any(k in v for k in c0.CHAVES):
                    continue
                k = (ws.title, c.coordinate)
                if k in limpas:
                    novo = None
                elif k == ("14_DASHBOARD", "B48"):
                    novo = c0._b48(v)
                else:
                    novo = c0.forma_unica(v, uso)
                if novo is not None:
                    if any(ch in novo for ch in c0.CHAVES):
                        raise ValueError(f"{k}: a chave continua na fórmula nova")
                    c0._valida(novo)
                cat.append(_item(ws.title, c.coordinate, v, novo, "B-CHAVE0", MOTIVO_CHAVE0))
                c.value = novo
    for aba, cel in c0.CELULAS_LIMPAS:                       # as de texto e valor (A a F das linhas 9 e 10; A11, A12...)
        c = wb[aba][cel]
        if c.value is not None:
            cat.append(_item(aba, cel, c.value, None, "B-CHAVE0", MOTIVO_CHAVE0 + " (célula esvaziada)"))
            c.value = None
    for (aba, cel), novo in c0.NOVAS_B_CHAVE0.items():
        antes = wb[aba][cel].value
        c0._valida(novo)
        cat.append(_item(aba, cel, antes, novo, "B-CHAVE0", MOTIVO_CHAVE0 + " (a situação não lê mais as chaves)"))
        wb[aba][cel].value = novo
    a48 = wb["14_DASHBOARD"]["A48"]
    cat.append(_item("14_DASHBOARD", "A48", a48.value, c0.ROTULO_A48, "B-CHAVE0", MOTIVO_CHAVE0 + " (rótulo)"))
    a48.value = c0.ROTULO_A48
    _tirar_validacoes(ws24, {"B9", "B10", "E9", "E10"})
    for nome in c0.NOMES_REMOVIDOS:
        if nome not in wb.defined_names:
            raise ValueError(f"nome a remover não existe: {nome}")
        del wb.defined_names[nome]
    return cat


# ---------------------------------------------------------------------------------------------------------------------
# Bloco B-TEXTOS
# ---------------------------------------------------------------------------------------------------------------------
TEXTO_A3_V44 = ("Versão do workbook: V4.4 (incremento 8: fórmulas das abas 03 a 14 por nome, valores iguais aos da V4.3; "
                "projeto T11) | Status: DRAFT — cross-check, ainda NÃO REFERENCE-validated")
TEXTO_A3_V50 = ("Versão do workbook: V5.0 (incremento 9: forma única do Ackermann e do Fx, parcela de tração no K, "
                "coerência completa das metas, contador por Origem e regulamento como dado; projeto T11) | Status: DRAFT "
                "— cross-check, ainda NÃO REFERENCE-validated")
A1_24_V44 = ("24_CURVA — raio do skidpad R, centro da curva e formas da V4.3 "
             "(EDR-066 e EDR-069; SUS-1009 a SUS-1011)")
A1_24_V50 = ("24_CURVA — raio do skidpad R, centro da curva e forma única do Ackermann e do Fx "
             "(EDR-066, EDR-069 e EDR-076; SUS-1009 a SUS-1011)")
A2_24_V44 = ("Entradas (B4 a B10) e resultados. O R usado (B20) vai à 16_EQUILIBRIO B9, que deixou de ser entrada. As chaves "
             "h2v e h9v escolhem a forma V4.3 (1) ou a da V4.2 (0). Resultados DEMONSTRATIVOS enquanto a pior origem (B23, "
             "ou a coluna E da 16) não for \"● Dado do T11\" (D16).")
A2_24_V50 = ("Entradas (B4 a B8) e resultados. O R usado (B20) vai à 16_EQUILIBRIO B9, que deixou de ser entrada. O "
             "Ackermann e o Fx exigido têm uma só forma desde a V5.0 (as chaves h2v e h9v saíram; EDR-076). Resultados "
             "DEMONSTRATIVOS enquanto a pior origem (B23, ou a coluna E da 16) não for \"● Dado do T11\" (D16).")
A24_24_V44 = "Centro da curva (EDR-069) e ângulos da velocidade das rodas dianteiras (EDR-066, h2v)"
A24_24_V50 = "Centro da curva (EDR-069) e ângulos da velocidade das rodas dianteiras (EDR-066)"
TEXTO_CHANGELOG = (
    "2026-12",
    "V5.0 (incremento 9): a forma única do Ackermann e do Fx exigido substitui as chaves h2v e h9v da 24_CURVA; parcela "
    "de tração no K; coerência completa das metas (valor real do setup, resíduo, custo e efeito no objetivo); contador "
    "por Origem e roteiro de entrada; regulamento 2027 como dado. Gerada da tag v4.4 por python/gerar_v5_0.py.",
    "EDR-072, EDR-073, EDR-074, EDR-076. Registro célula a célula: " + REGISTRO + ". NOT_VALIDATED fisicamente.")


def _trocar(wb, aba, cel, antes, novo, bloco, motivo, edr=EDR) -> dict:
    c = wb[aba][cel]
    if c.value != antes:
        raise ValueError(f"{aba}!{cel}: a origem não é a V4.4 esperada ({c.value!r} != {antes!r})")
    c.value = novo
    return _item(aba, cel, antes, novo, bloco, motivo, edr)


def bloco_textos(wb) -> list[dict]:
    """Textos que citam a V4.2, as chaves ou a versão: README A3, 24_CURVA A1, A2 e A24, e a linha da V5.0 do
    15_CHANGELOG. A 02_REQUIREMENTS não muda (P6 do passo do usuário: conferência regra a regra num passo próprio)."""
    b = "B-TEXTOS"
    cat = [
        _trocar(wb, "00_README", "A3", TEXTO_A3_V44, TEXTO_A3_V50, b, "versão"),
        _trocar(wb, "24_CURVA", "A1", A1_24_V44, A1_24_V50, b, "título sem as formas da V4.3"),
        _trocar(wb, "24_CURVA", "A2", A2_24_V44, A2_24_V50, b, "as chaves saíram"),
        _trocar(wb, "24_CURVA", "A24", A24_24_V44, A24_24_V50, b, "o centro da curva não depende mais da chave h2v"),
    ]
    ch = wb["15_CHANGELOG"]
    for col, novo in zip("ABC", TEXTO_CHANGELOG):
        cat.append(_trocar(wb, "15_CHANGELOG", f"{col}{LINHA_CHANGELOG}", None, novo, b, "changelog",
                           "EDR-072; EDR-073; EDR-074; EDR-076"))
    for col in "ABCDE":
        ch[f"{col}{LINHA_CHANGELOG}"]._style = copy.copy(ch[f"{col}{LINHA_CHANGELOG - 1}"]._style)
    return cat


# ---------------------------------------------------------------------------------------------------------------------
# Passes
# ---------------------------------------------------------------------------------------------------------------------
BLOCOS: tuple[Bloco, ...] = (
    Bloco("B-CHAVE0", "estrutura", bloco_chave0),
    Bloco("B-TEXTOS", "estrutura", bloco_textos),
    Bloco("B-REGULAMENTO", "fisica", aba_curva.bloco_regulamento_v50),
    Bloco("B-K-TRACAO", "fisica", aba_tracao_v50.bloco_k_tracao_v50),
    Bloco("B-COERENCIA", "fisica", aba_metas.bloco_coerencia_v50),
    Bloco("B-ORIGENS", "fisica", aba_curva.bloco_origens_v50),      # por último: lê os nomes org_* que os outros criam
)
nomes_v5_0.acrescentar(aba_curva.nomes_regulamento_v50())
nomes_v5_0.acrescentar(aba_tracao_v50.nomes_k_tracao_v50())
nomes_v5_0.acrescentar(aba_metas.nomes_coerencia_v50())
nomes_v5_0.acrescentar(aba_curva.nomes_origens_v50())


def registrar_bloco(bloco: Bloco) -> None:
    """Acrescenta um bloco a BLOCOS (usado pelos módulos dos blocos de física)."""
    global BLOCOS
    if any(b.nome == bloco.nome for b in BLOCOS):
        raise ValueError(f"bloco repetido: {bloco.nome}")
    BLOCOS = BLOCOS + (bloco,)


def _passe(wb, passe: str) -> list[dict]:
    cat: list[dict] = []
    for b in BLOCOS:
        if b.passe == passe:
            cat += b.aplicar(wb)
    return cat


def acrescentar_nomes(wb) -> None:
    """Os nomes novos (`nomes_v5_0.NOMES_V50`) no escopo da pasta de trabalho; recusa nome já existente."""
    existentes = set(wb.defined_names)
    for n in nomes_v5_0.NOMES_V50:
        if n.nome in existentes:
            raise ValueError(f"nome já definido: {n.nome}")
        existentes.add(n.nome)
        col = "".join(ch for ch in n.celula if ch.isalpha())
        wb.defined_names[n.nome] = DefinedName(n.nome, attr_text=f"'{n.aba}'!${col}${n.celula[len(col):]}")


def passe_estrutura(wb) -> list[dict]:
    """Passe 1: os blocos de estrutura (B-CHAVE0, B-TEXTOS). Nenhum valor muda. Devolve o catálogo."""
    return _passe(wb, "estrutura")


def passe_fisica(wb) -> list[dict]:
    """Passe 2: os blocos de física (valores novos). Só depois do passe de estrutura. Devolve o catálogo."""
    acrescentar_nomes(wb)
    return _passe(wb, "fisica")


def montar_v50(wb, *, so_estrutura: bool = False) -> list[dict]:
    """Workbook da V4.4 (aberto, da tag) -> V5.0 em memória; devolve o catálogo de fórmulas (todos os blocos). Não salva."""
    cat = passe_estrutura(wb)
    if not so_estrutura:
        cat += passe_fisica(wb)
    wb.calculation.fullCalcOnLoad = True
    return cat


# ---------------------------------------------------------------------------------------------------------------------
# Dependentes por valor
# ---------------------------------------------------------------------------------------------------------------------
def dependentes(wb, celulas: set[tuple[str, str]]) -> set[tuple[str, str]]:
    """Fecho das `celulas` pelo grafo de precedentes: toda fórmula que lê, direta ou indiretamente, uma delas (nomes
    resolvidos pelo leitor de `raizes`; coluna inteira não conta). A própria célula não entra, a menos que dependa de outra."""
    nomes = {n: d.attr_text for n, d in wb.defined_names.items()}
    leitores: dict[tuple[str, str], list[tuple[str, str]]] = {}
    for ws in wb.worksheets:
        for lin in ws.iter_rows():
            for c in lin:
                if isinstance(c.value, str) and c.value.startswith("="):
                    for ref in set(referencias(c.value, ws.title, [], nomes)):
                        leitores.setdefault(ref, []).append((ws.title, c.coordinate))
    visto: set[tuple[str, str]] = set()
    pilha = list(celulas)
    while pilha:
        for dep in leitores.get(pilha.pop(), ()):
            if dep not in visto:
                visto.add(dep)
                pilha.append(dep)
    return visto


# ---------------------------------------------------------------------------------------------------------------------
# Catálogo em Markdown
# ---------------------------------------------------------------------------------------------------------------------
INTRO_REGISTRO = (
    "# Registro de células da V5.0 (gerado por python/gerar_v5_0.py)\n\n"
    "Gerado por `python/gerar_v5_0.py` da tag `v4.4`; não edite à mão (regere com `uv run python -X utf8 "
    f"python/gerar_v5_0.py --registro {REGISTRO}`). Cada mudança pertence a um bloco aprovado no passo do usuário "
    "(`docs/inc9/passo-usuario.md`). As células das grades (17_EQ_PAR, 18_EQ_PAR_FINA, 19_EQ_LINEAR e 20a a 20d_TROCA) "
    "seguem o mesmo modelo de reescrita ao longo da coluna e vêm numa linha por coluna, com o exemplo da primeira "
    "célula; o catálogo completo, célula a célula, é a lista que o gerador devolve.\n\n")
_GRADES = ("17_", "18_", "19_", "20")


def _md(v) -> str:
    if v is None:
        return "(vazia)"
    s = str(v).replace("|", "\\|").replace("\n", " ")
    return f"`{s}`" if s.startswith("=") else s


def escrever_registro_v50(catalogo: list[dict], dependentes_: set[tuple[str, str]], caminho: Path) -> None:
    """Catálogo em Markdown (LF): uma seção por bloco; as grades agrupadas por coluna; a seção dos dependentes por valor."""
    linhas = [INTRO_REGISTRO.rstrip("\n"), ""]
    for b in dict.fromkeys(x["bloco"] for x in catalogo):
        itens = [x for x in catalogo if x["bloco"] == b]
        linhas += [f"## {b} ({len(itens)} células)", ""]
        soltas = [x for x in itens if not x["aba"].startswith(_GRADES)]
        grade: dict[tuple[str, str], list[dict]] = {}
        for x in itens:
            if x["aba"].startswith(_GRADES):
                col = "".join(ch for ch in x["cel"] if ch.isalpha())
                grade.setdefault((x["aba"], col), []).append(x)
        if soltas:
            linhas += ["| Aba | Célula | Antes | Depois | Motivo | EDR |", "|---|---|---|---|---|---|"]
            linhas += [f"| {x['aba']} | {x['cel']} | {_md(x['antes'])} | {_md(x['novo'])} | {x['motivo']} | {x['edr']} |"
                       for x in soltas]
            linhas.append("")
        if grade:
            linhas += ["Grades (uma linha por coluna; a primeira célula serve de exemplo):", "",
                       "| Aba | Coluna | Células | Exemplo | Antes | Depois |", "|---|---|---|---|---|---|"]
            for (aba, col), xs in sorted(grade.items()):
                p = xs[0]
                linhas.append(f"| {aba} | {col} | {len(xs)} | {p['cel']} | {_md(p['antes'])} | {_md(p['novo'])} |")
            linhas.append("")
    linhas += ["## Dependentes por valor", "",
               "Células que não mudam de fórmula, mas leem (direta ou indiretamente) uma célula alterada: o valor delas pode "
               "mudar na V5.0. O TC-WB50-007 confere que toda célula fora deste catálogo e do de fórmulas tem o mesmo "
               "valor da V4.4.", "", "| Aba | Células |", "|---|---|"]
    por_aba = Counter(a for a, _ in dependentes_)
    linhas += [f"| {a} | {n} |" for a, n in sorted(por_aba.items())]
    linhas.append("")
    Path(caminho).parent.mkdir(parents=True, exist_ok=True)
    Path(caminho).write_text("\n".join(linhas) + "\n", encoding="utf-8", newline="\n")


# ---------------------------------------------------------------------------------------------------------------------
# Geração
# ---------------------------------------------------------------------------------------------------------------------
def gerar(v44: Path | None, saida: Path, *, so_estrutura: bool = False, registro: Path | None = None,
          csv_nomes: Path | None = None) -> dict:
    """Abre a V4.4 (`v44`, ou a extraída da tag v4.4), aplica os passes e grava `saida`. Com `registro`, grava também o
    catálogo (.md). A recusa de `saida` vem antes de abrir qualquer arquivo. Devolve {"catalogo", "dependentes"}."""
    saida = Path(saida)
    with tempfile.TemporaryDirectory(prefix="dds_v50_") as tmp:
        if v44 is None:
            _recusar(Path(tmp) / "V4_4_tag.xlsx", saida)
            origem = extrair_v44(Path(tmp))
        else:
            _recusar(Path(v44), saida)
            origem = Path(v44)
        nomes_v5_0.conferir_tabela(ler_tabela(csv_nomes or CSV_NOMES))
        wb = openpyxl.load_workbook(origem)
        try:
            cat = montar_v50(wb, so_estrutura=so_estrutura)
            saida.parent.mkdir(parents=True, exist_ok=True)
            wb.save(saida)
        finally:
            wb.close()
        dep: set[tuple[str, str]] = set()
        if registro is not None:
            wb2 = openpyxl.load_workbook(saida)
            try:
                dep = dependentes(wb2, {(x["aba"], x["cel"]) for x in cat})
            finally:
                wb2.close()
            escrever_registro_v50(cat, dep, Path(registro))
    return {"catalogo": cat, "dependentes": dep}


def _copia(tmp: Path, so_estrutura: bool, alteracoes_: dict | None, nome: str) -> Path:
    import aba_equilibrio as ae
    tmp = Path(tmp)
    saida = (tmp / nome).resolve()
    _recusar(tmp / "V4_4_tag.xlsx", saida)
    wb = openpyxl.load_workbook(extrair_v44(tmp))
    try:
        montar_v50(wb, so_estrutura=so_estrutura)
        for nome_def, valor in (alteracoes_ or {}).items():
            aba, cel = ae._destino(wb, nome_def)
            wb[aba][cel].value = valor
        wb.calculation.fullCalcOnLoad = True
        wb.save(saida)
    finally:
        wb.close()
    return saida


def copia_v50(tmp: Path, alteracoes: dict | None = None, nome: str = "V5_0_copia.xlsx", so_estrutura: bool = False) -> Path:
    """Helper de teste: a V5.0 como o gerador a monta (V4.4 da tag + passes) + `alteracoes` (nome definido -> valor; None
    esvazia a célula), gravada em `tmp/nome`. Com `so_estrutura`, só o passe de estrutura. Recusa caminho em excel/."""
    return _copia(tmp, so_estrutura, alteracoes, nome)


def main() -> None:
    p = argparse.ArgumentParser(description="Gera a V5.0 da V4.4 da tag v4.4.")
    p.add_argument("--v44", type=Path, default=None, help="arquivo da V4.4 (padrão: extraído da tag v4.4)")
    p.add_argument("--saida", type=Path, default=None)
    p.add_argument("--so-estrutura", action="store_true", help="só o passe de estrutura (saída intermediária)")
    p.add_argument("--registro", type=Path, default=None, help="catálogo célula a célula (.md)")
    p.add_argument("--nomes-csv", type=Path, default=None, help="CSV dos nomes novos (padrão data/nomes_V5_0.csv)")
    p.add_argument("--regravar-nomes", type=Path, default=None, help="regrava o CSV dos nomes novos e sai")
    a = p.parse_args()
    if a.regravar_nomes:
        escrever_tabela(nomes_v5_0.NOMES_V50, a.regravar_nomes)
        print(f"{len(nomes_v5_0.NOMES_V50)} nomes gravados em {a.regravar_nomes}")
        return
    saida = a.saida or (SAIDA_ESTRUTURA if a.so_estrutura else SAIDA_PADRAO)
    r = gerar(a.v44, saida, so_estrutura=a.so_estrutura, registro=a.registro, csv_nomes=a.nomes_csv)
    print(f"salvo {saida} ({len(r['catalogo'])} células no catálogo)")


if __name__ == "__main__":
    sys.exit(main())
