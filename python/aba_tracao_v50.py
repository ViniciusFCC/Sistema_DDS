"""B-K-TRACAO da V5.0 (incremento 9, parte 9c; EDR-072): a parcela de tração no gradiente de subesterço K, na forma (ii)
(direta + rigidez, escolhida no estudo `docs/inc9/estudo-k-tracao.md` e aprovada no passo do usuário, P1).

Oráculo: `equilibrio_linear.parcela_tracao(caso, a_y, forma="direta+rigidez", n_alfa=N_ALFA)` (Gillespie eq. 6-62 a 6-67,
pp. 223-225). A planilha calcula numa aba auxiliar nova, a `25_TRACAO`, no a_y da **linha k do eixo saturado** da grade
pedida da 17_EQ_PAR (a_y = k·0,05 g, o mesmo ponto em que a grade já tem as cargas, os termos do pneu e o Fx exigido por
arrasto induzido), e não no a_y limite interpolado (que não é uma linha da grade): a diferença é de no máximo 0,05 g e
fica dita no texto do K. Passos (os mesmos do oráculo):
1. W_f, W_r (pesos de eixo sem aerodinâmica), F_xr (a coluna `fxr` da grade, forma v43) e F_xf = −Crr·W_f;
2. C_α de cada eixo em α_0 (rigidez do eixo no ponto de operação do passo 1, `19_EQ_LINEAR`), com os termos da grade;
3. ΔK direto = (W_r·F_xr/C_r² − W_f·F_xf/C_f²)/G (eq. 6-67, termo 3);
4. κ de cada roda traseira que dá F_x = F_xr/2 (e F_x = 0, a base) no PAC2002 combinado: varredura de 32 pontos até a primeira
   troca de sinal e 50 bisseções (o oráculo usa Brent; a raiz é a mesma);
5. C_r' = −∂F_y,eixo/∂α com κ fixo (diferença central, passo `H_RIG`), F_y combinado do PAC2002 (G_yκ e S_Vyκ);
6. ΔK rigidez = −W_r·(1/C_r'(F_x) − 1/C_r'(0))/G; ΔK tração = ΔK direto + ΔK rigidez.
Vazio (h9 = 0): nada muda, o K fica o da V4.4. Limites declarados: F_x exigido ≤ 0 não é tratado (N/A), e a raiz de κ é a da
varredura (um alvo no pico entre dois pontos da varredura dá N/A, onde o oráculo faria a busca do extremo).
"""
from __future__ import annotations

import aba_equilibrio as ae
from aba_equilibrio import ABA16, ABA17, H_RIG, PRIMEIRA_LINHA, TERMOS, _mf
from catalogo_v50 import copiar_estilo, item, mapa_nomes
from nomes_v4_0 import Nome

BLOCO = "B-K-TRACAO"
EDR = "EDR-072"
ABA25 = "25_TRACAO"
M_VARREDURA = 32           # = mmm._N_VARREDURA
N_BISSECAO = 50
ULTIMA_GRADE = PRIMEIRA_LINHA + ae.GRADES[ABA17][1] - 1     # 64
COL_W = {"FL": "B", "FR": "C", "RL": "D", "RR": "E"}
RODAS_T = ("RL", "RR")
CASOS = (("fx", "alvo = F_xr/2"), ("z", "alvo = 0 (base)"))


def P(k: str) -> str:
    """Nome definido do coeficiente `k` do .tir (10_TIRE)."""
    return ae.nome_coef(k)


# ---------------------------------------------------------------------------------------------------------------------
# Layout (linhas da 25_TRACAO)
# ---------------------------------------------------------------------------------------------------------------------
def _layout() -> dict:
    L: dict = {}
    r = 4
    for k in ("act", "kk", "ay", "fxr", "Wf", "Wr", "fxf", "a0F", "a0R"):
        L[k] = r
        r += 1
    r += 1
    L["hdr_w"] = r
    r += 1
    for t in TERMOS:
        L[("t", t)] = r
        r += 1
    for k in ("fz", "gf"):
        L[k] = r
        r += 1
    for t in ("Dx", "SVx", "SHx", "Bx"):
        L[("x", t)] = r
        r += 1
    r += 1
    for k in ("descF", "descR", "cF", "cR", "kdir"):
        L[k] = r
        r += 1
    r += 1
    L["sec2"] = r
    r += 1
    for w in RODAS_T:
        L[("alfa", w)] = r                # α_ref + Δα da roda no referencial do projeto (ISO) em α_0 (sem o passo h)
        r += 1
    r += 1
    L["sec3"] = r
    r += 1
    for w in RODAS_T:
        for q, _ in CASOS:
            L[("bloco", w, q)] = r
            r += 12 + M_VARREDURA + 3 + N_BISSECAO + 2
    L["sec4"] = r
    r += 1
    for q, _ in CASOS:
        for sg in ("p", "m"):
            for w in RODAS_T:
                L[("fy", q, sg, w)] = r
                r += 1
        L[("cr", q)] = r
        r += 1
    r += 1
    L["sec5"] = r
    r += 1
    for k in ("crf", "crz", "krig", "ktr", "dk_g", "mot"):
        L[k] = r
        r += 1
    L["fim"] = r
    return L


L25 = _layout()
NOME25 = {
    "act": "res_25_tracao_ativa_h9_e_caso_valido", "kk": "res_25_linha_k_de_avaliacao",
    "ay": "res_25_a_y_de_avaliacao", "fxr": "res_25_fx_exigido_na_traseira", "kdir": "res_25_dk_direto",
    "krig": "res_25_dk_rigidez", "ktr": "res_25_dk_tracao", "mot": "res_25_motivo_do_n_a_da_tracao",
}
# Linhas novas da 16_EQUILIBRIO (A:E), logo abaixo do bloco do K (a bisseção do Ackermann fica nas colunas H a L)
LINHA16_TIT = 193
L16 = {"dk_dir": 194, "dk_rig": 195, "dk_tr": 196, "ay": 197, "mot": 198}
ROT16 = {"dk_dir": "ΔK direto (Gillespie eq. 6-67, termo 3)",
         "dk_rig": "ΔK rigidez (perda de C_α da traseira com o Fx; PAC2002 combinado)",
         "dk_tr": "ΔK tração (direto + rigidez)", "ay": "a_y de avaliação da parcela de tração",
         "mot": "Motivo do N/A da parcela de tração"}
NOME16_V50 = {"dk_dir": "res_16_dk_direto_na_planilha", "dk_rig": "res_16_dk_rigidez_na_planilha",
              "dk_tr": "res_16_dk_tracao_na_planilha", "ay": "res_16_a_y_de_avaliacao_da_tracao",
              "mot": "res_16_motivo_do_n_a_da_tracao"}


def nomes_k_tracao_v50() -> list[Nome]:
    out = []
    for k, nome in NOME25.items():
        out.append(Nome(nome, ABA25, f"B{L25[k]}", "res", "SUS-1012" if k in ("ktr", "krig", "kdir") else "", k))
    for k, nome in NOME16_V50.items():
        out.append(Nome(nome, ABA16, f"B{L16[k]}", "res", "SUS-1012", ROT16[k]))
    return out


# ---------------------------------------------------------------------------------------------------------------------
# Fórmulas
# ---------------------------------------------------------------------------------------------------------------------
def _mapa() -> dict:
    m = ae._Subst()
    for parte in (dict(ae.V40), {f"P_{k}": ae.nome_coef(k) for k in ae.COEF_TIR},
                  {e.chave: ae.NOME_ENT[e.chave] for e in ae.ENTRADAS16}, dict(ae.NOME16)):
        m.update(parte)
    return m


def _grade(col: str) -> str:
    return f"'{ABA17}'!${col}${PRIMEIRA_LINHA}:${col}${ULTIMA_GRADE}"


def _celula(chave, col: str = "B") -> str:
    """Como ler a célula da 25_TRACAO numa fórmula: o nome, se ela tem um (regra da V4.4), senão o endereço absoluto."""
    if col == "B" and chave in NOME25:
        return NOME25[chave]
    return f"${col}${L25[chave]}"


def fx_comb(w: str, kappa: str, alfa_file: str) -> str:
    """F_x combinado do PAC2002 da roda traseira `w` (tire_model.combined_forces, Fx): `kappa` e `alfa_file` são células ou
    expressões; os termos vêm das linhas locais da 25_TRACAO (colunas D e E)."""
    c = COL_W[w]
    dfz, Dx, SVx, SHx, Bx = (f"${c}${L25[('t', 'dfz')]}", f"${c}${L25[('x', 'Dx')]}", f"${c}${L25[('x', 'SVx')]}",
                              f"${c}${L25[('x', 'SHx')]}", f"${c}${L25[('x', 'Bx')]}")
    kx = f"({kappa}+{SHx})"
    cx = f"{P('PCX1')}*{P('LCX')}"
    ex = (f"MIN(({P('PEX1')}+{P('PEX2')}*{dfz}+{P('PEX3')}*{dfz}^2)*(1-{P('PEX4')}*SIGN({kx}))*{P('LEX')},1)")
    u = f"{Bx}*{kx}"
    fx0 = f"{Dx}*SIN({cx}*ATAN({u}-{ex}*({u}-ATAN({u}))))+{SVx}"
    bxa = f"{P('RBX1')}*COS(ATAN({P('RBX2')}*{kappa}))*{P('LXAL')}"
    exa = f"MIN({P('REX1')}+{P('REX2')}*{dfz},1)"
    g = lambda x: f"COS({P('RCX1')}*ATAN({bxa}*({x})-{exa}*({bxa}*({x})-ATAN({bxa}*({x})))))"
    gxa = f"({g(f'{alfa_file}+{P('RHX1')}')}/{g(P('RHX1'))})"
    return f"({gxa}*({fx0}))"


def fy_comb_iso(w: str, alfa_iso: str, kappa: str) -> str:
    """F_y combinado [N, ISO] da roda `w` (tire_model.wheel_forces: espelho nas rodas L e s_α, s_F): `alfa_iso` é α_ref + Δα
    no referencial do projeto; `kappa`, a célula do κ da roda."""
    c = COL_W[w]
    T = {t: f"${c}${L25[('t', t)]}" for t in TERMOS}
    left = w.endswith("L")
    af = f"({{s_a}}*(-({alfa_iso})))" if left else f"({{s_a}}*({alfa_iso}))"
    dfz, fz, gf = T["dfz"], f"${c}${L25['fz']}", f"${c}${L25['gf']}"
    # o Fz e o γ do pneu são os limitados (grade: Fzu e gf); a linha local `fz` traz o Fzu
    pure = _mf(T, f"({af}+{T['SHy']})")
    shyk = f"({P('RHY1')}+{P('RHY2')}*{dfz})"
    byk = f"{P('RBY1')}*COS(ATAN({P('RBY2')}*({af}-{P('RBY3')})))*{P('LYKA')}"
    eyk = f"MIN({P('REY1')}+{P('REY2')}*{dfz},1)"
    gk = lambda x: f"COS({P('RCY1')}*ATAN({byk}*({x})-{eyk}*({byk}*({x})-ATAN({byk}*({x})))))"
    gyk = f"({gk(f'{kappa}+{shyk}')}/{gk(shyk)})"
    dvyk = f"{T['muy']}*{fz}*({P('RVY1')}+{P('RVY2')}*{dfz}+{P('RVY3')}*{gf})*COS(ATAN({P('RVY4')}*{af}))"
    svyk = f"{dvyk}*SIN({P('RVY5')}*ATAN({P('RVY6')}*{kappa}))*{P('LVYKA')}"
    fy_file = f"({gyk}*({pure})+{svyk})"
    return f"(-({{s_f}}*{fy_file}))" if left else f"({{s_f}}*{fy_file})"


def montar_aba(wb) -> list[dict]:
    """Cria a 25_TRACAO (depois da 24_CURVA) e devolve os itens do catálogo."""
    if ABA25 in wb.sheetnames:
        raise ValueError(f"a aba {ABA25} já existe")
    ws = wb.create_sheet(ABA25, index=wb.sheetnames.index("24_CURVA") + 1)
    m = _mapa()
    est = ae._estilos(wb)
    cat: list[dict] = []

    def put(cel: str, formula, motivo: str = "parcela de tração no K", estilo: str | None = None) -> None:
        texto = formula.format_map(m) if isinstance(formula, str) and "{" in formula and formula.startswith("=") else formula
        ws[cel] = texto
        if estilo:
            ae._estilo(ws[cel], est, estilo)
        cat.append(item(ABA25, cel, None, texto, BLOCO, motivo, EDR))

    def rot(lin: int, texto: str, estilo: str = "rotulo") -> None:
        ws[f"A{lin}"] = texto
        ae._estilo(ws[f"A{lin}"], est, estilo)
        cat.append(item(ABA25, f"A{lin}", None, texto, BLOCO, "rótulo", EDR))

    ws["A1"] = ("25_TRACAO — parcela de tração no gradiente de subesterço K, forma (ii) direta + rigidez "
                "(Gillespie eq. 6-62 a 6-67, pp. 223-225; EDR-072)")
    ws["A2"] = ("Cálculo auxiliar da 16_EQUILIBRIO (B181 a B184 e as linhas 193 a 198). Avaliada no a_y da linha k do eixo saturado "
                "da grade pedida (17_EQ_PAR, 0,05 g); só com a chave h9 ligada. Oráculo: equilibrio_linear.parcela_tracao.")
    ae._estilo(ws["A1"], est, "titulo")
    ae._estilo(ws["A2"], est, "secao")
    cat.append(item(ABA25, "A1", None, ws["A1"].value, BLOCO, "título", EDR))
    cat.append(item(ABA25, "A2", None, ws["A2"].value, BLOCO, "nota", EDR))
    ws.column_dimensions["A"].width = 58
    for c in "BCDE":
        ws.column_dimensions[c].width = 22

    def livre(cel: str, texto: str) -> None:
        ws[cel] = texto
        cat.append(item(ABA25, cel, None, texto, BLOCO, "rótulo", EDR))

    h9, ok = "{h9}", "{ok}"
    kk_mapa = "res_16_linha_k_do_eixo_saturado_intervalo_do_c"
    rot(L25["act"], "Parcela de tração ativa (chave h9 = 1 e caso válido)")
    put(f"B{L25['act']}", f"=IF(AND({h9}=1,{ok}=1),1,0)", estilo="calc")
    rot(L25["kk"], "Linha k de avaliação (linha k do eixo saturado, grade pedida)")
    put(f"B{L25['kk']}", f'=IF(AND({_celula("act")}=1,ISNUMBER({kk_mapa})),{kk_mapa},"N/A")', estilo="calc")
    rot(L25["ay"], "a_y de avaliação [m/s²]")
    put(f"B{L25['ay']}", f'=IF(ISNUMBER({_celula("kk")}),INDEX({_grade("C")},{_celula("kk")}),"N/A")', estilo="calc")
    rot(L25["fxr"], "F_xr: Fx exigido na traseira (forma v43; coluna fxr da grade) [N]")
    put(f"B{L25['fxr']}", f'=IF(ISNUMBER({_celula("kk")}),INDEX({_grade(ae.CL17["fxr"])},{_celula("kk")}),"N/A")',
        estilo="calc")
    rot(L25["Wf"], "W_f: peso do eixo dianteiro sem aerodinâmica [N]")
    put(f"B{L25['Wf']}", "={stFL}+{stFR}", estilo="calc")
    rot(L25["Wr"], "W_r: peso do eixo traseiro sem aerodinâmica [N]")
    put(f"B{L25['Wr']}", "={stRL}+{stRR}", estilo="calc")
    rot(L25["fxf"], "F_xf = −Crr·W_f (rolamento da dianteira) [N]")
    put(f"B{L25['fxf']}", f'=IF(ISNUMBER({{crr}}),-{{crr}}*{_celula("Wf")},0)', estilo="calc")
    for e in "FR":
        rot(L25[f"a0{e}"], f"α_0 do eixo {'dianteiro' if e == 'F' else 'traseiro'} (ângulo exigido em a_y = 0, 19_EQ_LINEAR) [rad]")
        put(f"B{L25[f'a0{e}']}", f"='19_EQ_LINEAR'!${ae.CL19[f'ang_{e}']}${ae.LINHA_AUX19}", estilo="calc")
    livre(f"A{L25['hdr_w']}", "Termos do pneu na linha k (copiados da grade pedida)")
    ae._estilo(ws[f"A{L25['hdr_w']}"], est, "secao")
    for c, col in COL_W.items():
        livre(f"{col}{L25['hdr_w']}", c)
        ae._estilo(ws[f"{col}{L25['hdr_w']}"], est, "cab")
    kk = _celula("kk")
    for t in TERMOS:
        rot(L25[("t", t)], f"termo {t}")
        for c, col in COL_W.items():
            put(f"{col}{L25[('t', t)]}", f'=IF(ISNUMBER({kk}),INDEX({_grade(ae.CL17[(t, c)])},{kk}),"N/A")', estilo="calc")
    rot(L25["fz"], "Fz limitado (Fzu) [N]")
    rot(L25["gf"], "γ limitado no referencial do arquivo (gf) [rad]")
    for c, col in COL_W.items():
        put(f"{col}{L25['fz']}", f'=IF(ISNUMBER({kk}),INDEX({_grade(ae.CL17["Fzu_" + c])},{kk}),"N/A")', estilo="calc")
        put(f"{col}{L25['gf']}", f'=IF(ISNUMBER({kk}),INDEX({_grade(ae.CL17["gf_" + c])},{kk}),"N/A")', estilo="calc")
    for t in ("Dx", "SVx", "SHx", "Bx"):
        rot(L25[("x", t)], f"termo de tração {t} (rodas traseiras)")
        for c in RODAS_T:
            put(f"{COL_W[c]}{L25[('x', t)]}", f'=IF(ISNUMBER({kk}),INDEX({_grade(ae.CL17[(t, c)])},{kk}),"N/A")',
                estilo="calc")
    # Rigidez de eixo (C_α) em α_0: -(Fy(α_0 + h) - Fy(α_0 - h))/(2h), o `_rigidez_eixo` do oráculo
    for e in "FR":
        l, r = ae.RODAS_EIXO[e]
        fzl, fzr = f"${COL_W[l]}${L25['fz']}", f"${COL_W[r]}${L25['fz']}"
        rot(L25[f"desc{e}"], f"Eixo {'dianteiro' if e == 'F' else 'traseiro'}: descolamento (Fz ≤ 0)?")
        put(f"B{L25[f'desc{e}']}", f'=IF(ISNUMBER({kk}),IF(OR({fzl}<=0,{fzr}<=0),"descolamento","-"),"N/A")', estilo="calc")
        TT = {c: {t: f"${COL_W[c]}${L25[('t', t)]}" for t in TERMOS} for c in ae.RODAS_EIXO[e]}
        a0 = _celula(f"a0{e}")
        fy = lambda a: ae._fy_eixo19(e, a, TT)
        rot(L25[f"c{e}"], f"C_α do eixo {'dianteiro' if e == 'F' else 'traseiro'} em α_0 [N/rad]")
        corpo = f"-({fy(a0 + '+' + H_RIG)}-{fy(a0 + '-' + H_RIG)})/(2*{H_RIG})"
        put(f"B{L25[f'c{e}']}", f'=IF(AND(ISNUMBER({kk}),ISNUMBER({a0}),{_celula(f"desc{e}")}="-"),{corpo},"N/A")',
            estilo="calc")
    rot(L25["kdir"], "ΔK direto = (W_r·F_xr/C_r² − W_f·F_xf/C_f²)/G [rad/(m/s²)]")
    cF, cR = _celula("cF"), _celula("cR")
    put(f"B{L25['kdir']}", (f'=IF(AND(ISNUMBER({_celula("fxr")}),ISNUMBER({cF}),ISNUMBER({cR})),IF(AND({cF}>0,{cR}>0),'
                            f'({_celula("Wr")}*{_celula("fxr")}/{cR}^2-{_celula("Wf")}*{_celula("fxf")}/{cF}^2)/9.81,"N/A"),'
                            f'"N/A")'), estilo="calc")
    # α de cada roda traseira em α_0 (sem o passo h), referencial do projeto
    rot(L25["sec2"], "α da roda traseira em α_0: α_0 + Δα (toe e Ackermann) [rad]", "secao")
    for w in RODAS_T:
        rot(L25[("alfa", w)], f"α_{w} = α_0R + Δα_{w}")
        put(f"B{L25[('alfa', w)]}", f"=IF(ISNUMBER({_celula('a0R')}),{_celula('a0R')}+{{da_{w}}},\"N/A\")", estilo="calc")
    # Busca de κ por roda e alvo
    rot(L25["sec3"], "κ de cada roda traseira (PAC2002 combinado; varredura de 32 pontos e 50 bisseções)", "secao")
    kap = {}
    for w in RODAS_T:
        for q, desc in CASOS:
            r0 = L25[("bloco", w, q)]
            rot(r0, f"Roda {w}: {desc}", "secao")
            alvo = f'IF(ISNUMBER({_celula("fxr")}),{_celula("fxr")}/2,"N/A")' if q == "fx" else "0"
            lin = {k: r0 + i for i, k in enumerate(("tgt", "af", "f0", "s", "x1", "idx", "lo0", "hi0", "kap", "st"), 1)}
            rot(lin["tgt"], "alvo de Fx da roda [N]")
            put(f"B{lin['tgt']}", f"={alvo}", estilo="calc")
            rot(lin["af"], "α no referencial do arquivo (s_α·α, espelho nas rodas L) [rad]")
            alfa = _celula(("alfa", w))
            put(f"B{lin['af']}", f'=IF(ISNUMBER({alfa}),{{s_a}}*{"(-" + alfa + ")" if w.endswith("L") else alfa},"N/A")',
                estilo="calc")
            tgt, af = f"$B${lin['tgt']}", f"$B${lin['af']}"
            pronto = f"AND(ISNUMBER({tgt}),ISNUMBER({af}),ISNUMBER({_celula('kk')}),ISNUMBER({COL_W[w]}${L25[('x', 'Dx')]}))"
            rot(lin["f0"], "f(0) = Fx(κ = 0) − alvo [N]")
            put(f"B{lin['f0']}", f'=IF({pronto},{fx_comb(w, "0", af)}-{tgt},"N/A")', estilo="calc")
            f0 = f"$B${lin['f0']}"
            rot(lin["s"], "s = sinal de f(0) (+1 se f(0) > 0)")
            put(f"B{lin['s']}", f'=IF(ISNUMBER({f0}),IF({f0}>0,1,-1),"N/A")', estilo="calc")
            rot(lin["x1"], "extremo da varredura (KPUMIN se f(0) > 0, KPUMAX senão)")
            put(f"B{lin['x1']}", f'=IF(ISNUMBER({f0}),IF({f0}>0,{{P_KPUMIN}},{{P_KPUMAX}}),"N/A")', estilo="calc")
            s, x1 = f"$B${lin['s']}", f"$B${lin['x1']}"
            ini = lin["st"] + 2
            fim_scan = ini + M_VARREDURA - 1
            for i in range(1, M_VARREDURA + 1):
                rr = ini + i - 1
                put(f"B{rr}", f'=IF(ISNUMBER({x1}),{x1}*{i}/{M_VARREDURA},"N/A")', estilo="calc")
                put(f"C{rr}", f'=IF(ISNUMBER(B{rr}),{s}*({fx_comb(w, f"B{rr}", af)}-{tgt}),"N/A")', estilo="calc")
                livre(f"A{rr}", f"varredura i = {i}")
            rot(lin["idx"], "primeira posição i da varredura com s·f ≤ 0 (0 = nenhuma)")
            put(f"B{lin['idx']}", f'=IF(ISNUMBER({f0}),IFERROR(MATCH(TRUE,INDEX(C{ini}:C{fim_scan}<=0,0),0),0),"N/A")',
                estilo="calc")
            idx = f"$B${lin['idx']}"
            rot(lin["lo0"], "extremo inferior da bisseção")
            put(f"B{lin['lo0']}", f'=IF(AND(ISNUMBER({idx}),{idx}>0),{x1}*({idx}-1)/{M_VARREDURA},"N/A")', estilo="calc")
            rot(lin["hi0"], "extremo superior da bisseção")
            put(f"B{lin['hi0']}", f'=IF(AND(ISNUMBER({idx}),{idx}>0),{x1}*{idx}/{M_VARREDURA},"N/A")', estilo="calc")
            b0 = fim_scan + 3
            livre(f"A{b0 - 1}", "bisseção: lo, hi, s·f(meio)")
            for j in range(N_BISSECAO):
                rr = b0 + j
                lo, hi, fm = f"B{rr}", f"C{rr}", f"D{rr}"
                if j == 0:
                    put(lo, f"=$B${lin['lo0']}", estilo="calc")
                    put(hi, f"=$B${lin['hi0']}", estilo="calc")
                else:
                    put(lo, f'=IF(ISNUMBER(D{rr - 1}),IF(D{rr - 1}<=0,B{rr - 1},(B{rr - 1}+C{rr - 1})/2),"N/A")', estilo="calc")
                    put(hi, f'=IF(ISNUMBER(D{rr - 1}),IF(D{rr - 1}<=0,(B{rr - 1}+C{rr - 1})/2,C{rr - 1}),"N/A")', estilo="calc")
                put(fm, f'=IF(AND(ISNUMBER({lo}),ISNUMBER({hi})),{s}*({fx_comb(w, f"(({lo}+{hi})/2)", af)}-{tgt}),"N/A")',
                    estilo="calc")
            ult = b0 + N_BISSECAO - 1
            rot(lin["kap"], "κ da roda")
            put(f"B{lin['kap']}", (f'=IF(ISNUMBER({f0}),IF({f0}=0,0,IF(AND(ISNUMBER({idx}),{idx}>0),'
                                   f'(B{ult}+C{ult})/2,"N/A")),"N/A")'), estilo="calc")
            rot(lin["st"], "situação da busca")
            put(f"B{lin['st']}", (f'=IF(NOT(ISNUMBER({f0})),"sem dados",IF({f0}=0,"κ = 0",IF(AND(ISNUMBER({idx}),{idx}>0),'
                                  f'"ok","tração excede o atrito longitudinal em {w} (sem κ)")))'), estilo="calc")
            kap[(w, q)] = f"$B${lin['kap']}"
    # C_α da traseira com κ fixo: diferença central em α_ref
    rot(L25["sec4"], "F_y combinado de cada roda traseira em α_0 ± h com κ fixo [N, ISO]", "secao")
    for q, desc in CASOS:
        for sg, op in (("p", "+"), ("m", "-")):
            for w in RODAS_T:
                lin = L25[("fy", q, sg, w)]
                rot(lin, f"F_y {w}, α_0 {op} h, {desc}")
                alfa = _celula(("alfa", w))
                k = kap[(w, q)]
                put(f"B{lin}", f'=IF(AND(ISNUMBER({alfa}),ISNUMBER({k})),{fy_comb_iso(w, alfa + op + H_RIG, k)},"N/A")',
                    estilo="calc")
        lin = L25[("cr", q)]
        rot(lin, f"C_r' com κ fixo ({desc}) [N/rad]")
        fyp = "+".join(f"$B${L25[('fy', q, 'p', w)]}" for w in RODAS_T)
        fym = "+".join(f"$B${L25[('fy', q, 'm', w)]}" for w in RODAS_T)
        ok_all = ",".join(f"ISNUMBER($B${L25[('fy', q, sg, w)]})" for sg in ("p", "m") for w in RODAS_T)
        put(f"B{lin}", f'=IF(AND({ok_all},{_celula("descR")}="-"),-(({fyp})-({fym}))/(2*{H_RIG}),"N/A")', estilo="calc")
    rot(L25["sec5"], "Resultado: ΔK rigidez, ΔK tração e motivo", "secao")
    rot(L25["crf"], "C_r'(F_xr) [N/rad]")
    put(f"B{L25['crf']}", f"=$B${L25[('cr', 'fx')]}", estilo="calc")
    rot(L25["crz"], "C_r'(0) [N/rad]")
    put(f"B{L25['crz']}", f"=$B${L25[('cr', 'z')]}", estilo="calc")
    crf, crz = _celula("crf"), _celula("crz")
    rot(L25["krig"], "ΔK rigidez = −W_r·(1/C_r'(F_xr) − 1/C_r'(0))/G [rad/(m/s²)]")
    put(f"B{L25['krig']}", (f'=IF(AND(ISNUMBER({crf}),ISNUMBER({crz})),IF(AND({crf}>0,{crz}>0),'
                            f'-{_celula("Wr")}*(1/{crf}-1/{crz})/9.81,"N/A"),"N/A")'), estilo="calc")
    rot(L25["ktr"], "ΔK tração = ΔK direto + ΔK rigidez [rad/(m/s²)]")
    kd, kr = _celula("kdir"), _celula("krig")
    put(f"B{L25['ktr']}", f'=IF(AND(ISNUMBER({kd}),ISNUMBER({kr})),{kd}+{kr},"N/A")', estilo="calc")
    rot(L25["dk_g"], "ΔK tração [°/g]")
    put(f"B{L25['dk_g']}", f'=IF(ISNUMBER({_celula("ktr")}),DEGREES({_celula("ktr")})*9.81,"N/A")', estilo="calc")
    rot(L25["mot"], "Motivo do N/A da parcela de tração")
    stat = lambda w, q: f"$B${L25[('bloco', w, q)] + 10}"
    motivos = (f'IF({_celula("act")}<>1,"tração desligada (chave h9) ou caso inválido",'
               f'IF(NOT(ISNUMBER({kk})),"a_y de avaliação indisponível (veredito N/A)",'
               f'IF(NOT(ISNUMBER({_celula("fxr")})),"Fx exigido indisponível ("&{_celula("fxr")}&")",'
               f'IF(OR(NOT(ISNUMBER({cF})),NOT(ISNUMBER({cR}))),"C_α do eixo N/A (descolamento ou C ≤ 0)",'
               f'IF({_celula("fxr")}<=0,"F_xr ≤ 0: a planilha não trata tração negativa",'
               + "".join(f'IF({stat(w, q)}<>"ok",IF({stat(w, q)}<>"κ = 0",{stat(w, q)},"-"),' for w in RODAS_T for q in ("fx",))
               + f'IF(OR(NOT(ISNUMBER({crf})),NOT(ISNUMBER({crz}))),"C_r\' com tração N/A","-")'
               + ")" * len(RODAS_T) + ")))))")
    put(f"B{L25['mot']}", f"={motivos}", estilo="calc")
    return cat


# ---------------------------------------------------------------------------------------------------------------------
# 16_EQUILIBRIO: K com a parcela, texto e linhas novas
# ---------------------------------------------------------------------------------------------------------------------
TEXTO_K_ANTES = ("pneus + transferência + deslocamento com a carga (ply steer, conicidade, toe e camber estático) + camber + "
                 "roll steer; sem compliance, torque de alinhamento e tração")
TEXTO_K_COM_TRACAO = ("pneus + transferência + deslocamento com a carga (ply steer, conicidade, toe e camber estático) + camber + "
                      "roll steer + tração (Gillespie p. 223-225, secante no a_y da linha k do eixo saturado, ver "
                      "25_TRACAO); sem compliance e torque de alinhamento")
LIMITE_K_V44 = ("Limitação (EDR-066): o K não inclui o arrasto, a resistência ao rolamento nem o Fx exigido pelo balanço "
                "completo (hipóteses 10 e 9b da escada); num caso sintético, sem dado do carro, a diferença foi "
                "ΔK = +1,57 °/g. A confirmar com dados do T11.")
LIMITE_K_V50 = ("Limitação (EDR-066 e EDR-072): sem compliance e torque de alinhamento; a tração entra por aproximação "
                "(Gillespie p. 223-225, forma direta + rigidez), secante no a_y da linha k do eixo saturado da grade pedida "
                "(0,05 g), e só com a chave h9 ligada; com h9 desligada o K é o da V4.4. A confirmar com dados do T11.")


def bloco_k_tracao_v50(wb) -> list[dict]:
    """B-K-TRACAO: cria a 25_TRACAO, troca o K da 16_EQUILIBRIO (B181, B183, B184, o texto B188 e o F188) para incluir a
    parcela quando h9 = 1, acrescenta a pior origem de CdA, Crr e ρ nas células de K e as linhas 193 a 198."""
    cat = montar_aba(wb)
    ws = wb[ABA16]
    mapa = mapa_nomes(wb)
    m = _mapa()
    h9 = m["h9"]
    nome = lambda k: NOME25[k]

    def trocar(cel: str, antes: str, novo: str, motivo: str) -> None:
        if ws[cel].value != antes:
            raise ValueError(f"{ABA16}!{cel}: a V4.4 não é a esperada: {ws[cel].value!r}")
        ws[cel] = novo
        cat.append(item(ABA16, cel, antes, novo, BLOCO, motivo, EDR))

    k19 = "res_19_k_total_linha_0"
    trocar("B181", f"={k19}",
           f'=IF({h9}=1,IF(AND(ISNUMBER({k19}),ISNUMBER({nome("ktr")})),{k19}+{nome("ktr")},"N/A"),{k19})',
           "K total inclui a parcela de tração com h9 ligada")
    trocar("B183", "=res_19_k_total_em_g_linha_0", '=IF(ISNUMBER(res_16_k_total),DEGREES(res_16_k_total)*9.81,"N/A")',
           "K em °/g lê o K total da própria linha")
    trocar("B184", "=res_19_motivo_do_n_a_do_k_linha_0",
           f'=IF(AND({h9}=1,ISNUMBER({k19}),NOT(ISNUMBER({nome("ktr")}))),{nome("mot")},res_19_motivo_do_n_a_do_k_linha_0)',
           "motivo do N/A inclui o da parcela de tração")
    # pior origem: CdA, Crr e ρ entram quando a parcela entra (h9 ligada)
    extra = (f',IF({h9}=1,MAX(IFERROR(MATCH(org_16_cda,Origens,0),6),IFERROR(MATCH(org_16_crr_resistencia_ao_rolamento,'
             f'Origens,0),6),IFERROR(MATCH(org_16_rho_densidade_do_ar,Origens,0),6)),0)')
    for cel in ("E181", "E183", "E184", "E185", "E186", "E188"):
        antes = ws[cel].value
        if not (isinstance(antes, str) and antes.startswith("=INDEX(Origens,MAX(") and antes.endswith("))")):
            raise ValueError(f"{ABA16}!{cel}: a pior origem não tem a forma esperada")
        trocar(cel, antes, antes[:-2] + extra + "))", "a pior origem do K inclui CdA, Crr e ρ (h9 ligada)")
    antes_b188 = ws["B188"].value
    if antes_b188.count(TEXTO_K_ANTES) != 1:
        raise ValueError("B188: o trecho do texto do K não aparece uma vez")
    novo_b188 = antes_b188.replace(f'" °/g ({TEXTO_K_ANTES}) · "',
                                   f'" °/g ("&IF({h9}=1,"{TEXTO_K_COM_TRACAO}","{TEXTO_K_ANTES}")&") · "')
    if novo_b188 == antes_b188:
        # o trecho vem dentro de uma cadeia maior de texto: troca só o texto
        novo_b188 = antes_b188.replace(TEXTO_K_ANTES, f'"&IF({h9}=1,"{TEXTO_K_COM_TRACAO}","{TEXTO_K_ANTES}")&"')
    trocar("B188", antes_b188, novo_b188, "o texto do K diz como a tração entra")
    antes_f = ws["F188"].value
    if LIMITE_K_V44 not in antes_f:
        raise ValueError("F188: a limitação da V4.4 não é a esperada")
    trocar("F188", antes_f, antes_f.replace(LIMITE_K_V44, LIMITE_K_V50), "limitação do K e ponto de avaliação (P2)")
    # linhas novas
    ws[f"A{LINHA16_TIT}"] = "Parcela de tração no K (V5.0; EDR-072): resumo da 25_TRACAO, só com a chave h9 ligada"
    copiar_estilo(ws, "A175", f"A{LINHA16_TIT}")
    cat.append(item(ABA16, f"A{LINHA16_TIT}", None, ws[f"A{LINHA16_TIT}"].value, BLOCO, "título", EDR))
    fontes = {"dk_dir": (f'=IF(ISNUMBER({nome("kdir")}),DEGREES({nome("kdir")})*9.81,"N/A")', "°/g"),
              "dk_rig": (f'=IF(ISNUMBER({nome("krig")}),DEGREES({nome("krig")})*9.81,"N/A")', "°/g"),
              "dk_tr": (f'=IF(ISNUMBER({nome("ktr")}),DEGREES({nome("ktr")})*9.81,"N/A")', "°/g"),
              "ay": (f'=IF(ISNUMBER({nome("ay")}),{nome("ay")},"N/A")', "m/s²"),
              "mot": (f"={nome('mot')}", "-")}
    for k, (f, un) in fontes.items():
        lin = L16[k]
        for col, v in (("A", ROT16[k]), ("B", f), ("C", un), ("D", "F13; equilibrio_linear.parcela_tracao (EDR-072)")):
            ws[f"{col}{lin}"] = v
            copiar_estilo(ws, f"{col}176", f"{col}{lin}")
            cat.append(item(ABA16, f"{col}{lin}", None, v, BLOCO, "resumo da parcela de tração", EDR))
    return cat
