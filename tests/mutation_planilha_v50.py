"""Mutação da planilha V5.0 (incremento 9, parte 9c, Task 21): cinco erros plantados numa CÓPIA da V5.0 de excel/ (openpyxl, em
pasta temporária; excel/ nunca é gravada), que o teste tests/test_workbook_v5_0.py (TC-WB50-006, o oráculo) tem de pegar, mais o
mutante identidade (T17 do PR #37: a regeneração sem mudança), que tem de SOBREVIVER, para provar que a mutação não reprova o que
está certo. O arquivo mutado vai ao teste por DDS_V50 e os casos, por DDS_CASOS50:
  (a) sinal da parcela de tração: 16_EQUILIBRIO B181, `+ΔK` -> `-ΔK`;
  (b) troca de CdA por Crr: 25_TRACAO, o F_xf = −Crr·W_f lê o CdA;
  (c) ordem de precedência TBD e sem setup trocada: 03_TARGETS O5, a regra do TBD desligada (a ficha TBD sem setup passa a dizer
      "sem valor real do setup");
  (d) sinal do resíduo: 03_TARGETS Z7, `resultado − target` -> `target − resultado`;
  (e) contador que ignora "(vazia)": 14_DASHBOARD, a linha "(vazia)" passa a dar 0;
  (f) identidade: a cópia sem mudança.
Cada mutante confere antes que o trecho aparece exatamente uma vez. "Detectado" = o teste termina dentro do tempo, sai com
código != 0 e tem [FAIL] de TC-WB50-006. Casos: TR_BASE, FI_ESTADOS, FI_TBD_SEM_SETUP e DIR_ORIGENS_VAZIAS; o TC-WB50-008 fica
PULADO (DDS_CASOS50). Excel (DDS_RECALC=excel). Esperado: 5/5 e o identidade vivo.
Roda como script: uv run python -X utf8 tests/mutation_planilha_v50.py
Código de saída: 0 = os cinco detectados e o identidade vivo; 1 = algum escapou ou o identidade morreu; 2 = pré-checagem falhou
ou lista desatualizada; 3 = sem motor.
"""
import os
import re
import shutil
import sys
import tempfile

import openpyxl

from executor_testes import CODIGO_TEMPO, Execucao, executar, orcamento_do_ambiente

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TESTE = os.path.join("tests", "test_workbook_v5_0.py")
V50 = os.path.join(ROOT, "excel", "FSAE_EV_Suspension_Fase1_V5_0.xlsx")
RE_RESUMO = re.compile(r"^(\d+) PASS, 0 FAIL, de (\d+) testes$")
RE_FAIL = re.compile(r"^\[FAIL\] (TC-WB50-006[^ ]*)")
TIMEOUT = 3600
ORCAMENTO = orcamento_do_ambiente(30000)
CASOS = "TR_BASE,FI_ESTADOS,FI_TBD_SEM_SETUP,DIR_ORIGENS_VAZIAS"

# nome -> (aba, célula, regex do trecho (uma ocorrência) ou texto, texto novo)
muts = {
    "sinal da parcela de tração (B181: +ΔK -> -ΔK)":
        ("16_EQUILIBRIO", "B181", r"res_19_k_total_linha_0\+res_25_dk_tracao", "res_19_k_total_linha_0-res_25_dk_tracao"),
    "CdA no lugar do Crr (25_TRACAO: F_xf = −Crr·W_f lê o CdA)":
        ("25_TRACAO", "B10", r"-ent_16_crr_resistencia_ao_rolamento\*", "-ent_16_cda*"),
    "TBD desligado na coerência (O5: ficha TBD sem setup)":
        ("03_TARGETS", "O5", r"IF\(OR\([^\n]*?\),\"NÃO AVALIÁVEL: meta sem valor ou papel \(TBD\)\"", 'IF(FALSE,"NÃO AVALIÁVEL: meta sem valor ou papel (TBD)"'),
    "sinal do resíduo (Z7: resultado − target -> target − resultado)":
        ("03_TARGETS", "Z7", None, None),
    "contador sem a linha (vazia) (14_DASHBOARD)":
        ("14_DASHBOARD", None, "=SUMPRODUCT(--(TRIM(", "=0*SUMPRODUCT(--(TRIM("),
}


def tempo_esgotado():
    return Execucao(CODIGO_TEMPO, "", "", 0.0, True)


def rodar(arquivo=None, orcamento=None):
    """Roda o teste com a V5.0 de `arquivo` (None = a de excel/, intacta). Devolve Execucao."""
    orcamento = orcamento or ORCAMENTO
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONUNBUFFERED="1", DDS_RECALC="excel",
               DDS_CASOS50=CASOS)
    if arquivo:
        env["DDS_V50"] = arquivo
    else:
        env.pop("DDS_V50", None)
    if orcamento.restante() <= 0:
        return tempo_esgotado()
    out = executar([sys.executable, "-X", "utf8", TESTE], cwd=ROOT, env=env, timeout_s=min(TIMEOUT, orcamento.restante()))
    print(f"  tempo da rodada: {out.tempo_s:.0f} s (orçamento restante {orcamento.restante():.0f} s)", flush=True)
    return out


def falhas_006(out):
    return [m.group(1) for m in (RE_FAIL.match(l) for l in out.stdout.splitlines()) if m]


def detectado(out, falhas=None):
    falhas = falhas_006(out) if falhas is None else falhas
    return (not out.estourou) and out.returncode != 0 and bool(falhas)


def resumo(out):
    return (out.stdout.strip().splitlines() or [""])[-1]


def mutar(wb, aba, cel, a, b):
    """Aplica o mutante em `wb` (em memória); devolve False se o trecho não aparece exatamente uma vez."""
    ws = wb[aba]
    if aba == "03_TARGETS" and cel == "Z7":
        f = ws[cel].value
        m = re.fullmatch(r"=IF\(AND\((.*?),ISNUMBER\((.*?)\),ISNUMBER\((.*?)\)\),(.*?)-(.*?),\"-\"\)", f)
        if not m:
            return False
        ws[cel].value = f"=IF(AND({m.group(1)},ISNUMBER({m.group(2)}),ISNUMBER({m.group(3)})),{m.group(5)}-{m.group(4)},\"-\")"
        return True
    if aba == "14_DASHBOARD":
        alvo = [c for lin in ws.iter_rows() for c in lin if isinstance(c.value, str) and a in c.value]
        if len(alvo) != 1:
            return False
        alvo[0].value = alvo[0].value.replace(a, b, 1)
        return True
    f = ws[cel].value
    if not isinstance(f, str):
        return False
    if len(re.findall(a, f)) != 1:
        return False
    ws[cel].value = re.sub(a, lambda _m: b, f, count=1)
    return True


def gravar(destino, mutante=None):
    wb = openpyxl.load_workbook(V50)
    try:
        if mutante is not None and not mutar(wb, *mutante):
            print("ERRO: lista de mutantes desatualizada ->", mutante[:2])
            sys.exit(2)
        wb.save(destino)
    finally:
        wb.close()


def main():
    wb = openpyxl.load_workbook(V50)
    try:
        for nome, mu in muts.items():           # a lista confere antes de gastar tempo no Excel
            if not mutar(wb, *mu):
                print("ERRO: lista de mutantes desatualizada ->", nome)
                sys.exit(2)
    finally:
        wb.close()
    out = rodar()
    if out.estourou:
        print("PRE-CHECAGEM FALHOU: tempo esgotado")
        sys.exit(2)
    if out.stdout.startswith("NÃO EXECUTÁVEL"):
        print(out.stdout.strip().splitlines()[0])
        sys.exit(3)
    m = RE_RESUMO.match(resumo(out))
    if out.returncode != 0 or not m or m.group(1) != m.group(2) or int(m.group(1)) == 0:
        print("PRE-CHECAGEM FALHOU: original ->", resumo(out), "| código", out.returncode)
        print(out.stdout[-3000:], out.stderr[-2000:])
        sys.exit(2)
    print("PRE-CHECAGEM OK: original ->", resumo(out), flush=True)
    det = 0
    for nome, mu in muts.items():
        d = tempfile.mkdtemp(prefix="dds_mut_v50_")
        try:
            arq = os.path.join(d, "V5_0_mutada.xlsx")
            gravar(arq, mu)
            out = rodar(arq)
        finally:
            shutil.rmtree(d, ignore_errors=True)
        falhas = falhas_006(out)
        ok = detectado(out, falhas)
        det += ok
        if out.estourou:
            print("NÃO DETECTADO (tempo)", nome, flush=True)
            continue
        extra = "" if ok or out.returncode == 0 else f" (código {out.returncode}: {resumo(out)})"
        print(("DETECTADO     " if ok else "NÃO DETECTADO "), nome, "->", "; ".join(falhas) if falhas else "nenhum FAIL de TC-WB50-006",
              extra, flush=True)
    d = tempfile.mkdtemp(prefix="dds_mut_v50_")
    try:
        arq = os.path.join(d, "V5_0_identidade.xlsx")
        gravar(arq)
        out = rodar(arq)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    m = RE_RESUMO.match(resumo(out))
    vivo = (not out.estourou) and out.returncode == 0 and bool(m) and m.group(1) == m.group(2)
    print(("VIVO (esperado) " if vivo else "MORREU (erro: a mutação reprova o que está certo) "), "mutante identidade ->", resumo(out), flush=True)
    print(det, "/", len(muts), "+ identidade", "viva" if vivo else "morta")
    sys.exit(0 if (det == len(muts) and vivo) else 1)


if __name__ == "__main__":
    main()
