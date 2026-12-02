"""Testes da V5.0 (incremento 9, parte 9c: forma única do Ackermann e do Fx, parcela de tração no K, coerência completa,
contador por Origem e regulamento como dado), sem recálculo.
Uso: uv run python -X utf8 tests/test_v5_0.py        (DDS_V50=<arquivo> troca a V5.0 de excel/ por outra, no desenvolvimento)
Namespace TC-WB50-xxx (IDs autorizados: 001 a 008; este script tem o 001 a 004; o 005 a 008, com recálculo, ficam em
tests/test_workbook_v5_0.py). A V4.4 de partida é o arquivo da tag v4.4, extraído para pasta temporária; nada é gravado em excel/.

TC-WB50-001 (estrutura e nomes): 1290 nomes da V4.4 − 8 que saem + os novos de `nomes_v5_0.NOMES_V50`, sem colisão; cada
nome novo aponta para uma célula vazia na V4.4 e criada por um bloco; data/nomes_V5_0.csv = NOMES_V50; o gerador recusa excel/.
TC-WB50-002 (CA-07 contra a V4.4): `ca07_texto.comparar(V4.4 da tag, V5.0 de excel/, catálogo, removidos, novos)` dá []; cada
item do catálogo tem o texto "antes" na V4.4 e o "novo" na V5.0; os checks do módulo `ca07_texto` (planilhas sintéticas).
TC-WB50-003 (regeneração): a V5.0 regenerada da tag v4.4 é igual à de excel/ (texto de toda célula, nomes e estrutura), e toda
fórmula nova lê por nome (nenhum operando de célula única que tenha nome).
TC-WB50-004 (migração por nome): viva V4.4 sintética com dados migra para a V5.0 com código 0, 0 conflito e todos os dados
levados; entradas novas vazias não dão conflito; viva com B9 = 0 ou B10 = "1" (texto) dá conflito listado e código 1; B5
diferente da viva é preservado.
"Passou" = estrutura, catálogo e migração conferidos; não é validação física.
"""
import os
import re
import sys
import tempfile
from pathlib import Path

import openpyxl
from openpyxl.formula import Tokenizer

import ca07_texto as ca
import chave0_v50 as c0
import dados_planilha as dp
import gerar_v4_4 as g44
import gerar_v5_0 as g
import nomes_v5_0 as n50
import origens
from nomes_v4_0 import ler_tabela

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "tools"))
import comparar_planilhas as cp  # noqa: E402
import migrar_viva as migr_viva  # noqa: E402

results = []
CAMINHO_V44 = "excel/FSAE_EV_Suspension_Fase1_V4_4.xlsx"
V50 = Path(os.environ.get("DDS_V50", "").strip() or RAIZ / "excel" / "FSAE_EV_Suspension_Fase1_V5_0.xlsx")   # só leitura
N_NOMES_V44 = 1290


def check(name, condition, detail=""):
    status = "PASS" if condition else "FAIL"
    results.append((name, status, detail))
    print(f"[{status}] {name}  {detail}")


def raises(fn, exc=Exception):
    try:
        fn()
    except exc:
        return True
    return False


def pre_checagem() -> bool:
    """Pré-checagem (fora da contagem): a reescrita da chave 0 (14 casos), a recusa de excel/ e os nomes dos blocos."""
    ok = True
    falhas = c0.autoteste()
    if falhas:
        ok = False
        print("  reescrita da chave 0:", falhas[:2])
    if not raises(lambda: g.gerar(None, RAIZ / "excel" / "x_V5_0.xlsx"), SystemExit):
        ok = False
        print("  gerador: saída em excel/ não deu SystemExit")
    if not raises(lambda: n50.conferir_tabela(list(n50.NOMES_V50[:-1])), ValueError):
        ok = False
        print("  nomes: conferir_tabela aceitou tabela diferente")
    if not raises(lambda: n50.acrescentar([n50.NOMES_V50[0]]), ValueError):
        ok = False
        print("  nomes: acrescentar aceitou nome repetido")
    return ok


def ca07_unitarios(t: Path) -> tuple[bool, str]:
    """Os checks do módulo ca07_texto (planilhas sintéticas, SINTÉTICO) que valem como parte do TC-WB50-002."""
    import subprocess
    import zipfile

    from openpyxl import Workbook
    from openpyxl.workbook.defined_name import DefinedName

    def montar(caminho, abas, nomes=None, nomes_aba=None):
        wb = Workbook()
        wb.remove(wb.active)
        for aba, cels in abas.items():
            ws = wb.create_sheet(aba)
            for c, v in cels.items():
                ws[c] = v
        for n, destino in (nomes or {}).items():
            wb.defined_names[n] = DefinedName(n, attr_text=destino)
        for aba, nms in (nomes_aba or {}).items():
            for n, destino in nms.items():
                wb[aba].defined_names[n] = DefinedName(n, attr_text=destino)
        wb.save(caminho)
        return caminho

    def com_decimal(origem, destino):
        with zipfile.ZipFile(origem) as zi, zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as zo:
            for item in zi.infolist():
                dados = zi.read(item.filename)
                if item.filename.startswith("xl/worksheets/sheet"):
                    dados = dados.replace(b"<v>1</v>", b"<v>1.0</v>").replace(b"<v>5</v>", b"<v>5.0</v>")
                zo.writestr(item, dados)
        return destino

    falhas = []
    BASE = {"A": {"A1": "x", "B2": "=SOMA(A1)", "C3": 5}, "B": {"A1": "y"}}
    nm = {"n_a": "A!$A$1", "n_b": "A!$B$2"}
    ref = montar(t / "ref.xlsx", BASE, nm)

    def conf(nome, cond):
        if not cond:
            falhas.append(nome)

    conf("igual", ca.comparar(ref, montar(t / "igual.xlsx", BASE, nm), set()) == [])
    nova = montar(t / "alt.xlsx", {"A": {"A1": "x", "B2": "=SOMA(A1)+1", "C3": 5}, "B": {"A1": "y"}}, nm)
    d = ca.comparar(ref, nova, set())
    conf("fora do catálogo", len(d) == 1 and d[0] == {"aba": "A", "cel": "B2", "ref": "=SOMA(A1)", "nova": "=SOMA(A1)+1"})
    conf("no catálogo", ca.comparar(ref, nova, {("A", "B2")}) == [])
    vaz = montar(t / "vaz.xlsx", {"A": {"A1": "x", "B2": "=SOMA(A1)"}, "B": {"A1": "y"}}, nm)
    d = ca.comparar(ref, vaz, set())
    conf("célula que some", len(d) == 1 and d[0]["cel"] == "C3" and d[0]["ref"] == 5 and d[0]["nova"] is None)
    sem = montar(t / "sem.xlsx", BASE, {"n_a": "A!$A$1"})
    d = ca.comparar(ref, sem, set())
    conf("nome removido sem declaração", len(d) == 1 and d[0]["cel"] == "n_b" and d[0]["nova"] is None)
    conf("nome removido declarado", ca.comparar(ref, sem, set(), nomes_removidos={"n_b"}) == [])
    com = montar(t / "com.xlsx", BASE, {**nm, "n_c": "A!$C$3"})
    d = ca.comparar(ref, com, set())
    conf("nome novo sem declaração", len(d) == 1 and d[0]["cel"] == "n_c" and d[0]["ref"] is None)
    conf("nome novo declarado", ca.comparar(ref, com, set(), nomes_novos={"n_c"}) == [])
    mud = montar(t / "mud.xlsx", BASE, {"n_a": "A!$A$2", "n_b": "A!$B$2"})
    conf("nome com destino alterado", len(ca.comparar(ref, mud, set())) == 1
         and len(ca.comparar(ref, mud, set(), nomes_removidos={"n_a"})) == 1
         and len(ca.comparar(ref, mud, set(), nomes_novos={"n_a"})) == 1)
    tr, bo = montar(t / "tr.xlsx", {"A": {"A1": 1}}), montar(t / "bo.xlsx", {"A": {"A1": True}})
    conf("tipo: 1 para TRUE e 1 para 1.0", len(ca.comparar(tr, bo, set())) == 1
         and len(ca.comparar(tr, com_decimal(tr, t / "fl.xlsx"), set())) == 1)
    c5 = montar(t / "c5.xlsx", {"A": {"A1": 5}})
    conf("tipo: 5 para 5.0 e igual", len(ca.comparar(c5, com_decimal(c5, t / "c5f.xlsx"), set())) == 1
         and ca.comparar(c5, c5, set()) == [])
    abr = montar(t / "abr.xlsx", BASE, None, {"A": {"loc": "A!$A$1"}})
    abs_ = montar(t / "abs.xlsx", BASE, None, None)
    abm = montar(t / "abm.xlsx", BASE, None, {"A": {"loc": "A!$B$2"}})
    conf("nome de aba", ca.comparar(abr, abr, set()) == [] and len(ca.comparar(abr, abs_, set())) == 1
         and ca.comparar(abr, abs_, set(), nomes_removidos={"A!loc"}) == []
         and ca.comparar(abs_, abr, set(), nomes_novos={"A!loc"}) == []
         and len(ca.comparar(abr, abm, set(), nomes_removidos={"A!loc"}, nomes_novos={"A!loc"})) == 1)
    nab = dict(BASE)
    nab["C"] = {"A1": 1, "A2": 2, "B1": "=A1+A2"}
    n2 = montar(t / "aba.xlsx", nab, nm)
    d = ca.comparar(ref, n2, set())
    conf("aba nova e aba removida", sorted((x["aba"], x["cel"]) for x in d) == [("C", "A1"), ("C", "A2"), ("C", "B1")]
         and len(ca.comparar(n2, ref, set())) == 3)
    p = ca.ler_ref_da_tag("v4.4", CAMINHO_V44, t)
    esperado = subprocess.run(["git", "rev-parse", f"v4.4:{CAMINHO_V44}"], cwd=RAIZ, capture_output=True, text=True,
                              check=True).stdout.strip()
    conf("tag: SHA do blob e comparação consigo mesma", ca.sha_blob(p) == esperado and ca.comparar(p, p, set()) == [])
    adult = t / "adulterado.xlsx"
    adult.write_bytes(p.read_bytes() + b"x")
    conf("arquivo adulterado recusado", raises(lambda: ca.conferir_sha(adult, esperado), ValueError)
         and ca.conferir_sha(p, esperado) is None)
    return not falhas, f"{'ok' if not falhas else 'falhas: ' + ', '.join(falhas)}"


RE_CEL = re.compile(r"^(?:(?P<aba>'[^']+'|[^!']+)!)?\$?(?P<c>[A-Z]{1,3})\$?(?P<r>\d+)$")


def operandos_de_celula_unica(formula: str, aba: str):
    """Operandos RANGE da fórmula que são uma célula só: [(aba, célula, texto)] (nomes definidos não entram)."""
    out = []
    for t in Tokenizer(formula).items:
        if t.type == "OPERAND" and t.subtype == "RANGE":
            m = RE_CEL.match(t.value)
            if m:
                out.append(((m["aba"] or aba).strip("'"), f"{m['c']}{m['r']}", t.value))
    return out


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="dds_t50_") as tmp:
        tmp = Path(tmp)
        v44 = ca.ler_ref_da_tag("v4.4", CAMINHO_V44, tmp)
        wb44 = openpyxl.load_workbook(v44)
        nomes44 = {n: d.attr_text for n, d in wb44.defined_names.items()}
        wb44.close()
        # --- geração (uma vez): só estrutura e completa
        est = tmp / "estrutura.xlsx"
        r_est = g.gerar(None, est, so_estrutura=True)
        cheia = tmp / "completa.xlsx"
        r_cheia = g.gerar(None, cheia, registro=tmp / "reg.md")
        cat = r_cheia["catalogo"]
        celulas_cat = {(x["aba"], x["cel"]) for x in cat}

        # TC-WB50-001
        wb_e, wb_c = openpyxl.load_workbook(est), openpyxl.load_workbook(cheia)
        n_est, n_cheia = set(wb_e.defined_names), set(wb_c.defined_names)
        wb_e.close()
        novos = {n.nome for n in n50.NOMES_V50}
        remov = set(n50.REMOVIDOS_V50)
        destinos_ok = True
        sem_celula = []
        for n in n50.NOMES_V50:
            if n.nome not in n_cheia or wb_c.defined_names[n.nome].attr_text != f"'{n.aba}'!${re.match('[A-Z]+', n.celula).group(0)}${n.celula[len(re.match('[A-Z]+', n.celula).group(0)):]}":
                destinos_ok = False
            if (n.aba, n.celula) not in celulas_cat and not any(x["aba"] == n.aba and x["cel"] == n.celula for x in cat):
                sem_celula.append(n.nome)
        wb_c.close()
        wb44b = openpyxl.load_workbook(v44)
        vazias_na_v44 = all(n.aba not in wb44b.sheetnames or wb44b[n.aba][n.celula].value is None for n in n50.NOMES_V50)
        wb44b.close()
        csv_ok = ler_tabela(g.CSV_NOMES) == n50.NOMES_V50
        blocos_est = {x["bloco"] for x in r_est["catalogo"]}
        check("TC-WB50-001: estrutura e nomes: V4.4 com 1290 nomes, 8 saem e os novos entram sem colisão; só o passe de "
              "estrutura (B-CHAVE0 e B-TEXTOS) não cria nome; cada nome novo aponta para uma célula vazia na V4.4 e "
              "criada por um bloco; a tabela data/nomes_V5_0.csv é a NOMES_V50",
              len(nomes44) == N_NOMES_V44 and len(remov) == 8 and remov <= set(nomes44) and not (remov & n_cheia)
              and not (novos & set(nomes44)) and len(novos) == len(n50.NOMES_V50)
              and len(n_cheia) == N_NOMES_V44 - 8 + len(novos) and n_cheia == (set(nomes44) - remov) | novos
              and len(n_est) == N_NOMES_V44 - 8 and n_est == set(nomes44) - remov
              and blocos_est == {"B-CHAVE0", "B-TEXTOS"} and destinos_ok and not sem_celula and vazias_na_v44 and csv_ok,
              f"nomes V4.4={len(nomes44)} cheia={len(n_cheia)} (esperado {N_NOMES_V44 - 8 + len(novos)}) estrutura="
              f"{len(n_est)} novos={len(novos)} destinos={destinos_ok} sem célula de bloco={sem_celula[:3]} "
              f"vazias na V4.4={vazias_na_v44} csv={csv_ok} blocos da estrutura={sorted(blocos_est)}")

        # TC-WB50-002
        if not V50.exists():
            check("TC-WB50-002: CA-07 por texto contra a V4.4", False, f"falta a V5.0 em {V50}")
            check("TC-WB50-003: regeneração e fórmulas novas por nome", False, f"falta a V5.0 em {V50}")
        else:
            difs = ca.comparar(v44, V50, celulas_cat, nomes_removidos=remov, nomes_novos=novos)
            w_ref, w_nova = openpyxl.load_workbook(v44), openpyxl.load_workbook(V50)
            mentiras = []
            for x in cat:
                a = w_ref[x["aba"]][x["cel"]].value if x["aba"] in w_ref.sheetnames else None
                b = w_nova[x["aba"]][x["cel"]].value if x["aba"] in w_nova.sheetnames else None
                if a != x["antes"] or b != x["novo"]:
                    mentiras.append((x["aba"], x["cel"]))
            w_ref.close()
            w_nova.close()
            ok_un, det_un = ca07_unitarios(tmp)
            check("TC-WB50-002: CA-07 por texto contra a V4.4: toda célula fora do catálogo de mudanças tem o texto da V4.4 "
                  "(0 diferença), os nomes novos e removidos são os declarados, cada item do catálogo tem o 'antes' na "
                  "V4.4 e o 'novo' na V5.0, e os checks do módulo ca07_texto passam",
                  not difs and not mentiras and ok_un,
                  f"diferenças fora do catálogo={len(difs)} {difs[:2]} catálogo={len(cat)} itens que não batem="
                  f"{len(mentiras)} {mentiras[:3]} módulo ca07: {det_un}")

            # TC-WB50-003
            dif_reg = ca.comparar(cheia, V50, set())
            est_a, est_b = cp._estrutura(cheia), cp._estrutura(V50)
            dif_est = cp._difs_estrutura(est_a, est_b, "regenerada", "excel/")
            wbn = openpyxl.load_workbook(V50)
            por_nome = {}
            for nome, d in wbn.defined_names.items():
                m = re.match(r"^'?([^'!]+)'?!\$([A-Z]+)\$(\d+)$", d.attr_text)
                if m:
                    por_nome.setdefault((m.group(1), f"{m.group(2)}{m.group(3)}"), nome)
            soltas = []
            n_form = 0
            for x in cat:
                f = x["novo"]
                if x["bloco"] in ("B-CHAVE0", "B-TEXTOS") or not (isinstance(f, str) and f.startswith("=")):
                    continue
                n_form += 1
                velhos = {t for _, _, t in operandos_de_celula_unica(x["antes"], x["aba"])} if isinstance(
                    x["antes"], str) and x["antes"].startswith("=") else set()
                for aba_o, cel_o, txt in operandos_de_celula_unica(f, x["aba"]):
                    if txt in velhos:
                        continue                  # operando que já estava na fórmula da V4.4 (a regra vale para o que é novo)
                    if (aba_o, cel_o) in por_nome and not (aba_o == "03_TARGETS" and re.fullmatch(r"[RSTU]\d+", cel_o)):
                        soltas.append(f"{x['aba']}!{x['cel']}:{txt}")
            wbn.close()
            check("TC-WB50-003: regeneração: a V5.0 regenerada da tag v4.4 é igual à de excel/ (texto de toda célula, nomes, "
                  "validações e formatação), e toda fórmula nova dos blocos de física lê por nome (nenhum operando de "
                  "célula única que tenha nome)",
                  not dif_reg and not dif_est and not soltas and n_form > 0,
                  f"diferenças de texto={len(dif_reg)} {dif_reg[:2]} de estrutura={len(dif_est)} {dif_est[:2]} fórmulas novas="
                  f"{n_form} operandos soltos={len(soltas)} {soltas[:3]}")

        # TC-WB50-004
        tc_004(tmp, v44)


def tc_004(tmp: Path, v44: Path) -> None:
    if not V50.exists():
        check("TC-WB50-004: migração por nome", False, f"falta a V5.0 em {V50}")
        return
    base = dp.ler_por_nome(v44)
    chaves = {n for n in base if "chave_h2v" in n or "chave_h9v" in n}
    regul = {n for n in base if "diametro_do_circulo" in n and n.endswith(("interno", "externo")) or n.startswith("fte_24_diametro")}
    sint = {}
    for nome, v in base.items():
        if nome in chaves or nome in regul or isinstance(v, bool) or v is None:
            continue
        if isinstance(v, (int, float)):
            sint[nome] = round(v + 1.5, 4)
        elif nome.startswith("org_"):
            sint[nome] = next(o for o in origens.ORIGENS_V42 if o != v)
        else:
            sint[nome] = f"{v} (teste sintético)"

    def migrar(nome, alt):
        viva = g44.copia_v44(tmp, alt, nome=f"viva_{nome}.xlsx")
        pasta = tmp / f"mig_{nome}"
        pasta.mkdir()
        saida, rel = pasta / "saida.xlsx", pasta / "relatorio.md"
        cod = migr_viva.migrar(viva, V50, saida, rel, pasta / "cp", referencia_antiga=v44)
        return cod, (rel.read_text(encoding="utf-8") if rel.exists() else ""), saida

    cod, txt, saida = migrar("dados", sint)
    escritos = dp.ler_por_nome(saida) if saida.exists() else {}
    levados = sum(1 for k, v in sint.items() if k in escritos and dp.iguais(escritos[k], v))
    ok_dados = (cod == 0 and "| Conflitos (não escritos) | 0 |" in txt and "| Faltando na versão nova | 0 |" in txt
                and "Resultado: **PASS**" in txt and levados == len(sint))
    # entradas novas vazias não dão conflito: valor real do setup, tolerância de projeto e Tmin ficam vazios na saída
    vazias = all(escritos.get(n) is None for n in escritos if n.startswith("ent_03_target_") and n.split("_")[-1][:1] in "v"
                 or n.startswith("ent_24_tmin"))
    cod_b, txt_b, _ = migrar("chave_h2v_0", {"ent_24_chave_h2v_forma_do_ackermann": 0})
    cod_c, txt_c, _ = migrar("chave_h9v_texto", {"ent_24_chave_h9v_forma_do_fx_exigido": "1"})
    nome_b, nome_c = "ent_24_chave_h2v_forma_do_ackermann", "ent_24_chave_h9v_forma_do_fx_exigido"
    ok_chaves = (cod_b == 1 and nome_b in txt_b and "Faltando na versão nova" in txt_b
                 and cod_c == 1 and nome_c in txt_c)
    cod_d, txt_d, saida_d = migrar("b5", {"ent_24_diametro_do_circulo_interno": 16.0})
    esc_d = dp.ler_por_nome(saida_d) if saida_d.exists() else {}
    ok_b5 = cod_d == 0 and esc_d.get("ent_24_diametro_do_circulo_interno") == 16.0
    cod_e, txt_e, saida_e = migrar("padrao", {})
    wb_e = openpyxl.load_workbook(saida_e) if saida_e.exists() else None
    b5_formula = bool(wb_e) and str(wb_e["24_CURVA"]["B5"].value).startswith("=ent_24_")
    if wb_e:
        wb_e.close()
    check("TC-WB50-004: migração por nome: viva V4.4 com valores SINTÉTICOS DE TESTE migra para a V5.0 com código 0, "
          "0 conflito, Faltando 0 e todos os dados levados; as entradas novas ficam vazias sem conflito; chave h2v = 0 ou "
          "h9v = \"1\" (texto) na viva dá código 1 com o nome listado; B5 diferente na viva é preservado e igual ao padrão "
          "mantém a fórmula do regulamento",
          ok_dados and vazias and ok_chaves and ok_b5 and cod_e == 0 and b5_formula,
          f"dados: código={cod} levados={levados}/{len(sint)} novas vazias={vazias}; chaves: h2v=0 código={cod_b}, h9v texto "
          f"código={cod_c}; B5=16: código={cod_d} preservado={ok_b5}; padrão: código={cod_e} B5 com fórmula={b5_formula} "
          "(valores de teste, não do carro)")


if __name__ == "__main__":
    ok_pre = pre_checagem()
    print(f"Pré-checagem (fora da contagem): {'OK' if ok_pre else 'FALHOU'}")
    main()
    n_pass = sum(1 for _, s, _ in results if s == "PASS")
    n_fail = sum(1 for _, s, _ in results if s == "FAIL")
    print("\n--- Resumo ---")
    print(f"{n_pass} PASS, {n_fail} FAIL, de {len(results)} testes")
    sys.exit(1 if (n_fail or not ok_pre) else 0)
