# Parcela de tração no gradiente de subesterço K (incremento 9, Task 7)

**Caso sintético, não é dado do carro.** O estudo parte do caso do pneu-1 (`data/casos/caso_pneu1_demonstrativo.json`,
EDR-075), que é o caso da V4.4 rodando com o .tir de 12 psi do TTC Round 6. Sobre ele liga a tração na traseira com os
mesmos valores sintéticos da escada: ρ = 1,2 kg/m³, CdA = 1,0 m² e Crr = 0,015. CdA e Crr continuam "a confirmar", e o
Crr segue sem fonte, a mesma lacuna do item 15 do pneu-1. Os números completos estão em
[estudo-k-tracao-dados.md](estudo-k-tracao-dados.md), gerado por `tools/estudo_k_tracao.py`.

Convenção: K > 0 é subesterço (EDR-002). K sai em rad/(m/s²) no código e em °/g nas tabelas.

## 1. Resposta curta

- **Escolha: forma (ii), direta + rigidez** (`forma="direta+rigidez"`). É a mais próxima do Python completo em todo
  a_y ≥ 0,5 g, nos dois casos e nos dois R. Nenhuma das formas inverte o veredito, porque o K não entra na saturação.
- **Tamanho:** a parcela fica abaixo de 0,03 °/g em módulo até 1,61 g no caso que satura, para um K de −0,21 °/g no
  mesmo ponto (cerca de 10 %). Ela não explica os −1,57 °/g entre a linha `todas` e a `planilha V4.3` da escada: em
  0,05 g vale +0,0013 °/g na forma (i) e +0,0002 °/g na (ii).
- **A parcela direta traseira não existe no balanço de corpo rígido do projeto** (§4). Ela vem da projeção eixo a eixo da
  eq. 6-63 do Gillespie. Fica no oráculo por decisão do usuário (caminho A, as duas parcelas com sinal), mas o achado
  vai ao passo do usuário (Task 15).
- **Perto do limite, nenhuma forma acompanha o Python completo.** Em 1,61 g, o MMM acoplado dá −0,33 °/g e a forma (ii)
  dá −0,02 °/g. A diferença vem de a rigidez ser avaliada no ponto de operação linear (α_0) e não no α real perto do pico
  (§6).
- **O Fx da forma v43 e o arrasto do pneu-1 usam a mesma definição** (Σ F_y exigida·|α|), com uma exceção registrada em
  §5: quando a força do eixo em α = 0 já passa da exigida.

## 2. Gillespie, conferido na imagem do PDF

Fonte: T. D. Gillespie, *Fundamentals of Vehicle Dynamics*, seção "Effect of Tractive Forces on Cornering". As equações
estão nas pp. 223 a 225 (PDF, pp. 146 a 148, página dupla) e foram conferidas na imagem.

- Eq. 6-62: W_f·V²/(R·g) = F_yf·cos(α_f + δ) + F_xf·sen(α_f + δ).
- Eq. 6-63: W_r·V²/(R·g) = F_yr·cos α_r + F_xr·sen α_r.
- Eq. 6-64: δ = 57,3·L/R + α_f − α_r.
- Eq. 6-65: δ isolado depois de substituir F_y = C_α·α, com os denominadores 1 + F_xf/C_αf e 1 + F_xr/C_αr. Na imagem,
  o sinal do terceiro termo parece "+", mas a página dupla não tem resolução para garantir a leitura. Pela 6-64 ele é
  "−", e é esse o sinal que a 6-67 traz. O estudo usa a 6-67.
- Eq. 6-66: 1/(1 + F_x/C_α) ≈ 1 − F_x/C_α.
- Eq. 6-67: δ = 57,3·(L/R)/(1 + F_xf/C_αf) + [(W_f/C_αf − W_r/C_αr) − (W_f·F_xf/C_αf² − W_r·F_xr/C_αr²)]·V²/(R·g).
  O termo 1 é o Ackermann alterado pela tração dianteira e não depende de a_y, então não entra no K. O termo 2 é o K dos
  pneus. O termo 3 é a parcela de tração no K.
- Leitura do livro para o termo 3 (p. 225 e p. 226): F_xf > 0 é sobresterço e F_xr > 0 é subesterço num RWD. Com F_xf < 0
  (resistência ao rolamento na dianteira de um RWD), o termo dianteiro também dá subesterço.
- p. 299 (cap. 8, "Influence of Tractive Force on Tire Cornering Stiffness", Fig. 8.22; PDF, p. 184): a força de tração
  reduz a força lateral do pneu, e o texto só dá a figura qualitativa, sem equação. O livro fala da dianteira, onde a
  perda dá subesterço. Pela mesma lógica, na traseira ela dá sobresterço. Essa leitura é do projeto, porque o livro não
  a escreve.

Em SI, com W em N, C_α de eixo em N/rad e G = 9,81 m/s², a parcela direta é

  ΔK_direto = (W_r·F_xr/C_r² − W_f·F_xf/C_f²)/G   [rad/(m/s²)].

A parcela de rigidez (forma (ii)) troca o C_r do termo dos pneus pelo C_r' do pneu traseiro com o κ que dá o Fx:

  ΔK_rigidez = −W_r·(1/C_r' − 1/C_r)/G,

que é negativa (sobresterço) quando C_r' < C_r. O C_r' é a derivada central da Σ F_y do eixo em α_ref = α_0, com κ fixo
em cada roda. O κ é o que dá Fx = F_xr/2 no α da roda (diferencial aberto, `mmm._kappa_para_fx`), e o Fy vem do PAC2002
combinado (`tire_model.combined_forces`, G_yκ e SV_yκ). Os passos e o ponto de operação são os mesmos de
`equilibrio_linear._rigidez_eixo`.

O C_r da diferença é a mesma derivada com o κ que dá Fx = 0, e não com κ = 0. Os offsets do PAC2002 (SHx, SVx) dão
Fx ≠ 0 em κ = 0, e com a base em κ = 0 a parcela não iria a zero junto com o Fx: no veículo do `test_k_tracao`, ela
valia +4,5e-6 rad/(m/s²) com Fx = 0. A correção veio da revisão do PR #47 (2026-12-01); a tabela abaixo já usa a base
em Fx = 0, e a escolha da forma não mudou.

**Entradas.** O F_xr vem de `equilibrio.fx_exigido_traseira(caso, a_y, formas=FORMAS_V43)` e nunca de uma conta
reescrita. O F_xf é −Crr·W_f. W_f e W_r são os pesos de eixo sem aerodinâmica (`equilibrio_linear._pesos_eixo`, os mesmos do
K). C_f e C_r são as rigidezes de eixo nas cargas e no camber do a_y da linha (`_rigidez_eixo`), no α_0 do K.

**Ponto de avaliação.** O Fx cresce com a_y (arrasto aerodinâmico ∝ a_y, arrasto induzido ≈ ∝ a_y²). Por isso a
parcela é **secante** no a_y pedido, isto é, δ = L/R + K·a_y com o Fx desse a_y, e não a derivada em a_y → 0.

## 3. Coeficientes combinados no .tir

Os dois .tir em uso têm todos os coeficientes do peso combinado: o da planilha
(`data/Hoosier_R25B_13x7_TTC_provisional.tir`) e o de 12 psi do caso do pneu-1
(`references/ttc/round6_hoosier_r25b_20p5x7_13_7in/Round_6_..._12psi_PAC02_UM4.tir`). Os valores são iguais nos dois:
RBY1 = 14,6284, RBY2 = 10,4, RBY3 = −0,0204267, RCY1 = 1,04408, REY1 = −0,0483501, REY2 = −0,0248675, RHY1 = 0,00863079,
RHY2 = −0,00727934, RVY1 a RVY6, e LYKA = LVYKA = 1. Além disso, `tire_model.REQUIRED` exige esses campos, então um .tir sem
eles nem carrega. **A forma (ii) fica no estudo.** A ressalva é a do relatório da escada (`NOTA_TIR` em
`tools/relatorio_escada.py`): a origem desses coeficientes não foi determinada, e alguns valores são redondos (RBY2 = 10,4,
RVY1 = 0,01, RVY6 = 18).

## 4. Dupla contagem

| Onde | O que tem da tração | Arquivo e linha |
|---|---|---|
| K do oráculo (`parcelas_k`) | nada: `_rigidez_eixo` chama `_fy_eixo_limitado` sem `fatores` (κ = 0, sem elipse) e a força exigida é W·a_y/G | `python/equilibrio_linear.py:162` a `182` e `:290` |
| Saturação (`analise_par`) | a elipse reduz a **capacidade** traseira (pico de Fy), não a inclinação usada no K | `python/equilibrio.py:713` (`elipse_traseira`) e `:747` (`capacidade_eixo`) |
| MMM desacoplado (`planilha V4.3` da escada) | a elipse entra na curva do eixo do trim | `python/mmm.py:337` |
| MMM acoplado (Python completo) | Fx traseiro por balanço, κ por roda e Fy combinado do PAC2002 (`pac2002`) ou Fy × elipse (`elipse`); o Fx traseiro **não** entra no resíduo lateral nem no momento | `python/mmm.py:625` a `654` e `:794` |

O K do oráculo não tem nenhuma das duas parcelas, então somá-las a ele não conta nada duas vezes. A elipse da 24_CURVA e a
parcela de rigidez são o mesmo mecanismo físico (o Fx tira força lateral do pneu), mas agem em grandezas diferentes: a
elipse no limite (a_y de saturação e veredito) e a parcela na inclinação (K). Isso fica no rótulo do K.

**A parcela direta traseira não está no Python completo.** No balanço de corpo rígido do projeto
(`equilibrio.fx_balanco_exato` e `mmm._avalia`), as forças ficam nos eixos do carro: em Y, Σ F_y = m·A·cos β, e o
momento em torno do CG é Σ(x_i·F_y,i − y_i·F_x,i). O Fx traseiro está no eixo X do carro e, com o diferencial aberto (Fx
igual nas duas rodas), o termo y_i·F_x,i se cancela. Então o F_xr não muda o F_yr exigido. Na eq. 6-63, o Gillespie
projeta as forças da traseira na direção do centro da curva com a "massa" W_r do eixo, e assim aparece F_xr·sen α_r. No
corpo rígido, a parte da aceleração dessa massa que fica no eixo X do carro é dada pela força interna do chassi, que a
6-63 não tem. Na projeção, o F_xr·sen α_r da força interna anula o do pneu. Na dianteira esterçada, o F_xf·sen δ tem
componente no Y do carro e existe nos dois modelos. Esta dedução é do controlador, não do livro, e os números a sustentam:
com a elipse, que só reduz o Fy, o MMM acoplado dá Δδ/a_y entre 0,0000 e −0,0003 °/g até 0,5 g. Se a parcela direta
estivesse no MMM, esse valor seria da ordem de +0,001 °/g. Como a diferença fica na mesma ordem do efeito da elipse, essa
conferência numérica é só indício, não prova. A prova é a estrutura das equações citadas.

## 5. Fx v43 contra o arrasto do pneu-1

O pneu-1 (§6 de `docs/pneu/sensibilidade-e-arrasto.md`) mede D = Σ −F_y,i·sen α_i roda a roda (Milliken §2.9) e o
compara com a forma de 1ª ordem Σ_eixo F_y exigida·|α_ref|, que usa os α de `angulos_necessarios`. O termo induzido da v43
é F_yf·|α_F| + F_yr·|α_R|, com os α de `alfas_de_arrasto` (réplica contínua, curva sem a elipse). No mesmo caso e a_y, o
estudo refez as duas contas do pneu-1:

- o induzido da v43 é igual à 1ª ordem do pneu-1, até 1e−6 N, em todo ponto com a_y ≥ 0,5 g e em todos os pontos do caso
  de 316,5 kg;
- **exceção:** no caso com o Ackermann exato, em 0,05 g, a v43 dá 0,0119 N e o pneu-1 dá 0,0251 N (diferença de
  −0,013 N). Com o Ackermann, a força do eixo dianteiro em α_ref = 0 já passa da exigida. A v43 corta o α em 0
  (`_alfa_continuo`: "a curva já alcança req em α = 0: 0"), enquanto `angulos_necessarios` acha a raiz em α > 0 e o pneu-1
  soma o |α| dela. A diferença é de definição e só aparece com assimetria em α_ref = 0. Nenhuma das duas foi escolhida aqui:
  o K usa a v43, como pede a spec (C2);
- D roda a roda / induzido v43 fica entre 1,006 e 1,009 nos casos com R. No pneu-1 essa razão dava 1,0000 porque o caso
  dele não tinha R nem Ackermann.

Uma diferença de convenção, sem efeito na escolha: o F_xr da v43 inclui Crr·m·G, o rolamento dos dois eixos, porque é o
que a traseira precisa empurrar. A força longitudinal líquida no plano do pneu traseiro seria F_xr − Crr·W_r, de 25 N a
37 N a menos neste caso. O MMM acoplado usa a mesma convenção (`fx_r` inteiro para o κ), então a comparação do §6 fica
coerente.

## 6. Resultados (caso sintético)

Nos casos de 316,5 kg nenhum eixo satura até 2 g. Com 500 kg e o Ackermann exato, a traseira satura primeiro (LOOSE):
a_y_sat R = 1,6576 g na linha central e 1,6577 g rente aos cones. O R muda pouco os números (só o arrasto
aerodinâmico depende dele), por isso a tabela traz só a linha central (R = 9,125 m). Os quatro casos estão no arquivo de
dados.

Caso de 500 kg, R = 9,125 m (ΔK em °/g):

| a_y (g) | Fx_r (N) | induzido (N) | ΔK direto | ΔK rigidez | (i) direta | (ii) direta + rigidez | MMM pac2002 | MMM elipse | K v43 |
|---|---|---|---|---|---|---|---|---|---|
| 0,05 | 76,3 | 0,0 | +0,0013 | −0,0011 | +0,0013 | +0,0002 | +0,0008 | −0,0001 | −0,2352 |
| 0,50 | 112,4 | 11,9 | +0,0023 | −0,0020 | +0,0023 | +0,0003 | −0,0006 | −0,0003 | −0,2462 |
| 1,00 | 238,1 | 110,8 | +0,0051 | −0,0058 | +0,0051 | −0,0007 | −0,0057 | −0,0025 | −0,2318 |
| 1,50 | 601,5 | 447,4 | +0,0166 | −0,0263 | +0,0166 | −0,0097 | −0,0790 | −0,0724 | −0,2150 |
| 1,608 | 799,2 | 639,3 | +0,0239 | −0,0439 | +0,0239 | −0,0201 | −0,3280 | −0,3273 | −0,2109 |

O "ΔK direto" soma as duas contribuições, a da traseira e a da dianteira (a dianteira fica entre +0,0004 e +0,0011 °/g).
"MMM" é Δδ/a_y do MMM acoplado (`Hipoteses(alfa="eixo_traseiro", fx_exigido="balanco", tracao=...)`), com e sem a tração
no mesmo caso. É uma comparação secante, como a parcela. O K v43 é o `parcelas_k(..., formas=FORMAS_V43).k_total` sem
tração. A perda de rigidez da dianteira pelo κ < 0 do rolamento (de −0,0013 a −0,0003 °/g) fica só como informação, fora
das formas. A spec trata da rigidez traseira.

Ordem de grandeza: em 1,5 g, o Fx por roda traseira é de cerca de 300 N, e o κ fica abaixo
de 0,006. O C_r' cai 1,3 %. Em 1,608 g, κ ≈ 0,011 e o C_r' cai 2,1 %. Em 1,5 g, 74 % do Fx_r é arrasto induzido, que não
depende de CdA nem de Crr. A incerteza dessas duas entradas mexe só no resto.

Comparação com a escada (`docs/inc6/escada-caso-sintetico.md`, K em 0,05 g): o K v43 deste caso em 0,05 g é −0,2352 °/g,
igual ao −0,235 °/g da linha `planilha V4.3` da escada. A linha `todas` dá −1,803 °/g, a −1,568 °/g da `planilha V4.3`.
A parcela de tração nesse ponto vale +0,0013 °/g na forma (i) e +0,0002 °/g na (ii), menos de 0,1 % da diferença. A
diferença vem de outras hipóteses.

## 7. Escolha pela regra da spec (§4.2)

1. **Não inverter o veredito.** O veredito vem da saturação dos eixos (`analise_par`) e não do K. Nenhuma forma muda o
   veredito, e o critério não separa as duas.
2. **Mais perto do Python completo.** No ponto de avaliação do skidpad (1,5 g e 1,608 g, no caso que satura), a forma
   (ii) fica mais perto do MMM pac2002 do que a (i): −0,0097 contra +0,0166 para −0,0790, e −0,0201 contra +0,0239 para
   −0,3280. O mesmo acontece em 0,5 g e em 1,0 g, nos dois casos e nos dois R. Em 0,05 g, a (i) fica mais perto
   (+0,0013 e +0,0002 contra +0,0008), com todas as diferenças abaixo de 0,003 °/g.
3. **Empate:** não houve.
4. **Sem saturação, a forma (i):** a regra vale para o caso sem saturação (316,5 kg). O caso sintético da escada, que é o
   caso da regra, satura, e então valem os critérios 1 e 2.
5. **Desprezível?** Perante o K, não: chega a cerca de 10 % do K em 1,6 g. Perante o que o Python completo mostra perto
   do limite, sim: o MMM dá −0,08 °/g em 1,5 g e −0,33 °/g em 1,61 g, de 8 a 16 vezes a forma (ii). Nenhuma das formas
   representa esse efeito, e a parcela entra como aproximação rotulada.

**Escolha: forma (ii), `"direta+rigidez"`.** O rótulo do K passa a dizer "sem compliance e torque de alinhamento; tração
por aproximação (Gillespie p. 223-224), secante no a_y do skidpad". Com CdA e Crr vazios, a parcela é 0 e o K é o da
V4.4. Isso segue a spec e é o TC-KTR-002.

## 8. Pontos para o passo do usuário (Task 15)

- **Parcela direta traseira (§4).** Ela não existe no balanço de corpo rígido do projeto. A decisão do usuário (caminho A)
  a mantém. A alternativa seria um oráculo só com a parcela direta dianteira e a de rigidez traseira, que, no caso que
  satura, ficaria mais perto do Python completo do que a (ii) em todo a_y ≥ 0,5 g: dá −0,0253 em 1,5 g e −0,0428 em
  1,608 g. No caso de 316,5 kg, em 0,5 g, ela fica mais longe que a (ii). Essa forma não está na spec e precisa de decisão.
- **Rigidez no α de operação.** Avaliar o C_r' no α real da traseira (secante na curva Fy × α) e não em α_0 aproximaria
  o efeito do MMM perto do limite. Isso muda a definição do K (hoje no ponto de operação linear) e fica como pergunta, sem
  número neste estudo.
- **Definição do α em α = 0 (§5).** A diferença entre a v43 e o pneu-1 com o Ackermann vai como observação ao EDR-072.

## 9. Como rodar

```powershell
uv run tools/estudo_k_tracao.py --saida docs/inc9/estudo-k-tracao-dados.md
```

Exige os .tir do TTC Round 6 (`caso_pneu1.achar_ttc`, ou `DDS_TTC_DIR`). Leva cerca de 10 s.
