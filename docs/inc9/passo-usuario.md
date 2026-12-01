# Passo do usuário da V5.0 (incremento 9, Task 15)

Este relatório fecha a parte 9b. A 9c (o gerador da V5.0) só começa depois que você aprovar, recusar ou mudar cada bloco
abaixo. Um bloco recusado sai da V5.0 sem derrubar os outros (C1 da spec). As decisões ficam registradas na tabela da
seção 1, na coluna "Decisão", e nos EDRs indicados.

Nada aqui mudou a planilha. A V4.4 de `excel/` foi só lida, com o SHA-256 conferido antes e depois. Os números de exemplo
vêm de casos sintéticos ou demonstrativos, rotulados, e não são resultado do carro.

## 1. Resumo para decidir

| Bloco | O que muda para a equipe | Recomendação | Decisão |
|---|---|---|---|
| B-CHAVE0 | As chaves h2v e h9v da 24_CURVA somem. A planilha passa a ter uma só forma do Ackermann e do Fx exigido, a da V4.3, que já é a usada hoje. | Aprovar |Aprovado como recomendado (2026-12-01) |
| B-K-TRACAO | O K passa a contar a força de tração na traseira quando a h9 estiver ligada e CdA, Crr e ρ preenchidos. Com eles vazios, o K fica igual ao da V4.4. | Aprovar, com a forma (ii); ver a pergunta P1 |Aprovado como recomendado (2026-12-01) |
| B-COERENCIA | Cada meta ganha o campo "valor real do setup". A planilha passa a dizer se o setup cumpre o target, quanto isso custa e quanto muda o tempo do skidpad. | Aprovar, com a pergunta P3 respondida |Aprovado como recomendado (2026-12-01) |
| B-ORIGENS | O painel conta quantas entradas já são "Dado do T11". A 00_README ganha o roteiro de entrada dos dados. | Aprovar |Aprovado como recomendado (2026-12-01) |
| B-REGULAMENTO | Os diâmetros do skidpad e os pontos de cada prova passam a vir de uma tabela do regulamento. A troca de edição vira só troca de tabela. | Aprovar, com a escolha (a) da P5 |Aprovado como recomendado (2026-12-01) |
| B-TEXTOS | Textos que citam a V4.2, as chaves ou as Rules 2026 passam a citar a V5.0 e as Rules 2027. | Aprovar, mas a 02_REQUIREMENTS só depois da conferência da P6 |Aprovado como recomendado (2026-12-01) |

Além dos blocos, há perguntas avulsas na seção 3: a P2 e as P4 a P10 decidem detalhes dos blocos, e a seção 4 traz os
IDs e os EDRs pendentes.

## 2. Blocos

### 2.1 B-CHAVE0: retirada das chaves h2v e h9v

**O que muda para a equipe:** some a opção de voltar às fórmulas da V4.2 do Ackermann e do Fx exigido. Os números da
planilha não mudam, porque as chaves já estão em 1 (a forma da V4.3) na V4.4.

**Tamanho real.** A spec (C3) falava das fórmulas da 24_CURVA. A leitura da V4.4 mostrou que **26 892 fórmulas** citam as
chaves, em 10 abas: 5 da 24_CURVA (B11, B12, B25, B26 e B28), 2 da 16_EQUILIBRIO, 1 do 14_DASHBOARD e o resto nas grades 17_EQ_PAR (1148),
18_EQ_PAR_FINA (4212), 19_EQ_LINEAR (84) e 20a a 20d_TROCA (5360 cada). São 27 512 citações. A reescrita célula a
célula, com o texto anterior e o novo, está em [previa-b-chave0.md](previa-b-chave0.md), gerado por
`tools/previa_v5_0.py`, que é o rascunho do `passe_estrutura` da 9c.

**Regras da reescrita** (exatas com a chave em 1; cada citação cai em exatamente uma):

| Regra | Citações | Exemplo |
|---|---|---|
| `AND(..., chave=1, ...)` perde o termo da chave | 26 887 | 17_EQ_PAR FI24: sai `ent_24_chave_h9v_forma_do_fx_exigido=1` do AND |
| `IF(chave=1; A; B)` vira `A` (o ramo B era a forma da V4.2) | 615 | 16_EQUILIBRIO B114: `+IF(h2v=1;θ_FL−θ_F;0)` vira `+(θ_FL−θ_F)` |
| Célula esvaziada | 6 | 24_CURVA B11 e B12 (verificações das chaves) |
| Texto fixo no lugar do IF das chaves | 4 | 14_DASHBOARD B48 |

Em 613 fórmulas, o `AND(chave=1; OR(...="semF"))` fica só com o `OR(...)`.

**Células feitas à mão:**
- **24_CURVA, linhas 9 a 12:** as células A a F ficam vazias (rótulo, valor, unidade, EDR, Origem e Fonte das chaves;
  rótulo e fórmula das verificações). As linhas não são apagadas, para nenhum endereço da aba mudar.
- **24_CURVA B37 (situação):** perde os dois primeiros testes, os das chaves. Fica
  `=IF(res_24_verificacao_fator_da_faixa_do_neutro<>"-";...;res_24_verificacao_geometria_do_centro_da_curva)`.
- **14_DASHBOARD:**
  - A48 passa de "Formas da V4.3 (24_CURVA)" a "Formas de Ackermann e Fx (24_CURVA)".
  - B48 troca o texto que dependia das chaves por "Ackermann com o centro da curva no eixo traseiro e Fx por arrasto
    induzido (forma única desde a V5.0, EDR-076; as chaves h2v e h9v da V4.3 saíram)". O resto (o R usado) não muda.

**Nomes que saem: 8, não 6.** Aos 6 da C3 (`ent_`, `org_` e `fte_` das duas chaves) somam-se os das verificações,
`res_24_verificacao_chave_h2v_deve_ser_0_ou_1` e `res_24_verificacao_chave_h9v_deve_ser_0_ou_1`, que perdem o objeto.

**Dependências.**
- Depois da reescrita, um nome deixa de ser lido: `res_16_tan_delta_ref_arrasto_do_pneu_dianteiro`, o Fx da forma da
  V4.2, antes lido por 613 fórmulas. Ver a P7.
- Na migração da viva, uma viva com B9 ou B10 diferente de 1 vira conflito listado antes da troca (Review Focus 2, caso
  de teste com B9 = 0).
- No Python nada sai: `FORMAS_V42` fica só para as referências V4.3 e V4.4 (A1).

**Justificativa.** A U9 do inc. 7 e a A1 do plano. A V4.3 virou o padrão com o EDR-066, e manter as chaves deixa a
equipe trocar de modelo sem querer.

**Teste.** TC-WB50-005: tolerância zero de valor contra a V4.4 em todas as células, no passe de estrutura. O CA-07 por
texto trata os nomes que saem como mudança catalogada. O `tools/previa_v5_0.py` já confere a forma: nenhuma fórmula nova
cita uma chave, todas passam pelo `Tokenizer`, e a soma por regra fecha com as 27 512 citações.

### 2.2 B-K-TRACAO: parcela de tração no K

**O que muda para a equipe:** com CdA, Crr e ρ preenchidos e a h9 ligada, o K (16_EQUILIBRIO B181, B183 e o texto B188)
passa a incluir o efeito da força de tração da traseira. Vazio dá o K da V4.4.

**Correção da C8.** CdA (16_EQUILIBRIO B13), Crr (B14) e ρ (B12) **já existem na V4.4** como entradas, com Origem e Fonte,
e já alimentam a h9 (Fx exigido). A spec os chamava de "entradas novas". Na V5.0 eles não mudam de lugar nem de nome: só
passam a alimentar também a parcela. A única entrada nova da V5.0 é o valor real do setup (B-COERENCIA). Proposta: a C8
fica corrigida assim no EDR-076.

**O que entra (células novas na 16_EQUILIBRIO; o endereço é fixado pelo gerador da 9c, por nome):**

| Grandeza | Conta (SI) | Fonte da conta |
|---|---|---|
| Fx traseiro no a_y do skidpad | o Fx exigido da forma v43 que a grade já calcula (coluna BP das grades) | `equilibrio.fx_exigido_traseira(..., formas=FORMAS_V43)` |
| Fx dianteiro | −Crr·W_f | Gillespie, eq. 6-67 |
| ΔK direto | (W_r·F_xr/C_r² − W_f·F_xf/C_f²)/G | eq. 6-67, termo 3 |
| ΔK rigidez (só forma ii) | −W_r·(1/C_r' − 1/C_r)/G, com C_r' a rigidez do eixo traseiro com o κ que dá o Fx | PAC2002 combinado (G_yκ) do `.tir` |
| K com tração | K da V4.4 + ΔK direto + ΔK rigidez | `equilibrio_linear.k_com_tracao` |
| Motivo | "sem CdA e Crr: parcela de tração não avaliada" quando vazios | `MOTIVO_SEM_TRACAO` |

O texto do K (B188) passa a dizer "sem compliance e torque de alinhamento; tração por aproximação (Gillespie
p. 223-225), secante no a_y do skidpad". A pior origem do K passa a incluir CdA, Crr e ρ quando a parcela entra.

**Escolha do estudo:** forma (ii), direta + rigidez ([estudo-k-tracao.md](estudo-k-tracao.md), seção 7). Pela regra da
spec (§4.2), nenhuma forma inverte o veredito. A (ii) é a mais perto do Python completo em todo a_y ≥ 0,5 g.
O tamanho, no caso sintético que satura (500 kg; não é o carro), é este:
- até 1,61 g, a parcela fica abaixo de 0,03 °/g em módulo, cerca de 10 % do K;
- ela não explica os −1,57 °/g entre as linhas `todas` e `planilha V4.3` da escada ([escada-v5.md](escada-v5.md)).

**Custo na planilha (achado deste passo).** A forma (ii) precisa do κ de cada roda traseira que produz o Fx. No Python
isso é uma iteração (`mmm._kappa_para_fx`). Na planilha, é uma grade nova em κ, no padrão da grade em α, ou uma busca
por fórmula, com mais algumas centenas de células e um mutante a mais. A forma (i) é fechada: três células. Ver a P1.

**Justificativa.** O D3 da spec (caminho A, usuário, 2026-11-11) e o EDR-072.

**Teste.**
- TC-KTR-001 a 003, já no Python (3/3): sinais, vazio = V4.4 e ponto de avaliação.
- TC-WB50-003 na 9c: o K com a parcela na planilha igual à função Python, nos casos sintéticos rotulados.
- Um mutante da parcela em `mutation_planilha_v50`.

### 2.3 B-COERENCIA: coerência completa das metas

**O que muda para a equipe:** cada ficha da 03_TARGETS ganha o campo "valor real do setup", que a equipe preenche com o
valor do hardware montado. A planilha passa a mostrar quatro coisas:
- se esse valor cumpre o target (resíduo);
- se o target sai mais caro do que o declarado;
- o efeito no tempo do skidpad, em segundos e em %;
- por que uma ficha não pôde ser avaliada.

O 14_DASHBOARD conta as fichas por motivo.

**O que entra (03_TARGETS, colunas novas à direita das atuais, uma por ficha; 14_DASHBOARD, linhas novas no bloco
"Metas"):**

| Grandeza | Regra | Fonte |
|---|---|---|
| Valor real do setup | entrada, vazia por padrão, com Origem e Fonte | C8 (a única entrada nova) |
| Resíduo | valor do modelo com o setup − target | `metas.residuo` |
| Estado | as regras da V4.4 (vocabulário e sobredeterminação), depois TBD, sem setup, resíduo fora da tolerância e custo (sem EDR dá CONFLITO; com EDR, COMPROMISSO DECLARADO), e por fim COERENTE | `metas.estado_coerencia(regras="v50")` |
| Efeito no objetivo | Δt do skidpad em s e em %, com "DEMONSTRATIVO (R provisório da 24_CURVA)" na célula | `metas.efeito_objetivo_s` |
| Contagem por motivo | quantas fichas em cada motivo do NÃO AVALIÁVEL | `metas.contagem_por_motivo` |

A ficha-exemplo, TARGET-003 e DEMONSTRATIVA, está em [../metas/ficha-exemplo.md](../metas/ficha-exemplo.md). Ela dá
Δt = −0,085 s (−1,68 %).

A tolerância do resíduo (C6) foi medida por refinamento da grade ([tolerancia-residuo.md](tolerancia-residuo.md)):
`TOL_RESIDUO = {"TARGET-003": 1e-9, "TARGET-006": 1e-9}`, que é o piso do ruído numérico.

**Justificativa.** O EDR-073 e as seções C4 a C6 da spec.

**Efeito do setup vazio.** Na V4.4 de referência, as 7 fichas têm target e papel TBD. A regra do TBD vem antes, e
nenhum estado muda. Na viva, uma ficha com target preenchido e setup vazio passa a "NÃO AVALIÁVEL: sem valor real do
setup", mesmo que hoje apareça como COERENTE. É a intenção da C4, mas contraria a letra do Review Focus 1 do plano ("vazio
dá o valor da V4.4 em toda célula que já existia"). Ver a P10.

**Teste.**
- TC-COE-001 a 004, já no Python (4/4).
- TC-WB50-006 e 007 na 9c: ficha sem target e sem setup ao mesmo tempo, e R inválido, que dá N/A.

### 2.4 B-ORIGENS: contador por Origem e roteiro de entrada

**O que muda para a equipe:** o 14_DASHBOARD mostra quantas entradas estão em cada Origem, como "Dado do T11" ou
"? A confirmar", e a 00_README traz o roteiro de entrada dos dados do T11, grupo por grupo.

**O que entra:**
- 14_DASHBOARD: uma linha por Origem da lista `Origens`, com a contagem, mais a hierarquia entre provas pelos pontos
  máximos (`pontos_max_*` do regulamento, rotulados PROVISÓRIO).
- 00_README: o texto de [../v5-0/roteiro-entrada-t11.md](../v5-0/roteiro-entrada-t11.md).

A conta da contagem é a de `python/contagem_origens.py`: conta os nomes `org_*`, menos os 4 de
`ORIGENS_FORA_DAS_ENTRADAS`.

**Justificativa.** As seções C8 e C10 da spec, para a equipe ver quanto do modelo ainda não é dado do carro.

**Teste.** TC-ORG-001 no Python e TC-WB50 (equivalência com o oráculo) na 9c.

### 2.5 B-REGULAMENTO: regulamento como dado

**O que muda para a equipe:** os diâmetros do skidpad, a penalidade por cone, a regra do tempo e os pontos máximos
passam a vir de um bloco de células com nome, gravado a partir de `data/regulamento.csv`. Nenhum valor numérico muda
contra a V4.4: 15,25 m e 21,25 m conferem com as FSAE Rules 2027 V1.0 (D.10.1.1). A conferência completa está em
[../regulamento/conferencia-d10.md](../regulamento/conferencia-d10.md).

**O que entra:**
1. Bloco novo com as 13 chaves do CSV (valor, unidade, documento, edição, regra, página e status), uma célula com nome
   por chave.
2. 24_CURVA B5 e B6 lidos do bloco (ver a P5).
3. 24_CURVA F5 e F6:
   - texto anterior: "Formula SAE Rules 2026 v1.0 (10/09/2025), D.10.1.1 (o regulamento da competição do T11; FSAE
     Brasil a conferir no inc. 9)";
   - texto novo: a chave e a regra, sem o valor. Por exemplo: "data/regulamento.csv: skidpad_diametro_interno_m (FSAE
     Rules 2027 V1.0, D.10.1.1, p. 137; conferido na FSAE Brasil, inc. 9)".
4. Uma linha de texto na 24_CURVA com a regra do tempo (`skidpad_tempo`): a prova usa a média dos dois sentidos, e a
   planilha analisa um sentido por vez.

**Justificativa.** O EDR-074 e a C7. Aprovar o bloco fecha a condição do EDR-069.

**Teste.** TC-REG-001 e 002, já no Python; na 9c, a regeneração com 0 diferença e toda fórmula nova lendo por nome.

### 2.6 B-TEXTOS: textos

**O que muda para a equipe:** os textos deixam de citar a V4.2 e as chaves e passam a citar a V5.0 e as Rules 2027.

**O que entra:**
- os textos de B-CHAVE0 (A48 e B48 do 14_DASHBOARD);
- o B188 (texto do K), descrito em B-K-TRACAO;
- a 15_CHANGELOG com a linha da V5.0;
- a 00_README com a versão nova.

A **02_REQUIREMENTS** (A3, A12 e H5 a H10) cita "FSAE Rules 2026 V1.0". Trocar a edição exige conferir cada regra citada
contra as Rules 2027, e isso não foi feito (P6).

**Teste.** CA-07 por texto (`ca07_texto`): 0 diferença fora do catálogo.

## 3. Perguntas avulsas

**P1. Forma da parcela de tração (EDR-072).**
- **Recomendação:** forma (ii) no Python e na planilha, como manda a regra da spec. Se o custo na planilha for
  inaceitável para você, a alternativa é a (i) na planilha e a (ii) só no oráculo, com o rótulo dizendo isso.
- **Achado 1:** a parcela direta **traseira** da eq. 6-63 do Gillespie não existe no balanço de corpo rígido do projeto
  (estudo, §4).
- **Alternativa ao achado 1:** uma forma só com a direta dianteira e a rigidez traseira, que ficaria mais perto do MMM.
  Ela não está na spec e precisa da sua decisão; a recomendação é manter o caminho A como está.
- **Achado 2:** perto do limite, nenhuma forma acompanha o MMM, porque o C_r' é avaliado em α_0. Avaliar no α real muda a
  definição do K e fica para outro incremento.

**P2. Ponto de avaliação na planilha.** O K da planilha é o da "linha 0" da 19_EQ_LINEAR (a_y → 0). A parcela é secante no
a_y do skidpad. Recomendação: usar o a_y limite da 16_EQUILIBRIO, o mesmo do veredito, e dizer isso no B188. Com a_y →
0, a parcela fica perto de 0 e não mostra nada.

**P3. Tolerância de projeto por ficha.** Com a tolerância medida (1e-9), uma barra de catálogo que dá λ_f = 0,5426 para
um target de 0,55 fica em **CONFLITO** (resíduo −0,0074). A spec pede tolerância numérica (C6), e então quase toda ficha
vai acusar conflito com hardware de catálogo. Recomendação: manter a tolerância numérica e acrescentar, por ficha, uma
tolerância de projeto opcional, vazia por padrão. Quando preenchida, ela exige um EDR citado na ficha. O estado diria
"COERENTE dentro da tolerância de projeto (EDR-xxx)". Se você aprovar, ela entra no EDR-073.

**P4. Efeito em pontos (D6, D.10.4.1).** As Rules 2027 fixam Tmax = 125 % do Tmin. Os pontos dependem só de Tyour/Tmin
e podem sair sem Tmax inventado, mas o Tmin, o melhor tempo das equipes, a planilha não tem. Recomendação da S2: manter
segundos como resultado principal e, se quiser pontos, uma linha com Tmin como entrada "a confirmar", vazia por
padrão, que dá N/A. Na FSAEB, o coeficiente A da fórmula é ajustado (Addendum BR.2.3), e a tabela dos A ainda não foi
lida. A resposta fica no EDR-074.

**P5. B5 e B6 da 24_CURVA.**
- (a) **Recomendado:** continuam entradas, com o valor do regulamento como padrão. A migração preserva um valor diferente
  da viva. A equipe ainda pode testar uma pista diferente.
- (b) Viram constantes, sem entrada.

**P6. 02_REQUIREMENTS e as Rules 2027.** Recomendação: deixar fora da V5.0 e fazer a conferência regra a regra num
passo próprio. Trocar o texto sem conferir as regras citaria uma edição que ninguém leu.

**P7. `res_16_tan_delta_ref_arrasto_do_pneu_dianteiro`.** Sem a chave h9v, ninguém mais lê essa célula. Recomendação:
mantê-la como informação, porque a escada do Python ainda usa a forma da V4.2 (A1). Apagá-la mexeria em mais nomes sem
ganho.

**P8. Penalidade por cone.** As Rules 2027 dão 0,125 s (D.10.3.1). O briefing da FSAEB 2026 usou 0,25 s. A diferença pode
ser mudança de regra ou regra própria da FSAEB e fica "a confirmar" até o Dynamic Events Procedures de 2027. Nenhuma
célula usa a penalidade hoje, e a conferência da D.10 mostra que o R rente aos cones continua valendo com qualquer um dos
dois.

**P9. "Regulamento PROVISÓRIO".** O plano trata as Rules 2027 como provisórias até a versão final. A versão baixada (V1.0,
1 Sept 2026) já é a final. O CSV marca FINAL nas chaves das Rules 2027 e PROVISÓRIO nas da FSAEB 2026, cujos documentos
de 2027 ainda não saíram. Recomendação: aceitar essa marcação.

**P10. Ficha com target e sem setup.** Na V5.0, ela deixa de ser COERENTE e passa a NÃO AVALIÁVEL (B-COERENCIA).
Recomendação: aceitar, porque é o que a C4 pede (o painel não afirma coerência sem o hardware real). A célula de estado
entra no catálogo de dependentes por valor do passe de física, e o Review Focus 1 fica valendo para as células que não
dependem das regras novas. A alternativa é a regra "sem setup" só se aplicar quando a equipe marcar a ficha como "setup
montado", o que pede mais uma entrada por ficha.

## 4. IDs e EDRs

**SUS propostos** (livres; só existem como proposta na spec e no plano):

| ID | Grandeza | Unidade | Domínio |
|---|---|---|---|
| SUS-1012 | Parcela de tração no gradiente de subesterço (ΔK_tração = ΔK direto + ΔK rigidez), secante no a_y do skidpad | °/g (rad/(m/s²) no código) | Equilíbrio |
| SUS-1013 | Resíduo da malha fechada de uma meta (modelo com o valor real do setup − target) | a da grandeza da ficha | Metas |
| SUS-1014 | Efeito no objetivo: Δt do skidpad pela mudança do setup | s e % | Metas |
| SUS-1015 | Contagem de entradas por Origem | entradas | Governança |

**EDRs deste incremento:**
- EDR-072: física do K. Atualizado com o estudo; espera a P1.
- EDR-073: coerência. Espera a P3.
- EDR-074: regulamento. Espera a P4, a P5 e a P9.
- EDR-076: V5.0, chave 0 e dois passes. Ainda não escrito; nasce na 9c com as decisões deste passo. Leva também a
  correção da C8 e os 8 nomes que saem.

**EDR-023 (SUS-407 a 413, AWAITING_DECISION).** A auditoria achou IDs agrupados (SUS-410, 411, 412 e 413) e dois fora da
faixa do domínio (SUS-409 e SUS-413). Recomendação: alternativa (b), dividir os agrupados em um ID por grandeza e
realocar o SUS-409 para a faixa 2XX e o SUS-413 para a 6XX. A criação dos IDs fica para o incremento que tratar da
cinemática do CAD do T11, e não para a V5.0. Ninguém usa esses IDs sem os hardpoints reais, e criá-los agora só abriria
trabalho no Standard e no Data Contract sem dado para verificar.

**EDR-036 (camber e toe estáticos, AWAITING_DECISION).** Depende do EDR-023. Recomendação: opção A, os 4 IDs, junto com o
EDR-023, no mesmo incremento de cinemática. Até lá, a 16_EQUILIBRIO continua com toe 0 "até medir" (F5 a F8 já citam o
EDR-036).

## 5. Notas da sessão do regulamento (S2)

- A lista de Origens da planilha se chama `Origens`, não `Lista_Origens` como dizem a spec e o plano.
- O `ca07_texto` pode dar FAIL falso em fórmulas de matriz (array formulas). A 9c precisa conferir isso antes de usá-lo
  como critério do CA-07 da V5.0.
- As Rules 2026 não foram baixadas, e a posição dos cones foi conferida só pelo texto da D.10.1.2, porque o diagrama é
  figura.

## 6. O que este passo não fez ou não verificou

- As fórmulas novas de B-K-TRACAO, B-COERENCIA, B-ORIGENS e B-REGULAMENTO estão descritas pela conta e pela função Python
  de referência, não pelo texto final da fórmula. O texto sai do `passe_fisica` (Task 18), e a equivalência com o Python
  é o TC-WB50-003. Só o B-CHAVE0 tem o texto célula a célula, porque é uma reescrita mecânica das fórmulas que já existem.
- A forma (ii) na planilha não foi prototipada: o custo da grade em κ é uma estimativa.
- O `tests/test_workbook_v4_2.py` passou a usar `regras="v42"` (Task 9), mas não foi rodado nesta parte, porque precisa
  do Excel. Ele roda na suíte inteira (Task 24).
- A suíte inteira não rodou. Rodaram só os testes afetados: test_k_tracao 3/3, test_coerencia 4/4,
  test_equilibrio_linear 18/18, test_v4_2 4/4, test_escada 3/3 e test_v4_3 3/3.

## 7. Registro das decisões

**Decisão do usuário (2026-12-01): "Approve as recommended".** Os seis blocos estão aprovados como recomendados na seção 1,
e as perguntas P1 a P10 ficam respondidas pela recomendação de cada uma:

| Pergunta | Resposta |
|---|---|
| P1 | Forma (ii), direta + rigidez, no Python e na planilha; o caminho A fica como está (com a parcela direta traseira) |
| P2 | Parcela avaliada no a_y limite da 16_EQUILIBRIO, o do veredito, dito no B188 |
| P3 | Tolerância numérica medida; tolerância de projeto opcional por ficha, vazia por padrão, com EDR citado (EDR-073) |
| P4 | Efeito em segundos como resultado principal; linha de pontos com Tmin como entrada "a confirmar", vazia (EDR-074) |
| P5 | (a): B5 e B6 continuam entradas, com o valor do regulamento como padrão |
| P6 | 02_REQUIREMENTS fora da V5.0; conferência regra a regra num passo próprio |
| P7 | `res_16_tan_delta_ref_arrasto_do_pneu_dianteiro` fica, como informação |
| P8 | Penalidade 0,125 s (Rules 2027) "a confirmar" contra o documento de 2027 da FSAEB |
| P9 | Rules 2027 V1.0 FINAL; documentos da FSAEB 2026 PROVISÓRIOS |
| P10 | Ficha com target e sem setup passa a NÃO AVALIÁVEL; o estado entra no catálogo de dependentes por valor |

Também aprovados: os SUS-1012 a SUS-1015 da seção 4 (criados na 9c); o EDR-023 na alternativa (b) e o EDR-036 na
opção A, os dois com a criação dos IDs no incremento de cinemática do CAD do T11; a correção da C8 e os 8 nomes que saem,
que vão ao EDR-076 quando ele for escrito na 9c. Os EDR-072, 073 e 074 passaram a APPROVED nesta data.

## 8. Ajustes da revisão do PR #47 (2026-12-01)

A revisão do PR achou três pontos que mudam detalhes dos blocos aprovados, sem mudar nenhuma decisão:

- **B-K-TRACAO.** A parcela de rigidez agora parte da rigidez com Fx = 0, e não com κ = 0, e vai a zero junto com o Fx.
  Os números do estudo mudaram pouco (em 1,608 g, a forma (ii) dá −0,0201 °/g, antes −0,0205), e a forma (ii) continua
  a mais perto do Python completo. Detalhe no EDR-072.
- **B-COERENCIA.** Setup preenchido sem resultado do modelo passa a "NÃO AVALIÁVEL: sem resultado do modelo com o
  setup", e não mais "CONFLITO: resíduo da malha fechada". Custo preenchido sem número continua sem mudar o estado, mas o
  motivo deixa de dizer que o custo foi avaliado. O contador por motivo do 14_DASHBOARD ganha esse motivo. Detalhe no
  EDR-073.
- **B-CHAVE0.** A reescrita põe parênteses sempre que o IF da chave tem operador ao lado, e não só com `*`, `/`, `^` e
  `&`. Nenhuma das 615 fórmulas reais caía no caso errado, e a prévia gerada não mudou. A ferramenta ganhou um autoteste
  com 14 casos e passou a recusar uma V4.4 com as chaves diferentes de 1.
