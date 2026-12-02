"""Leva os dados da planilha viva (Drive) para uma cópia da versão nova, por nome (EDR-063; troca a cada versão).

Uso:
    uv run python -X utf8 tools/migrar_viva.py VIVA --para REF_NOVA.xlsx [--saida build/<nome>_com_dados.xlsx]
                                               [--relatorio build/migracao-viva.md]

Diretriz do usuário (2026-10-23): a cada versão que terminarmos, o arquivo do Drive passa a ser o da versão mais recente e
os dados preenchidos se mantêm. Esta ferramenta prepara a cópia; a troca no Drive é um passo à parte, feito pelo usuário.

Passos:
1. recusa (código 2) saída ou relatório em excel/, no Drive, ou por cima de um arquivo de entrada, antes de abrir qualquer arquivo;
2. copia a viva para uma pasta temporária (o original só é lido); 0 byte, ausente ou bloqueada = código 3;
3. lê a versão da viva (00_README A3) e a referência dela (tag Git; `viva.arquivo_de_referencia`). Toda célula em que a viva difere
   dessa referência tem de ter nome de dado (`ent_`, `org_`, `fte_`); senão, código 2 com a lista. Comentário, hiperlink,
   imagem ou gráfico diferentes da referência também dão código 2 (não migráveis);
4. dado da equipe = valor da viva diferente da referência da versão dela, depois de mapear os rótulos de Origem entre versões
   (`viva.MAPAS_ROTULO`; V4.1 -> V4.2: `origens.MAPA_DADO_V41_V42`, EDR-062 decisão 1). O mapa vale para a viva e para a base
   antes da comparação: um `● Dado do TX` que a equipe manteve, ou trocou por `◐ Dado do T09`, vira `◐ Dado de outro carro`
   nos dois lados e não conta como dado da equipe;
5. (V4.2 -> V4.3, catálogo C-M2 e C-M3) leva o R digitado da viva: B9, E9 e F9 da 16_EQUILIBRIO (nomes `ent_`, `org_` e `fte_`
   `16_raio_do_skidpad_r`, que na V4.3 são fórmula e texto de aviso, fora dos destinos: C-M1) passam ao R manual, à Origem e à
   Fonte dele na 24_CURVA (B8, E8, F8); a base da comparação desses nomes é o padrão da V4.3, então a escrita não dá conflito; com
   número em B9, o modo do R (24_CURVA B4) recebe "Manual" (com B9 vazio fica "Linha central", D5);
6. injeta o dado da equipe na cópia da versão nova (`dados_planilha.injetar`), com a base = a referência antiga mapeada. Se a
   versão nova também mudou a célula em relação à base, é conflito: listado, nunca sobrescrito.
O relatório (Markdown) lista contagens, conflitos (nome, base, destino, novo), faltas e escritas.

Código de saída: 0 migrado; 1 conflito ou nome sem célula na versão nova; 2 célula alterada fora dos nomes de dado, objeto não
migrável, dado com fórmula, abas diferentes ou caminho recusado; 3 viva não lida. Nunca grava no Drive; nunca recalcula.
"""
from __future__ import annotations

import argparse
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "python"))
import aba_curva  # noqa: E402
import dados_planilha as dp  # noqa: E402
import viva as v  # noqa: E402

PASTA_EXCEL = RAIZ / "excel"
RELATORIO_PADRAO = RAIZ / "build" / "migracao-viva.md"
# Redirecionamento fixo por par de versões (C-M2): nome da versão antiga -> nome da versão nova (a célula nova ainda não
# tem dado da equipe, então a base da comparação é o padrão dela).
REDIRECIONAMENTOS: dict[tuple[str, str], dict[str, str]] = {
    ("V4.2", "V4.3"): {f"{p}_16_raio_do_skidpad_r": f"{p}_24_r_manual" for p in ("ent", "org", "fte")}}
MODO_R_V43 = aba_curva.NOME24["modo"]
# V4.4 -> V5.0 (EDR-074, P5 (a)): B5 e B6 da 24_CURVA passam a ler o regulamento (fórmula), mas continuam entradas. Um valor
# diferente do padrão na viva é preservado: a base da comparação desses nomes é a própria fórmula do destino, então a escrita
# não dá conflito. Valor igual ao da V4.4 não é dado da equipe e deixa a fórmula como está.
BASE_PELA_FORMULA: dict[tuple[str, str], tuple[str, ...]] = {
    ("V4.4", "V5.0"): ("ent_24_diametro_do_circulo_interno", "ent_24_diametro_do_circulo_externo")}


def _recusar(viva: Path, para: Path, saida: Path, relatorio: Path, extras: list[Path]) -> str | None:
    """Mensagem da recusa (só compara caminhos; nenhum arquivo é aberto), ou None."""
    entradas = [viva, para, *extras]
    if v.dentro(para, v.PASTA_DRIVE):
        return f"destino (--para) na pasta do Drive recusado ({para}): a viva do Drive é só leitura, e a cópia de destino sai da referência"
    if (m := v.recusa_de_saida(saida, entradas)):
        return m
    if (m := v.recusa_de_saida(relatorio, entradas + [saida], "relatório")):
        return m
    if relatorio.suffix.lower() != ".md" or saida.suffix.lower() != ".xlsx":
        return f"recusado: o relatório deve ser .md e a saída .xlsx ({relatorio}, {saida})"
    return None


def _md(x) -> str:
    return "(vazio)" if x is None else repr(x).replace("|", "\\|").replace("\n", " ")


def _escrever(caminho: Path, linhas: list[str]) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with open(caminho, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(linhas) + "\n")


def _falhar(relatorio: Path, codigo: int, cab: list[str], msg: str) -> int:
    """Erro (código 2 ou 3): escreve o relatório com o erro por cima de qualquer relatório antigo, para que nenhum pareça o
    resultado desta execução. A saída .xlsx não é gravada."""
    print(msg, file=sys.stderr)
    _escrever(relatorio, ["# Migração da viva para a versão nova (por nome)", "", *cab, "",
                          f"Resultado: **ERRO** (código {codigo}). Nada foi migrado.", "", "## Erro", "", msg.replace("\n", " ")])
    return codigo


def _mapear(dados: dict, mapa: dict[str, str]) -> dict:
    """Aplica o mapa de rótulos de Origem aos valores `org_` (os outros dados ficam como estão)."""
    return {k: (mapa.get(x, x) if k.startswith("org_") and isinstance(x, str) else x) for k, x in dados.items()}


def migrar(viva: Path, para: Path, saida: Path, relatorio: Path, pasta: Path, referencia_antiga: Path | None = None) -> int:
    """Executa os passos do módulo; devolve o código de saída. `pasta` é a pasta temporária das cópias. `referencia_antiga`
    substitui a referência da tag (para teste)."""
    viva, para, saida, relatorio, pasta = Path(viva), Path(para), Path(saida), Path(relatorio), Path(pasta)
    extras = [Path(referencia_antiga)] if referencia_antiga else []
    recusa = _recusar(viva, para, saida, relatorio, extras)
    if recusa:
        print(recusa, file=sys.stderr)
        return 2
    cab = [f"- Viva: `{viva}`", f"- Versão nova (destino): `{para}`", f"- Saída: `{saida}` (não gravada nesta execução)"]
    try:
        copia = v.copia_local(viva, pasta)
        ver = v.versao(copia)
        ver_nova = v.versao(para)
    except v.VivaIlegivel as e:
        return _falhar(relatorio, 3, cab, f"viva não lida: {e}")
    num = lambda s: tuple(int(x) for x in v.RE_VERSAO_NUM.fullmatch(s).groups())
    if num(ver) > num(ver_nova):
        return _falhar(relatorio, 2, cab, f"a viva é da versão {ver}, mais nova que o destino ({ver_nova}): migrar para trás "
                                          "perderia dados; use como destino a versão da viva ou uma mais nova")
    try:
        ref_antiga = Path(referencia_antiga) if referencia_antiga else v.arquivo_de_referencia(ver, pasta)
    except v.VivaIlegivel as e:
        return _falhar(relatorio, 3, cab, f"viva não lida: {e}")
    cab = [f"- Viva: `{viva}` (versão {ver}, SHA-256 da cópia `{v.sha256(copia)}`)", f"- Referência da versão da viva: `{ref_antiga}`",
           f"- Versão nova (destino): `{para}` (versão {ver_nova})", f"- Saída: `{saida}`"]
    mapa = v.MAPAS_ROTULO.get((ver, ver_nova), {})
    try:
        try:
            alteradas = dp.celulas_alteradas(copia, ref_antiga)
        except dp.AbasDiferentes as e:
            return _falhar(relatorio, 2, cab, f"abas da viva diferentes das da referência {ver}: {e}")
        import openpyxl
        wb = openpyxl.load_workbook(ref_antiga)
        try:
            com_nome = set(dp._destinos(wb).values())
        finally:
            wb.close()
        fora = sorted(alteradas - com_nome)
        if fora:
            return _falhar(relatorio, 2, cab, f"viva com {len(fora)} célula(s) alterada(s) fora dos nomes de dado (ent/org/fte): "
                                              + ", ".join(f"{a}!{c}" for a, c in fora[:40]))
        objetos = dp.objetos_alterados(copia, ref_antiga)
        if objetos:
            return _falhar(relatorio, 2, cab, f"viva com comentários, hiperlinks, imagens ou gráficos diferentes da referência "
                                              f"({len(objetos)}): " + "; ".join(f"{a}!{c} ({t})" for a, c, t in objetos)
                           + ". Estes objetos não são migrados por esta ferramenta: leve-os à mão ou obtenha aprovação para deixá-los de fora.")
        viva_m = _mapear(dp.ler_por_nome(copia, incluir_formulas=True), mapa)
        base_m = _mapear(dp.ler_por_nome(ref_antiga, incluir_formulas=True), mapa)
        equipe = {n: x for n, x in viva_m.items() if not dp.iguais(x, base_m.get(n))}
        redirecionar = REDIRECIONAMENTOS.get((ver, ver_nova), {})
        if redirecionar:
            padrao_novo = dp.ler_por_nome(para)
            for antigo, novo in redirecionar.items():
                if antigo in equipe:
                    equipe[novo] = equipe.pop(antigo)
                    base_m[novo] = padrao_novo.get(novo)
                base_m.pop(antigo, None)
            b9 = equipe.get(redirecionar["ent_16_raio_do_skidpad_r"])
            if isinstance(b9, (int, float)) and not isinstance(b9, bool):   # C-M3: número em B9 = o R passa a ser manual
                equipe[MODO_R_V43] = "Manual"
                base_m[MODO_R_V43] = padrao_novo.get(MODO_R_V43)
        preservar = {n: equipe.pop(n) for n in BASE_PELA_FORMULA.get((ver, ver_nova), ()) if n in equipe}
        celula = {n: f"{a}!{c}" for n, (a, c) in _destinos_de(para).items()}
        rel = dp.injetar(para, equipe, saida, base=base_m)
        if preservar:
            _preservar_sobre_formula(para, saida, preservar, rel)
            equipe.update(preservar)
    except ValueError as e:
        return _falhar(relatorio, 2, cab, f"erro de dado na migração: {e}")
    falha = bool(rel.conflitos or rel.faltando)
    linhas = ["# Migração da viva para a versão nova (por nome)", "", *cab, f"- Mapa de rótulos de Origem ({ver} -> {ver_nova}): "
              + (", ".join(f"`{a}` -> `{b}`" for a, b in mapa.items()) or "nenhum"), "",
              "| Situação | Nomes |", "|---|---|",
              f"| Dado da equipe (viva ≠ referência {ver}, rótulos mapeados) | {len(equipe)} |",
              f"| Escritos | {len(rel.escritas)} |", f"| Já iguais na versão nova | {len(rel.iguais)} |",
              f"| Conflitos (não escritos) | {len(rel.conflitos)} |", f"| Faltando na versão nova | {len(rel.faltando)} |", "",
              f"Resultado: **{'FAIL' if falha else 'PASS'}** (conflito ou falta dão código 1). Para resolver um conflito, escolha o "
              "valor e acerte-o na viva (pelo Excel) ou na saída desta execução; rodar de novo com a mesma `--saida` a sobrescreve.",
              "", "## Conflitos", ""]
    if rel.conflitos:
        linhas += ["| Nome | Célula | Base | Destino (versão nova) | Novo (viva) |", "|---|---|---|---|---|"]
        linhas += [f"| `{n}` | {celula.get(n, '?')} | {_md(b)} | {_md(d)} | {_md(x)} |" for n, b, d, x in rel.conflitos]
    else:
        linhas.append("Nenhum.")
    linhas += ["", "## Faltando na versão nova", ""] + ([f"- `{n}`" for n in rel.faltando] or ["Nenhum."])
    linhas += ["", "## Escritas", ""]
    if rel.escritas:
        linhas += ["| Nome | Célula | Novo |", "|---|---|---|"] + [f"| `{n}` | {celula.get(n, '?')} | {_md(equipe[n])} |" for n in rel.escritas]
    else:
        linhas.append("Nenhuma.")
    _escrever(relatorio, linhas)
    print(f"dado da equipe {len(equipe)}: escritos {len(rel.escritas)}, iguais {len(rel.iguais)}, conflitos {len(rel.conflitos)}, "
          f"faltando {len(rel.faltando)} -> {saida}; relatório: {relatorio}")
    return 1 if falha else 0


def _preservar_sobre_formula(para: Path, saida: Path, valores: dict, rel) -> None:
    """V4.4 -> V5.0 (P5 (a)): escreve na `saida` o valor da viva sobre a fórmula do regulamento, nos nomes de `valores`.
    A célula tem de ser, na versão nova, uma fórmula (senão `dp.injetar` já a trataria); sem destino, vai a `faltando`."""
    import openpyxl
    wb = openpyxl.load_workbook(saida)
    try:
        achados = _destinos_com_formula(wb)
        for n, v in valores.items():
            if n not in achados:
                rel.faltando.append(n)
                continue
            aba, cel = achados[n]
            wb[aba][cel].value = v
            rel.escritas.append(n)
        wb.save(saida)
    finally:
        wb.close()


def _destinos_com_formula(wb) -> dict[str, tuple[str, str]]:
    """Nome definido -> (aba, célula) para nomes de célula única, com ou sem fórmula (`dp._destinos` só devolve dados)."""
    import re
    ref = re.compile(r"^'?([^'!]+)'?!\$([A-Z]+)\$(\d+)$")
    out = {}
    for n, d in wb.defined_names.items():
        m = ref.match(d.attr_text)
        if m:
            out[n] = (m.group(1), f"{m.group(2)}{m.group(3)}")
    return out


def _destinos_de(xlsx: Path) -> dict[str, tuple[str, str]]:
    import openpyxl
    wb = openpyxl.load_workbook(xlsx)
    try:
        return dp._destinos(wb)
    finally:
        wb.close()


def main() -> int:
    p = argparse.ArgumentParser(description="Leva os dados da viva para uma cópia da versão nova, por nome.")
    p.add_argument("viva", type=Path, help="planilha viva (só leitura)")
    p.add_argument("--para", type=Path, required=True, help="planilha da versão nova (só leitura)")
    p.add_argument("--saida", type=Path, default=None)
    p.add_argument("--relatorio", type=Path, default=RELATORIO_PADRAO)
    a = p.parse_args()
    saida = a.saida or RAIZ / "build" / f"{a.para.stem}_com_dados.xlsx"
    with tempfile.TemporaryDirectory(prefix="dds_viva_", ignore_cleanup_errors=True) as tmp:
        return migrar(a.viva, a.para, saida, a.relatorio, Path(tmp))


if __name__ == "__main__":
    sys.exit(main())
