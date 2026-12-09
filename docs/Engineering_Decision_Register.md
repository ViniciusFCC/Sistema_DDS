# Engineering Decision Register — Sistema_DDS (Tupã Suspension System)

**Versão do registro:** V2.4-PARCIAL (2026-10-14; EDR-043 acrescentado, implementado e VERIFIED, EDR-017 substituído e EDR-044 acrescentado e VERIFIED, em 2026-10-19; EDR-045 a EDR-049 acrescentados e EDR-026 aprovado com a revisão metodológica, em 2026-10-19; EDR-025 e EDR-035 decididos e EDR-050 e EDR-051 acrescentados na 1ª rodada de feedback da V3.0, em 2026-10-19; EDR-052 e EDR-053 na 2ª rodada; correções de integridade no índice, nas §1, §3 e §4 e nos EDR-032, 034 e 041, EDR-032 reaberto e EDR-054 acrescentado, em 2026-10-20; EDR-055 acrescentado em 2026-10-20, incremento 1 da V4.0; EDR-056 acrescentado em 2026-10-21; EDR-057 acrescentado em 2026-10-21, incremento 2 da V4.0; EDR-058 acrescentado em 2026-10-21, incremento 3 da V4.0; EDR-059 e EDR-060 acrescentados em 2026-10-22, incremento 4 da V4.1; EDR-061 a EDR-063 acrescentados e EDR-034 decidido em 2026-10-23, incremento 5 da V4.2, e EDR-060 item 8 (x) resolvido e (xi) acrescentado; EDR-064 a EDR-066 acrescentados em 2026-10-28, incremento 6; EDR-067 acrescentado em 2026-11-02, modelo estático de pneu, PR #25; EDR-068 e EDR-069 acrescentados em 2026-10-29, incremento 7, sendo o EDR-069 o antigo EDR-067 desta branch, renumerado em 2026-11-02 por colisão com o do PR #25; EDR-070 acrescentado em 2026-11-09, incremento 8, parte 8b, V4.4, e item 5 acrescentado ao EDR-066; EDR-071 acrescentado em 2026-11-03, pneu com variação de pressão; EDR-075 acrescentado em 2026-11-12, pneu-1, estudo de sensibilidade e arrasto induzido; EDR-072 a EDR-074 acrescentados como PROPOSED em 2026-11-30, incremento 9, parte 9b, e triagem dos EDR-023, 024, 033, 036 e 040; EDR-072 a EDR-074 APPROVED e EDR-023 e EDR-036 APPROVED_WITH_CONDITIONS em 2026-12-01, no passo do usuário do incremento 9). **Estado do documento:** em construção; mantido a cada decisão relevante.
**Escopo:** registra as decisões de engenharia tomadas (ou pendentes) nas conversas do projeto, com rastreabilidade para artefatos, parâmetros e testes. **Não substitui** o Engineering Standard, o registro de versões, as fichas de validação nem a documentação técnica: conecta-os.

## 1. Convenções e governança

**Namespace.** `EDR-xxx` (Engineering Decision Record). Não reutiliza `DR-xxx` (aba `04_DECISION_REGISTER` da planilha, resumo) nem `DEC-xxx` (citados na arquitetura, cujos registros individuais não estão disponíveis). Em caso de divergência entre este arquivo e `04_DECISION_REGISTER`, vale este arquivo. IDs são estáveis: uma decisão substituída recebe o estado SUPERSEDED e aponta a sucessora; o ID não é reutilizado.

**Campo `Status` do registro (`Record_Status`).** É uma terceira coisa, **distinta** do Lifecycle Status (OPEN/DRAFT/CHECKED/FROZEN/STALE) e do Validation Status (NOT_VALIDATED/PASS/WARNING/FAIL) de parâmetros (arquitetura §3). Nenhum nome desses é reutilizado aqui.

| Estado | Significado |
|---|---|
| PROPOSED | Proposta em elaboração; ainda não apresentada para decisão. |
| AWAITING_DECISION | Apresentada ao usuário com alternativas; decisão não tomada. |
| PENDING_CONFIRMATION | A decisão efetiva não pode ser determinada pela evidência disponível (ex.: instrução ambígua ou aprovação implícita). **Não preencher a lacuna por inferência.** |
| APPROVED_WITH_CONDITIONS | Aprovada pelo usuário com condições registradas em `Approval_Conditions`. |
| APPROVED | Aprovada sem condições pendentes. |
| IMPLEMENTED | Implementada nos artefatos (pode não estar verificada). |
| VERIFIED | Implementação verificada por testes/inspeção. **Não implica validação física.** |
| SUPERSEDED | Substituída por outra decisão (campo `Related_Decisions`). |
| REOPENED | Reaberta por nova evidência ou mudança upstream. |

**Transições e critérios.** PROPOSED → AWAITING_DECISION (decisão apresentada com alternativas e evidências) → APPROVED ou APPROVED_WITH_CONDITIONS (decisão explícita do usuário; recomendação do assistente **não** conta) → IMPLEMENTED (artefatos alterados e registrados) → VERIFIED (testes pertinentes executados e resultados registrados). Qualquer estado → REOPENED quando: nova evidência contradiz as premissas; uma dependência upstream muda de revisão (decisão dependente vira candidata a STALE no artefato); uma condição de aprovação deixa de valer. APPROVED/IMPLEMENTED → SUPERSEDED quando outra decisão a substitui explicitamente. Uma decisão pode estar APPROVED e não implementada; uma implementação pode estar VERIFIED sem validação física.

**Regra de atualização.** A partir da V2.1, toda decisão relevante é registrada antes ou durante sua implementação, e este arquivo é atualizado quando: uma decisão for tomada ou alterada; uma condição de aprovação for satisfeita; uma implementação for concluída; uma validação produzir evidência; uma dependência mudar; uma decisão for substituída ou reaberta.

**Limites de proveniência.** Datas e autoria exatas de turnos anteriores não estão disponíveis; onde faltam, consta "Não registrada". Decisões herdadas da arquitetura citam o documento, pois os registros DEC individuais não foram fornecidos. "Usuário (instrução na conversa)" indica instrução textual do usuário na conversa Sistema_DDS.

**Referência cruzada.** Registro de versões: `registro-de-versoes-V2.1.md`. Auditoria: `audit-report-V2.1.md`. Mapa de dependências da planilha: `placeholder-dependency-map-V2.1.csv`. Geometry Brief: `geometry-brief-V2.1.md`. Critérios de promoção: `kinematics-exploratory-and-promotion-V2.1.md`.

> **Nota de integridade (2026-10-20).** Dos cinco arquivos acima, só o `placeholder-dependency-map-V2.1.csv` existe (em `data/`). Os outros quatro (`registro-de-versoes-V2.1.md`, `audit-report-V2.1.md`, `geometry-brief-V2.1.md`, `kinematics-exploratory-and-promotion-V2.1.md`) não estão no repositório nem no registro da migração (`importado-claude-ai/`): foram citados nas conversas do claude.ai, mas não chegaram a ser entregues. Os registros que os usam como evidência levam nota própria (EDR-032, EDR-034). Os registros de versões existentes estão em `docs/registro-de-versoes-*.md`.

## 2. Índice

Total: 75 registros. APPROVED: 32 · APPROVED_WITH_CONDITIONS: 12 · AWAITING_DECISION: 3 · IMPLEMENTED: 6 · PENDING_CONFIRMATION: 1 · PROPOSED: 0 · REOPENED: 1 · SUPERSEDED: 1 · VERIFIED: 19 (contagem conferida contra a tabela em 2026-10-22; EDR-060 aprovado no mesmo dia; em 2026-10-23, EDR-034 passou de AWAITING_DECISION a APPROVED e EDR-061 a EDR-063 entraram como APPROVED; em 2026-10-28, EDR-064 a EDR-066 entraram como IMPLEMENTED, PROPOSED e AWAITING_DECISION; na revisão final do incremento 6, em 2026-10-28, EDR-064 e EDR-065 passaram a AWAITING_DECISION: as decisões do controlador e a tolerância aguardam o usuário no PR; em 2026-10-29, EDR-068 entrou como IMPLEMENTED, incremento 7, Task 1, e EDR-069 como PROPOSED, Task 2; em 2026-11-02, EDR-067 (modelo estático de pneu, PR #25, vindo da main) entrou como APPROVED_WITH_CONDITIONS, e o EDR-067 desta branch, do raio do skidpad, foi renumerado para EDR-069; ainda em 2026-11-02, no passo do usuário entre a 7a e a 7b, EDR-069 passou de PROPOSED a APPROVED e o item 2 do EDR-065 foi decidido; em 2026-11-09, com o item 3, o EDR-065 passou de AWAITING_DECISION a APPROVED, e o EDR-066 (aprovado em 2026-11-03, implementado na V4.3) passou a IMPLEMENTED no índice; em 2026-11-09, EDR-064 passou de AWAITING_DECISION a APPROVED no índice, igual ao corpo (usuário); em 2026-11-09, EDR-070 entrou como IMPLEMENTED, incremento 8, parte 8b; em 2026-11-11, EDR-064 (de APPROVED) e EDR-070 (de IMPLEMENTED) passaram a VERIFIED com a suíte única do incremento 8; em 2026-11-11, na integração da main na branch do pneu com pressão, EDR-071 (aprovado em 2026-11-03) entrou como APPROVED; em 2026-11-11, EDR-071 passou de APPROVED a VERIFIED com a suíte do pneu com pressão; em 2026-11-12, EDR-075 entrou como IMPLEMENTED, pneu-1; em 2026-11-30, EDR-072 a EDR-074 entraram como PROPOSED, incremento 9, parte 9b, Task 14, e a triagem dos EDR-023, 024, 033, 036 e 040 acrescentou a cada um a linha "Triagem" sem mudar o status; a contagem foi refeita contra a tabela do índice nesta data)

| ID | Título | Status |
|---|---|---|
| EDR-001 | Sistema de coordenadas ISO 8855 (X frente, Y esquerda, Z cima) | APPROVED |
| EDR-002 | Convenções de camber e toe (camber + = topo para fora; toe + = toe-out) | APPROVED |
| EDR-003 | Motion Ratio definido como wheel/spring | APPROVED |
| EDR-004 | Hierarquia de autoridade das ferramentas | APPROVED |
| EDR-005 | Namespaces e faixas de ID (SUS-0XX a 8XX; REQ/TARGET/VAL separados) | APPROVED |
| EDR-006 | Taxonomia de Data Type (INPUT, TARGET, REFERENCE, MODEL, CALCULATED, REQUIREMENT) | APPROVED |
| EDR-007 | Ciclo de vida e validação como duas dimensões independentes | APPROVED |
| EDR-008 | Relação Excel–Python–CAD e intercâmbio de dados | APPROVED |
| EDR-009 | RC estático no ride height de referência (V1); RC(z) permanece na REFERENCE | APPROVED |
| EDR-010 | Anti-dive/anti-squat não alteram a magnitude da transferência de carga longitudinal | APPROVED |
| EDR-011 | Transferência lateral pelo modelo de duas molas de Milliken | APPROVED |
| EDR-012 | Separar referência histórica (T09) do baseline do carro atual (TX/E05) | APPROVED |
| EDR-013 | Aero fixo por Setup (sem mapa aerodinâmico) | APPROVED |
| EDR-014 | Design Mode explícito, sem goal seek opaco | APPROVED |
| EDR-015 | Pneu como REFERENCE, sem ajuste próprio na V1 | APPROVED |
| EDR-016 | Numeração canônica de Test Cases | IMPLEMENTED |
| EDR-017 | Regra de versionamento dos artefatos | SUPERSEDED (por EDR-043) |
| EDR-018 | Consolidação do Decision Register da planilha (versão mais completa) | PENDING_CONFIRMATION |
| EDR-019 | Tratamento do Guide, de valores de teste e foco | APPROVED |
| EDR-020 | Solver cinemático 3D como MODEL/cross-check (Kinematics V2) | IMPLEMENTED |
| EDR-021 | Aviso de Fz<0 e validações de entrada no Python | VERIFIED |
| EDR-022 | Valores de teste e demonstrativos sem rastreabilidade obrigatória | APPROVED |
| EDR-023 | D1 — Identificadores SUS-407 a SUS-413 | APPROVED_WITH_CONDITIONS |
| EDR-024 | D2 — Schema de hardpoints V2.0 | AWAITING_DECISION |
| EDR-025 | D3 / Decisão A — Tratamento de placeholders na planilha | VERIFIED |
| EDR-026 | D4 — Convenção de sinal de AD/AS (positivo = anti; negativo = pro; zero = sem efeito líquido) | APPROVED_WITH_CONDITIONS |
| EDR-027 | D4-MR / D6 / Decisão B — Limiar absoluto de MR e cross-check | VERIFIED |
| EDR-028 | D5 — IC lateral: funcionalidade exploratória | APPROVED_WITH_CONDITIONS |
| EDR-029 | D8 — Roll Center: funcionalidade exploratória e procedimento de validação | APPROVED_WITH_CONDITIONS |
| EDR-030 | D7 — Camber/toe estáticos: referência x calculado; sem distância mínima universal | APPROVED_WITH_CONDITIONS |
| EDR-031 | REQ-001/REQ-002 e proveniência do REQ-003 em 13_VALIDATION | VERIFIED |
| EDR-032 | Geometry Brief — estrutura de interface especificação→CAD | REOPENED |
| EDR-033 | Escopo de AD/AS e anti-lift (frenagem regenerativa) | AWAITING_DECISION |
| EDR-034 | Critérios de promoção DRAFT/CHECKED/FROZEN/STALE | APPROVED |
| EDR-035 | Semântica de N/A e TBD (e proveniência de dados) | APPROVED_WITH_CONDITIONS |
| EDR-036 | Decisão C — IDs para camber e toe estáticos (referência e calculado) | APPROVED_WITH_CONDITIONS |
| EDR-037 | Escopo da implementação do pneu em 10_TIRE (V2.2) | IMPLEMENTED |
| EDR-038 | Dataset .tir TTC como dado PROVISÓRIO de desenvolvimento | APPROVED |
| EDR-039 | Sistema de eixos do arquivo de pneu (SAE→ISO), convenção de sinais e espelhamento esquerdo | APPROVED_WITH_CONDITIONS |
| EDR-040 | Formato do dataset de pneu (PAC2002 x MF 5.2 x 6.1.2 x 6.2) e origem (OptimumTire 2) | AWAITING_DECISION |
| EDR-041 | Entradas α/γ/κ demonstrativas e N/A como estado de saída sem dado | APPROVED_WITH_CONDITIONS |
| EDR-042 | Verificação das equações do pneu contra fontes de terceiros; caminho até a fonte primária | VERIFIED |
| EDR-043 | Versionamento por Git e nomes estáveis (substitui o EDR-017) | VERIFIED |
| EDR-044 | Recálculo da planilha no teste via Excel (COM), com LibreOffice como alternativa | VERIFIED |
| EDR-045 | Pneu em série na frequência natural e na rigidez de rolagem (novos SUS-211 e SUS-212) | VERIFIED |
| EDR-046 | Termo gravitacional da rolagem na transferência lateral (SUS-103) | VERIFIED |
| EDR-047 | Massa suspensa por eixo exata e CG suspenso em a_s | VERIFIED |
| EDR-048 | Anti-dive/anti-squat: IC lateral pelo movimento, forma com sinal e ponto de reação do carro | VERIFIED |
| EDR-049 | Ky com um único λFz0 | VERIFIED |
| EDR-050 | Valor derivado entra como fórmula, não digitado | VERIFIED |
| EDR-051 | Fonte de verdade da planilha: gerada durante o desenvolvimento, viva depois de fechada a V3.0 | VERIFIED |
| EDR-052 | Direção pela literatura: Ackermann, relação de direção, ride steer, roll steer e efeitos do pino mestre (SUS-414 a 416) | VERIFIED |
| EDR-053 | Linha de força pelo trabalho virtual como definição primária do IC/RC no MODEL (SUS-412) | VERIFIED |
| EDR-054 | Roadmap V0-V5 como plano do projeto; etapas E0-E5 e "V" só para revisão de artefatos | APPROVED_WITH_CONDITIONS |
| EDR-055 | Amplitude exploratória da varredura do pneu (LFZO, LMUY, LKY × 0,8/1,0/1,2) | APPROVED |
| EDR-056 | Regras do veredito no limite: entrada do pneu limitada à faixa (convenção PAC2002), neutro pelo momento desbalanceado e eixo que satura primeiro | APPROVED |
| EDR-057 | Método do equilíbrio no Python (incremento 2 da V4.0) | APPROVED_WITH_CONDITIONS |
| EDR-058 | Fonte de verdade da V4.0: gerada da tag v3.0, com nomes definidos e dados da equipe migrados por chave | APPROVED |
| EDR-059 | Domínio "Equilíbrio / dirigibilidade" na faixa SUS-10XX (revisão do EDR-005) | APPROVED |
| EDR-060 | Equilíbrio na planilha V4.1 | APPROVED |
| EDR-061 | Processo de metas e coerência (V4.2) | APPROVED |
| EDR-062 | Projeto T11: Origens e prefixo D16 | APPROVED |
| EDR-063 | Viva da equipe no Drive: conferência, retrato por nome e troca a cada versão | APPROVED |
| EDR-064 | Método do MMM em raio fixo e da escada de hipóteses no Python | VERIFIED |
| EDR-065 | Tolerância da escada e regra do NEUTRO | APPROVED |
| EDR-066 | Achados da escada sobre fórmulas da planilha | IMPLEMENTED |
| EDR-067 | Modelo estático de pneu (família de pressões e momentos PAC2002): correções de Mx e Mz | APPROVED_WITH_CONDITIONS |
| EDR-068 | Executor dos testes: tempo-limite que encerra a árvore de processos | IMPLEMENTED |
| EDR-069 | Centro de curva único, raio do skidpad e decomposição do inc. 7 | APPROVED |
| EDR-070 | Fundação parte 2: V4.4 com as fórmulas das abas 03 a 14 por nome | VERIFIED |
| EDR-071 | Pneu com variação de pressão: interpolação rotulada de saídas, comparação e escolha | VERIFIED |
| EDR-072 | Física do K: parcela de tração e escolha do estudo | APPROVED |
| EDR-073 | Coerência completa: malha fechada, custo, efeito no objetivo e motivos do NÃO AVALIÁVEL | APPROVED |
| EDR-074 | Regulamento 2027 como dado; fecha a condição do EDR-069 | APPROVED |
| EDR-075 | pneu-1: estudo de sensibilidade do pneu e arrasto induzido | IMPLEMENTED |

## 3. Decisões que dependem do usuário (agora)

- **EDR-018** (PENDING_CONFIRMATION): Consolidação do Decision Register da planilha (versão mais completa)
- **EDR-024** (AWAITING_DECISION): D2 — Schema de hardpoints V2.0
- **EDR-032** (REOPENED): Geometry Brief — o artefato declarado não existe; decidir entre escrevê-lo ou substituir a decisão
- **EDR-033** (AWAITING_DECISION): Escopo de AD/AS e anti-lift (frenagem regenerativa)
- **EDR-040** (AWAITING_DECISION): Formato do dataset de pneu e origem (OptimumTire 2)
- **EDR-065** (APPROVED): Tolerância da escada de hipóteses e regra do NEUTRO (valor e regra são do usuário)
- **EDR-066** (IMPLEMENTED): Achados da escada sobre as fórmulas de Ackermann e de Fx exigido da planilha
- **EDR-069** (APPROVED): Centro de curva único e raio do skidpad; D4, D5 e D6 aprovadas pelo usuário em 2026-11-02

## 4. Proposta de IDs para camber/toe estáticos (Decisão C — NÃO criados)

> **Nota (2026-10-20).** Os números SUS-414 a SUS-416 desta proposta já foram usados pelo EDR-052 (direção: Ackermann, relação de direção, ride steer e roll steer). A proposta não foi renumerada aqui: novos números só com autorização, quando o EDR-036 for decidido.

Proposta apresentada para decisão; números **provisórios**, dependentes da resolução de D1 (EDR-023). Segue o padrão SUS-401/402 (um ID por fonte) e a regra de que uma estimativa geométrica **não substitui silenciosamente** um valor de referência.

| ID proposto | Nome e definição | Unidade | Tipo de dado | Origem / método | Dependências | Faixa |
|---|---|---|---|---|---|---|
| SUS-414 | Static Camber (Reference): camber estático por canto no ride height do Setup | ° | INPUT / REFERENCE | Medição, especificação ou export de ferramenta de referência, com fonte, configuração (KOP) e incerteza declaradas | SUS-000, Setup S-XXX, KOP | SUS-4XX |
| SUS-415 | Static Toe (Reference): toe estático por canto (+ = toe-out) | ° | INPUT / REFERENCE | Idem | SUS-000, Setup, KOP | SUS-4XX |
| SUS-416 | Static Camber (Model/Check): camber em z=0 derivado dos hardpoints | ° | MODEL (cross-check) | `asin(−â_z)`, `â=(SPINDLE_PT−WHEEL_CENTER)/\|·\|`; σ_γ ≈ √2·σ_z/d (1ª ordem) | hardpoints.csv | SUS-4XX |
| SUS-417 | Static Toe (Model/Check): toe em z=0 derivado dos hardpoints | ° | MODEL (cross-check) | `asin(−â_x/√(â_x²+â_y²))` | hardpoints.csv | SUS-4XX |

Impactos: Standard (novas fichas), Data Contract §6 (campos com unidade e proveniência), Geometry Brief (campos de camber/toe estáticos), rastreabilidade. Alternativa mais enxuta (2 IDs: apenas SUS-414/415, usando SUS-407/408 em z=0 como calculado) reduz IDs mas mistura "curva" e "valor estático" no mesmo ID, contrariando a exigência de significado único. Recomendação preliminar do prompt: Opção A, condicionada a D1.

## 5. Registros

### EDR-001 — Sistema de coordenadas ISO 8855 (X frente, Y esquerda, Z cima)

- **Date:** Não registrada
- **Status:** APPROVED
- **Context:** Ambiguidade de eixos entre CAD, OptimumKinematics e Lotus.
- **Question:** Qual sistema de eixos é a autoridade do projeto?
- **Alternatives:** Convenção Lotus (X trás, Y direita) ou a do OptimumKinematics default.
- **Decision:** ISO 8855 destro; ferramentas externas se adaptam (arquitetura 17.1).
- **Rationale:** Uma única autoridade evita erros de sinal.
- **Evidence:** arquitetura-consolidada-V2.0 (decisão registrada no documento; registro DEC individual não disponível), §4 e §17.1; DR-001 (planilha).
- **Assumptions:** OptimumKinematics configurado explicitamente (não confiar no default).
- **Consequences:** Adapter Lotus obrigatório: X=-X, Y=-Y, Z=Z.
- **Affected_Artifacts:** arquitetura §4/§17.1; Standard; Data Contract; hardpoints_V2_0.py (lotus_to_iso8855); planilha 00_README.
- **Affected_Tests:** TC-HP-010, TC-HP-011a/b, TC-HP-101a-e
- **Dependencies:** —
- **Approval_Conditions:** —
- **Reopening_Criteria:** Mudança de ferramenta de referência ou de convenção de exportação.
- **Related_Decisions:** EDR-002, EDR-024, DR-001
- **Source_Conversation_or_Document:** arquitetura-consolidada-V2.0 (decisão registrada no documento; registro DEC individual não disponível)

### EDR-002 — Convenções de camber e toe (camber + = topo para fora; toe + = toe-out)

- **Date:** Não registrada
- **Status:** APPROVED
- **Context:** Lotus usa toe + = toe-in.
- **Question:** Qual convenção de camber/toe?
- **Alternatives:** Convenção do Lotus.
- **Decision:** Camber + = topo para fora; toe + = toe-out (igual ao OptimumKinematics; Lotus exige inversão de sinal do toe).
- **Rationale:** Coincide com a ferramenta de referência de cinemática.
- **Evidence:** arquitetura-consolidada-V2.0 (decisão registrada no documento; registro DEC individual não disponível), §17.2; test_kinematics TC-KIN-106a/b (esq. e dir.).
- **Assumptions:** Verificar a convenção real exportada pelo OptimumKinematics da equipe.
- **Consequences:** Importação direta do OptimumKinematics; inversão do toe do Lotus.
- **Affected_Artifacts:** arquitetura §17.2; Standard SUS-404/405/407/408; kinematics_model_V2_0.py.
- **Affected_Tests:** TC-KIN-106a, TC-KIN-106b
- **Dependencies:** EDR-001
- **Approval_Conditions:** —
- **Reopening_Criteria:** Divergência encontrada contra o export real do OptimumKinematics.
- **Related_Decisions:** EDR-001
- **Source_Conversation_or_Document:** arquitetura-consolidada-V2.0 (decisão registrada no documento; registro DEC individual não disponível)

### EDR-003 — Motion Ratio definido como wheel/spring

- **Date:** Não registrada
- **Status:** APPROVED
- **Context:** Risco de fator invertido entre fontes.
- **Question:** Qual a convenção de MR?
- **Alternatives:** spring/wheel.
- **Decision:** MR = Δwheel travel / Δspring travel; nome explícito `MR [wheel/spring]` / `motion_ratio_wheel_spring`; K_wheel = K_spring/MR².
- **Rationale:** Evita fator invertido.
- **Evidence:** arquitetura-consolidada-V2.0 (decisão registrada no documento; registro DEC individual não disponível) §5; DR-002 (planilha); test_suspension TC-009, TC-010.
- **Assumptions:** E03 não especifica a direção do 1,76: assumida wheel/spring (comentário de 06_SUSPENSION B6).
- **Consequences:** Inversão não é detectada por limiar absoluto (ver EDR-027).
- **Affected_Artifacts:** Standard SUS-201/202/409; suspension_model; planilha 06_SUSPENSION.
- **Affected_Tests:** TC-009, TC-SUS-V21-001..005
- **Dependencies:** —
- **Approval_Conditions:** —
- **Reopening_Criteria:** Confirmação de que o 1,76 do E03 está na convenção oposta.
- **Related_Decisions:** EDR-027
- **Source_Conversation_or_Document:** arquitetura-consolidada-V2.0 (decisão registrada no documento; registro DEC individual não disponível)

### EDR-004 — Hierarquia de autoridade das ferramentas

- **Date:** Não registrada
- **Status:** APPROVED
- **Context:** Várias ferramentas calculam as mesmas grandezas.
- **Question:** Quem é autoridade de quê?
- **Alternatives:** Python como autoridade.
- **Decision:** Milliken (framework) → OptimumKinematics (cinemática) → OptimumTire (pneu) → Lotus (cross-check independente) → Python (modelo) → Excel (interface/orquestração); CAD = master geometry; FEA = estrutural.
- **Rationale:** Python é autoridade só por implementar equação previamente congelada.
- **Evidence:** arquitetura-consolidada-V2.0 (decisão registrada no documento; registro DEC individual não disponível) §17; memória de projeto.
- **Assumptions:** OptimumKinematics e OptimumTire ainda não disponíveis.
- **Consequences:** Todo MODEL de cinemática é cross-check, nunca REFERENCE.
- **Affected_Artifacts:** Todos.
- **Affected_Tests:** —
- **Dependencies:** —
- **Approval_Conditions:** —
- **Reopening_Criteria:** Mudança de ferramentas da equipe.
- **Related_Decisions:** EDR-020, DR-009
- **Source_Conversation_or_Document:** arquitetura-consolidada-V2.0 (decisão registrada no documento; registro DEC individual não disponível)

### EDR-005 — Namespaces e faixas de ID (SUS-0XX a 8XX; REQ/TARGET/VAL separados)

- **Date:** Não registrada
- **Status:** APPROVED
- **Context:** Colisão SUS-001/002 e esquemas de ID conflitantes.
- **Question:** Como identificar parâmetros sem colisão?
- **Alternatives:** Esquema VEH/KIN/DYN/TIR/FREQ.
- **Decision:** SUS-XXX por faixa de domínio; REQ-XXX, TARGET-XXX, VAL-XXX com namespaces próprios, sem reutilizar IDs.
- **Rationale:** Evita colisões e 1:1 forçado.
- **Evidence:** arquitetura-consolidada-V2.0 (decisão registrada no documento; registro DEC individual não disponível) §2 e §18.
- **Assumptions:** —
- **Consequences:** Novos IDs devem respeitar faixas (ver EDR-023).
- **Affected_Artifacts:** arquitetura; Standard; Data Contract; planilha.
- **Affected_Tests:** —
- **Dependencies:** —
- **Approval_Conditions:** —
- **Reopening_Criteria:** Necessidade de grandeza sem faixa adequada.
- **Related_Decisions:** EDR-023, EDR-036
- **Source_Conversation_or_Document:** arquitetura-consolidada-V2.0 (decisão registrada no documento; registro DEC individual não disponível)
- **Nota (2026-10-22):** revisto pelo EDR-059 (domínio "Equilíbrio / dirigibilidade", faixa SUS-10XX). A decisão original não muda.

### EDR-006 — Taxonomia de Data Type (INPUT, TARGET, REFERENCE, MODEL, CALCULATED, REQUIREMENT)

- **Date:** Não registrada
- **Status:** APPROVED
- **Context:** Mistura de natureza do dado e metadados.
- **Question:** Quais tipos de dado existem?
- **Alternatives:** Sétimo tipo 'MODEL/CHECK'.
- **Decision:** Seis tipos; 'cross-check' é flag de metadado de MODEL, não tipo novo.
- **Rationale:** Mantém a taxonomia fechada.
- **Evidence:** arquitetura-consolidada-V2.0 (decisão registrada no documento; registro DEC individual não disponível) §3 e §18.
- **Assumptions:** —
- **Consequences:** MODELs de cinemática V2 levam a flag cross-check.
- **Affected_Artifacts:** arquitetura; Standard.
- **Affected_Tests:** —
- **Dependencies:** —
- **Approval_Conditions:** —
- **Reopening_Criteria:** Caso que a taxonomia não consiga representar (demonstrado).
- **Related_Decisions:** EDR-007
- **Source_Conversation_or_Document:** arquitetura-consolidada-V2.0 (decisão registrada no documento; registro DEC individual não disponível)

### EDR-007 — Ciclo de vida e validação como duas dimensões independentes

- **Date:** Não registrada
- **Status:** APPROVED
- **Context:** Lista única de status misturava maturidade e resultado de validação.
- **Question:** Como representar estado de um parâmetro?
- **Alternatives:** Lista única.
- **Decision:** Lifecycle: OPEN, DRAFT, CHECKED, FROZEN, STALE. Validation: NOT_VALIDATED, PASS, WARNING, FAIL.
- **Rationale:** Um parâmetro pode ser FROZEN e STALE/NOT_VALIDATED ao mesmo tempo.
- **Evidence:** arquitetura-consolidada-V2.0 (decisão registrada no documento; registro DEC individual não disponível) §3; DEC-010 referenciada.
- **Assumptions:** —
- **Consequences:** Estados do registro de decisões (este arquivo) são uma terceira coisa e não reutilizam esses nomes.
- **Affected_Artifacts:** arquitetura; Standard; Data Contract §2.1.
- **Affected_Tests:** —
- **Dependencies:** —
- **Approval_Conditions:** —
- **Reopening_Criteria:** Estado necessário que não caiba nas duas dimensões (demonstrado).
- **Related_Decisions:** EDR-034, EDR-035
- **Source_Conversation_or_Document:** arquitetura-consolidada-V2.0 (decisão registrada no documento; registro DEC individual não disponível)

### EDR-008 — Relação Excel–Python–CAD e intercâmbio de dados

- **Date:** Não registrada
- **Status:** APPROVED
- **Context:** Excel como interface; modelos em Python.
- **Question:** Como trocar dados?
- **Alternatives:** xlwings/PyXLL/macros.
- **Decision:** Python externo ao Excel; JSON de configuração/resultados e CSV tabular; unidade explícita no nome do campo; hardpoints.csv único; sem bridge automático por ora (Excel é segunda implementação/cross-check; DR-008).
- **Rationale:** Evita unidade implícita (450 mm lido como 450 m) e dupla digitação.
- **Evidence:** arquitetura-consolidada-V2.0 (decisão registrada no documento; registro DEC individual não disponível) §8, §10; Data Contract; DR-008.
- **Assumptions:** Bridge não implementado: o Python não faz JSON I/O (Data Contract V2.0 §5).
- **Consequences:** Resultados de kinematics entram na planilha por atualização manual.
- **Affected_Artifacts:** Data Contract; hardpoints_V2_0.py; planilha.
- **Affected_Tests:** TC-HP-003
- **Dependencies:** —
- **Approval_Conditions:** —
- **Reopening_Criteria:** Implementação do bridge.
- **Related_Decisions:** EDR-024
- **Source_Conversation_or_Document:** arquitetura-consolidada-V2.0 (decisão registrada no documento; registro DEC individual não disponível)

### EDR-009 — RC estático no ride height de referência (V1); RC(z) permanece na REFERENCE

- **Date:** Não registrada
- **Status:** APPROVED
- **Context:** Migração de RC com a rolagem.
- **Question:** Como o modelo quase-estático usa o RC?
- **Alternatives:** RC(z) iterativo.
- **Decision:** V1 usa RC_static = RC(z_RH) (REFERENCE do OptimumKinematics); migração é limitação conhecida.
- **Rationale:** Escopo controlável.
- **Evidence:** arquitetura-consolidada-V2.0 (decisão registrada no documento; registro DEC individual não disponível) §5/§6/§17.4; DR-005.
- **Assumptions:** —
- **Consequences:** O cálculo de RC cinemático da V2 é exploratório (EDR-029).
- **Affected_Artifacts:** Standard SUS-103/401/402; planilha 06_SUSPENSION.
- **Affected_Tests:** TC-007
- **Dependencies:** EDR-004
- **Approval_Conditions:** —
- **Reopening_Criteria:** Decisão de modelar RC(z) no load transfer.
- **Related_Decisions:** EDR-029
- **Source_Conversation_or_Document:** arquitetura-consolidada-V2.0 (decisão registrada no documento; registro DEC individual não disponível)

### EDR-010 — Anti-dive/anti-squat não alteram a magnitude da transferência de carga longitudinal

- **Date:** Não registrada
- **Status:** APPROVED
- **Context:** Risco de descontar ΔFz por (1−%AD).
- **Question:** Como AD/AS entram na cadeia de cálculo?
- **Alternatives:** Descontar do load transfer.
- **Decision:** AD/AS descrevem a partição geométrica vs elástica; ΔFz_long nunca é descontado.
- **Rationale:** Equilíbrio de corpo rígido.
- **Evidence:** arquitetura-consolidada-V2.0 (decisão registrada no documento; registro DEC individual não disponível) §5; DR-006.
- **Assumptions:** —
- **Consequences:** SUS-301/302 nunca alimentam SUS-102.
- **Affected_Artifacts:** Standard SUS-102/301/302.
- **Affected_Tests:** TC-002, TC-003
- **Dependencies:** —
- **Approval_Conditions:** —
- **Reopening_Criteria:** —
- **Related_Decisions:** EDR-026, EDR-033
- **Source_Conversation_or_Document:** arquitetura-consolidada-V2.0 (decisão registrada no documento; registro DEC individual não disponível)

### EDR-011 — Transferência lateral pelo modelo de duas molas de Milliken

- **Date:** Não registrada
- **Status:** APPROVED
- **Context:** Escolha do modelo de load transfer.
- **Question:** Qual modelo lateral?
- **Alternatives:** Modelos simplificados sem RC.
- **Decision:** Modelo de duas molas (elástica por rigidez de rolagem, geométrica por RC, não-suspensa).
- **Rationale:** Framework de referência do projeto.
- **Evidence:** Standard SUS-103 (CHECKED): transcrição conferida contra reprodução secundária (Chalmers 2015:68); conservação de momento verificada (TC-005). Fonte primária não consultada nesta etapa.
- **Assumptions:** Teoria de referência não é 'validada' por teste; valida-se transcrição/implementação/aplicação.
- **Consequences:** Validation Status permanece NOT_VALIDATED.
- **Affected_Artifacts:** Standard SUS-103; suspension_model; planilha 09_LOADS.
- **Affected_Tests:** TC-001, TC-005..008
- **Dependencies:** EDR-009
- **Approval_Conditions:** —
- **Reopening_Criteria:** Divergência contra dado real de Fz.
- **Related_Decisions:** EDR-009
- **Source_Conversation_or_Document:** Standard SUS-103; DR-003

### EDR-012 — Separar referência histórica (T09) do baseline do carro atual (TX/E05)

- **Date:** Não registrada
- **Status:** APPROVED
- **Context:** Dados de carros diferentes misturados.
- **Question:** Como tratar dados do T09/E03?
- **Alternatives:** Usar T09 como baseline.
- **Decision:** T09/E03 servem como referência histórica; powertrain só do E05/TX.
- **Rationale:** Evitar contaminação.
- **Evidence:** DR-004 (planilha); memória do projeto.
- **Assumptions:** —
- **Consequences:** OBSERVAÇÃO DE AUDITORIA: 06_SUSPENSION usa spring rate, MR, ARB e RC de T09/E03 (comentários de B4–B7, B10, B11, B14, B15). Se o Setup S-001 pretende representar o TX, há tensão com esta decisão; o usuário precisa esclarecer.
- **Affected_Artifacts:** planilha 06_SUSPENSION; mapa de dependências.
- **Affected_Tests:** —
- **Dependencies:** —
- **Approval_Conditions:** —
- **Reopening_Criteria:** Esclarecimento sobre o propósito de S-001.
- **Nota (2026-10-22):** o projeto atual é o T11, em definição (usuário). A planilha ainda não tem dados do T11; os que existem são do TX/E05 e do T09/E03. O TX/E05 passa a ser, como o T09/E03, referência para o T11, e não baseline. Ajustar a lista Origens e o prefixo DEMONSTRATIVO (D16) na V4.2.
- **Related_Decisions:** EDR-025
- **Source_Conversation_or_Document:** DR-004; comentários de células

### EDR-013 — Aero fixo por Setup (sem mapa aerodinâmico)

- **Date:** Não registrada
- **Status:** APPROVED
- **Context:** Escopo V1.
- **Question:** Aero variável?
- **Alternatives:** F_aero(v).
- **Decision:** Downforce e balanço fixos por Setup.
- **Rationale:** Escopo controlável.
- **Evidence:** DR-007; planilha 00_README (limitação conhecida).
- **Assumptions:** —
- **Consequences:** —
- **Affected_Artifacts:** Standard SUS-701/702.
- **Affected_Tests:** TC-004
- **Dependencies:** —
- **Approval_Conditions:** —
- **Reopening_Criteria:** Dados de túnel/CFD.
- **Related_Decisions:** —
- **Source_Conversation_or_Document:** DR-007

### EDR-014 — Design Mode explícito, sem goal seek opaco

- **Date:** Não registrada
- **Status:** APPROVED
- **Context:** Cálculo reverso.
- **Question:** Como resolver o sentido inverso?
- **Alternatives:** Goal Seek/solver genérico.
- **Decision:** Relações analíticas fechadas, indicando qual variável é alvo e qual é resolvida.
- **Rationale:** Evita uso da equação no sentido errado.
- **Evidence:** Guide Apêndice E.1 (DR-010 do Guide); planilha DR-010.
- **Assumptions:** Valores de 11_DESIGN (2,5/2,7 Hz; λ_f 0,55) são demonstrativos, não TARGET.
- **Consequences:** —
- **Affected_Artifacts:** Standard SUS-202/205/208; planilha 11_DESIGN.
- **Affected_Tests:** TC-010
- **Dependencies:** —
- **Approval_Conditions:** —
- **Reopening_Criteria:** —
- **Related_Decisions:** EDR-025
- **Source_Conversation_or_Document:** DR-010

### EDR-015 — Pneu como REFERENCE, sem ajuste próprio na V1

- **Date:** Não registrada
- **Status:** APPROVED
- **Context:** Modelo de pneu.
- **Question:** A V1 ajusta o pneu?
- **Alternatives:** Fit próprio.
- **Decision:** Tire consumido do OptimumTire/TTC; níveis 1 (lookup) ou 2 (paramétrico), DEC-007.
- **Rationale:** Sem fit próprio na V1.
- **Evidence:** DR-011 (planilha V2.0; no Guide é DR-008); Standard SUS-501..503.
- **Assumptions:** Convenção de sinal de α e slip a verificar.
- **Consequences:** 10_TIRE implementada na V2.2 com dataset provisório (EDR-037; era WAITING INPUT até a V2.1). Cargas verticais por canto NÃO dependem do pneu (arquitetura §1.1).
- **Affected_Artifacts:** Standard; planilha 10_TIRE.
- **Affected_Tests:** —
- **Dependencies:** —
- **Approval_Conditions:** —
- **Reopening_Criteria:** Disponibilidade do OptimumTire.
- **Related_Decisions:** EDR-032
- **Source_Conversation_or_Document:** DR-011; arquitetura §1.1

### EDR-016 — Numeração canônica de Test Cases

- **Date:** Sessão 2026-10-09/10 (data/hora exatas do turno não registradas)
- **Status:** IMPLEMENTED
- **Context:** Guide, arquitetura/Standard/Python usam numerações de TC diferentes.
- **Question:** Qual numeração é a canônica?
- **Alternatives:** Numeração do Guide (Apêndice D).
- **Decision:** Canônica = arquitetura §17.7 / Standard / Python (TC-001..012); Guide a alinhar depois. Namespaces próprios: TC-KIN, TC-HP, TC-SUS-V2/V21, TC-WB.
- **Rationale:** Três de quatro documentos concordam.
- **Evidence:** Resposta do usuário ('3. Confirmo') ao registro de decisões anterior; Standard V1.0+ e arquitetura V1.0+ atualizados.
- **Assumptions:** —
- **Consequences:** Guide permanece divergente (fora de escopo agora).
- **Affected_Artifacts:** arquitetura; Standard; Data Contract; testes.
- **Affected_Tests:** todos
- **Dependencies:** —
- **Approval_Conditions:** Alinhar o Guide quando o foco voltar a ele.
- **Reopening_Criteria:** —
- **Related_Decisions:** EDR-019
- **Source_Conversation_or_Document:** Conversa Sistema_DDS

### EDR-017 — Regra de versionamento dos artefatos

- **Date:** Sessão 2026-10-09/10 (data/hora exatas do turno não registradas)
- **Status:** SUPERSEDED (por EDR-043, 2026-10-19)
- **Context:** Problemas de versionamento.
- **Question:** Como versionar?
- **Alternatives:** —
- **Decision:** Inicia em V1.0; o decimal sobe a cada pequena implementação (V1.0→V1.1...). Arquivos .py usam _V1_0 (ponto impede import). Arquivos históricos nunca são sobrescritos.
- **Rationale:** Rastreabilidade.
- **Evidence:** Mensagem do usuário ('Vamos de V1 e mudamos os decimais...').
- **Assumptions:** A numeração V2.x foi adotada pelo assistente para a rodada de Kinematics; confirmação explícita do usuário para 'V2' não registrada.
- **Consequences:** Arquivos de teste podem ter versão diferente do módulo que testam.
- **Affected_Artifacts:** Todos.
- **Affected_Tests:** —
- **Dependencies:** —
- **Approval_Conditions:** —
- **Reopening_Criteria:** —
- **Related_Decisions:** Substituído pelo EDR-043 (versionamento por Git e nomes estáveis; a planilha mantém a versão no nome).
- **Source_Conversation_or_Document:** Conversa Sistema_DDS

### EDR-018 — Consolidação do Decision Register da planilha (versão mais completa)

- **Date:** Sessão 2026-10-09/10 (data/hora exatas do turno não registradas)
- **Status:** PENDING_CONFIRMATION
- **Context:** Planilha (DR-001..009) e Guide (DR-001..010) divergiam.
- **Question:** Qual versão é a mais completa?
- **Alternatives:** Manter a do Guide.
- **Decision:** O usuário DELEGOU a avaliação ('avalie qual é a mais completa e implemente'). Implementado: base da planilha + DR-010 (Design Mode) e DR-011 (Tire; era DR-008 no Guide); colunas Status/Origem.
- **Rationale:** Planilha traz Why/Constraints/Owner.
- **Evidence:** planilha V1.0+/V2.0 04_DECISION_REGISTER.
- **Assumptions:** DR-009 do Guide interpretado como a mesma decisão do DR-009 da planilha (interpretação do assistente).
- **Consequences:** Guide a alinhar.
- **Affected_Artifacts:** planilha 04_DECISION_REGISTER; registro de versões.
- **Affected_Tests:** —
- **Dependencies:** —
- **Approval_Conditions:** Confirmação explícita do usuário sobre o resultado e sobre a interpretação do DR-009.
- **Reopening_Criteria:** —
- **Related_Decisions:** EDR-019
- **Source_Conversation_or_Document:** Conversa Sistema_DDS

### EDR-019 — Tratamento do Guide, de valores de teste e foco

- **Date:** Sessão 2026-10-09/10 (data/hora exatas do turno não registradas)
- **Status:** APPROVED
- **Context:** Divergências entre Guide e demais documentos.
- **Question:** Como lidar com o Guide?
- **Alternatives:** —
- **Decision:** Divergências são esperadas até certo ponto (o Guide considera só as últimas versões); valores usados para testar fórmulas não têm necessariamente rastreabilidade; os códigos não entram no Guide; o foco é completar a planilha, não o Guide.
- **Rationale:** Declarado pelo usuário.
- **Evidence:** Mensagens do usuário.
- **Assumptions:** —
- **Consequences:** Alinhamento do Guide fica pendente.
- **Affected_Artifacts:** Guide (fora de escopo).
- **Affected_Tests:** —
- **Dependencies:** —
- **Approval_Conditions:** —
- **Reopening_Criteria:** Mudança de foco do projeto.
- **Related_Decisions:** EDR-016, EDR-018
- **Source_Conversation_or_Document:** Conversa Sistema_DDS

### EDR-020 — Solver cinemático 3D como MODEL/cross-check (Kinematics V2)

- **Date:** Sessão 2026-10-09/10 (data/hora exatas do turno não registradas)
- **Status:** IMPLEMENTED
- **Context:** Pedido de Kinematics o mais completa possível; DR-009 previa o solver interno para a V2.
- **Question:** Implementar o solver 3D?
- **Alternatives:** Manter só 2D da V1.
- **Decision:** Implementado kinematics_model_V2_0.py como MODEL/cross-check, nunca REFERENCE (DR-012, DRAFT).
- **Rationale:** Pedido do usuário; formulação verificada por solver independente.
- **Evidence:** test_kinematics_model_V2_0: 47/47; mutação 14/14 detectados. Nenhuma comparação com OptimumKinematics/Lotus/carro real.
- **Assumptions:** Hipóteses gerais do Bloco E.2 (corpos rígidos, juntas ideais, curso = Z do centro da roda).
- **Consequences:** IDs SUS-407..413 propostos (EDR-023).
- **Affected_Artifacts:** kinematics_model_V2_0.py; Standard V2.0 Bloco E.2; planilha 07_KINEMATICS/04.
- **Affected_Tests:** TC-KIN-001..006, 101..117
- **Dependencies:** EDR-004, EDR-024
- **Approval_Conditions:** Validação externa pendente (TC-011/012).
- **Reopening_Criteria:** Divergência contra OptimumKinematics/Lotus.
- **Related_Decisions:** EDR-023, EDR-028, EDR-029
- **Source_Conversation_or_Document:** Conversa Sistema_DDS; DR-012

### EDR-021 — Aviso de Fz<0 e validações de entrada no Python

- **Date:** Sessão 2026-10-09/10 (data/hora exatas do turno não registradas)
- **Status:** VERIFIED
- **Context:** Standard SUS-104 e Guide D.2 especificavam o comportamento; só a planilha o tinha.
- **Question:** Implementar no Python?
- **Alternatives:** —
- **Decision:** FzLiftoffWarning por canto (sem clamp), bloqueios do Guide D.2 com ID da ficha; limiar de aviso de MR provisório (EDR-027).
- **Rationale:** Spec existente.
- **Evidence:** test_suspension_model_V2_0: 33/33; mutação 6/6 detectados; regressão idêntica à V1.0.
- **Assumptions:** —
- **Consequences:** Verificado por testes; não é validação física.
- **Affected_Artifacts:** suspension_model_V2_0.py (V2_1 mantém); Data Contract §5.
- **Affected_Tests:** TC-SUS-V2-001..004
- **Dependencies:** —
- **Approval_Conditions:** —
- **Reopening_Criteria:** —
- **Related_Decisions:** EDR-027
- **Source_Conversation_or_Document:** Conversa Sistema_DDS

### EDR-022 — Valores de teste e demonstrativos sem rastreabilidade obrigatória

- **Date:** Sessão 2026-10-09/10 (data/hora exatas do turno não registradas)
- **Status:** APPROVED
- **Context:** Valores usados para testar fórmulas.
- **Question:** Exigir rastreabilidade para valores de teste?
- **Alternatives:** Exigir.
- **Decision:** Não necessariamente; valores sintéticos devem ser identificados como tais (Status SYNTHETIC; rótulos).
- **Rationale:** Declarado pelo usuário.
- **Evidence:** Mensagem do usuário.
- **Assumptions:** —
- **Consequences:** Interage com EDR-025: valores sem proveniência não podem aparecer como resultado do carro.
- **Affected_Artifacts:** testes; hardpoints sintéticos.
- **Affected_Tests:** —
- **Dependencies:** —
- **Approval_Conditions:** —
- **Reopening_Criteria:** —
- **Related_Decisions:** EDR-025
- **Source_Conversation_or_Document:** Conversa Sistema_DDS

### EDR-023 — D1 — Identificadores SUS-407 a SUS-413

- **Date:** 2026-10-10
- **Status:** APPROVED_WITH_CONDITIONS (2026-12-01; usuário, 2026-12-01: "Approve as recommended" (passo do usuário, `docs/inc9/passo-usuario.md`)): alternativa (b).
- **Context:** IDs propostos na V2.0 (Standard Bloco E.2).
- **Question:** Aprovar SUS-407..413?
- **Alternatives:** (a) aprovar como estão; (b) dividir IDs agrupados e realocar fora de faixa; (c) adiar.
- **Decision:** PENDENTE. Condições já declaradas pelo usuário: no máximo CHECKED nesta etapa; não renumerar IDs existentes; não criar IDs sem autorização; aprovação de ID não valida equação.
- **Decisão do usuário (2026-12-01):** alternativa (b): dividir SUS-410, 411, 412 e 413 em um ID por grandeza e realocar SUS-409 para a faixa 2XX e SUS-413 para a 6XX. Condição: os IDs novos só são criados no incremento que tratar da cinemática do CAD do T11, não na V5.0.
- **Rationale:** Auditoria confirmou 4 inconsistências estruturais (ver Evidence).
- **Evidence:** Confirmado em Standard V2.0: SUS-410 agrupa caster, KPI, scrub e trail (4 grandezas); SUS-412 agrupa IC frontal, IC lateral, RC por canto, RC do eixo e inclinação (5); SUS-411 agrupa track e wheelbase change (2); SUS-413 agrupa yaw(s) e razão de direção (2). SUS-409 (MR, Domain 'Kinematics / Stiffness') fica fora da faixa 2XX onde está SUS-201; SUS-413 (Domain 'Steering / Kinematics') fora da faixa 6XX onde está SUS-601. A arquitetura não define IDs compostos; sufixo -F/-R existe só como indexação por eixo. Sem colisão: SUS-407..413 não aparecem em nenhum outro documento. Guide tem 0 menções.
- **Assumptions:** Cada ID = um parâmetro inequívoco (exigência de D1).
- **Consequences:** Proposta (NÃO aplicada): dividir SUS-410/411/412/413 em IDs individuais; realocar MR cross-check (SUS-409→faixa 2XX, ex. SUS-209) e direção (SUS-413→faixa 6XX, ex. SUS-602) — ou documentar exceção de faixa. Requer autorização para criar IDs.
- **Affected_Artifacts:** Standard V2.0 Bloco E.2; arquitetura adendo; Data Contract §6; Geometry Brief; testes.
- **Affected_Tests:** TC-KIN-101..117
- **Dependencies:** EDR-005, EDR-036
- **Approval_Conditions:** Resolver as 4 inconsistências antes de qualquer congelamento.
- **Reopening_Criteria:** —
- **Triagem (2026-11-30, inc. 9):** aguarda a decisão de IDs pelo usuário; reabre no passo do usuário do inc. 9 (Task 15), com a recomendação pronta. Status inalterado.
- **Related_Decisions:** EDR-005, EDR-020, EDR-036
- **Source_Conversation_or_Document:** Prompt D1; auditoria V2.1

### EDR-024 — D2 — Schema de hardpoints V2.0

- **Date:** 2026-10-10
- **Status:** AWAITING_DECISION
- **Context:** Schema proposto na V2.0 (hardpoint-schema-V2.0.md).
- **Question:** Aprovar como contrato oficial?
- **Alternatives:** (a) aprovar V2.0; (b) V2.1 com campos de origem/transformação, depois aprovar; (c) adiar.
- **Decision:** PENDENTE. Condição declarada: não congelar antes da primeira importação real de aceitação.
- **Rationale:** Auditoria encontrou lacunas.
- **Evidence:** TC-HP-101c: X invertido isolado em eixo único é ACEITO (GAP-HP-001). TC-HP-103a/b: .meta.json não registra convenção/transformação de origem; 'UNKNOWN' é aceito silenciosamente (GAP-HP-002). TC-HP-102b: tolerância de 1 mm do contact patch é erro rígido (GAP-HP-003). Y e Z invertidos, e X invertido com dois eixos, são rejeitados (TC-HP-101a/b/d). Vocabulários de Component/Status são proposta do assistente.
- **Assumptions:** Formato real do export do OptimumKinematics desconhecido.
- **Consequences:** Proposta (NÃO aplicada): meta com source_coordinate_system, target_coordinate_system, transform_applied (eixos/sinais), unidades de origem/destino, ferramenta/versão, id/versão do arquivo e convention_status ∈ {TUPA, TRANSFORMED, KNOWN_NOT_CONVERTED, UNKNOWN}; UNKNOWN rejeitado; tolerância do solo configurável (erro/warning); bump para schema V2.1 com migração explícita.
- **Affected_Artifacts:** hardpoint-schema; hardpoints_V2_0.py; Data Contract §6.
- **Affected_Tests:** TC-HP-001..018, TC-HP-101..104
- **Dependencies:** EDR-001, EDR-008
- **Approval_Conditions:** Congelar só após importação real que cubra campos, unidades, coordenadas, transformações, completude, regras geométricas e proveniência; achados corrigidos e registrados.
- **Reopening_Criteria:** Qualquer falha na importação real.
- **Triagem (2026-11-30, inc. 9):** aguarda a primeira importação real do CAD; reabre com o export do OptimumKinematics ou do Fusion do T11. Status inalterado.
- **Related_Decisions:** EDR-001, EDR-008, EDR-020
- **Source_Conversation_or_Document:** Prompt D2; auditoria V2.1

### EDR-025 — D3 / Decisão A — Tratamento de placeholders na planilha

- **Date:** 2026-10-10 (decisão em 2026-10-19)
- **Status:** VERIFIED
- **Context:** Planilha mostra números dependentes de dados não reais.
- **Question:** Opção A (marcar, manter fórmulas) ou B (proteger só células terminais)?
- **Alternatives:** A: proveniência visível + fórmulas intactas. B: guardar terminais com IF(origem válida; cálculo; 'N/A'). B': B com sensibilidade quantificada por saída.
- **Decision:** **A** (usuário, 2026-10-19, 1ª rodada de feedback da V3.0): proveniência visível em cada entrada, fórmulas intactas; nenhuma fórmula terminal ganha IF de proteção. A forma da proveniência está no EDR-035. Histórico: a recomendação preliminar do prompt era B com proteção seletiva; a do assistente, B' (ver Evidence). B e B' ficam rejeitadas por ora: escondem números que a equipe usa para comparar e mudam fórmulas terminais.
- **Rationale:** Mapa auditável confirma 45/84 fórmulas dependentes de dado que não é do veículo.
- **Evidence:** Implementação da opção A na V3.0 (1ª rodada de feedback): TC-WB30-010 a 012 PASS, pelo Excel via COM e pelo LibreOffice; nenhuma fórmula terminal alterada (CA-07). Auditoria anterior: placeholder-dependency-map-V2.1.csv: 45 fórmulas com raiz T1 (placeholder, arbitrário, estimativa ou alvo demonstrativo); 23 só com T2 (dado de outro veículo/hipótese/caso de carga sem proveniência); 16 só com T3. Das 45: 22 intermediárias, 17 terminais e 6 verificações de identidade/espelhos (TC-004/005 e λ). REQ-004 (13_VALIDATION B21/B22; dashboard B23/B24) retorna PASS a partir dos placeholders de curso 60/65 mm (07_KINEMATICS B31/B32). Anti-dive/squat (06_SUSPENSION B40/B41) dependem totalmente de placeholders. Sensibilidade (Python com os valores da planilha): trocar a massa não-suspensa arbitrária (15/18 kg) por 0 ou 2× altera Fz em ≤ 2,3 N (0,2%) e a frequência natural em 5,4% a 6,4%. Proteger o Fz por mera ascendência esconderia um dado quase insensível; a frequência é sensível. Proveniência existe nos 35 comentários de célula (não é legível por máquina nem visível sem passar o mouse).
- **Assumptions:** Classificação T1/T2/T3 baseada em comentários e preenchimentos; as massas não-suspensas são ARBITRÁRIAS segundo o comentário de 05_VEHICLE B14/B15.
- **Consequences:** B exige alterar fórmulas terminais (lista a registrar por célula: aba, célula, fórmula anterior/nova, dependências, justificativa, teste). Verificações de identidade (TC-004/005) permanecem intactas.
- **Affected_Artifacts:** planilha 06, 09, 11, 13, 14; testes de planilha.
- **Affected_Tests:** TC-WB30-010 a TC-WB30-012 (origem visível; ver EDR-035)
- **Dependencies:** EDR-022, EDR-035
- **Approval_Conditions:** — (a regra de elegibilidade só seria necessária para B/B').
- **Reopening_Criteria:** Novos dados reais substituindo placeholders.
- **Related_Decisions:** EDR-022, EDR-035
- **Source_Conversation_or_Document:** Prompt D3/Decisão A; auditoria V2.1; decisão do usuário na 1ª rodada de feedback da V3.0 (2026-10-19), a partir de feedback da equipe (2026-10-14) e de consulta a um conselho de quatro lentes.

### EDR-026 — D4 — Convenção de sinal de AD/AS (positivo = anti; negativo = pro; zero = sem efeito líquido)

- **Date:** 2026-10-10 (aprovado em 2026-10-19)
- **Status:** APPROVED_WITH_CONDITIONS
- **Context:** Forma V1 usa |d| e assume tan φ ≥ 0.
- **Question:** Adotar convenção de saída?
- **Alternatives:** Manter forma V1.
- **Decision:** Até 2026-10-18: o usuário instruiu 'Adote' num prompt e chamou de 'proposta' no seguinte, e a decisão não era determinável. Em 2026-10-19 o usuário autorizou todas as propostas da revisão metodológica que seguem a literatura, entre elas a forma com sinal (P-05/P-07); a Milliken p. 620 trata o "anti" negativo como pro-dive/squat/lift. Convenção adotada (EDR-048). A aprovação da convenção não valida o método geométrico.
- **Rationale:** —
- **Evidence:** anti_dive_percent_signed/anti_squat_percent_signed respeitam a convenção: TC-KIN-110b-e, TC-KIN-118a-f (zero, sinais, antissimetria, linearidade). A forma V1 devolve sinal positivo para IC à frente e acima na frente (TC-KIN-110d).
- **Assumptions:** Linha de força definida por (ponto de reação → IC lateral); reação em contact patch ou centro da roda depende da configuração real (em aberto).
- **Consequences:** Se aprovada: documentar no Standard, Python, Data Contract e planilha (planilha apenas documentada; resultados dela seguem placeholder).
- **Affected_Artifacts:** Standard SUS-301/302/406; kinematics_model; Data Contract; planilha 06/07.
- **Affected_Tests:** TC-KIN-110, TC-KIN-118
- **Dependencies:** EDR-028, EDR-033
- **Approval_Conditions:** Método de cálculo permanece PROVISÓRIO/NÃO VALIDADO até derivação completa e comparação independente.
- **Reopening_Criteria:** Comparação externa discordante.
- **Related_Decisions:** EDR-010, EDR-028, EDR-033
- **Source_Conversation_or_Document:** Prompts D4

### EDR-027 — D4-MR / D6 / Decisão B — Limiar absoluto de MR e cross-check

- **Date:** 2026-10-10 (decisão em 2026-10-19)
- **Status:** VERIFIED
- **Context:** Limiar 0,2 emite SmallMotionRatioWarning em wheel_rate().
- **Question:** Opção A (desligar por padrão) ou B (manter 0,2 provisório)?
- **Alternatives:** A: default None + cross-check. B: manter 0,2 configurável + cross-check.
- **Decision:** **A** (usuário, 2026-10-19: "Seguirei sua recomendação", depois da recomendação A na 2ª rodada da revisão metodológica): `MR_WARN_THRESHOLD = None` por padrão; erro para MR ≤ 0 continua; a proteção contra MR invertido é o `mr_crosscheck` contra o MR geométrico (SUS-409/OptimumKinematics). Quem quiser um aviso define o valor explicitamente. Histórico: decidido antes não oficializar 0,2 como limite de engenharia.
- **Rationale:** O limiar não detecta a inversão relevante.
- **Evidence:** TC-SUS-V21-004: com MR=1,76 e inverso 0,568 nenhum aviso é emitido; K_w erra 9,6× (=1,76^4). Cross-check implementado e testado (mr_crosscheck; TC-SUS-V21-001..005): sem referência → NOT_EXECUTED; sem tolerância → TOLERANCE_NOT_SET (sem tolerância padrão); inversão → INVERSION_SUSPECTED só como suspeita; MR≈1 → não distingue.
- **Assumptions:** A tolerância de comparação depende de incerteza real dos hardpoints, diferenças de definição e ponto de operação: NÃO definida.
- **Consequences:** 2026-10-19: aviso desligado por padrão (`python/suspension_model.py`); TC-SUS-V2-002 passa a verificar que não há aviso por padrão e que o aviso funciona com limite explícito. Nenhuma fonte consultada (Milliken, Gillespie, Seward, Pacejka, help do OptimumKinematics, help do Adams) dá um limiar de MR.
- **Affected_Artifacts:** suspension_model_V2_1.py; Standard; Data Contract.
- **Affected_Tests:** TC-SUS-V2-002, TC-SUS-V21-001..005
- **Dependencies:** EDR-003
- **Approval_Conditions:** Separar erro de entrada, condição numérica crítica e alerta configurável (categorias do prompt D6).
- **Reopening_Criteria:** Primeiro MR geométrico real disponível.
- **Related_Decisions:** EDR-003, EDR-021
- **Source_Conversation_or_Document:** Prompts D6/D4-MR/Decisão B

### EDR-028 — D5 — IC lateral: funcionalidade exploratória

- **Date:** 2026-10-10
- **Status:** APPROVED_WITH_CONDITIONS
- **Context:** IC lateral por normais às velocidades dos ball joints (SUS-412).
- **Question:** Qual o estado oficial?
- **Alternatives:** Declarar definição oficial.
- **Decision:** Mantido EXPLORATÓRIO (diretiva do usuário): sem definição oficial validada; resultado identificado como convenção interna do modelo; validação PENDENTE.
- **Rationale:** Convenção 3D não equivalente entre ferramentas por nome.
- **Evidence:** TC-KIN-107 (== 2D em mecanismo plano), TC-KIN-110a (== fórmula fechada), TC-KIN-114 (spread entre métodos: %AD 36,3/38,0/−680,7 na geometria sintética).
- **Assumptions:** Projeção 3D→plano não é movimento rígido plano.
- **Consequences:** Documentado em kinematics-exploratory-and-promotion-V2.1.md.
- **Affected_Artifacts:** Standard SUS-406/412; kinematics_model; documento exploratório.
- **Affected_Tests:** TC-KIN-107, 110, 111, 114
- **Dependencies:** EDR-004, EDR-026
- **Approval_Conditions:** Promoção só pelos critérios de EDR-034 e comparação com OptimumKinematics/Lotus.
- **Reopening_Criteria:** —
- **Related_Decisions:** EDR-026, EDR-034
- **Source_Conversation_or_Document:** Prompts D5/8.3

### EDR-029 — D8 — Roll Center: funcionalidade exploratória e procedimento de validação

- **Date:** 2026-10-10
- **Status:** APPROVED_WITH_CONDITIONS
- **Context:** RC cinemático (SUS-412) e RC estático de referência (SUS-401).
- **Question:** Estado oficial?
- **Alternatives:** Declarar referência validada.
- **Decision:** Mantido EXPLORATÓRIO (diretiva do usuário). Procedimento de validação documentado; nenhuma comparação executada.
- **Rationale:** Sem hardpoints reais nem referência.
- **Evidence:** Sensibilidade na geometria SINTÉTICA com σ=0,5 mm arbitrário (RC σ≈1,9 mm, 13%): ilustra o mecanismo, NÃO se aplica ao Tupã; migração +59/−29 mm em ±30 mm também é sintética.
- **Assumptions:** —
- **Consequences:** Não usar para decisões de setup.
- **Affected_Artifacts:** Standard SUS-401/402/412; documento exploratório.
- **Affected_Tests:** TC-KIN-107b, 113
- **Dependencies:** EDR-009, EDR-024
- **Approval_Conditions:** Executar o procedimento (7 passos) com dados reais.
- **Reopening_Criteria:** —
- **Related_Decisions:** EDR-009, EDR-028
- **Source_Conversation_or_Document:** Prompts D8/8.4

### EDR-030 — D7 — Camber/toe estáticos: referência x calculado; sem distância mínima universal

- **Date:** 2026-10-10
- **Status:** APPROVED_WITH_CONDITIONS
- **Context:** Camber estático derivado de SPINDLE_PT−WHEEL_CENTER; V2.0 recomendou ≥0,15 m sem justificativa.
- **Question:** Como tratar camber/toe estáticos?
- **Alternatives:** Aceitar a recomendação de 0,15 m.
- **Decision:** Diretivas do usuário: separar valor de referência de valor calculado, registrar proveniência, impedir substituição silenciosa, e NÃO adotar 0,15 m universal. A recomendação de 0,15 m da V2.0 era injustificada: CORRIGIDA na documentação V2.1. Criação de IDs depende da Decisão C.
- **Rationale:** O critério depende da incerteza das coordenadas e da tolerância angular.
- **Evidence:** TC-HP-104a/b: σ_ângulo ≈ √2·σ_coord/d verificado por Monte Carlo (3%), para erro em Z (camber) e em X (toe), no caso idealizado de uma componente por vez; TC-HP-104c: d_min = √2·σ/σ_γ,alvo reproduz o alvo; TC-HP-104d: CSV com 6 casas gera erro de 1,2e-4° na base de 0,08 m. O σ=0,5 mm do Monte Carlo da V2.0 foi arbitrário.
- **Assumptions:** Relação de 1ª ordem; sem correlação entre erros; não considera outros erros de CAD.
- **Consequences:** d_min é função da tolerância de ângulo escolhida pela equipe (não definida).
- **Affected_Artifacts:** hardpoint-schema-V2.1; Standard V2.1 (SUS-407); Data Contract; Geometry Brief.
- **Affected_Tests:** TC-HP-104a-d
- **Dependencies:** EDR-036
- **Approval_Conditions:** Dados reais de incerteza do CAD; tolerância angular definida pela equipe.
- **Reopening_Criteria:** —
- **Related_Decisions:** EDR-036
- **Source_Conversation_or_Document:** Prompts D7

### EDR-031 — REQ-001/REQ-002 e proveniência do REQ-003 em 13_VALIDATION

- **Date:** 2026-10-10
- **Status:** VERIFIED
- **Context:** 13_VALIDATION só checava REQ-003 e REQ-004.
- **Question:** Implementar REQ-001/002?
- **Alternatives:** —
- **Decision:** Autorizado condicionalmente pelo prompt (se definidos e sem decisão nova). Auditoria confirmou definições em 02_REQUIREMENTS (>=1525 mm, V.1.2; menor/maior >=0,75, V.1.3.2). Implementado em 13_VALIDATION linhas 28-33; comentário de proveniência em REQ-003 (B19). REQ-004 NÃO alterado (depende da Decisão A).
- **Rationale:** Requisitos suficientemente definidos.
- **Evidence:** test_workbook_V2_1: 11/11 (limites exatos 1525 mm e 0,75; ordem das bitolas; ausência → 'N/A'; 0 erros de recálculo; 84 fórmulas anteriores idênticas).
- **Assumptions:** Dados de entrada vêm de E05 Key Parameters (especificação), NOT_VALIDATED.
- **Consequences:** Dashboard não foi estendido (pendente).
- **Affected_Artifacts:** planilha V2.1 13_VALIDATION, 15_CHANGELOG.
- **Affected_Tests:** TC-WB-001..005
- **Dependencies:** EDR-025
- **Approval_Conditions:** —
- **Reopening_Criteria:** Mudança do texto do Rulebook.
- **Related_Decisions:** EDR-025
- **Source_Conversation_or_Document:** Prompt §10

### EDR-032 — Geometry Brief — estrutura de interface especificação→CAD

- **Date:** 2026-10-10
- **Status:** REOPENED (2026-10-20; antes IMPLEMENTED)
- **Context:** A planilha vem antes como especificação; hoje contribui pouco.
- **Question:** Criar a estrutura do brief?
- **Alternatives:** Aba nova na planilha; artefato separado.
- **Decision:** Estrutura criada como artefato separado (geometry-brief-V2.1.md), com campos pendentes explícitos. Aba nova NÃO criada (alteraria a arquitetura de 16 abas).
- **Rationale:** Não duplicar hardpoints; não inventar targets.
- **Evidence:** geometry-brief-V2.1.md. **Nota de integridade (2026-10-20):** o arquivo não existe no repositório nem no registro da migração (`importado-claude-ai/`); a implementação declarada não tem artefato verificável (ver §1, referência cruzada).
- **Assumptions:** Cargas verticais por canto não dependem do pneu (arquitetura §1.1): CORRIGE afirmação anterior do assistente.
- **Consequences:** Nenhum target/limite numérico foi criado.
- **Affected_Artifacts:** geometry-brief-V2.1.md; (futuro) planilha.
- **Affected_Tests:** Verificação estrutural manual
- **Dependencies:** EDR-023, EDR-025, EDR-036
- **Approval_Conditions:** Integração na planilha depende de decisão sobre aba nova.
- **Reopening_Criteria:** Targets definidos pela equipe. **Reaberto em 2026-10-20 (aprovado pelo usuário):** nova evidência contradiz a premissa de implementação — o `geometry-brief-V2.1.md` não existe (nota em Evidence), e um registro IMPLEMENTED sem artefato verificável não se sustenta. Próximo passo, decisão do usuário: escrever o brief (com os targets, quando existirem) ou substituir esta decisão.
- **Related_Decisions:** EDR-015
- **Source_Conversation_or_Document:** Prompt §11

### EDR-033 — Escopo de AD/AS e anti-lift (frenagem regenerativa)

- **Date:** 2026-10-10
- **Status:** AWAITING_DECISION
- **Context:** SUS-301 cobre frenagem dianteira; SUS-302, tração traseira.
- **Question:** As fichas cobrem a configuração real?
- **Alternatives:** Ampliar fichas; manter escopo.
- **Decision:** PENDENTE: análise de escopo apresentada primeiro (prompt 8.2). Nenhuma ficha ampliada.
- **Rationale:** Não presumir distribuição de frenagem ou torque regenerativo.
- **Evidence:** Fichas SUS-301/302: só frenagem na frente e tração atrás. Documentos do projeto só definem TF_r = 1 (RWD, hipótese da V1) e REQ-006 (até 90% do curso do pedal regenerativo, EV); não definem posição do motor, split de freio hidráulico/regenerativo nem eixo regenerativo. INFERÊNCIA (sem fonte primária): frenagem no eixo traseiro (inclusive regenerativa) também submete a geometria traseira (anti-lift), não coberta.
- **Assumptions:** —
- **Consequences:** Casos de carga a avaliar: frenagem hidráulica F/R, frenagem regenerativa no eixo motriz, tração, e tração dianteira se houver AWD.
- **Affected_Artifacts:** Standard SUS-301/302/013/014 (futuro).
- **Affected_Tests:** —
- **Dependencies:** EDR-026
- **Approval_Conditions:** Dados reais de powertrain e freio da equipe.
- **Reopening_Criteria:** —
- **Triagem (2026-11-30, inc. 9):** aguarda os dados de trem de força e de freio do T11; reabre quando o split hidráulico/regenerativo estiver definido. Status inalterado.
- **Related_Decisions:** EDR-010, EDR-026
- **Source_Conversation_or_Document:** Prompt 8.2

### EDR-034 — Critérios de promoção DRAFT/CHECKED/FROZEN/STALE

- **Date:** 2026-10-10 (decidido em 2026-10-23)
- **Status:** APPROVED (2026-10-23; antes AWAITING_DECISION)
- **Context:** Critérios implícitos na arquitetura.
- **Question:** Formalizar critérios?
- **Alternatives:** (a) adotar os níveis de congelamento F0 a F4 do Guia (§3.2), com a promoção proporcional ao uso (§3.12) e os critérios de descongelar (§3.13); (b) escrever critérios próprios para DRAFT/CHECKED/FROZEN/STALE; (c) não formalizar.
- **Decision:** (a). O usuário autorizou em 2026-10-23 ("Aprovo o plano e as autorizações 1 a 5 como recomendadas", autorização 2 do plano do incremento 5). Níveis: F0 aberto, exploração (somente investigação); F1 conceito definido (discussão arquitetural); F2 especificado (pode ser implementado); F3 implementado e verificado internamente (pode alimentar análises internas); F4 congelado para o uso definido (pode ser usado como baseline do ciclo). Promoção proporcional ao uso (Guia §3.12) e critérios de descongelar do Guia §3.13. Vale para fichas de meta e para parâmetros, **ao lado** do Lifecycle (EDR-007) e nunca no lugar dele. Na planilha V4.2 é a coluna Congelamento (J) da 03_TARGETS, com a lista de F0 a F4 na 23_LISTAS (EDR-061). A proposta antiga citada em `kinematics-exploratory-and-promotion-V2.1.md` §F nunca foi escrita (correção de 2026-10-20 abaixo): os critérios passam a ser os do Guia.
- **Rationale:** O Guia já define os níveis, o uso de cada um e a regra de promoção; adotá-los evita criar estados novos e mantém o vocabulário que a equipe conhece. Os significados e usos acima são os da especificação (§4.4) e da 23_LISTAS, a partir do Guia; o texto do Guia não foi reconferido nesta edição.
- **Evidence:** Documento citado. **Correção (2026-10-20, aprovada pelo usuário):** a proposta citada (`kinematics-exploratory-and-promotion-V2.1.md` §F) nunca foi escrita: o arquivo não existe no repositório nem no registro da migração. Não há, portanto, proposta de critérios registrada. Candidata para a decisão: os níveis de congelamento F0-F4 do Guia, com promoção proporcional ao uso ([GUIA] §3.2 e §3.12), conforme `docs/superpowers/specs/2026-10-20-v4-0-metas-equilibrio-design.md` §4.4. O status continua AWAITING_DECISION.
- **Assumptions:** —
- **Consequences:** Define quando IC, RC e AD/AS podem ser promovidos.
- **Affected_Artifacts:** documento exploratório; Standard; planilha V4.2 (03_TARGETS coluna J, 23_LISTAS); `python/metas.py`; `docs/metas/README.md`.
- **Affected_Tests:** TC-WB42-001, TC-WB42-003, TC-WB42-006 (vocabulário de Congelamento).
- **Dependencies:** EDR-007
- **Approval_Conditions:** —
- **Reopening_Criteria:** A equipe adota outro esquema de congelamento; o Guia muda os níveis.
- **Related_Decisions:** EDR-007, EDR-028, EDR-029, EDR-061
- **Source_Conversation_or_Document:** Prompt 8.5; conversa de 2026-10-23 (plano do incremento 5, autorização 2)

### EDR-035 — Semântica de N/A e TBD (e proveniência de dados)

- **Date:** 2026-10-10 (parte de proveniência decidida em 2026-10-19)
- **Status:** APPROVED_WITH_CONDITIONS
- **Context:** N/A e TBD não são estados oficiais (arquitetura §3). Na 1ª rodada de feedback da V3.0, feedback da equipe (2026-10-14): quem preenche a planilha não consegue distinguir o que é dado firme do que é estimado, nem de onde veio cada valor, e quer isso na própria planilha, sem documento separado.
- **Question:** Como formalizar sem criar dimensão nova?
- **Alternatives:** Nova dimensão 'estado do dado'; usar metadados existentes.
- **Decision:** **Proveniência (aprovada pelo usuário em 2026-10-19):** pelo metadado Provenance da arquitetura §3, sem estado novo, visível em cada linha de entrada da planilha: coluna E "Origem" (lista suspensa) e coluna F "Fonte" (texto); na 10_TIRE, colunas I (Origem) e J (Fonte), sem os avisos (cinco valores por linha). Rótulos (usuário, 2026-10-19: "Hipótese" e "Estimativa" se fundem; "Dado do T09" no lugar de "Outro carro"), com símbolo para leitura em P&B e por daltônicos: `● Dado do TX` (medido ou documento do TX/E05; tier T3 da auditoria V2.1), `◐ Dado do T09` (T09/E03; T2), `◐ Provisório (.tir TTC)` (T2), `○ Estimativa` (inclui hipótese de modelo e caso de carga sem fonte; T1 = a pior das categorias fundidas), `○ Arbitrário / demonstrativo` (arbitrário, placeholder, alvo demonstrativo; T1), `? A confirmar` (sem origem registrada; nunca preenchido por inferência). A cor da origem fica só na coluna E (formatação condicional), separada do código de papel da célula (fonte azul = entrada etc.); o fundo amarelo "hipótese-chave" sai da planilha (usuário, 2026-10-19). Aviso sem macro: o gerador grava em colunas ocultas G/H o valor e a origem com que gerou cada linha; a formatação condicional marca "valor mudou e a origem não" e "Dado do TX sem fonte". Resultado com selo estático de pior origem não é usado (fica velho em silêncio); pior origem viva nos resultados principais fica para uma fase 2, com aprovação. **Fase 2 (aprovada pelo usuário em 2026-10-19, 2ª rodada da revisão metodológica):** coluna E do 14_DASHBOARD nos 19 resultados principais = pior origem das entradas, por fórmula: `=INDEX(Origens,MAX(IFERROR(MATCH(<célula de origem>,Origens,0),6),…))`. Ordem (pior primeiro): `? A confirmar`, Arbitrário, Estimativa, Provisório (.tir TTC), Dado do T09, Dado do TX, que é a lista `Origens` invertida (o gerador confere); origem vazia ou fora da lista conta como `? A confirmar`. As células de origem de cada resultado saem do grafo de fórmulas na geração (`python/raizes.py`; mapa em `data/placeholder-dependency-map-V3.0.csv`): o rótulo é lido ao vivo, a lista de células é a da geração. **N/A e TBD (aprovados pelo usuário em 2026-10-19, 2ª rodada da revisão metodológica):** N/A = não se aplica, ou não dá para calcular na configuração atual (dado ausente, fora da faixa do dataset, instabilidade); a célula nunca mostra número inventado. TBD = dado, meta, requisito ou decisão pendente (equivale a Lifecycle OPEN para parâmetros). Não são estados novos: são textos de célula que apontam para estados que a arquitetura já tem. Diferença para `? A confirmar` (origem): TBD marca célula sem valor; `? A confirmar` marca valor presente sem origem registrada. Na planilha, item 7 do guia "Como preencher" (00_README A53).
- **Rationale:** O comentário de célula só aparece ao passar o mouse e não sai na impressão (EDR-025). Uma coluna de origem ao lado do valor resolve o pedido "abrir a planilha e já estar lá" e é editável sem Python. O vocabulário curto é para quem preenche; o mapeamento para as categorias da auditoria V2.1 mantém a rastreabilidade. Conselho de quatro lentes (2026-10-19; veredito na conversa): o modo de falha dominante é o rótulo que fica velho quando o valor muda, daí o aviso.
- **Evidence:** Parte de proveniência implementada e verificada: TC-WB30-010 (toda entrada com Origem e Fonte; origens iguais às categorias da auditoria V2.1), 011 (lista `Origens`, sem fundo amarelo, legenda), 012 (cores e avisos; semântica avaliada pelo motor de recálculo); TC-WB30-014 (fase 2: cobertura das raízes, valor de base = pior origem do grafo, troca e apagamento de origem mudam o resultado ao vivo); conferência no Excel por COM (lista `=Origens` e cores exibidas). Auditoria dos usos de N/A e TBD na V3.0 (2026-10-19): coerentes com as definições 02_REQUIREMENTS G5:G10 (dono externo), 03_TARGETS C5:E9 (metas abertas), 07_KINEMATICS B36:B61 (sem hardpoints reais) e B68 (Geometry REV), e as fórmulas que devolvem "N/A…" (09_LOADS B19:B21, 10_TIRE, 13_VALIDATION). Divergente: 01_SETUP B10 "N/A (Fase 2)" (Kinematics REV ainda não definida = TBD, como a Geometry REV em 07 B68); trocado para "TBD (Fase 2)" (aprovado pelo usuário em 2026-10-19). Histórico: N/A e TBD já existiam na V1.0 (8 N/A, 10 TBD, ex.: 03_TARGETS); na V2.0 há 34 N/A, dos quais 26 foram adicionados pelo assistente no bloco de resultados do solver. CORRIGE afirmação anterior de que seriam prática estabelecida em 34 células.
- **Assumptions:** —
- **Consequences:** Usados em campos do Geometry Brief e de 07_KINEMATICS.
- **Affected_Artifacts:** Standard; Data Contract; planilha.
- **Affected_Tests:** TC-WB-004a/b; TC-WB30-010 a TC-WB30-012, TC-WB30-014
- **Dependencies:** EDR-007, EDR-025
- **Approval_Conditions:** Demonstrar insuficiência da arquitetura antes de criar qualquer estado novo. Proveniência aprovada; N/A e TBD aprovados em 2026-10-19 (só significado; nenhum estado novo).
- **Reopening_Criteria:** —
- **Related_Decisions:** EDR-007, EDR-025, EDR-051
- **Source_Conversation_or_Document:** Prompt D3/6.1; feedback da equipe (2026-10-14) e decisão do usuário (2026-10-19), 1ª rodada de feedback da V3.0

### EDR-036 — Decisão C — IDs para camber e toe estáticos (referência e calculado)

- **Date:** 2026-10-10
- **Status:** APPROVED_WITH_CONDITIONS (2026-12-01; usuário, 2026-12-01: "Approve as recommended" (passo do usuário, `docs/inc9/passo-usuario.md`)): opção A.
- **Context:** Camber/toe estáticos não têm ID; SUS-407/408 são curvas de MODEL.
- **Question:** Opção A (autorizar IDs distintos) ou B (documentar e adiar)?
- **Alternatives:** A: criar IDs agora. B: documentar a proposta e adiar para a revisão formal.
- **Decision:** PENDENTE. Recomendação preliminar do prompt: A, condicionada à resolução das inconsistências de D1.
- **Decisão do usuário (2026-12-01):** opção A (4 IDs para camber e toe estáticos), criados junto com os do EDR-023, no incremento de cinemática do CAD do T11.
- **Rationale:** Segue o padrão SUS-401/402 (um ID por fonte).
- **Evidence:** Faixas: SUS-4XX = Kinematics (REFERENCE + MODEL/CHECK); SUS-8XX = Setup (SUS-801 Setup definition). Nenhum ID existente cobre camber/toe estáticos. PROPOSTA (não criada): ver tabela abaixo.
- **Assumptions:** A faixa 4XX acomoda as grandezas como REFERENCE/INPUT (medidas/especificadas) e MODEL (calculadas dos hardpoints).
- **Consequences:** Se A: 4 IDs novos; atualizar Standard, Data Contract, Brief, rastreabilidade.
- **Affected_Artifacts:** Standard; Data Contract; Geometry Brief.
- **Affected_Tests:** —
- **Dependencies:** EDR-023, EDR-030
- **Approval_Conditions:** D1 resolvido; autorização explícita.
- **Reopening_Criteria:** —
- **Triagem (2026-11-30, inc. 9):** aguarda o EDR-023 resolvido; reabre no passo do usuário do inc. 9 (Task 15). Status inalterado.
- **Related_Decisions:** EDR-023, EDR-030
- **Source_Conversation_or_Document:** Prompts D7/Decisão C

### EDR-037 — Escopo da implementação do pneu em 10_TIRE (V2.2)

- **Date:** 2026-10-12
- **Status:** IMPLEMENTED
- **Context:** Pedido do usuário: implementar na planilha tudo referente a tire, após receber um .tir TTC. Proposta de escopo apresentada (infraestrutura de entrada, fórmulas e guardas, verificação com dataset) e aceita ('execute as três propostas').
- **Question:** O que implementar sem dado real de pneu?
- **Alternatives:** Só estrutura vazia (N/A); lookup nível 1; avaliação paramétrica nível 2.
- **Decision:** 10_TIRE avalia Fx, Fy (puros e combinados) e μ_eff por canto (FL/FR/RL/RR + coluna VERIF) a partir dos coeficientes do .tir (nível 2, sem fit próprio; Mx/My/Mz, pressão e relaxamento fora). Fora da faixa do dataset ou com Fz≤0, saída N/A (sem extrapolar). Dataset inválido (IP≠IP_NOM, PP*≠0, faixas incoerentes) bloqueia tudo. A proposta inicial de nível 1 (lookup) foi substituída por nível 2 porque o dado recebido é paramétrico.
- **Rationale:** Guia: o workbook não apresenta μ próprio como medido; DR-011: sem fit próprio.
- **Evidence:** test_tire_model_V2_2.py 34/34 (limites analíticos, sinais, simetria, guardas, segunda transcrição independente em 800 pontos, sensibilidade a L*); teste de mutação 17/17 detectados (13 iniciais: 7 detectados; testes ampliados após o resultado); test_workbook_V2_2.py 15/15 (Excel recalculado == Python a ~4e-15 relativo em 25 pontos mais cenário com todos os coeficientes perturbados; faixas; dataset inválido; 88 fórmulas da V2.1 preservadas). Excel e Python reproduzem a MESMA transcrição das equações: isso não valida a física nem a origem das equações (H1).
- **Assumptions:** H1 equações PAC2002/MF 5.2 reproduzidas de memória do formato publicado, sem fonte primária (livro) consultada; na V2.3 foram verificadas contra duas implementações de terceiros (EDR-042); H2 pressão omitida; H3 convenção inferida; H4 espelhamento.
- **Consequences:** Validation = NOT_VALIDATED. Fichas SUS-501..503 do Standard ainda descrevem 'lookup ou paramétrico' e não registram a convenção nem o espelhamento (a atualizar).
- **Affected_Artifacts:** FSAE_EV_Suspension_Fase1_V2_2.xlsx (10_TIRE, 13_VALIDATION l.35-44, 14_DASHBOARD l.32-38, 04 DR-013, 01_SETUP, README, 15_CHANGELOG); tire_model_V2_2.py; data-contract-V2.2.
- **Affected_Tests:** TC-TIRE-001..009, TC-WB22-001..007
- **Dependencies:** EDR-015, EDR-038, EDR-039
- **Approval_Conditions:** Comparação com OptimumTire/TTC reais e implementação independente antes de qualquer promoção além de CHECKED interno.
- **Reopening_Criteria:** Dataset real; divergência contra OptimumTire; mudança de formato.
- **Related_Decisions:** EDR-015, EDR-038, EDR-039, EDR-040, EDR-041
- **Source_Conversation_or_Document:** Conversa Sistema_DDS (2026-10-12); DR-013

### EDR-038 — Dataset .tir TTC como dado PROVISÓRIO de desenvolvimento

- **Date:** 2026-10-12
- **Status:** APPROVED
- **Context:** Usuário forneceu um .tir (PAC2002, Hoosier R25B 13x7, TTC/Stackpole) 'apenas para possibilitar o andamento do desenvolvimento'; 'pode incluir na planilha, mas não necessariamente correspondem aos pneus que de fato serão utilizados'.
- **Question:** Como tratar o dataset?
- **Alternatives:** Não incluir; incluir sem rótulo.
- **Decision:** Incluído, rotulado PROVISÓRIO (T-REV-A) em 10_TIRE, 01_SETUP, dashboard e README. Metadados e hash do arquivo limpo em Hoosier_R25B_13x7_TTC_provisional.meta.json.
- **Rationale:** Declarado pelo usuário; EDR-022. **Nota de 2026-10-19 (usuário):** não existem dados do TTC para o R60A, o pneu da equipe; o R25B (TTC Round 6, 12 psi, o mesmo arquivo) é o substituto mais próximo e continua PROVISÓRIO até haver outra fonte (ensaio da equipe ou do fabricante).
- **Evidence:** O arquivo chegou colado de chat (prefixos '[data] autor:' removidos; valores não alterados; o hash registrado é do arquivo limpo, não do original recebido). Proveniência declarada no cabeçalho do .tir (Stackpole, cliente TTC, 2020-10-13); não verificada.
- **Assumptions:** Os valores colados estão íntegros (nenhum campo omitido além dos grupos não importados).
- **Consequences:** Trocar o dataset exige nova Tire REV e reexecução de 13_VALIDATION (resultados antigos STALE).
- **Affected_Artifacts:** 10_TIRE; 01_SETUP B11; meta.json.
- **Affected_Tests:** TC-WB22-006
- **Dependencies:** EDR-022
- **Approval_Conditions:** —
- **Reopening_Criteria:** Dataset real do pneu escolhido.
- **Related_Decisions:** EDR-037, EDR-022
- **Source_Conversation_or_Document:** Mensagem do usuário (2026-10-12)

### EDR-039 — Sistema de eixos do arquivo de pneu (ISO_TYDEX; até a V2.4, SAE→ISO), convenção de sinais e espelhamento esquerdo

- **Date:** 2026-10-12 (aberto); 2026-10-14 (decisão); 2026-10-19 (reaberto e revisto)
- **Status:** VERIFIED (revisão de 2026-10-19; a decisão de 2026-10-14 fica como histórico)
- **Context:** O .tir não declara o sistema de eixos. Em 2026-10-12 o usuário respondeu 'não tenho certeza'. Em 2026-10-14 informou que o TTC usa a convenção SAE e que o projeto usa ISO, e, perguntado se a implementação deveria ser alterada (declarar o sistema, transformar para ISO, corrigir textos), respondeu: 'Pode mudar porque sei que de fato existe essa convenção e os dados foram baixados diretamente do TTC'.
- **Question:** Qual o sistema de eixos do arquivo e como convertê-lo para a convenção do projeto (ISO 8855)?
- **Alternatives:** (a) só documentar; (b) transformação explícita com metadado obrigatório; (c) exigir confirmação documental antes de qualquer uso.
- **Decision:** **Revisão de 2026-10-19 (usuário: "Reabra o EDR-039 e troque o sistema de eixos do .tir para ISO_TYDEX, com o efeito medido em cada resultado antes de aplicar"):** o arquivo é PAC2002 do Adams (`TIRE_VERSION: PAC2002 2018`, `COMPATIBILITY: Adams Tire 2018`, Stackpole para o TTC) e o help do Adams 2024.1 ("Using the PAC2002 Tire Model", p. 7) diz que os parâmetros do arquivo "must always be valid for the TYDEX W-axis system (ISO oriented)". Sistema de eixos declarado = **ISO_TYDEX** (identidade), em `data/…provisional.meta.json`, na 10_TIRE B11 da V3.0 e nas referências do Python (13_VALIDATION B37:B39). O modo SAE_CALSPAN continua no módulo para dado bruto em SAE. A V2.4 fica como registro histórico, em SAE_CALSPAN. **Decisão de 2026-10-14 (histórico):** (b). Sistema de eixos do arquivo = SAE_CALSPAN (declarado pelo usuário), campo obrigatório; ausente/UNKNOWN rejeita o dataset. Transformação para roda direita ISO: α_arquivo = −α_ISO; Fy_ISO = −Fy_arquivo; γ_arquivo = −γ_projeto; Fx e κ iguais. Espelhamento das rodas esquerdas aplicado antes (H4). Modo ISO_TYDEX = identidade. A afirmação 'compatível com ISO' das versões V2.2/V2.3 foi retirada.
- **Rationale:** A declaração vem de quem baixou os dados; torna a convenção explícita e testável, em vez de implícita.
- **Evidence:** Revisão de 2026-10-19: (a) help do Adams, p. 7 (eixos C e W do TYDEX, orientação ISO; parâmetros do arquivo sempre no W); (b) avaliação do arquivo no referencial dele: Fy < 0 para α > 0 e Fy(γ = 2°, α = 0) = −160 N contra +27 N com γ = 0; Pacejka App. 1 (p. 612) e OptimumT fig. 8.2: só no ISO o camber positivo desloca Fy para baixo, o que dispensa o s_γ inferido; (c) efeito medido na V3.0 recalculada pelo Excel antes de aplicar (entradas demonstrativas): |Fx| muda ±10 a 11 % nos cinco pontos, |Fy| de −5,3 % a +7,1 % e μ efetivo de −5,9 % a +5,1 % (tabela no registro de versões V3.0); nada fora da 10_TIRE e do μ do 14_DASHBOARD muda; (d) suíte inteira PASS com o eixo novo (test_workbook TC-WB24-004c/d invertidos: base ISO, alternativa SAE). Histórico (decisão de 2026-10-14): (1) Declaração do usuário (base da decisão). (2) Fonte secundária: tese UNCC 2015 sobre dados TTC — α>0 corresponde a curva à esquerda, α>0 gera Fy<0 e Mz<0, Fz negativo no dado bruto; o .tir tem Fz positivo, logo foi processado (não se sabe se outros sinais também foram convertidos). (3) Resultado de código: entre SAE e ISO α e Fy trocam de sinal juntos, então a parte ímpar de Fy(α) é a mesma; mudam os termos assimétricos. Efeito medido (564 N, roda direita): Fy a α=4° vai de −1436 N (V2.2) para −1390 N (−3%); empuxo de camber a +3° de −141 N para −183 N (+30%); Fy em zero slip de +28 N para −28 N (inverte); Fx a α=4° de 49,5 N para 57,4 N. (4) tire_model_V2_4: 43/43 testes (invariantes físicos nos 4 cantos, empuxo de camber para o lado da inclinação, offset, parte ímpar invariante, loader); mutação 23/23; planilha V2.4 19/19.
- **Assumptions:** (i) O arquivo conserva a convenção SAE do dado bruto (declaração do usuário; não confirmada em documento do TTC). (ii) **Sinal de camber:** γ_arquivo = −γ_projeto é INFERÊNCIA (o empuxo de camber aponta para o lado da inclinação; os termos de camber do arquivo dão Fy_arquivo<0 para γ_arquivo>0). A definição de inclinação (IA) do TTC não foi verificada e, se contradisser a inferência, o efeito do camber inverte de sinal. (iii) Espelhamento (H4) é decisão de projeto provisória.
- **Consequences:** Valores de Fy, Fx e μ de 10_TIRE e do dashboard mudaram na V2.4. O resultado em Fy de rodas com camber ou deriva próximas de zero é o mais sensível.
- **Affected_Artifacts:** tire_model_V2_4.py; planilha V2.4 (10_TIRE m_axis, s_α, s_Fy, s_γ; 13_VALIDATION referência Python; 14_DASHBOARD; DR-013); data-contract-V2_4; Hoosier_R25B_13x7_TTC_provisional.meta.json.
- **Affected_Tests:** TC-TIRE-010a..i, TC-WB24-004c..f
- **Dependencies:** EDR-001, EDR-002, EDR-038, EDR-040
- **Approval_Conditions:** Revisão de 2026-10-19: a condição sobre o sistema de eixos foi atendida pela documentação do formato (Adams), não pela do TTC. Continua: comparar a grade tire_comparison_grid_V2_3.csv com o OptimumTire 2/Adams antes de FROZEN, e declarar o eixo de cada arquivo novo (o do R60A) pela documentação do programa que o gerou.
- **Reopening_Criteria:** Documento do TTC ou comparação contradizendo a transformação, em especial o sinal do camber.
- **Related_Decisions:** EDR-001, EDR-002, EDR-037, EDR-040, EDR-042
- **Source_Conversation_or_Document:** Conversa Sistema_DDS (2026-10-12 e 2026-10-14)

### EDR-040 — Formato do dataset de pneu (PAC2002 x MF 5.2 x 6.1.2 x 6.2) e origem (OptimumTire 2)

- **Date:** 2026-10-12
- **Status:** AWAITING_DECISION
- **Context:** Usuário: a forma de uso do pneu não está definida; OptimumTire 2 exporta .tir em PAC2002, MF 5.2, MF 6.1.2 e MF 6.2; a extensão .tir não garante compatibilidade matemática nem de sinais.
- **Question:** Qual formato será a referência do projeto?
- **Alternatives:** (a) PAC2002/MF 5.2 (suportado hoje); (b) MF 6.1.2/6.2 (exige novas equações e parâmetros — não implementadas); (c) lookup (nível 1) de curvas exportadas.
- **Decision:** PENDENTE. O loader aceita apenas PAC2002/MF 5.2-like e rejeita os demais (TC-TIRE-008f), inclusive FITTYP/MF_62.
- **Rationale:** Não implementar MF 6.x sem equações verificadas e sem escolha do usuário.
- **Evidence:** Informação do usuário sobre o OptimumTire 2; MF-Tyre 6.2 (TNO) citado pelo usuário como referência de convenções, não consultada diretamente.
- **Assumptions:** —
- **Consequences:** Trocar de formato implica nova avaliação de equações, novo schema e testes.
- **Affected_Artifacts:** tire_model_V2_2.py (load_dataset); 10_TIRE; Data Contract §7.
- **Affected_Tests:** TC-TIRE-008f
- **Dependencies:** EDR-015
- **Approval_Conditions:** Escolha do formato e dataset real.
- **Reopening_Criteria:** —
- **Triagem (2026-11-30, inc. 9):** aguarda o dataset real e a escolha do formato; reabre quando o pneu do T11 for escolhido. Status inalterado.
- **Related_Decisions:** EDR-015, EDR-037, EDR-039
- **Source_Conversation_or_Document:** Mensagem do usuário (2026-10-12)

### EDR-041 — Entradas α/γ/κ demonstrativas e N/A como estado de saída sem dado

- **Date:** 2026-10-12
- **Status:** APPROVED_WITH_CONDITIONS
- **Context:** Não há modelo de slip nem de camber estático aprovado; EDR-035 (N/A/TBD) e EDR-036 (IDs de camber) estão sem decisão. Pergunta ao usuário sobre depender dessas decisões: 'por enquanto sim'.
- **Question:** Como alimentar α, γ, κ e como representar a ausência de dado?
- **Alternatives:** Deixar vazio (tudo N/A); valores demonstrativos.
- **Decision:** Valores demonstrativos arbitrários (célula azul, fundo amarelo, comentário), com sinal coerente com 08_VEHICLE_STATE; saídas 'N/A' quando faltar entrada ou sair da faixa. Camber de entrada manual (sem ID, aguardando EDR-036). **Nota (2026-10-20):** o fundo amarelo saiu da planilha na V3.0; a marcação de valor demonstrativo passou a ser a coluna Origem (`○ Arbitrário / demonstrativo`), pelo EDR-035.
- **Rationale:** EDR-022 (valores de teste identificados como tais); permite exercitar a planilha.
- **Evidence:** TC-WB22-005c (entrada ausente → N/A sem erro).
- **Assumptions:** O Fz de 09_LOADS usado nas colunas FL..RR é ele próprio placeholder (EDR-025); FR do caso demonstrativo está a ~5% de FZMAX.
- **Consequences:** Os μ_eff do dashboard são demonstrativos e dependem de placeholders.
- **Affected_Artifacts:** 10_TIRE; 14_DASHBOARD.
- **Affected_Tests:** TC-WB22-005
- **Dependencies:** EDR-025, EDR-035, EDR-036
- **Approval_Conditions:** Substituir por casos de carga reais e por modelo de slip quando existirem; revisar quando EDR-035/036 forem decididos.
- **Reopening_Criteria:** Decisão de EDR-025/035/036.
- **Related_Decisions:** EDR-022, EDR-025, EDR-035, EDR-036
- **Source_Conversation_or_Document:** Conversa Sistema_DDS (2026-10-12)

### EDR-042 — Verificação das equações do pneu contra fontes de terceiros; caminho até a fonte primária

- **Date:** 2026-10-13
- **Status:** VERIFIED
- **Context:** O usuário pediu encontrar fonte primária e validar as equações usadas (H1 do EDR-037: equações reproduzidas de memória).
- **Question:** As equações implementadas coincidem com fontes publicadas?
- **Alternatives:** Aguardar o livro; usar implementações de terceiros como oráculo; comparar com o OptimumTire 2.
- **Decision:** Executada a verificação possível no ambiente: transcrição de (A) `RPacejka::CalcMF52()` do Racer v0.8.9 (código publicado, www.racer.nl/reference/pacejka.htm) e (B) ramo MF 5.2 do MFeval (port Julia matheusft/MFeval_julia, MIT, que cita Pacejka 2012 eqs. 4.E9–4.E67), comparadas ao módulo em 3000 pontos aleatórios no .tir provisório. Fonte primária (Pacejka, *Tyre and Vehicle Dynamics*, 2ª/3ª ed.; documentação TNO MF-Tyre 5.2 / Adams PAC2002) NÃO consultada diretamente: livro pago; relatório DTIC ADA535124 bloqueado no acesso.
- **Revisão de 2026-10-19/20 (fonte primária do formato):** o help do Adams 2024.1, "Using the PAC2002 Tire Model", foi recebido do usuário. Fy0 puro (eq. 30-44), Fx0 (eq. 18-29) e combinados (eq. 80-99) conferem termo a termo, conferidos na imagem, exceto o fator λKyγ (`LKYG`) nos termos de camber de S_Hy e S_Vy (eq. 41-42), que o código não aplicava nem lia. Corrigido em 2026-10-20 (usuário: "Pode corrigir"): `tire_model` lê `LKYG` (obrigatório) e o aplica; 10_TIRE ganha o LKYG em B177 e as fórmulas de SHy (linha 57) e SVy (linha 64), colunas B-F, passam a multiplicar o termo de camber por $B$177. Com LKYG = 1 no arquivo provisório, nenhum valor muda. TC-TIRE-009b/c (8 fatores), TC-WB24-004b (LKYG perturbado na planilha), mutante "LKYG ignorado em SHy" (25/25).
- **Rationale:** Duas implementações de terceiros, escritas sem relação com o meu código, são o oráculo independente disponível; reduzem o risco de erro de transcrição, não o de erro comum de origem.
- **Evidence:** test_tire_oracles_V2_2.py 5/5 (resultado de código): dif máx 3,4e-7 N vs Racer e 3,4e-4 N vs MFeval (ε diferente, 1e-3); os oráculos concordam entre si (3,4e-4 N). Trechos do livro (3ª ed.) vistos via ScienceDirect Topics para combinação (4.E54–4.E57, 4.E64–4.E66) coincidem com as fórmulas de Gxα, Gyκ e SVyκ. Divergências ENTRE as fontes, só visíveis com L*≠1 (o .tir tem L*=1): (i) Racer aplica um fator LFZO extra em Ky; MFeval não — o módulo segue o Racer (dif 111 N com LFZO=1,1 contra o MFeval); (ii) Racer aplica LGAX/LGAY ao camber; MFeval não — o módulo segue o Racer. Não implementados (irrelevantes aqui): condições Bxα>0 e Gxα>0 citadas no livro; limitador de Exα no Racer não existe, no MFeval existe (o módulo limita).
- **Assumptions:** As transcrições dos oráculos foram feitas por mim a partir do código exibido; viés de transcrição não pode ser excluído. 'MFeval' aqui = o port Julia, não o MATLAB original (não obtido).
- **Consequences:** Validation continua NOT_VALIDATED: comparação com código não é medição. Grade para comparar com o OptimumTire 2/Adams: tire_comparison_grid_V2_3.csv (resultado de código, 75 pontos).
- **Affected_Artifacts:** test_tire_oracles_V2_2.py; planilha V2.3 (10_TIRE metadado, DR-013, 13_VALIDATION l.44, README, changelog); tire_comparison_grid_V2_3.csv.
- **Affected_Tests:** TC-TIRE-ORC-001..005
- **Dependencies:** EDR-037, EDR-039, EDR-040
- **Approval_Conditions:** Promoção além de CHECKED interno só com: (a) conferência no livro (Appendix de MF 5.2), (b) comparação com OptimumTire 2/Adams usando a grade CSV, (c) para LFZO/LGAX/LGAY≠1, decisão da fonte de referência.
- **Reopening_Criteria:** Divergência na comparação com OptimumTire/Adams; acesso à fonte primária contradizendo as fontes de terceiros.
- **Related_Decisions:** EDR-037, EDR-039, EDR-040
- **Source_Conversation_or_Document:** Conversa Sistema_DDS (2026-10-13)

### EDR-043 — Versionamento por Git e nomes estáveis (substitui o EDR-017)

- **Date:** 2026-10-19 (proposta em 2026-10-18)
- **Status:** VERIFIED
- **Context:** O EDR-017 versiona pelo nome do arquivo (`tire_model_V2_4.py`, `test_suspension_model_V2_1.py`) e nunca sobrescreve os históricos. Com o projeto no Git (repositório privado ViniciusFCC/Sistema_DDS, tag `v2.4.1`), isso gera três problemas: (1) toda versão nova exige mudar os imports de todos os scripts que usam o módulo; (2) teste e módulo têm versões diferentes no nome (`test_kinematics_model_V2_1.py` testa `kinematics_model_V2_0.py`), como o próprio EDR-017 previa em Consequences; (3) o histórico passa a existir em dobro, no nome e no Git. A fase A da migração provou a reprodução com os nomes originais, o que torna a renomeação verificável.
- **Question:** Como versionar código, testes, dados e planilha a partir da V2.4.1?
- **Alternatives:** (a) manter o EDR-017 (versão no nome de tudo); (b) híbrido: Git com tags para código, testes, dados e docs, com nomes estáveis, e a planilha entregue mantendo a versão no nome; (c) Git para tudo, inclusive a planilha com nome estável.
- **Decision:** (b). (1) Código e testes sem versão no nome: `tire_model.py`, `suspension_model.py`, `kinematics_model.py`, `hardpoints.py`, `build_workbook.py`, `mutation_tire.py`, e os testes em `tests/` (`test_tire_model.py`, `test_tire_oracles.py`, `test_suspension_model.py`, `test_kinematics_model.py`, `test_hardpoints.py`, `test_workbook.py`). (2) Os arquivos de dados mantêm o sufixo `_V2.0` (`hardpoints_synthetic_V2.0.csv` e `.meta.json`), porque ali ele é a versão do schema de hardpoints (EDR-024), e não a revisão do arquivo. (3) A planilha continua `FSAE_EV_Suspension_Fase1_V2_x.xlsx`; a versão gravada dentro dela tem aprovação própria (SPEC §11, passo 3). (4) Versão do projeto: tag Git anotada `vX.Y.Z` a cada entrega; `X.Y` acompanha a versão da planilha (V2.4 → `v2.4.z`) e `Z` sobe em mudanças sem efeito na planilha; o decimal continua subindo a cada pequena implementação, como no EDR-017. (5) Históricos: "nunca sobrescrever" passa a ser garantido pelas tags do Git, por `importado-claude-ai/` (somente leitura) e pelo backup na OneDrive; a referência V1.0 do `TC-SUS-V2-004` fica congelada em `tests/regressao/suspension_model_V1_0.py`, com o nome original. (6) Os testes em `tests/` acham os módulos de `python/` porque o `uv sync` instala o projeto em modo editável, com `python/` no caminho de import (configuração do `pyproject.toml`).
- **Rationale:** Nomes estáveis acabam com a mudança de imports a cada versão e com o descompasso entre teste e módulo. O Git guarda o histórico com hash e data, em vez de cópias. A planilha fica fora da regra porque circula fora do Git. Os dados mantêm o sufixo porque ele identifica o schema.
- **Evidence:** Fase A da migração: CA-01 a CA-12 e tag `v2.4.1` (`docs/migracao/verificacao-V2.4-local.md`). Proposta: `docs/migracao/proposta-EDR-043.md`. Veredito do conselho (D1), registrado no SPEC §3. Implementação (PR #1, branch `refactor/nomes-estaveis`): mesmo resultado da fase A, registrado em `docs/migracao/verificacao-EDR-043-nomes-estaveis.md`, gerado numa árvore sem mudanças pendentes; revisão com o pr-review-toolkit.
- **Assumptions:** H1: a equipe não depende dos nomes `_V2_x` dos `.py` fora deste repositório (não verificado). H2: a confirmação do "V2", ausente no EDR-017, passa a valer com esta decisão.
- **Consequences:** A renomeação é um commit próprio de reestruturação: nos scripts de engenharia, ele só move arquivos e ajusta imports e caminhos; além disso, o `pyproject.toml` passa a instalar o projeto em modo editável e as ferramentas de `tools/` seguem os caminhos novos. Nenhuma equação muda, e os testes precisam dar o mesmo resultado da fase A (43, 5, 42, 53, 35; mutação 23/23; planilha com 347 fórmulas e 0 diferença). O `MANIFEST.sha256` continua valendo para a cópia fiel (conferida no blob do commit que adicionou cada arquivo). Os docstrings antigos e os textos gravados nas células da planilha por `build_workbook.py` mantêm os nomes `_V2_x` de propósito: mudar esses textos altera a planilha gerada e quebra a igualdade com a V2.4 entregue (CA-07).
- **Affected_Artifacts:** `python/*.py`; testes (para `tests/`); dados lidos pelos testes (para `data/`); `tools/rodar_testes.py`; `tools/comparar_planilhas.py`; `tools/verificar_manifest.py`; `pyproject.toml`; `uv.lock`; `CLAUDE.md`; `python/README.md`; SPEC.
- **Affected_Tests:** Todos os da fase A; o critério é o mesmo resultado.
- **Dependencies:** EDR-017; EDR-024; SPEC D1 e E1.
- **Approval_Conditions:** —
- **Reopening_Criteria:** A equipe precisar dos `.py` versionados fora do Git; qualquer diferença de resultado depois da renomeação (vale o processo de divergência, §2.6 do handoff).
- **Related_Decisions:** Substitui o EDR-017 (SUPERSEDED).
- **Source_Conversation_or_Document:** Usuário (instrução na conversa, 2026-10-19: "Autorizo o EDR-043 com a regra híbrida e as três recomendações"); SPEC §3 e §11.

### EDR-044 — Recálculo da planilha no teste via Excel (COM), com LibreOffice como alternativa

- **Date:** 2026-10-19
- **Status:** VERIFIED
- **Context:** O `test_workbook` (19 testes Excel × Python da planilha) recalcula cópias da planilha com o `recalc.py` da skill xlsx, que roda o LibreOffice em `/mnt/skills` (sandbox do claude.ai). Nesta máquina ele não roda (SPEC D2) e ficou NÃO EXECUTÁVEL na fase A. O EDR-008 proíbe xlwings/PyXLL/macros como ponte Excel–Python e o CLAUDE.md exige EDR próprio para qualquer uso em teste.
- **Question:** Que motor recalcula a planilha no teste?
- **Alternatives:** (a) só Excel via COM (pywin32); (b) só LibreOffice (headless, mesma macro do `recalc.py`); (c) Excel quando houver, LibreOffice quando não houver; (d) não integrar.
- **Decision:** (c). O teste usa o Excel via COM (instância própria e invisível, `CalculateFull` + `Save`, sempre em cópias) quando o Excel e o `pywin32` existem; senão, o LibreOffice headless com a macro `calculateAll()` + `store()`. A variável `DDS_RECALC=excel|libreoffice` força um motor. O log registra qual motor rodou. O `pywin32` é dependência só de desenvolvimento e só no Windows. Sem nenhum motor, o teste sai como NÃO EXECUTÁVEL (nunca como aprovado).
- **Rationale:** O Excel é o programa da equipe e é ~7 vezes mais rápido; o LibreOffice mantém o teste executável fora do Windows e é o motor do resultado original. Os dois dão o mesmo resultado (experimento).
- **Evidence:** `docs/migracao/experimento-recalculo-libreoffice-x-excel.md`: `test_workbook` 19/19 com os dois motores, reproduzindo o 19/19 do sandbox (`registro-de-versoes-V2_4.md:17`); nas 347 fórmulas, diferença relativa máxima LibreOffice × Excel de 4,0e-15 e textos idênticos; 0,9 s (Excel) contra 6,3 s (LibreOffice) por recálculo. Implementação (PR #4): `test_workbook` 19/19 pelo Excel no `tools/rodar_testes.py` (`docs/migracao/verificacao-EDR-044-planilha.md`, árvore sem mudanças pendentes) e 19/19 com `DDS_RECALC=libreoffice`; `DDS_RECALC` inválido dá FAIL.
- **Assumptions:** H1: o comportamento numérico do Excel do Office 16 e do LibreOffice 26.8 vale para as versões que a equipe usa (não verificado em outras versões). H2: a mesma macro do `recalc.py` equivale ao arquivo usado no sandbox em 2026-10-14 (o arquivo exato não foi obtido).
- **Consequences:** Não altera o EDR-008: a planilha entregue continua sem ponte automática; o COM só abre cópias temporárias dentro do teste. Nenhum check, tolerância ou fórmula muda. O CA-09 deixa de ser NÃO EXECUTÁVEL quando há motor.
- **Affected_Artifacts:** `tests/test_workbook.py`; `tests/recalculo_planilha.py`; `pyproject.toml`; `uv.lock`; `tools/rodar_testes.py`; `CLAUDE.md`; SPEC (D2, §11).
- **Affected_Tests:** TC-WB24-001..007 (19 testes).
- **Dependencies:** EDR-008; EDR-043; SPEC D2.
- **Approval_Conditions:** —
- **Reopening_Criteria:** Diferença entre os motores que mude algum check; o EDR-008 passar a permitir uma ponte (o recálculo poderia virar parte dela); necessidade de rodar o teste num CI.
- **Related_Decisions:** EDR-008, EDR-043.
- **Source_Conversation_or_Document:** Usuário (instrução na conversa, 2026-10-19: experimento com os dois motores e escolha "Excel, com LibreOffice opcional").

### EDR-045 — Pneu em série na frequência natural e na rigidez de rolagem (SUS-205/206/207/208; novos SUS-211 e SUS-212)

- **Date:** 2026-10-19
- **Status:** VERIFIED
- **Context:** A revisão metodológica (`docs/revisao-metodologica.md`, propostas P-01/P-02) mostrou que as três fontes de dinâmica põem a rigidez vertical do pneu em série com a mola, e o projeto não.
- **Question:** SUS-205 e SUS-206/207 devem incluir o pneu?
- **Alternatives:** (a) manter K_W (forma da V2.4, igual à planilha histórica do T09); (b) pôr o pneu em série, como a literatura.
- **Decision:** (b). Novos IDs: SUS-211 (rigidez vertical do pneu, K_T, INPUT por eixo) e SUS-212 (ride rate, K_R = K_W·K_T/(K_W+K_T), CALCULATED). SUS-205 usa K_R; SUS-206/207 = (K_W·t²/2 + K_ARB) em série com K_T·t²/2 (barra referida à roda); o modo Design inverte as duas séries (K_W = K_R·K_T/(K_T − K_R); K_ARB pela inversa da série). Os IDs são SUS-211/212, e não SUS-209/210, porque o EDR-023 cita SUS-209 numa proposta ainda aberta.
- **Rationale:** Milliken p. 588-592 e p. 680 ("tire deflection rates are included in the front and rear roll rate values"); Gillespie eq. 5-8/5-9; Seward eq. 4.1, 4.2, 4.4 e 4.5.
- **Evidence:** `test_suspension_model.py` 54/54, com os exemplos publicados: Seward Ex. 4.1 (K_R 18,2 e 100 N/mm; f_s 2,05 e 4,8 Hz), Gillespie p. 154 (RR 127 lb/in; 1,14 Hz), Milliken p. 592 (K_W 476/254 lb/in; barra 19 904 lb·ft/rad). Planilha V3.0: `test_workbook_suspensao.py` 9/9 (Excel = Python).
- **Assumptions:** K_T é o `VERTICAL_STIFFNESS` do .tir TTC PROVISÓRIO (120 312 N/m, EDR-038), não o pneu do carro: a equipe ainda não tem o valor (usuário, 2026-10-19). Rigidez do pneu linear e igual nos dois lados do eixo.
- **Consequences:** Com os valores da planilha, f_n cai cerca de 6 % e K_φ de 13 a 16 % (demonstrativo). A planilha histórica do T09 (caso A3) usava a forma sem pneu: o caso T09 deixa de bater por construção.
- **Affected_Artifacts:** `python/suspension_model.py`; planilha V3.0 (06_SUSPENSION B22, B23, B32, B33 e l. 46-52; 11_DESIGN B8, B9, B20); Standard SUS-205/206/207/208/211/212.
- **Affected_Tests:** TC-010, piloto, TC-SUS-V30-001..006; TC-WB30-002..007.
- **Dependencies:** EDR-038 (dataset provisório); EDR-003.
- **Approval_Conditions:** —
- **Reopening_Criteria:** Rigidez vertical medida do pneu real; comparação com o OptimumKinematics ou medição de frequência discordante.
- **Related_Decisions:** EDR-014, EDR-038, EDR-046.
- **Source_Conversation_or_Document:** Usuário (instrução na conversa, 2026-10-19): seguir a literatura, principalmente o Milliken; "Todas as propostas que corroboram para com isso estão autorizadas."

### EDR-046 — Termo gravitacional da rolagem na transferência lateral (SUS-103)

- **Date:** 2026-10-19
- **Status:** VERIFIED
- **Context:** Proposta P-03 da revisão. SUS-103 usava a forma sem o deslocamento lateral do CG suspenso com a rolagem.
- **Question:** Incluir o termo W_s·h2 da Milliken p. 682?
- **Alternatives:** (a) manter a forma simplificada; (b) fórmula completa da Milliken.
- **Decision:** (b): φ = m_s·a_y·h2/(K_φF + K_φR − m_s·g·h2); ΔFz_F = [K_φF·φ + a_y·(m_s,F·z_F + m_uF·h_uF)]/t_F (análogo atrás), com h2 na vertical. Se m_s·g·h2 ≥ K_φF + K_φR, o Python bloqueia e a planilha devolve "N/A - instabilidade". TC-005 passa a t_F·ΔF_F + t_R·ΔF_R = m·a_y·h + m_s·g·h2·φ.
- **Rationale:** Milliken p. 682-684 e §18.10 (p. 703); Gillespie eq. 6-31 a 6-34. A forma impressa de K_F' na p. 682 não reproduz o exemplo da p. 683; a forma sem essa correção reproduz exatamente e é a coerente com o equilíbrio do carro (ver a revisão).
- **Evidence:** TC-SUS-V30-009 (590,81/483,39 contra 590,8/483,4 lb/g do livro) e TC-SUS-V30-010 (−1,99 °/g contra −2,0 °/g); TC-005 com a nova identidade (resíduo ~1e-13); TC-WB30-003, 006 e 008.
- **Assumptions:** Regime permanente, pequenos ângulos, RC fixo (EDR-009).
- **Consequences:** Muda 09_LOADS B19-B21 e 13_VALIDATION B6. Efeito típico de +2 a +3 % na transferência elástica.
- **Affected_Artifacts:** `suspension_model.lateral_dfz`; planilha V3.0; Standard SUS-103.
- **Affected_Tests:** TC-005, TC-007, TC-008, TC-SUS-V2-004, TC-SUS-V30-009..011; TC-WB30-003/006/008.
- **Dependencies:** EDR-011, EDR-047.
- **Approval_Conditions:** —
- **Reopening_Criteria:** REFERENCE (OptimumKinematics ou medição) discordante.
- **Related_Decisions:** EDR-011, EDR-045, EDR-047.
- **Source_Conversation_or_Document:** Usuário, 2026-10-19 (mesma autorização do EDR-045).

### EDR-047 — Massa suspensa por eixo exata e CG suspenso em a_s (SUS-009, SUS-103)

- **Date:** 2026-10-19
- **Status:** VERIFIED
- **Context:** Proposta P-04. A V2.4 distribuía a massa suspensa pela posição do CG total (aproximação documentada em SUS-006).
- **Question:** Usar a distribuição da própria massa suspensa?
- **Alternatives:** (a) manter a aproximação; (b) forma da fonte.
- **Decision:** (b): m_s,F = m·b/L − m_uF, m_s,R = m·a/L − m_uR; a_s = L·m_s,R/m_s; z_s = z_F + (z_R − z_F)·a_s/L; parcela geométrica de SUS-103 = m_s,F·z_F na frente (análogo atrás).
- **Rationale:** Milliken p. 601 (Tab. 16.3: W_SF = W_F − W_UF) e p. 602-603 (h_s, a_s); Seward eq. 5.14.
- **Evidence:** TC-SUS-V30-007/008 (979,5/1163 lb; h_s 15,56 in; 45,7 %); TC-SUS-V30-009 (a_s 4,37 ft como no livro).
- **Assumptions:** CG das massas não suspensas sobre o eixo (Seward Fig. 5.9).
- **Consequences:** 05_VEHICLE l. 25-27 (novas); 06_SUSPENSION B28/B29; 09_LOADS B18-B20. Diferença de ~0,7 % na massa por canto com os valores da planilha.
- **Affected_Artifacts:** `suspension_model` (sprung_mass_axle, sprung_cg_to_front, sprung_mass_per_corner, lateral_dfz); planilha V3.0; Standard SUS-006/009/103.
- **Affected_Tests:** TC-SUS-V30-007..009; TC-WB30-002/005.
- **Dependencies:** EDR-011.
- **Approval_Conditions:** —
- **Reopening_Criteria:** Medição das massas não suspensas com CG fora do eixo.
- **Related_Decisions:** EDR-046.
- **Source_Conversation_or_Document:** Usuário, 2026-10-19.

### EDR-048 — Anti-dive/anti-squat: IC lateral pelo movimento, forma com sinal e ponto de reação do carro (SUS-301/302/406)

- **Date:** 2026-10-19
- **Status:** VERIFIED
- **Context:** Propostas P-05 e P-07. O método V1 de SUS-406 (ponto médio das buchas, tan φ = Z_IC/|d|) não aparece na literatura e dá %AD sem sentido em geometria realista (−680,7, TC-KIN-114). A linha de reação (contact patch ou centro da roda) estava em aberto.
- **Question:** Que construção e que ponto de reação usar?
- **Alternatives:** IC: V1, eixos de pivô ou cinemático (SUS-412). Reação: contact patch ou centro da roda.
- **Decision:** IC lateral pelo solver cinemático (SUS-412), que reduz à construção clássica no caso plano; as funções V1 ficam só como legado de regressão. %AD/%AS com sinal (EDR-026): AD = FB_f·(−s)·L/h·100, AS = TF_r·s·L/h·100, s = dz/dx da linha ponto de reação → IC. Ponto de reação pela regra da Milliken (p. 618-619, Fig. 17.12, 17.13 e 17.15), com a configuração informada pelo usuário em 2026-10-19 (freio dentro da roda, em volta do cubo, sem planetária; motor no chassi, atrás): anti-dive dianteiro e anti-lift traseiro pelo **contact patch**; anti-squat traseiro pelo **centro da roda**. Na planilha, 07_KINEMATICS passa a pedir o Δx com sinal e a altura do centro da roda traseira.
- **Rationale:** Milliken p. 612-620; Gillespie p. 249 (IC na interseção projetada dos eixos dos braços) e eq. 7-17 a 7-19 (tração independente: e − r). O IC cinemático e o dos eixos de pivô diferem pouco (36,3 × 38,0 %AD, sintético); a escolha entre os dois cabe à REFERENCE (TC-011).
- **Evidence:** TC-KIN-110/111/114/118 (existentes) e TC-KIN-119 (novo); TC-WB30-002/009 (planilha com sinal; IC à frente dá pro-dive).
- **Assumptions:** Os valores de 07_KINEMATICS continuam PLACEHOLDER (sem hardpoints reais). A altura do centro da roda traseira usa SUS-011 até haver o CAD (2ª rodada da revisão metodológica, 2026-10-19: passa a usar o raio sem carga do pneu, 05_VEHICLE B34, sem passar pelo CG não suspenso; ver EDR-050). A frenagem regenerativa pelo motor no chassi reage pelo chassi, então o anti-lift traseiro sob regeneração seria pelo centro da roda: o escopo fica no EDR-033 (sem decisão).
- **Consequences:** 06_SUSPENSION B38-B41 e 07_KINEMATICS B11/B13/B14. O %AS placeholder muda bastante (a linha agora sai do centro da roda): é placeholder, não resultado.
- **Affected_Artifacts:** `kinematics_model` (REACTION_POINT, docstrings de legado); planilha V3.0; Standard SUS-301/302/406.
- **Affected_Tests:** TC-KIN-119; TC-WB30-002/005/009.
- **Dependencies:** EDR-026, EDR-033, EDR-010.
- **Approval_Conditions:** Método geométrico continua NOT_VALIDATED até a comparação com OptimumKinematics/Lotus (TC-011/012).
- **Reopening_Criteria:** Mudança na configuração de freio ou motor (por exemplo, motor no cubo); REFERENCE discordante.
- **Related_Decisions:** EDR-010, EDR-026, EDR-028, EDR-033.
- **Source_Conversation_or_Document:** Usuário, 2026-10-19 ("O motor fica no empacotamento do chassi, na parte traseira. O freio fica dentro do empacotamento de roda ao redor do cubo").

### EDR-049 — Ky com um único λFz0 (SUS-501)

- **Date:** 2026-10-19
- **Status:** VERIFIED
- **Context:** Proposta P-06; divergência (i) do EDR-042 entre o Racer (dois λFz0) e o MFeval (um).
- **Question:** Qual forma seguir?
- **Alternatives:** Racer; MFeval.
- **Decision:** Um único λFz0 (dentro de F'z0), como Pacejka (2006) eq. 4.E25 (com γ = 0) e Seward eq. 5.9. Sem efeito numérico com o .tir atual (LFZO = 1).
- **Rationale:** Duas fontes publicadas contra uma implementação de terceiros.
- **Evidence:** test_tire_model 43/43 (transcrição independente atualizada); TC-TIRE-ORC-004 invertido (agora concorda com o MFeval e diverge do Racer); mutação 24/24 (novo mutante "LFZO extra em Ky"); test_workbook 19/19 com os L* perturbados.
- **Assumptions:** —
- **Consequences:** 10_TIRE, linha de Ky (B:F); `tire_model.pure_fy0`.
- **Affected_Artifacts:** `tire_model.py`; planilha V3.0 (10_TIRE); EDR-042.
- **Affected_Tests:** TC-TIRE-009, TC-TIRE-ORC-004, mutação.
- **Dependencies:** EDR-042.
- **Approval_Conditions:** —
- **Reopening_Criteria:** Documentação TNO/Adams do PAC2002 com outra forma.
- **Related_Decisions:** EDR-042.
- **Source_Conversation_or_Document:** Usuário, 2026-10-19.

### EDR-050 — Valor derivado entra como fórmula, não digitado (05_VEHICLE, 08_VEHICLE_STATE)

- **Date:** 2026-10-19
- **Status:** VERIFIED
- **Context:** Feedback da equipe (2026-10-14), 1ª rodada de feedback da V3.0: alguns números calculados estavam digitados na célula, não como fórmula. Inventário das 124 constantes numéricas da V3.0: 05_VEHICLE B4 (316,5 = 248,5 kg medidos + 68 kg de piloto), B9/B10 (a, b = L × 51,57 % e L × 48,43 %, digitados arredondados), B16/B17 (0,254 = diâmetro 20,0 in / 2) e 08_VEHICLE_STATE B5 (11,772 = 1,2 g × 9,81).
- **Question:** Como tratar valor que é resultado de conta?
- **Alternatives:** (a) manter digitado com a conta no comentário; (b) fórmula.
- **Decision:** (b), com a regra do usuário (2026-10-19): se todas as parcelas já estão na planilha, a célula referencia as células e mostra só o resultado da conta; se há parcela externa (medição, documento, referência), a parcela externa vira entrada própria, com origem (EDR-035), e a célula vira a conta. Aplicado: 05_VEHICLE B30 (massa medida sem piloto), B31 (massa do piloto), B32 (fração de peso no eixo dianteiro), B33/B34 (diâmetro do pneu) como entradas novas; B4 = B30 + B31; B9 = L·(1 − f); B10 = L·f; B16/B17 = diâmetro·0,0254/2 (conversão de polegada só na planilha); 08_VEHICLE_STATE B11 (a_y em g) e B5 = B11·9,81 (mesmo g das fórmulas existentes). **2ª rodada da revisão metodológica (usuário, 2026-10-19, "vamos seguir a metodologia estabelecida"):** a hipótese "CG não suspenso na altura do centro da roda" (Milliken p. 672, conferida na imagem: "a good first approximation is the wheel center height"; a fórmula do livro usa o raio carregado R_LF, R_LR) também é parcela externa e vira entrada: 05_VEHICLE B35/B36 (razão h_ns / raio, 1,0, ○ Estimativa); B16 = B33·0,0254/2·B35; B17 = B34·0,0254/2·B36. A 07_KINEMATICS B14 (altura do centro da roda traseira, ponto de reação do anti-squat, EDR-048) usava `='05_VEHICLE'!$B$17`, isto é, a mesma célula do CG não suspenso; passa a `='05_VEHICLE'!$B$34*0.0254/2`, para que mudar a razão não mova o centro da roda. Raio sem carga nos dois casos (deflexão estática ignorada; dito na Fonte). Ficam de propósito como valor: as molas de 06_SUSPENSION B4/B5 (no carro real são entrada de catálogo; a conta sobre o T09 fica registrada na Fonte), 13_VALIDATION B37:B39 (referência externa do Python) e o caso VERIF da 10_TIRE (caso fixo de teste).
- **Rationale:** Valor digitado esconde a conta e as parcelas, e cada parcela tem origem diferente (a massa mistura medida e referência). Nenhum caso do inventário tinha todas as parcelas dentro da planilha.
- **Evidence:** `tools/rodar_testes.py` inteiro PASS (2026-10-19), CA-07 da V3.0 com 362 fórmulas e 0 diferença; TC-WB30-013 (as cinco células são fórmula e reproduzem os valores anteriores; a e b diferem do digitado em 4,2 µm, o arredondamento antigo); TC-WB30-002/005 (Excel = Python com as entradas novas). 2ª rodada da revisão metodológica: TC-WB30-013 estendido (B16/B17 e 07 B14 são fórmula das parcelas; razão 0,8/0,9 move B16/B17 e não move 07 B14) e TC-WB30-005 com a razão perturbada; test_workbook_suspensao 13/13 pelo Excel via COM (2026-10-19).
- **Assumptions:** g = 9,81 m/s², o mesmo valor literal das fórmulas existentes (09_LOADS, 13_VALIDATION).
- **Consequences:** +6 fórmulas na V3.0 (356 → 362). Resultados mudam só pelo arredondamento de a e b (ordem de 1e-5 relativo). A 2ª rodada da revisão metodológica não muda nenhum valor (razão 1) nem o número de fórmulas (B16, B17 e 07 B14 trocam de fórmula; B35/B36 são valores).
- **Affected_Artifacts:** `python/atualizar_planilha.py`; planilha V3.0 (05_VEHICLE l. 4, 9, 10, 16, 17, 29-36; 07_KINEMATICS l. 14; 08_VEHICLE_STATE l. 5 e 11); `tests/test_workbook_suspensao.py`; `tools/comparar_planilhas.py`.
- **Affected_Tests:** TC-WB30-002, 005, 006, 013; CA-07.
- **Dependencies:** EDR-035.
- **Approval_Conditions:** —
- **Reopening_Criteria:** Valor medido que substitua a conta (por exemplo, a e b medidos direto na balança por eixo).
- **Related_Decisions:** EDR-035, EDR-051.
- **Source_Conversation_or_Document:** Feedback da equipe (2026-10-14); 2ª rodada da revisão metodológica (usuário, 2026-10-19: aprovação da tabela B35/B36, B16, B17, 07 B14); usuário, 2026-10-19 ("caso o valor tenha vindo inteiramente de uma fórmula, apenas referencie a célula [...]; para os que têm algum componente externo, siga a metodologia proposta").

### EDR-051 — Fonte de verdade da planilha: gerada durante o desenvolvimento, viva depois de fechada a V3.0

- **Date:** 2026-10-19
- **Status:** APPROVED_WITH_CONDITIONS
- **Context:** O `atualizar_planilha.py` refaz a V3.0 inteira a partir da V2.4 a cada geração, e o CA-07 compara a planilha regenerada com a entregue. Com a coluna de origem editável (EDR-035) e o preenchimento pela equipe, a próxima geração apagaria o que fosse preenchido, ou o CA-07 falharia por motivo legítimo.
- **Question:** Depois que a equipe começar a preencher, qual é a fonte de verdade dos valores e das origens?
- **Alternatives:** (a) CSV versionado no Git com valores e origens, lido e escrito pelo script; (b) planilha gerada enquanto a V3.0 está em desenvolvimento e planilha viva depois do fechamento; (c) decidir depois.
- **Fechamento (2026-10-20):** o usuário fechou a V3.0 ("Vamos fechar a V.3.0"; o FB-04 passa para a V3.1) e pediu que o tratamento do CA-07 fosse decidido por conselho com base na melhor prática. Conselho de 4 lentes (Pragmático, Cético, Arquiteto, Usuário/Produto) com revisão anônima; a resposta do Cético ficou em 1º com e sem o voto próprio, a do Arquiteto em 2º. Decisão (as condições de aprovação abaixo ficam atendidas): (1) **dois objetos**: a V3.0 de referência é o arquivo gravado na tag `v3.0` (imutável, com o `uv.lock` da tag); `excel/FSAE_EV_Suspension_Fase1_V3_0.xlsx` é o arquivo vivo da equipe. (2) **CA-07 em duas verificações**: a regeneração (V2.4 → `atualizar_planilha.py`) bate célula a célula com a referência; a viva bate com a referência em tudo (fórmulas, rótulos, unidades, validações, formatação condicional, nomes definidos, colunas ocultas) menos as células de entrada, derivadas das listas do gerador (`celulas_de_entrada()`: valor, Origem e Fonte das entradas; casos, metadados e coeficientes do pneu; metas; setup); nelas só se exige que a Origem seja um dos 6 rótulos e que a entrada não vire fórmula. (3) **CA-09** (testes que dependem de valor) roda sobre a referência; com a viva ele é só informativo. (4) **A próxima versão (V3.1) parte de um retrato commitado da viva**, por migração com pré-condição: célula de estrutura só é escrita se estiver como esperado (senão aborta); célula de entrada só se ainda tiver o valor da geração (B = G), senão o conflito é listado e o preenchimento fica; blocos novos vão em linhas livres (o openpyxl não reescreve referências ao inserir linhas); antes de regravar G/H, relatório dos avisos ativos; congelamento do preenchimento anunciado entre o retrato e a entrega. Se a equipe acrescentar objetos que o openpyxl não preserva (gráficos, imagens), a V3.1 parte da tag e os dados entram por chave (alternativa registrada). (5) **Versionamento**: um responsável faz os commits da viva (`dados: ...`, separados de código), com o extrato `tools/extrato_entradas.py`; tags de versão só para estrutura (`vX.Y`); retratos podem levar tag `dados-AAAA-MM-DD`. (6) **Regra do Excel**: a equipe salva a viva pelo Excel; o LibreOffice continua proibido. Verificado antes de decidir (2026-10-20): uma cópia salva pelo Excel passa no CA-07 completo (2 485 células, 0 diferença); o Excel só regrava a lista como `Origens` (sem o `=`) e junta as colunas G e H ocultas numa faixa, o que o comparador normaliza; a ida e volta pelo openpyxl de um arquivo salvo pelo Excel preserva validações, formatação condicional e nomes. Não adotadas por ora: proteção nativa de planilha (pode atrapalhar uso legítimo; exige aprovação) e nome de arquivo sem versão (exige mudar o check de versão; fica para a V3.1, com EDR). Pendência do usuário: o local oficial onde a equipe edita a viva (repositório ou pasta compartilhada com retrato no Git). **Decisão de 2026-10-19:** (b) (usuário, 2026-10-19). Enquanto a V3.0 estiver em desenvolvimento (até terminar a implementação do feedback), a planilha entregue é saída do `atualizar_planilha.py` e não é preenchida pela equipe. Ao fechar a V3.0, a planilha entregue vira o arquivo vivo da equipe e a regeneração para para ela.
- **Rationale:** Escolha do usuário. Mantém a planilha como interface única da equipe (EDR-019), sem um segundo arquivo de dados para manter.
- **Evidence:** 2026-10-20: `tools/test_comparar_planilhas.py` 15/15 (casos 11-15: viva preenchida → PASS; fórmula virando valor, unidade alterada, lista removida e Origem fora dos rótulos → FAIL); teste de fumaça com cópia salva pelo Excel (CA-07 completo e da viva PASS); `tools/rodar_testes.py` inteiro PASS com a referência e a viva.
- **Assumptions:** A equipe não preenche a planilha entregue antes do fechamento da V3.0 (aviso na 00_README).
- **Consequences:** O aviso de origem desatualizada (EDR-035) compara com o valor gravado na geração; depois do fechamento, ele passa a comparar com o valor da versão fechada. O CA-07 vale para a V3.0 até o fechamento.
- **Affected_Artifacts:** planilha V3.0 (00_README); `tools/comparar_planilhas.py` e `tools/rodar_testes.py` no fechamento.
- **Affected_Tests:** CA-07.
- **Dependencies:** EDR-035, EDR-043.
- **Approval_Conditions:** No fechamento da V3.0, definir e aprovar: como o CA-07 trata a planilha viva (por exemplo, comparar só as fórmulas, ou comparar a regeneração com a versão marcada pela tag) e de que arquivo parte a próxima versão gerada (a viva, para não perder o preenchimento).
- **Reopening_Criteria:** Necessidade de rodar o Python sobre os dados preenchidos (ponte Excel → input.json, Fase 2), que favorece a alternativa (a).
- **Related_Decisions:** EDR-008, EDR-035, EDR-043, EDR-044.
- **Source_Conversation_or_Document:** Usuário, 2026-10-19 (escolha "Planilha viva ao fim").

### EDR-052 — Direção pela literatura: Ackermann, relação de direção, ride steer, roll steer e efeitos do pino mestre

- **Date:** 2026-10-19
- **Status:** VERIFIED
- **Context:** Pendência da 1ª rodada da revisão metodológica (§6): cap. 19 da Milliken contra SUS-405/408/413. O usuário (2026-10-19): não há dados; o Ackermann não foi dimensionado no projeto passado; "crie as fichas, implemente os cálculos e metodologias de acordo com a literatura".
- **Question:** Que grandezas de direção o projeto calcula e com que equações?
- **Alternatives:** (a) só conferir as fichas existentes; (b) criar fichas e cálculos para o que a literatura define.
- **Decision:** (b). Fichas novas SUS-414 (Ackermann), SUS-415 (roll steer) e SUS-416 (efeitos do esterço pelo pino mestre); revisão de SUS-408 (ride steer), SUS-410 (spindle length; convenções conferidas), SUS-413 e SUS-601 (razão total e aproximação pela cremalheira). Equações: Ackermann exato `cot δo − cot δi = t/L` (Gillespie eq. 8-1/8-2); % Ackermann = (δi − δo)/(δi,Ack − δo)·100 (forma do projeto entre os extremos que a literatura define: 100 % exato, 0 % paralelo, < 0 reverso); raio externo L/sin δo (Seward); razão total = gradiente do volante sobre o ângulo médio das rodas (SAE J670 9.4.6); SR ≈ 360/asin(c/braço) (Milliken p. 718, com errata: o livro imprime o inverso); ride steer pela inclinação e pela curvatura do toe (Milliken 19.4); roll steer ε e K = (ε_f − ε_r)·∂φ/∂a_y (Gillespie eq. 6-57, conferida na imagem); camber e elevação pela rotação em torno do pino mestre (Milliken 19.1). Planilha: bloco novo na 07_KINEMATICS (l. 71-85) com 6 fórmulas novas; entradas placeholder com origem. Python: `kinematics_model` (ackermann_*, steering_ratio_overall, steering_ratio_rack_approx, ride_steer, roll_steer_*, steer_effects; spindle_length nas métricas).
- **Rationale:** São as grandezas de direção que os três livros definem; a planilha não tinha nenhuma.
- **Evidence:** TC-KIN-121 a 127 (spindle analítico; Tab. 6.2 do Seward reproduzida; limite c → 0 da aproximação do Milliken igual ao gradiente; ride steer nulo no plano; ε = b·t/2; sinais de caster como na Milliken p. 712-713); TC-WB30-015 (planilha == Python, base e entradas trocadas, a_y = 0 → N/A); suíte inteira PASS. Sintético: Ackermann da geometria ≈ 4,8 %; ε_f = −0,125 °/°.
- **Assumptions:** Cinemática pura, sem compliance (a Milliken p. 715 e 724-726 avisa que ela pode dominar). Bitola no lugar do afastamento dos pinos mestres no Ackermann. Entradas da planilha são placeholder.
- **Consequences:** 381 → 387 fórmulas na V3.0; cinemática 54 → 70 testes; test_workbook_suspensao 14 → 15.
- **Affected_Artifacts:** `kinematics_model`; planilha V3.0 (07_KINEMATICS l. 71-85); Standard; arquitetura (tabela de IDs).
- **Affected_Tests:** TC-KIN-121..127, TC-WB30-015.
- **Dependencies:** EDR-004, EDR-035.
- **Approval_Conditions:** —
- **Reopening_Criteria:** Hardpoints reais (ε, ride steer e Ackermann da geometria do TX) ou medição de esterço.
- **Related_Decisions:** EDR-036 (camber/toe estáticos), EDR-053.
- **Source_Conversation_or_Document:** Usuário, 2026-10-19; Milliken cap. 19 (p. 709-727); Gillespie cap. 6 (p. 196, 220) e cap. 8 (p. 277-293); Seward 6.3 (p. 161-163).

### EDR-053 — Linha de força pelo trabalho virtual como definição primária do IC/RC no MODEL

- **Date:** 2026-10-19
- **Status:** VERIFIED
- **Context:** O IC/RC do código (normais às velocidades projetadas dos dois ball joints) difere do que o help do OptimumKinematics (REFERENCE, EDR-004) descreve (eixo instantâneo ∩ plano vertical pelos contact patches). O usuário pediu o conselho e disse que seguiria a recomendação.
- **Question:** Que definição de IC/RC o MODEL usa?
- **Alternatives:** (a) manter o método atual; (b) adotar a leitura literal do help; (c) linha de força pelo trabalho virtual, com as outras como diagnóstico.
- **Decision:** (c), recomendação do conselho de 4 lentes (veredito na conversa; ranking de Borda: a resposta do especialista em cinemática e a do cético, que convergiam nisso, ficaram empatadas em 1º sem o voto próprio). Primária: linha pelo ponto de reação, perpendicular à velocidade dele (SAE J670: RC é onde força lateral não produz rolagem; Gillespie, Apêndice A). Contact patch para o anti-dive e o RC; centro da roda para o anti-squat (EDR-048). IC exibido = centro instantâneo no plano do ponto de reação, único nesse plano. Legado: método dos ball joints, V1 e pivot_axes, só como diagnóstico. Diagnóstico da REFERENCE: leitura literal do help, com o passo do helicoide. Comparação com o OptimumKinematics, quando houver: primeiro curvas que não dependem da definição de IC (variação de bitola, deslocamento longitudinal do contact patch e do centro da roda com o curso); depois digitar a geometria sintética no programa (passo grande, caso discriminante) para identificar a definição dele; comparar ângulo da linha e altura do RC, nunca a coordenada do IC. Planilha: nenhuma fórmula muda; a Fonte das entradas de IC (07_KINEMATICS B10:B13) passa a pedir a definição que gerou o valor.
- **Rationale:** Nem o método dos ball joints (depende do par de pontos: RC de −98,6 a +36,0 mm conforme o par, no sintético) nem a leitura literal (ignora o passo: RC −142,6 mm, ~93 % AD) dão a força nos braços que a planilha usa. A primária se reduz à construção clássica no caso plano.
- **Evidence:** TC-KIN-120a (plano: primária == ball joints), 120b (corpo rígido e IC no plano independente dos pontos), 120c (sintético FL: RC 17,7 × 14,8 × −142,6 mm; passo −0,47 m/rad), 128 (plano: passo nulo e leitura literal == primária). AD sintético: 38,6 % (primária) × 36,3 % (legado).
- **Assumptions:** Quase-estático, pequeno deslocamento, corpo rígido, cremalheira fixa, pneu rígido no contact patch. O que o OptimumKinematics calcula com o passo é desconhecido (o help não diz).
- **Consequences:** Novas funções e colunas no `kinematics_model` (`force_lines_vw`, `axle_roll_center_vw`, `instant_screw_axis`, `reference_literal_centers`; `rc_height_vw_m`, `side_force_line_slope_vw`). Hoje não muda número da planilha (ICs placeholder). Riscos registrados: contact patch fixo na manga fora da pose estática; plano J670 pelos centros das rodas × pelos contact patches; sem canto traseiro sintético para o anti-squat; acesso ao OptimumKinematics não confirmado.
- **Affected_Artifacts:** `kinematics_model`; Standard SUS-412; planilha V3.0 (07_KINEMATICS F10:F13, texto).
- **Affected_Tests:** TC-KIN-120a-c, 128.
- **Dependencies:** EDR-004, EDR-026, EDR-048.
- **Approval_Conditions:** A REFERENCE continua sendo o padrão de comparação; se o OptimumKinematics se mostrar com outra definição, a diferença vai para "hipóteses" (ordem de investigação), não para ajuste.
- **Reopening_Criteria:** Saídas do OptimumKinematics para a geometria sintética ou para os hardpoints reais.
- **Related_Decisions:** EDR-004, EDR-028, EDR-048, EDR-052.
- **Source_Conversation_or_Document:** Conselho de 2026-10-19 (Pragmático, Cético, Arquiteto, especialista em cinemática; revisão anônima); help do OptimumKinematics §6.10, 7.3.3.13-23; Gillespie Apêndice A (J670); Milliken p. 612-620.

### EDR-054 — Roadmap V0-V5 como plano do projeto; etapas E0-E5 e "V" só para revisão de artefatos

- **Date:** 2026-10-20
- **Status:** APPROVED_WITH_CONDITIONS
- **Context:** O projeto tem dois roadmaps: o do Guia ([GUIA] §8.4-8.9: V1.0, V1.1, V2, V3, que o Guia chama de "Fase") e o [ROADMAP] V0-V5 recebido do usuário (`docs/arquitetura-planejada-roadmap-V0-V5.md`). Três numerações começam por "V" (os dois roadmaps e a revisão dos artefatos: planilha V3.0, próxima V4.0) e a palavra "Fase" tem quatro sentidos (etapa do Guia, como em `Fase1` no nome da planilha e em "PROVISÓRIO até a Fase 2"; fases A-J de processo do [ROADMAP]; fases A e B da migração, `SPEC.md`; "fase 2" da pior origem, EDR-035). A planilha V4.0 não tem relação com a etapa V4 (otimização) do [ROADMAP]. Análise em `docs/arquitetura-planejada.md` §1, §3, §4 e §7.
- **Question:** Qual roadmap é o plano do projeto e como nomear as etapas sem colisão?
- **Alternatives:** Plano: (a) o roadmap do Guia; (b) o [ROADMAP] V0-V5, com os complementos do Guia (`docs/arquitetura-planejada.md` §4); (c) um documento novo que funda os dois. Nomes: (i) "Fase 0" a "Fase 5" (colide com os outros três sentidos de "Fase"); (ii) "Etapa E0" a "Etapa E5".
- **Decision:** (b) e (ii) (usuário, 2026-10-20, aceitando a recomendação do assistente). O [ROADMAP] V0-V5 é o plano; o Guia é a referência técnica do conteúdo da etapa 1 e complementa o [ROADMAP] nos pontos da `arquitetura-planejada.md` §4 (F0-F4, ciclo de vida de metas G.1, processo G.3, marcadores, proveniência, descarte de resultado). As etapas do [ROADMAP] passam a se chamar **E0** (fundação e governança), **E1** (dinâmica e dimensionamento), **E2** (cinemática), **E3** (pneu, CarSim e desempenho do veículo), **E4** (otimização) e **E5** (validação experimental). "V" fica reservado à revisão de artefatos (planilha V4.0, tags `vX.Y`). Os outros usos mantêm o nome, sempre com qualificador: "fase A-J do processo" ([ROADMAP]), "fase A/B da migração", "Fase 1/2 do Guia" (= E1/E2 quanto ao conteúdo, com a diferença registrada na `arquitetura-planejada.md` §3.1: o Guia põe compliance na V2, o [ROADMAP] em E5).
- **Rationale:** O [ROADMAP] é mais recente e mais amplo (pneu, CarSim, otimização, validação experimental); o Guia é o documento técnico da equipe e já resolve pontos que o [ROADMAP] deixa "a definir". "Etapa E" não colide com nenhum nome em uso.
- **Evidence:** `docs/arquitetura-planejada.md` §1 (três numerações), §3.1 (correspondência), §4 (complementos do Guia).
- **Assumptions:** O [ROADMAP] é um documento do projeto aceito pelo usuário; sua origem não está registrada.
- **Consequences:** Textos novos (documentos, especificação e planilha V4.0) usam "Etapa E0-E5". Os textos da planilha V3.0 não mudam (planilha fechada, CA-07); o "Fase1" do nome do arquivo continua significando a etapa 1 do Guia, e o nome do arquivo da V4.0 é decidido no plano de implementação. Não muda o foco do EDR-019 (completar a planilha).
- **Affected_Artifacts:** `docs/arquitetura-planejada.md`; especificação da V4.0; textos da planilha V4.0.
- **Affected_Tests:** —
- **Dependencies:** EDR-019, EDR-043.
- **Approval_Conditions:** Registrar a origem (autoria e data) do [ROADMAP]; até lá ele vale como plano, mas não é citado como documento da equipe.
- **Reopening_Criteria:** A equipe adotar outro plano ou o Guia ganhar revisão que mude as etapas.
- **Related_Decisions:** EDR-017, EDR-019, EDR-034, EDR-043.
- **Source_Conversation_or_Document:** Conversa de 2026-10-20 (lista consolidada da V4.0, decisão B8; conselho rigoroso de 7 assentos).

### EDR-055 — Amplitude exploratória da varredura do pneu (LFZO, LMUY, LKY × 0,8/1,0/1,2)

- **Date:** 2026-10-20
- **Status:** APPROVED
- **Context:** A análise de par no limite (`python/equilibrio.py`, incremento 1 da V4.0) precisa saber se o veredito (sub/sobreesterçante) resiste a uma mudança nas propriedades do pneu (spec `docs/superpowers/specs/2026-10-20-v4-0-metas-equilibrio-design.md` §7.6, D15; plano `docs/superpowers/plans/2026-10-20-v4-0-inc1-viabilidade-robustez.md`, Task 7). O pneu é o dataset TTC provisório (EDR-038) e não há faixa de incerteza do pneu registrada (EDR-022). Os fatores de escala do PAC2002 existem, segundo o help do Adams 2024.1 (pp. 23-24, "User Scaling Factors"), "to easily examine the influence of changing tire properties without the need to change one of the real Magic Formula coefficients": LFZO (escala da carga nominal), LMUY (escala do coeficiente de atrito de pico de Fy) e LKY (escala da rigidez de curva de Fy). Medição da Task 6 (commit a732c39, `tests/exp_viabilidade_par.py`): no caso da planilha viva, a análise de par fica N/A a partir de 1,55 g porque a roda traseira externa passa de FZMAX (Fz_RR = 1526 N contra 1521 N); em 1,50 g cada eixo usa cerca de 53% da capacidade. Os fatores λ não alteram a faixa FZMIN/FZMAX.
- **Question:** Quais fatores e quais multiplicadores a varredura exploratória do pneu usa?
- **Alternatives:** (a) LFZO, LMUY e LKY × {0,8; 1,0; 1,2}, produto cartesiano (27 combinações); (b) os mesmos fatores × {0,5; 0,75; 1,0; 1,25; 1,5} (125 combinações); (c) só LFZO e LKY × {0,8; 1,0; 1,2}. LKYG fica fora em todas: a cambagem do caso atual é 0, sem efeito.
- **Decision:** (a) (usuário, 2026-10-20, aceitando a recomendação do assistente). Fatores LFZO, LMUY e LKY, cada um × {0,8; 1,0; 1,2}, em produto cartesiano (27 combinações). Os valores são exploratórios, origem "○ Arbitrário / demonstrativo", e nunca uma faixa do pneu (EDR-022). Ficam em `data/varredura_pneu_exploratoria.json`.
- **Rationale:** Três níveis por fator bastam para ver se o veredito muda de sinal e custam 27 casos, contra 125 da alternativa (b), sem faixa de pneu que justifique a amplitude maior. O que cada fator faz é exato por definição: LFZO escala a carga nominal e, com ela, a sensibilidade à carga; LMUY multiplica o coeficiente de atrito de pico de Fy das quatro rodas por igual; LKY escala a rigidez de curva. Os efeitos sobre o sinal do veredito e sobre a saturação são hipóteses, a verificar na varredura (relatório do incremento 1): LMUY, por ser igual nos dois eixos, pode pouco alterar o sinal; LFZO pode ser o fator que mais muda a diferença entre os eixos. A escolha dos fatores e dos multiplicadores é do usuário e não precisa de outra justificativa física. A decisão não valida nenhum valor do pneu.
- **Evidence:** Help do Adams 2024.1 PAC2002, pp. 23-24 (conferido na imagem do PDF). Task 6 do incremento 1 (commit a732c39, `tests/exp_viabilidade_par.py`).
- **Assumptions:** Os multiplicadores 0,8/1,0/1,2 são arbitrários e não representam a incerteza real do R60A. Para o caso da planilha viva (N/A por FZMAX a partir de 1,55 g), espera-se "N/A em toda a varredura" nessa região, porque os λ não mudam a faixa FZMIN/FZMAX; isso ainda não foi medido com os λ aplicados.
- **Consequences:** `varredura_pneu` aplica os 27 casos e relata se o veredito muda; o resultado é apenas robustez a uma perturbação demonstrativa, nunca incerteza do carro. Um veredito "robusto" aqui não vale como validação do pneu.
- **Affected_Artifacts:** `python/equilibrio.py` (`varredura_pneu`); `data/varredura_pneu_exploratoria.json`; `tools/relatorio_inc1.py` (futuro).
- **Affected_Tests:** TC-EQ-016, TC-EQ-017, TC-EQ-018.
- **Dependencies:** EDR-022, EDR-038, EDR-039.
- **Approval_Conditions:** —
- **Reopening_Criteria:** Pneu real (R60A) ou dataset do OptimumTire disponível; mudança da política de faixa do pneu (EDR-022).
- **Related_Decisions:** EDR-015, EDR-022, EDR-038, EDR-049.
- **Source_Conversation_or_Document:** Conversa de 2026-10-20 (incremento 1 da V4.0, Task 7); help do Adams 2024.1 PAC2002, pp. 23-24.

### EDR-056 — Regras do veredito no limite: entrada do pneu limitada à faixa (convenção PAC2002), neutro pelo momento desbalanceado e eixo que satura primeiro

- **Date:** 2026-10-21
- **Status:** APPROVED (2026-10-21; antes APPROVED_WITH_CONDITIONS)
- **Context:** O incremento 1 da V4.0 (PR #12, `docs/v4-0/inc1-viabilidade-e-robustez.md`) deixou três regras da análise de par para decisão do usuário. (1) Pneu fora da faixa: o incremento 1 devolvia N/A quando Fz, γ ou α saíam da faixa do `.tir`; no caso da planilha viva isso dá N/A a partir de 1,55 g porque a roda externa traseira passa de FZMAX (1526 N > 1521 N), com cada eixo usando cerca de 53 % da capacidade. (2) Neutro: o critério era \|S_f − S_r\| < passo da grade, mas as saturações são interpoladas e saem quase iguais com passo 0,05 e 0,01 g; o veredito mudava com um parâmetro de exibição (λ_f 0,7: NEUTRO com 0,05 g, PUSH com 0,01 g). (3) PUSH/LOOSE com o outro eixo sem saturar: a regra aceitava o outro eixo conhecido até uma linha depois da saturação, o que podia contradizer o critério de neutro (revisão final do PR #12).
- **Question:** Que regras a análise de par usa nesses três pontos?
- **Alternatives:** (1) manter N/A fora da faixa; limitar a entrada ao valor do limite com aviso (convenção do PAC2002); Fy = 0 só para Fz ≤ 0. (2) manter o passo como banda; banda de engenharia por EDR da equipe; neutro só quando a diferença de saturação está abaixo da resolução numérica medida. (3) manter a regra; exigir que o outro eixo siga válido e com folga além da saturação do primeiro por mais que a resolução numérica.
- **Decision:** Usuário, 2026-10-21: "siga uma metodologia coerente com a literatura enviada e as convenções recomendadas pelos softwares". Aplicado pelo assistente assim:
  1. **Faixa do pneu (convenção PAC2002):** Fz > 0, γ e α fora da faixa de validade do `.tir` entram no cálculo limitados ao valor mínimo ou máximo da faixa, e a linha leva o aviso de limitação (quais rodas, qual limite, valor real e valor usado). O resultado dessa linha conta para a saturação. Fz ≤ 0 continua N/A: ali deixa de valer o modelo linear de transferência de carga (SUS-104; aviso de descolamento do Python, Guide D.4), não o pneu. O pico na borda da grade de α continua inválido (é limite da grade, não entrada do pneu).
  2. **Neutro (Milliken p. 320):** o veredito segue a posição do ponto de cruzamento das fronteiras dos eixos em relação a N = 0: frente satura primeiro = PUSH, traseira primeiro = LOOSE, sobre o eixo = NEUTRO. NEUTRO só quando \|S_f − S_r\| ≤ resolução numérica, medida pela diferença entre a análise na grade pedida e numa grade refinada (metade do passo, o dobro de pontos de α menos um). O "quanto" é o C_N residual (momento desbalanceado, Milliken p. 320 e §8.4), mais a diferença S_r − S_f em g. Banda de neutro de engenharia só por EDR da equipe (spec 7.3, item 4).
  3. **Eixo que satura primeiro (Milliken p. 320):** PUSH quando a frente satura e a traseira continua válida e com folga positiva até pelo menos S_f + resolução (simétrico para LOOSE); caso contrário, N/A com o motivo do eixo que parou.
- **Rationale:** O help do Adams 2024.1 PAC2002 (p. 83 do PDF, conferida na imagem) diz que, se uma entrada passa de um limite de validade, o cálculo é feito com o valor mínimo ou máximo da faixa, para evitar comportamento irrealista, e uma mensagem avisa. O Milliken, §8.6, p. 320 (conferida na imagem): o ponto de cruzamento abaixo de N = 0 dá plow, acima dá spin, sobre o eixo o carro "drifts (is neutral)"; a distância ao eixo é a medida da tendência (momento desbalanceado). Na mesma página, com a frente saturada e a traseira ainda capaz de momento de guinada, o carro faz plow (push). Neutro é um ponto, não uma faixa; a única faixa que o método numérico justifica é a sua própria resolução.
- **Evidence:** Help do Adams 2024.1 PAC2002, p. 83 (Validity Range of the Tire Model Input); Milliken & Milliken, *Race Car Vehicle Dynamics*, §8.6, p. 320 (Figura 8.12 e texto); relatório `docs/v4-0/inc1-viabilidade-e-robustez.md` (PR #12); revisão final do PR #12 (achados Important 1 e 2).
- **Assumptions:** A limitação do Fz ao FZMAX subestima a força da roda externa quando a carga real passa do limite; a planilha e o relatório mostram o excesso para que a equipe veja o tamanho do efeito. A resolução numérica medida por refinamento de grade é uma estimativa do erro de discretização, não um erro de engenharia.
- **Consequences:** O caso da planilha viva deixa de parar em 1,55 g por FZMAX; o veredito passa a depender do primeiro eixo que satura ou do descolamento da roda interna. A aba 10_TIRE da V3.0 usa N/A fora da faixa (DR-013, EDR-037, EDR-041); alinhá-la a esta regra na V4.0 é mudança de fórmula e entra na lista de aprovação do incremento que gerar a aba. O protótipo descartável da Task 6 usava a regra antiga e não é refeito.
- **Affected_Artifacts:** `python/equilibrio.py` (`capacidade_eixo`, `analise_par`); `tools/relatorio_inc1.py`; relatório novo do incremento 1; especificação da V4.0 (7.3, item 4; 7.6).
- **Affected_Tests:** TC-EQ-007, TC-EQ-010 a TC-EQ-014.
- **Dependencies:** EDR-022, EDR-038, EDR-039, EDR-055.
- **Approval_Conditions:** O usuário confere a aplicação no relatório regenerado do incremento 1 (a instrução foi de método, não de cada regra). **Cumprida em 2026-10-21:** o usuário conferiu `docs/v4-0/inc1-viabilidade-e-robustez-edr056.md` e aprovou a aplicação ("Conferi o relatório … e aprovo a aplicação do EDR-056").
- **Reopening_Criteria:** Pneu real (R60A) ou OptimumTire com outra convenção de faixa; banda de neutro de engenharia definida pela equipe; modelo de transferência de carga com descolamento.
- **Related_Decisions:** EDR-004, EDR-015, EDR-037, EDR-041, EDR-055.
- **Source_Conversation_or_Document:** Conversa de 2026-10-21 (decisões pendentes do PR #12); help do Adams 2024.1 PAC2002, p. 83; Milliken, p. 320.
- **Nota (2026-10-22, EDR-060):** o item 1 vale também para o κ. O help do Adams 2024.1 PAC2002 lista o LONG_SLIP_RANGE (KPUMIN/KPUMAX) entre as faixas de validade (p. 82) e a regra de calcular com o valor mínimo ou máximo da faixa vale para qualquer entrada (p. 83). Na V4.1, a `10_TIRE` limita Fz, α, γ e κ, com aviso; o alinhamento que a Consequência acima deixava para a planilha foi feito (decisão do usuário, 2026-10-22).

### EDR-057 — Método do equilíbrio no Python (incremento 2 da V4.0)

- **Date:** 2026-10-21
- **Status:** APPROVED_WITH_CONDITIONS
- **Context:** O incremento 2 da V4.0 (plano `docs/superpowers/plans/2026-10-21-v4-0-inc2-equilibrio-linear-e-hipoteses.md`) leva ao Python o passo 1 da especificação (gradiente de subesterço K pelas parcelas do Gillespie cap. 6) e as hipóteses do limite que a planilha do incremento 4 vai implementar (spec `docs/superpowers/specs/2026-10-20-v4-0-metas-equilibrio-design.md`, §6 e §7.4). As escolhas de método foram feitas pelo controlador da implementação, por delegação do usuário (2026-10-21: "siga uma metodologia coerente com a literatura e as convenções dos softwares"). O usuário autorizou este registro em 2026-10-21.
- **Question:** Que método o Python usa para K (passo 1) e para as hipóteses do limite (passo 2) neste incremento?
- **Alternatives:** Os itens da decisão são as escolhas feitas; as alternativas de cada uma estão no plano `docs/superpowers/plans/2026-10-21-v4-0-inc2-equilibrio-linear-e-hipoteses.md`.
- **Decision:**
  1. **K pelas parcelas do Gillespie cap. 6:** C_α do eixo = soma das rigidezes de deriva do PAC2002 das duas rodas, com a definição de sinal C_α = −∂Fy_ISO/∂α na roda FR. A parcela de transferência é a diferença entre o K na carga da linha e o K na carga estática. O camber segue a eq. 6-56, com o gradiente de eixo (R − L)/2. O roll steer segue a eq. 6-57 (SUS-415). A rigidez de eixo (C_α e C_γ) é a inclinação da curva do eixo do passo 2 no ponto de operação, −∂Fy_eixo/∂α_ref em α_ref = α_0 (ângulo exigido em a_y = 0), com o Δα do toe e do Ackermann, o cos δ_ref e a limitação do EDR-056; no carro simétrico, sem toe, raio e Ackermann, é a soma das rigidezes das duas rodas. As parcelas seguem a forma secante do Gillespie: a de transferência é W/C(a_y) − W/C(0) (K_llt, pp. 216-217). A coluna de inclinação da tabela é a tangente, o gradiente da SAE (p. 227). A igualdade entre a soma das parcelas e a inclinação só é exigida na primeira linha (a_y → 0); acima dela, k_total e k_inclinacao diferem por definição. O roll steer só existe no passo 1, porque o passo 2 não esterça a traseira nem soma o roll steer ao α das rodas; por isso a igualdade do passo 1 com o passo 2 vale sem o roll steer.
  2. **Parcela nova "deslocamento do pneu"** (conicidade e ply steer, Gillespie p. 367): aparece porque os termos PHY/PVY do PAC2002 dependem da carga. No veículo de teste ela vale −0,004 °/g; sem ela, o K do passo 1 difere da inclinação inicial do passo 2 em cerca de 13 %. A parcela é calculada sobre a Fy do eixo em α_0, com o Δα do toe e do Ackermann e o γ da linha fixo; por isso contém também o toe × ΔFz (a força do toe muda com a carga de cada roda) e a variação, com a carga, do empuxo do camber estático. Só a variação do γ com a_y fica fora dela (é a parcela de camber).
  3. **b local e Richardson:** na verificação cruzada pela forma do livro, b é o local, −½·d²C_α/dFz² na carga estática de cada eixo, porque o Gillespie deduz a forma aproximada por Taylor em torno da estática (eq. 6-49, p. 217); o ajuste global do polinômio fica como informação. Na primeira linha da tabela, K é estimado por Richardson, 2·S(0,005 g) − S(0,01 g), porque o gradiente é a derivada (Gillespie p. 227).
  4. **Exemplos resolvidos do Gillespie como oráculos (pp. 231-234):** a V_char da p. 232 foi calculada com L = 110,6 in, mas o problema dá 100,6 in (errata); o K de 0,11 °/g impresso é a diferença dos termos já arredondados (4,09 − 3,98), e a conta sem arredondar dá 0,1153 °/g; o roll steer traseiro dá −1,28 °/g, sobresterçante, como o texto do livro diz.
  5. **Hipóteses do limite no Python, desligadas por padrão:** h2 Ackermann (SUS-414) e h3 cos δ_ref (spec 7.1), com δ_ref = L/R; h7 CG lateral, com os dois sentidos de curva pelo espelho (no espelho, o ganho de camber troca de lado e de sinal); h8 aero com V² = a_y·R, que substitui o downforce fixo do EDR-013 só quando CzA é dado (ρ e CzA "a confirmar"); h9 tração com elipse de atrito normalizada (simplificação da planilha; a referência na escada de modelos, no incremento 6, é o modelo combinado do PAC2002) e arrasto do pneu dianteiro F_yf·tan δ_ref; h10 diferencial aberto (Fx igual nas duas rodas traseiras).
  6. **Fora do Python neste incremento** (spec 7.4): as hipóteses 11 a 16, o diferencial autoblocante ou travado e o MMM (incremento 6).
- **Rationale:** Cada escolha segue a fonte citada no item. A parcela de deslocamento do pneu entra para que o K do passo 1 seja igual à inclinação inicial das curvas de eixo do passo 2 (spec §6). A elipse normalizada, (Fx/Fx_max)² + (Fy/Fy_max)² ≤ 1 com semieixos nos picos puros do PAC2002, é a elipse com esses dois eixos: o Gillespie (pp. 364-365) diz que, com limites lateral e longitudinal diferentes, o limite é uma elipse, e o Milliken (§2.7, p. 59) dá o círculo de atrito; nenhum dos dois imprime a fórmula normalizada. O arrasto do pneu dianteiro é F_yf·tan δ_ref porque F_yf é a componente da força do pneu na direção lateral do carro (F_pneu·cos δ_ref, o mesmo cos δ_ref da h3).
- **Evidence:** Gillespie, *Fundamentals of Vehicle Dynamics*: eq. 6-15 (p. 202), pp. 215-217 (eq. 6-49), eqs. 6-56 e 6-57 (pp. 218-220), p. 227, exemplos resolvidos (pp. 231-234; p. 235 para o sobresterço), pp. 364-365 (elipse), p. 367 (conicity and ply steer); Milliken & Milliken, *Race Car Vehicle Dynamics*, §2.7, p. 59. Achados físicos com o `.tir` do TTC (valores de teste, rotulados; não são do carro): o efeito de λ_f de 0,5 para 0,7 é de cerca de 0,04 g; a tração empurra para LOOSE (S_r −0,01 g, C_N à metade) sem inverter o veredito do caso de teste; o gradiente de camber do eixo dianteiro sintético é 0,81 rad/rad.
- **Assumptions:** Os achados físicos acima são de um veículo de teste, com o pneu provisório (EDR-038) e a geometria sintética; não valem como resultado do carro (EDR-022). As entradas novas (R, % Ackermann, CG lateral, CzA, ρ, CdA, Crr, ε_f/ε_r) têm padrão "sem dado" e não mudam o resultado atual.
- **Consequences:** O Python passa a ter o K do passo 1 e as hipóteses do limite que a planilha do incremento 4 vai implementar, como referência para ela. A especificação recebe as emendas da §6 e da §7.4 marcadas "(EDR-057, 2026-10-21)".
- **Affected_Artifacts:** `python/equilibrio.py`; `python/equilibrio_linear.py`; `python/tire_model.py`; `python/kinematics_model.py`; `python/suspension_model.py`; especificação da V4.0, §6 e §7.4.
- **Affected_Tests:** TC-EQ-021 a TC-EQ-048.
- **Dependencies:** EDR-002, EDR-004, EDR-013, EDR-022, EDR-039, EDR-052, EDR-055, EDR-056.
- **Approval_Conditions:** O usuário confere as escolhas quando o relatório do incremento 2 sair (as escolhas foram do controlador, por delegação de método).
- **Reopening_Criteria:** O usuário discorda de alguma escolha ao conferir o relatório do incremento 2.
- **Related_Decisions:** EDR-002, EDR-004, EDR-013, EDR-022, EDR-038, EDR-039, EDR-052, EDR-055, EDR-056.
- **Source_Conversation_or_Document:** Conversa de 2026-10-21 (incremento 2 da V4.0; autorização do EDR-057); plano do incremento 2; Gillespie, cap. 6 e pp. 364-367; Milliken, §2.7.
- **Nota (2026-10-22, EDR-060):** (1) o rótulo da parcela do item 2 passou a ser "deslocamento com a carga (ply steer, conicidade, toe e camber estático)", porque com toe ou Ackermann ela é dominada pelo toe × ΔFz; o nome "deslocamento do pneu" do texto acima é o original. (2) Em a_y = 0, a derivada dessa parcela passou a ser a diferença de um lado de 2ª ordem, (−3·F0(0) + 4·F0(h) − F0(2h))/(2h): com a h8 (downforce proporcional a |a_y|) a diferença central dava o valor errado, e a de um lado é a que a inclinação do passo 2 enxerga (decisão do usuário, 2026-10-22).

### EDR-058 — Fonte de verdade da V4.0: gerada da tag v3.0, com nomes definidos e dados da equipe migrados por chave

- **Date:** 2026-10-21
- **Status:** APPROVED
- **Context:** O incremento 3 da V4.0 (plano `docs/superpowers/plans/2026-10-21-v4-0-inc3-fundacao-nomes.md`; spec `docs/superpowers/specs/2026-10-20-v4-0-metas-equilibrio-design.md`, §8.2 e §10) é a fundação da planilha nova: nomes definidos em todas as entradas e resultados e uma ponte de dados por chave entre a V3.0 viva e a V4.0. O EDR-051 fixou a V3.0 como arquivo vivo da equipe; a V4.0 precisa de uma fonte de verdade própria sem perder o preenchimento da equipe, que já começou. O usuário autorizou o plano que nomeia este registro em 2026-10-21 ("Execute as 5 tarefas").
- **Question:** De onde a V4.0 é gerada, como os nomes são formados e como os dados da equipe passam da V3.0 viva para a V4.0?
- **Alternatives:** As do plano do incremento 3 e da spec (§8.2): gerar a V4.0 sobre um retrato da viva (caminho do EDR-051) ou da tag `v3.0` com os dados injetados por chave; reescrever as fórmulas para nomes já neste incremento ou só acrescentar os nomes (D13).
- **Decision:**
  1. **Origem:** a V4.0 (`excel/FSAE_EV_Suspension_Fase1_V4_0.xlsx`) é gerada por `python/gerar_v4_0.py` a partir do arquivo da tag `v3.0`, extraído para uma pasta temporária; a V3.0 da árvore não é usada.
  2. **Nomes:** 698 nomes definidos no escopo do workbook (ent 195, org 58, fte 58, res 387), da tabela `data/nomes_V4_0.csv` (`python/nomes_v4_0.py`), pelas regras de nome do plano (`<papel>_<aba2>_<slug>`, letras gregas transliteradas, colisão resolvida com a célula); o `sus_id` vem das colunas de rótulo ou de ID, sem criar ID.
  3. **Fórmulas:** as 387 fórmulas são idênticas às da V3.0 (decisão D13 do usuário; a reescrita para nomes fica para o incremento 7). Só mudam o A3 da 00_README e a linha 20 do 15_CHANGELOG (`docs/registro-de-versoes-V4_0-celulas.md`).
  4. **Dados por chave:** `python/dados_planilha.py` e `tools/migrar_dados_v3_v4.py` levam os dados da V3.0 viva para uma cópia da V4.0 pelos nomes. Conflito é listado no relatório e nunca sobrescrito; célula alterada na viva fora dos nomes de dado aborta com código 2, e também comentário, hiperlink, imagem ou gráfico diferente da tag, que a ferramenta não migra; a saída nunca fica em `excel/`.
  5. **Equivalência:** TC-WB40-005 (valor de cada resultado pelo nome igual ao da V3.0 pelo endereço, no Excel e no LibreOffice) e TC-WB40-006 (nomes válidos nos dois motores).
  6. **Viva da equipe:** continua a V3.0, na pasta compartilhada da equipe (usuário, 2026-10-20). Caminho da pasta e responsável pelos retratos `dados:`: a informar (usuário, 2026-10-21). A migração roda quando o usuário fornecer o arquivo.
     *Nota (2026-10-22):* o usuário informou a pasta (Google Drive da equipe, `T11 - Tupã\2. Projeto\Mecanica\Suspensao\Documentacao\Planilha DDS`) e assumiu a responsabilidade pela planilha e pelos retratos `dados:`. Por delegação do usuário ("tome as decisões pensando no que for melhor para a arquitetura, usabilidade e valor do projeto"), a viva da equipe passou a ser a cópia da V4.1 de referência (tag `v4.1`) nessa pasta: a V3.0 viva não tinha dados da equipe (SHA-256 igual ao do arquivo da tag `v3.0`), então não houve migração.
  7. **Versão seguinte:** a partir do incremento 4 a versão é V4.1, numa conversa nova (usuário, 2026-10-21).
- **Rationale:** Gerar da tag dá uma origem imutável e regenerável (CA-07), sem depender do estado da viva, que pode estar sendo preenchida. Manter as fórmulas iguais (D13) deixa o CA-07 por texto e a equivalência por valor com a V3.0 como prova de que nada mudou no cálculo. A migração por chave não depende de endereço, e por isso continua valendo quando a reescrita do incremento 7 mexer no layout.
- **Evidence:** `tests/test_v4_0.py` (TC-WB40-001 a 004) e `tests/test_workbook_v4_0.py` (TC-WB40-005 e 006), registrados em `tools/rodar_testes.py`; `docs/registro-de-versoes-V4_0-celulas.md`. `tests/test_workbook_v4_0.py` 2/2 no Excel via COM, na suíte (`tools/rodar_testes.py`), e 2/2 no LibreOffice (`DDS_RECALC=libreoffice`, 2026-10-21, cerca de 57 s).
- **Assumptions:** A V3.0 viva da equipe tem a mesma estrutura da tag `v3.0` (abas e fórmulas); a migração confere isso e sai com código 2 quando não tem.
- **Consequences:** A V4.0 de referência passa a ser o arquivo de `excel/` regenerável da tag. Para a V4.0, este registro adota a alternativa já registrada no item (4) do EDR-051 (partir da tag `v3.0`, com os dados entrando por chave) em vez do retrato commitado da viva; o status do EDR-051 não muda, porque ele continua regendo a V3.0 viva. A troca da viva para a V4.0 depende de o usuário fornecer o arquivo da pasta compartilhada e decidir a troca.
- **Affected_Artifacts:** `python/gerar_v4_0.py`; `python/nomes_v4_0.py`; `python/dados_planilha.py`; `tools/migrar_dados_v3_v4.py`; `tools/comparar_planilhas.py` (`comparar_v40`, estrutura no CA-07); `tools/rodar_testes.py`; `data/nomes_V4_0.csv`; `excel/FSAE_EV_Suspension_Fase1_V4_0.xlsx`; `docs/registro-de-versoes-V4_0-celulas.md`; `docs/registro-de-versoes-V4_0.md`; CLAUDE.md.
- **Affected_Tests:** TC-WB40-001 a TC-WB40-006.
- **Dependencies:** EDR-043, EDR-044, EDR-051, EDR-054.
- **Approval_Conditions:** —
- **Reopening_Criteria:** O usuário decide trocar a viva para a V4.0 ou mudar a forma de migração; a reescrita das fórmulas (incremento 7) muda a regra de fórmulas idênticas.
- **Related_Decisions:** EDR-043, EDR-044, EDR-050, EDR-051, EDR-054.
- **Source_Conversation_or_Document:** Conversa de 2026-10-21 (incremento 3 da V4.0; "Execute as 5 tarefas"); decisão do usuário de 2026-10-20 (viva na pasta compartilhada); plano do incremento 3; spec da V4.0, §8.2 e §10 (D13).

### EDR-059 — Domínio "Equilíbrio / dirigibilidade" na faixa SUS-10XX (revisão do EDR-005)

- **Date:** 2026-10-21
- **Status:** APPROVED
- **Context:** A especificação da V4.0 (`docs/superpowers/specs/2026-10-20-v4-0-metas-equilibrio-design.md`, D9, D18 e §11) previu um domínio de ID próprio para o equilíbrio, na faixa SUS-10XX, com a revisão do EDR-005 "no incremento que criar o primeiro ID da faixa". O incremento 4 da V4.1 (plano `docs/superpowers/plans/2026-10-21-v4-1-inc4-equilibrio-na-planilha.md`) é esse incremento: a planilha passa a calcular o equilíbrio em fórmulas e cada resultado novo precisa de um ID. A faixa SUS-9XX não serve, porque foi aposentada na arquitetura V2.0 (D18), e os IDs não se reutilizam (EDR-005).
- **Question:** Que faixa e que IDs o domínio de equilíbrio usa?
- **Alternatives:** (a) domínio novo "Equilíbrio / dirigibilidade" na faixa SUS-10XX (quatro dígitos); (b) acomodar os resultados nos domínios existentes (SUS-1XX a SUS-8XX); (c) não dar ID aos resultados do equilíbrio.
- **Decision:** (a). O usuário autorizou os IDs e a revisão do EDR-005 em 2026-10-21 ("Autorizo tudo", itens 1 a 5 do plano). Domínio "Equilíbrio / dirigibilidade", faixa **SUS-10XX**, com estes IDs e definições:
  - SUS-1001: gradiente de subesterço K e parcelas (Gillespie cap. 6);
  - SUS-1002: curva e capacidade de eixo (Milliken §7.1);
  - SUS-1003: saturação de cada eixo e a_y limite;
  - SUS-1004: veredito no limite (PUSH/LOOSE/NEUTRO) e C_N residual;
  - SUS-1005: resolução numérica da saturação (EDR-056);
  - SUS-1006: tabela de troca e perda em relação ao neutro (spec §5, itens 3 e 4);
  - SUS-1007: Δt no skidpad (t = 2π√(R/a_y));
  - SUS-1008: velocidades característica e crítica (Gillespie pp. 203-204).
  O EDR-005 ganha só uma nota "revisto pelo EDR-059"; a decisão original dele não muda. Nenhum outro ID é criado por este registro.
- **Rationale:** Os resultados do equilíbrio não cabem em nenhum domínio existente (o SUS-1XX é carga por canto, o SUS-5XX é pneu, e o equilíbrio combina as duas coisas com a rolagem). Quatro dígitos deixam a faixa fora das de três dígitos (SUS-0XX a 8XX do EDR-005), sem colisão. As definições seguem o plano aprovado e a especificação; aprovar um ID não valida a equação (CLAUDE.md).
- **Evidence:** Especificação da V4.0, D9, D18 e §11; plano do incremento 4, "Autorizações a pedir", item 1; resposta do usuário de 2026-10-21 ("Autorizo tudo"). Os IDs são usados nas notas e nos rótulos da planilha V4.1 (`16_EQUILIBRIO`, `20_EQ_TROCA`, `14_DASHBOARD`), conferidos pelo TC-WB41-001.
- **Assumptions:** O significado de cada ID é o da lista acima; Lifecycle e Validation de cada um começam como os de qualquer parâmetro novo (NOT_VALIDATED), e nenhum deles é resultado do carro: o caso da planilha é demonstrativo (EDR-022).
- **Consequences:** Novos IDs de equilíbrio nascem na faixa SUS-10XX, pela sequência a partir de SUS-1009, com autorização. A especificação e o plano continuam a fonte das definições até que o Data Contract seja atualizado (incremento 7).
- **Affected_Artifacts:** `docs/Engineering_Decision_Register.md` (EDR-005, nota); planilha V4.1 (`python/aba_equilibrio.py`, `data/nomes_V4_1.csv`); especificação da V4.0 (§11).
- **Affected_Tests:** TC-WB41-001.
- **Dependencies:** EDR-005, EDR-054.
- **Approval_Conditions:** —
- **Reopening_Criteria:** Conflito de faixa com um domínio novo; mudança da política de IDs (EDR-023, EDR-005).
- **Related_Decisions:** EDR-005, EDR-023, EDR-054, EDR-060.
- **Source_Conversation_or_Document:** Conversa de 2026-10-21 (plano do incremento 4, autorização 2); especificação da V4.0, D9, D18 e §11.

### EDR-060 — Equilíbrio na planilha V4.1

- **Date:** 2026-10-22
- **Status:** APPROVED (2026-10-22; antes APPROVED_WITH_CONDITIONS)
- **Context:** O incremento 4 da V4.1 (plano `docs/superpowers/plans/2026-10-21-v4-1-inc4-equilibrio-na-planilha.md`; spec `docs/superpowers/specs/2026-10-20-v4-0-metas-equilibrio-design.md`, §5 itens 3 e 4, §6, §7.1 a §7.4, §7.6 item 4, §8.2, §9, §10 e §12.1) leva à planilha, em fórmulas, o que o Python já tinha (`equilibrio.py` no EDR-056, `equilibrio_linear.py` no EDR-057): o gradiente de subesterço K pelas parcelas, a análise de par no limite com as regras do EDR-056, as chaves de hipótese, a tabela de troca da barra dianteira, a exibição da §7.3, o dashboard e as páginas "o que o modelo cobre" e "cadeia de decisão". O usuário autorizou o plano em 2026-10-21 (itens 1 a 5, 6a, 6b, 6c e 7) e decidiu em 2026-10-22 as questões que a implementação levantou. O Python é o oráculo de cada bloco (EDR-004).
- **Question:** Que decisões de método, de fórmula e de alteração em células existentes a V4.1 adota?
- **Alternatives:** As de cada item abaixo; as rejeitadas estão no plano e no ledger do incremento (`.superpowers/sdd/2026-10-21-v4-1-inc4-equilibrio-na-planilha/progress.md`, fora do Git).
- **Decision:**
  1. **Decisões 1 a 7 do plano** (o controlador escolheu onde uma opção domina):
     1. A robustez ao pneu (D15) fica no relatório do Python: as 27 combinações do EDR-055 exigiriam 54 análises completas em fórmulas. A célula mostra o veredito nominal e o aviso fixo "robustez ao pneu: ver relatório docs/v4-1/inc4-equilibrio-na-planilha.md (não recalculada na planilha)", como prevê a spec §7.6, item 4; nenhum número do Python é copiado (§7.5).
     2. Um sentido de curva por vez (h7): entrada "Sentido da curva" (Esquerda/Direita); com "Direita", as fórmulas trocam L↔R e o sinal do CG lateral e do ganho de camber, como `equilibrio.espelhar`.
     3. Diferencial aberto (h10) é declarado em texto, sem chave: é o único tipo implementado.
     4. Pico de Fx (h9) pela forma fechada D_x + S_Vx, válida quando o κ do pico cai em [max(0, KPUMIN), KPUMAX]; fora disso a linha é N/A ("pico de Fx fora da forma fechada"). O Python usa o máximo numérico nesse caso.
     5. Ângulos necessários (α_0 e a coluna de inclinação do K) por Newton, em colunas fixas (8 iterações, a partir de −req/C), com bandeira de convergência |folga| < 1e-9·req; sem convergência, N/A. O Python usa bissecção.
     6. Rótulo da parcela de deslocamento: "deslocamento com a carga (ply steer, conicidade, toe e camber estático)", no Python (`texto_k`), na planilha, na spec §6 e no EDR-057 (nota).
     7. Tabela de troca: tamanho decidido no portão da Task 4 (item 5 abaixo).
  2. **Catálogo de fórmulas F1 a F19** (aprovado por família; o texto exato de cada célula sai de `python/aba_equilibrio.py` e é conferido pelo TC-WB41-001 e pela regeneração, TC-WB41-002), com as extensões aceitas durante a implementação: F4 a F11 na mini-grade da `19_EQ_LINEAR` (a_y = 0,005 g e 0,01 g do Richardson); F1 e F4 a F16 nas abas auxiliares `20a_TROCA` a `20d_TROCA` e no bloco da `20_EQ_TROCA`; F19 no `14_DASHBOARD` (linhas 40 a 47, sete nomes `res_14_*`); família REF (`=nome`) nas `21_COBERTURA` e `22_CADEIA`; F4, F7 a F9, F14 e F15 na `16_EQUILIBRIO` (constantes de linha das grades e o K da primeira linha). O registro célula a célula está resumido por aba e família em `docs/registro-de-versoes-V4_1-celulas.md` (o texto completo teria cerca de 31 MB).
  3. **Entradas e chaves:** toe e CG lateral em 0 com origem "? A confirmar" (sem dado, EDR-036); R, CzA, ρ, CdA e Crr vazios ("a confirmar"); chaves h2, h3, h7, h8 e h9 desligadas. Chave ligada com entrada vazia dá N/A com o motivo "<entrada> a confirmar", nunca o resultado da chave desligada. A h3 é estrita (usuário, 2026-10-22): h2, h8 ou h9 ligadas sem a h3 dão N/A com o motivo, porque o oráculo aplica cos δ_ref sempre que há R. A h9 exige R, CdA, Crr e ρ, embora o Python aceite o Crr sozinho. Chaves e sentido têm Origem e Fonte, mas ficam fora da pior origem (são escolhas de modelagem, não dado do carro). Toda entrada nova tem nome `ent_16_*`, Origem, Fonte e validação de dados, e entra em `celulas_de_entrada_v41()`. Ganho de camber em rolagem derivado do SUS-404 (07_KINEMATICS B23/B24) por `camber_gradient_from_body`; o valor demonstrativo atual dá ∂γ/∂φ ≈ −5,7 rad/rad, implausível, e o camber em curva fica limitado à faixa do pneu, com aviso. O roll steer da `07_KINEMATICS` (SUS-415, B82/B83) entra no `k_roll_steer`; ε vazio dá K N/A com o motivo.
  4. **Alterações em células existentes** (cada uma com antes e depois em `docs/registro-de-versoes-V4_1-celulas.md`):
     - **6a, `10_TIRE` alinhada ao EDR-056:** as fórmulas que devolviam N/A fora da faixa (DR-013, EDR-037, EDR-041) passam a limitar Fz, α, γ **e κ** à faixa do `.tir`, com o aviso na linha de status (B26:F26); só Fz ≤ 0 continua N/A. São 215 fórmulas, mais a nota I26 e o rótulo A31 (μ efetivo "usado, limitado à faixa com aviso"). Dentro da faixa nenhum valor muda (TC-WB41-003).
     - **6b, textos da §12.1:** `13_VALIDATION` A25 (nome e contagem do `suspension_model.py`, 54 testes), `00_README` A8 (nomes do EDR-043), `14_DASHBOARD` A19 ("Status de verificação (identidades algébricas, EDR-007)"). O `04_DECISION_REGISTER` D8 fica como está.
     - **6c, versão:** `00_README` A3 (V4.1) e a linha 21 do `15_CHANGELOG`.
     - **Consequência da 6a:** `00_README` A37 e A53 descreviam "N/A fora da faixa" do pneu, que a 6a tornou falso; foram atualizadas (com a pontuação da A53 corrigida). O `04_DECISION_REGISTER` C17 fica (registro histórico).
     - **`13_VALIDATION` B40:B43 e C43 (usuário, 2026-10-22):** com o caso VERIF limitado à faixa, B40:B42 mostram "N/A - caso VERIF limitado à faixa (EDR-056)" em vez de "FAIL - Excel diverge"; B43 conta como válidos os status "OK" e "OK - limitado …" e continua numérico (equivalência com a V4.0); a C43 diz quantos foram limitados.
  5. **Decisões do usuário de 2026-10-22:**
     - **κ limitado como Fz, α e γ** (emenda do EDR-056, item 1): o help do Adams 2024.1 PAC2002 lista o LONG_SLIP_RANGE (KPUMIN/KPUMAX) entre as faixas de validade (p. 82) e a regra de calcular com o valor mínimo ou máximo da faixa vale para qualquer entrada (p. 83; conferido na imagem do PDF pelo controlador, 2026-10-22).
     - **`13_VALIDATION` B40:B43:** corrigir como no item 4.
     - **μ efetivo com Fz limitado:** manter. A `10_TIRE` divide pelo Fz limitado, e a nota I26 declara isso.
     - **h3 estrita:** aceita (item 3).
     - **K com aero dependente da velocidade (h8):** corrigir pelo método de menor custo, com Python e planilha alinhados. Em a_y = 0, a derivada dF0/da_y do k_deslocamento é a diferença de um lado, de 2ª ordem, (−3·F0(0) + 4·F0(h) − F0(2h))/(2h), com h = 1e-4·G, em todos os casos (sem condição sobre a h8); nas outras linhas continua a diferença central. Motivo: com a downforce da h8 (V² = a_y·R, proporcional a |a_y|), o Fz tem um bico em a_y = 0, e só a derivada de um lado em 0+ é a que a inclinação do passo 2 enxerga. Efeito: o resíduo da igualdade da primeira linha (TC-EQ-034) com a h8, o toe, o camber estático e o CG lateral cai de 4,01e-3 (medição do revisor da Task 8b) ou de 2,04e-3 (medição da Task 9, com a central trocada de volta temporariamente) para 3,78e-5 e 3,94e-5, respectivamente, da ordem do caso sem h8 (3,92e-5, medição do revisor); sem a h8 o valor do k_deslocamento muda só por O(h²) (cerca de 9e-7 relativo no caso-base do TC-EQ-034; essa ordem de grandeza vale só para aquele caso, e não para o caso com h8). Antes da correção, o oráculo e a revisão tinham achado o resíduo de 7,9e-3 relativo no C4 da Task 3.
  6. **Tabela de troca da barra dianteira** (`20_EQ_TROCA`, F18; usuário, 2026-10-22): cinco valores de K_ARB dianteiro, ×{0,5; 0,75; 1; 1,5; 2} do valor digitado na `06_SUSPENSION` (o ×1 é a base), numa grade de exibição rotulada, **não meta**. Cada linha mede também a resolução (grade refinada) e o K da primeira linha (variante RK do portão), porque o EDR-056 só admite NEUTRO dentro da resolução medida e a F18 inclui K. Uma aba auxiliar por linha extra (`20a_TROCA` a `20d_TROCA`). Regra do a_y neutro (spec §5, item 4): o primeiro par de linhas vizinhas válidas em que S_r − S_f troca de sinal (interpolação linear); sem troca, a linha NEUTRO de menor |S_r − S_f|; senão N/A "neutro fora da faixa da tabela", sem extrapolação. Custo = a_y do neutro − a_y limite atual, com "limiar não definido" (spec §5, item 5: nenhum veredito de custo).
  7. **Rulings do controlador durante a implementação** (cada um com o custo se errado no ledger): `caso_da_planilha_v41` e `pior_origem_do_caso_v41` nasceram na Task 2, onde existem os nomes; a 6a é testada no TC-WB41-003 (não em `tests/test_workbook.py`, que testa a V3.0 de referência); a equivalência por valor com a V4.0 vale em todo `res` antigo com as entradas nominais; células das grades por linha e da bissecção sem nome (nome em toda linha de fórmula da 16, nos resumos de 17/18 e nas entradas); a igualdade da primeira linha compara o resíduo da planilha com o do Python (|Δ| ≤ 1e-6 °/g), porque o próprio Python tem tolerância 1e-3 (TC-EQ-034); a mini-grade da 19 usa as famílias F4 a F11; o TC-EQ-034b (ID não autorizado) foi retirado e o caso h8 do TC-EQ-034 foi reforçado com toe, camber estático e CG lateral de teste, para falhar sem a correção; a contagem de limitados da `13_VALIDATION` vai na C43, e a B43 continua um número.
  8. **Limitações conhecidas** (achados da revisão que ficam, registrados aqui para não se perderem): (i) as grades das linhas extras da tabela de troca leem células da 16 sob o {ok} global, de modo que K_ARB ×1 instável com a linha estável dá N/A com motivo enganoso (caso patológico); (ii) a pior origem do K (`PIOR_K`, com o roll steer) vale também para S_f, S_r e o veredito de cada linha da tabela de troca, o que é conservador; (iii) "Neutro" só com K = 0 exato, cópia fiel do Python; (iv) o rótulo "Δt" mostra o tempo de volta absoluto, não uma diferença; (v) κ: a limitação existe na `10_TIRE` da planilha, e o Python (`tire_model.wheel_forces`) continua levantando `TireRangeError` fora da faixa, com a limitação de Fz e γ feita por quem chama (`equilibrio._entrada_limitada`); (vi) a troca a↔b na força exigida só é pega pelo caso C1 na mutação da planilha (os casos C2 a C4 têm a = b); (vii) o CA-07 não compara notas de célula; (viii) o TC-WB41-003 não tem casos CAMMAX/ALPMIN e o texto colado em entrada numérica é testado só no R; (ix) o registro de células é um resumo por aba e família (item 2), não o texto de cada célula. **Resolvido em 2026-10-23 (EDR-061, decisão 8; usuário: autorizações 1 a 5):** (x) a regra de `equilibrio.veredito_robusto` (código do incremento 2, EDR-055/EDR-056) trata qualquer mistura de vereditos, inclusive de LOOSE com N/A, como NÃO CONCLUSIVO, enquanto a spec §7.6 item 3 só fala em NÃO CONCLUSIVO quando a varredura inverte push/loose. No caso demonstrativo da varredura há 9 LOOSE, 18 N/A e nenhum PUSH, então o NÃO CONCLUSIVO vem da mistura com N/A (não satura até 2 g), não de inversão de sinal. **Decisão:** manter a regra estrita (a spec só mostra o veredito quando ele é o mesmo em toda a varredura, e um ponto N/A não tem veredito) e corrigir o **motivo**, que dizia "o sinal depende do pneu" também sem inversão: PUSH e LOOSE juntos, ou NEUTRO em algum ponto, dão "o sinal depende do pneu"; um só sinal misturado com N/A dá "N/A em parte da varredura (sem inversão de sinal)". `texto_veredito` passa a mostrar `? NÃO CONCLUSIVO: <motivo>`. Nota na spec §7.6 item 3. O relatório do incremento 4 não é regenerado (é evidência da V4.1). (xi) acrescentado em 2026-10-23: `equilibrio.angulos_necessarios` usa uma grade de 401 pontos e a planilha usa 25 colunas de α; perto da saturação um lado pode dar N/A onde o outro acha o ângulo, mas nunca outra raiz. É diferença de resolução conhecida, não erro.
- **Rationale:** Cada escolha segue a spec aprovada, a literatura (Milliken §7.1 e §8.6; Gillespie cap. 6) ou a convenção do PAC2002 no help do Adams. O Python é o oráculo, e a planilha só vale se reproduzir o resultado dele em casos de teste (TC-WB41-004 a 006), que são rotulados como teste. A robustez ao pneu fora da planilha evita 54 análises completas em fórmulas e é a saída prevista pela spec. A tabela de troca é grade de exibição e não meta porque não há limiar registrado (spec §9, item 10). A derivada de um lado é o ajuste de menor custo: uma fórmula, sem ramo novo, e fora do caso h8 só muda por O(h²).
- **Evidence:** Suíte inteira (`uv run python -X utf8 tools/rodar_testes.py`, 2026-10-22, Excel via COM, log em `build/verificacao-ultima.md`, fora do Git), todos os itens PASS: pneu 43/43, oráculos 5/5, suspensão 54/54, cinemática 76/76, hardpoints 35/35, equilíbrio 28/28, equilíbrio linear 18/18, V4.0 nomes e dados 4/4, V4.1 estrutura e CA-07 (TC-WB41-001 e 002) 2/2; mutação 25/25 do pneu, 6/6 do equilíbrio e 5/5 da planilha do equilíbrio; autoteste do comparador 15/15; CA-07 sem diferença para a V2.4 (347 fórmulas), a V3.0 (387), a V4.0 (387 fórmulas e 698 nomes) e a V4.1 (117569 fórmulas e 1145 nomes), e a viva da V3.0 igual à referência fora das entradas; versão do `00_README` A3 igual à do nome em todas as planilhas de `excel/`; `tests/test_workbook.py` 19/19, `tests/test_workbook_suspensao.py` 15/15, `tests/test_workbook_v4_0.py` 2/2 e `tests/test_workbook_v4_1.py` 5/5 (TC-WB41-003 a 006). No LibreOffice (`DDS_RECALC=libreoffice`), os mesmos quatro scripts de planilha: 19/19, 15/15, 2/2 e 5/5. Equilíbrio linear 18/18 depois da troca do TC-EQ-034 (a central trocada de volta temporariamente faz o TC-EQ-034 falhar: 2,04e-3 > 1e-3). Relatório `docs/v4-1/inc4-equilibrio-na-planilha.md` (gerado por `tools/relatorio_inc4.py`) e medição do portão `docs/v4-1/inc4-viabilidade-tabela-de-troca.md`; help do Adams 2024.1 PAC2002, pp. 82-83 (faixas de validade e limitação); Milliken §7.1 e §8.6; Gillespie cap. 6. Estes testes mostram que a planilha reproduz o Python nos casos de teste; não validam o carro.
- **Assumptions:** O caso da planilha é demonstrativo (T09/E03; pneu provisório do TTC, EDR-038; geometria sintética); nenhum resultado aqui é do carro (EDR-022). A planilha mostra a robustez ao pneu apenas como remissão ao relatório, e o relatório vale para as entradas do momento em que foi gerado. Os tempos de recálculo medidos variam de execução para execução (relatório, seção 7).
- **Consequences:** `excel/FSAE_EV_Suspension_Fase1_V4_1.xlsx` passa a ser a planilha de referência do equilíbrio, gerada da tag `v4.0` por `python/gerar_v4_1.py`; a viva da equipe continua a V3.0 até o usuário decidir a troca (EDR-051, EDR-058). A `10_TIRE` da V4.1 mostra valor limitado onde a V3.0 e a V4.0 mostravam N/A (EDR-056 já tinha previsto esse alinhamento). O incremento 5 em diante parte da V4.1. O EDR-056 recebe uma nota sobre o κ, e o EDR-057 uma nota sobre o rótulo novo do deslocamento e a derivada de um lado.
- **Affected_Artifacts:** `excel/FSAE_EV_Suspension_Fase1_V4_1.xlsx`; `python/aba_equilibrio.py`; `python/gerar_v4_1.py`; `python/caso_planilha.py`; `python/equilibrio_linear.py`; `data/nomes_V4_1.csv`; `tools/comparar_planilhas.py`; `tools/rodar_testes.py`; `tools/relatorio_inc4.py`; `docs/v4-1/inc4-equilibrio-na-planilha.md`; `docs/v4-1/inc4-viabilidade-tabela-de-troca.md`; `docs/registro-de-versoes-V4_1.md`; `docs/registro-de-versoes-V4_1-celulas.md`; especificação da V4.0 (§6, §7.4 h7, §7.6 item 4); CLAUDE.md.
- **Affected_Tests:** TC-WB41-001 a TC-WB41-006; TC-EQ-034 (h8); mutação da planilha do equilíbrio (5 mutantes).
- **Dependencies:** EDR-004, EDR-013, EDR-022, EDR-036, EDR-038, EDR-044, EDR-050, EDR-055, EDR-056, EDR-057, EDR-058, EDR-059.
- **Approval_Conditions:** O usuário confere o relatório do incremento 4 (`docs/v4-1/inc4-equilibrio-na-planilha.md`), em especial a seção 5 (robustez ao pneu) e a seção 6 (tabela de troca). **Cumprida em 2026-10-22:** o usuário conferiu o relatório e aprovou ("Conferi o relatório e aprovo"). Os itens PENDING_CONFIRMATION do item 8 continuam pendentes: a aprovação do registro não os decide.
- **Reopening_Criteria:** O usuário discorda de alguma escolha ao conferir o relatório; pneu real (R60A) ou OptimumTire; limiar de custo definido pela equipe (spec §9, item 10); troca da viva para a V4.1.
- **Related_Decisions:** EDR-004, EDR-013, EDR-022, EDR-044, EDR-051, EDR-055, EDR-056, EDR-057, EDR-058, EDR-059.
- **Source_Conversation_or_Document:** Conversa de 2026-10-21 (plano do incremento 4; "Autorizo tudo"; item 7 derivado do SUS-404); conversa de 2026-10-22 (portão da Task 4: tamanho da tabela de troca; κ, `13_VALIDATION`, μ efetivo, h3 e h8); plano e ledger do incremento 4; help do Adams 2024.1 PAC2002, pp. 82-83.

### EDR-061 — Processo de metas e coerência (V4.2)

- **Date:** 2026-10-23
- **Status:** APPROVED (2026-10-23)
- **Context:** O incremento 5 da V4.2 (plano `docs/superpowers/plans/2026-10-23-v4-2-inc5-metas-e-coerencia.md`; spec `docs/superpowers/specs/2026-10-20-v4-0-metas-equilibrio-design.md`, §4, §5, §8.2 e §10) leva à planilha o processo comum de metas: a ficha, os quatro grupos de estados e a coerência entre fichas. A 03_TARGETS tinha cinco metas TBD (TARGET-001 a 005) e nenhum campo de papel, alavanca ou coerência. O usuário aprovou o plano e as autorizações 1 a 5 em 2026-10-23. O oráculo é `python/metas.py` (EDR-004: o Python confere a planilha).
- **Question:** Como a planilha registra o papel, a alavanca e a coerência de cada meta sem inventar valor nem peso?
- **Alternatives:** (a) colunas de ficha na 03_TARGETS, aba de listas com relações de fonte declarada e estado de coerência por fórmula; (b) ficha só em documento fora da planilha; (c) coerência calculada só no Python.
- **Decision:** (a).
  1. **IDs de meta (autorização 1):** TARGET-006 "Gradiente de subesterço K (SUS-1001)" e TARGET-007 "Comportamento no limite: push/loose e C_N (SUS-1004)", ambos TBD. Nenhum outro ID é criado.
  2. **Colunas novas da 03_TARGETS (H:Q, mais as auxiliares ocultas R:U) e as linhas 10 e 11** para as duas metas novas; as notas A11 e A12 descem para A14 e A15. H Papel, I Alavanca, J Congelamento, K Valor atual do modelo, L Pior origem da grandeza, M Compromisso declarado, N EDR do compromisso, O Coerência, P Ficha, Q Objetivo atendido. Entradas têm nome `ent_03_*`; resultados, `res_03_*` e `res_14_*` (75 nomes novos em `data/nomes_V4_2.csv`).
  3. **Vocabulários fechados:** Papel {META, CONSEQUÊNCIA, TBD}; ciclo de vida da meta (Guia G.1) {TBD, OPEN, PROPOSED, APPROVED, FROZEN, STALE}; congelamento {F0 a F4} (EDR-034); coerência {COERENTE, COMPROMISSO DECLARADO, CONFLITO, NÃO AVALIÁVEL}; fonte da relação {L, E, M}. Listas na 23_LISTAS com nome definido (`Lista_Papel`, `Lista_Ciclo_Meta`, `Lista_Congelamento`, `Lista_Coerencia`) e validação de dados nas entradas. A comparação é exata (maiúsculas contam): na planilha, `EXACT`.
  4. **Estado de coerência (decisão 4 do plano; a primeira regra que bate decide):** (i) campo fora do vocabulário: `CONFLITO: <campo> fora do vocabulário`; (ii) Papel = META e outra META na mesma alavanca: `CONFLITO: sobredeterminação (<alavanca>; escolha qual manda)` (spec §5, itens 1b e 2); (iii) Papel = TBD ou Target = TBD/vazio: `NÃO AVALIÁVEL: meta sem valor ou papel (TBD)`, extensão do NÃO AVALIÁVEL da spec §4.4 a meta sem valor, porque `COERENTE` numa meta vazia diria "ok" onde nada foi avaliado (spec §5, item 8); (iv) compromisso preenchido: com EDR no formato `EDR-ddd`, `COMPROMISSO DECLARADO`; sem EDR ou fora do formato, `CONFLITO: compromisso sem EDR` (spec §5, item 1c); (v) senão, `COERENTE (regras avaliadas: vocabulário e sobredeterminação)`. Texto final: `<estado> · <pior origem da grandeza>`. O efeito no objetivo, a malha fechada e o custo ficam para o incremento 7 (spec §10). Que o EDR citado existe e está num dos estados aceitos (`viva.EDR_ACEITOS`: APPROVED, IMPLEMENTED ou VERIFIED) é conferido fora da planilha (`tools/conferir_viva.py` e o TC-WB42-001), porque uma cópia do status na planilha envelheceria sem aviso. Pior coerência no 14_DASHBOARD (linhas 49 a 51): CONFLITO > NÃO AVALIÁVEL > COMPROMISSO DECLARADO > COERENTE, e o contador de compromissos declarados.
  5. **Alavanca por relação, não digitada (decisão 5):** a coluna I é fórmula sobre a tabela de relações da 23_LISTAS (uma fonte só, spec §5 item 8). Alavancas: TARGET-001 mola dianteira; 002 mola traseira; 003, 006 e 007 distribuição de rolagem λ_f (barras); 004 geometria dianteira (anti-dive); 005 geometria traseira (anti-squat). A regra "com meta de K ou de limite, o λ_f passa a CONSEQUÊNCIA" (spec §5, item 2) sai assim da regra geral de sobredeterminação, sem caso especial.
  6. **Fonte de cada relação (spec §5, item 8):** relação sem fonte não existe; ausência de linha é "não avaliado", nunca "ok". L = livro e página conferidos na imagem do PDF (`references/pdf/`, 2026-10-23): Gillespie p. 214, Milliken §7.1 p. 283-286 e Milliken p. 313-315. E = EDR existente e APPROVED (nenhuma relação E na V4.2). M = nome do resultado e nome da entrada da alavanca, e a entrada tem de ser raiz do resultado no grafo de fórmulas (`raizes.Grafo`). São sete relações M e três L. Prefixo REL- não foi criado; a numeração é interna.
  7. **Valores iniciais (decisão 6; nenhum inventado):** Papel TBD nas sete fichas; ciclo de vida OPEN nas cinco atuais e TBD nas duas novas; congelamento F0; Target TBD; Owner TBD; compromisso, EDR do compromisso e objetivo vazios (TBD). Coerência inicial das sete: NÃO AVALIÁVEL.
  8. **Fichas completas** em `docs/metas/TARGET-001.md` a `TARGET-007.md` e o processo em `docs/metas/README.md`. As páginas de livro só aparecem onde a fonte L as confere; nas outras fichas as equações vêm do Engineering Standard e o texto diz que a página não foi reconferida.
  9. **Fórmulas novas (autorização 4):** famílias G1 a G6 (alavanca, valor atual e pior origem, vocabulário, outras METAs na alavanca, coerência, dashboard): 58 fórmulas novas, 117627 no total. G3, G4 e o formato do EDR usam `EXACT`/`SUMPRODUCT` (e não `MATCH`, `COUNTIFS` e `--MID` sozinhos), para a planilha reproduzir o oráculo exato.
  10. **Alterações em células existentes (autorização 5 (c) e (e)):** 03_TARGETS A3, A11 e A12 e as notas que descem para A14 e A15; 00_README A3 e a linha 22 do 15_CHANGELOG. A lista completa está em `docs/registro-de-versoes-V4_2-celulas.md` (gerado) e resumida em `docs/registro-de-versoes-V4_2.md`.
- **Rationale:** Cada regra segue a spec aprovada e o conselho de 5 lentes que a baseou (§5). `COERENTE` só aparece quando as regras avaliadas foram de fato avaliadas; sem valor ou papel o estado é NÃO AVALIÁVEL. Alavanca por relação evita duas fontes para o mesmo fato. Aprovar um ID ou uma regra não valida a equação (CLAUDE.md).
- **Evidence:** Plano do incremento 5 (decisões 4 a 6, autorizações 1, 2 e 4); relatórios das tarefas 3 e 4 (`.superpowers/sdd/2026-10-23-v4-2-inc5-metas-e-coerencia/`, fora do Git); conferência das três páginas L na imagem do PDF (2026-10-23, task-3-report). Testes: `tests/test_v4_2.py` (TC-WB42-001 a 003) e `tests/test_workbook_v4_2.py` (TC-WB42-006, no Excel). Registrada a suíte inteira de 2026-10-27 sobre o commit 9cb19cf (cópia da V4.2 para `excel/`; `build/verificacao-ultima.md`): todos os itens PASS no Excel, com `test_workbook_v4_2.py` 2/2.
- **Assumptions:** Toda meta é TBD; o caso da planilha é demonstrativo e nenhum resultado é do carro (EDR-022). O significado de Papel e de Fonte na 23_LISTAS é texto novo da V4.2 (o Guia define só o ciclo e o F0 a F4, e a spec define a coerência).
- **Consequences:** A 03_TARGETS passa a ter sete fichas com coerência calculada. A 22_CADEIA, etapa 8, diz que a ficha de meta "ainda não existe nesta planilha", o que a V4.2 torna falso; a célula é existente e fora da autorização 5, e fica como pendência com o usuário (`docs/registro-de-versoes-V4_2.md`).
- **Affected_Artifacts:** `python/metas.py`; `python/aba_metas.py`; `python/gerar_v4_2.py`; `data/nomes_V4_2.csv`; `docs/metas/`; `docs/registro-de-versoes-V4_2.md`; `docs/registro-de-versoes-V4_2-celulas.md`; planilha V4.2 (03_TARGETS, 23_LISTAS, 14_DASHBOARD); especificação da V4.0 (§7.6); CLAUDE.md.
- **Affected_Tests:** TC-WB42-001, TC-WB42-002, TC-WB42-003, TC-WB42-006.
- **Dependencies:** EDR-004, EDR-005, EDR-007, EDR-022, EDR-034, EDR-058, EDR-059, EDR-060.
- **Approval_Conditions:** —
- **Reopening_Criteria:** A equipe define a lista de objetivos ou valores-alvo (as regras de coerência podem pedir extensão); uma página L não se confirma; limiar de custo definido por EDR; incremento 7 (efeito no objetivo e malha fechada).
- **Related_Decisions:** EDR-004, EDR-005, EDR-034, EDR-058, EDR-059, EDR-060, EDR-062, EDR-063.
- **Source_Conversation_or_Document:** Conversa de 2026-10-23 (plano do incremento 5; "Aprovo o plano e as autorizações 1 a 5 como recomendadas. Pode executar por subagentes."); especificação da V4.0, §4, §5 e §8.2.

### EDR-062 — Projeto T11: Origens e prefixo D16

- **Date:** 2026-10-23
- **Status:** APPROVED (2026-10-23)
- **Context:** O projeto atual é o T11 (usuário, 2026-10-22), e a planilha ainda não tem dado do T11: os dados que existem são do TX/E05 e do T09/E03. A lista Origens e o prefixo "DEMONSTRATIVO · " do D16 (K e veredito no limite, 16_EQUILIBRIO B188 e B189) ainda tratavam o TX como o carro do projeto (EDR-012, nota de 2026-10-22). O TX/E05 passa a ser o carro anterior e o T09/E03 segue só como referência histórica.
- **Question:** Como a planilha rotula a origem de um dado quando o carro do projeto é o T11 e ainda não há dado dele?
- **Alternatives:** (a) manter 6 rótulos nas mesmas posições e trocar os dois primeiros; (b) uma sétima posição na lista (obrigaria a reescrever todas as fórmulas de pior origem); (c) manter `● Dado do TX`.
- **Decision:** (a).
  1. **Lista Origens (00_README A43:A48):** posição 1 `● Dado do TX` passa a `● Dado do T11` (medido no T11 ou em documento do projeto T11); posição 2 `◐ Dado do T09` passa a `◐ Dado de outro carro (TX, T09)` (valor do TX/E05 ou do T09/E03; o carro vai na Fonte). As posições 3 a 6 não mudam. Todas as fórmulas de pior origem usam o índice na lista (`IFERROR(MATCH(...,Origens,0),6)`, com 6 = `? A confirmar`) e as cores usam o símbolo; com 6 posições nenhuma fórmula muda. TX e T09 são, os dois, "não é o carro" para o T11; a diferença fica na Fonte.
  2. **Duas substituições diferentes, nunca misturadas:** (a) **dado** (célula de Origem com valor e a coluna oculta H): `● Dado do TX` e `◐ Dado do T09` viram `◐ Dado de outro carro (TX, T09)`, em 32 células (05_VEHICLE 16 e 06_SUSPENSION 16 na planilha da V4.2); ninguém vira `● Dado do T11` por mapa, porque o T11 ainda não tem dado; (b) **regra** (texto explicativo e o literal do D16): `● Dado do TX` passa a `● Dado do T11`. Só o T11 tira o prefixo "DEMONSTRATIVO · ". O 04_DECISION_REGISTER e o 15_CHANGELOG ficam como estão (registro histórico).
  3. **Python do D16:** `equilibrio.texto_veredito` e `equilibrio_linear.texto_k` ganham `origem_do_carro: str = origens.T11` (só por nome). Quem testa a V4.1 (`tests/test_workbook_v4_1.py`, `tools/relatorio_inc4.py`, testes puros que esperam o TX) passa `origens.TX_V41`. `raizes` e `aba_equilibrio.pior_origem_de_valores` ganham `lista=` para receber `origens.ORIGENS_V42`.
  4. **Alterações em células existentes (autorização 5 (a), (b), (d) e (e)):** os 32 dados acima; 00_README A43, B43, E43, A44, B44 e E44 (lista e significado), A49 (regra); 14_DASHBOARD A40, 16_EQUILIBRIO A2, 20_EQ_TROCA A2 e 22_CADEIA A2 (textos que explicam a Origem); **fórmulas existentes 16_EQUILIBRIO B188 (K) e B189 (veredito): só o literal `"● Dado do TX"` do `EXACT` passa a `"● Dado do T11"`, nada mais nelas**; 21_COBERTURA D12 (emenda da h7, texto da spec §7.4 linha 7, deferida do incremento 4; a coluna D é a "Planilha", e a F12, que é fórmula, não muda); 00_README A3 (V4.2) e 15_CHANGELOG linha 22. Em todas, o antes e o depois estão em `docs/registro-de-versoes-V4_2-celulas.md`. Total: 55 células existentes (32 de dado, 8 do 00_README, 5 da 03_TARGETS do EDR-061, 3 da 16_EQUILIBRIO, 3 do 15_CHANGELOG, 1 do 14_DASHBOARD, 1 da 20_EQ_TROCA, 1 da 22_CADEIA e 1 da 21_COBERTURA).
  5. **Rótulo antigo colado na viva** (alguém cola `● Dado do TX` de outra planilha): a validação de dados recusa na digitação; colado, o `MATCH` falha e conta como `? A confirmar` (o pior), nunca como dado do T11 (TC-WB42-005).
- **Rationale:** Manter 6 posições é a opção que muda menos fórmula (nenhuma de pior origem), e a distinção entre carros fica onde já estava, na Fonte. Separar dado e regra impede que um dado do TX seja promovido a dado do T11 por substituição de texto.
- **Evidence:** Plano do incremento 5 (decisões 1 e 2, autorização 5); `tests/test_v4_2.py` (TC-WB42-001 e 002) e `tests/test_workbook_v4_2.py`; `test_equilibrio.py` 28/28 e `test_equilibrio_linear.py` 18/18 com as asserções estendidas. A equivalência por valor com a V4.1 e o TC-WB42-005 passam na suíte inteira de 2026-10-27 sobre o commit 9cb19cf (cópia da V4.2 para `excel/`; `build/verificacao-ultima.md`): todos os itens PASS no Excel, com `test_workbook_v4_2.py` 2/2.
- **Assumptions:** Freio dentro da roda e motor no chassi, atrás (usuário, 2026-10-19), foram ditos antes de o T11 ser informado: confirmar se valem para o T11 (EDR-048). Os dados da planilha continuam do TX/E05 e do T09/E03.
- **Consequences:** O que era "● Dado do TX" aparece como "◐ Dado de outro carro (TX, T09)" e conta na pior origem como dado que não é do carro; o K e o veredito seguem com o prefixo DEMONSTRATIVO até todas as origens serem `● Dado do T11`. A viva da V4.1 no Drive precisa do mapa de rótulos para migrar (EDR-063).
- **Affected_Artifacts:** `python/origens.py`; `python/gerar_v4_2.py`; `python/equilibrio.py`; `python/equilibrio_linear.py`; `python/raizes.py`; `python/aba_equilibrio.py`; `tests/test_workbook_v4_1.py`; `tools/relatorio_inc4.py`; planilha V4.2; `docs/registro-de-versoes-V4_2-celulas.md`; CLAUDE.md.
- **Affected_Tests:** TC-WB42-001, TC-WB42-002, TC-WB42-005; os testes da V4.1 que esperam o TX (passam `origens.TX_V41`).
- **Dependencies:** EDR-012, EDR-022, EDR-035, EDR-058, EDR-060.
- **Approval_Conditions:** —
- **Reopening_Criteria:** O T11 passa a ter dado medido (rótulo `● Dado do T11` em uso); a equipe pede uma sétima categoria; mudança do carro do projeto.
- **Related_Decisions:** EDR-012, EDR-035, EDR-058, EDR-060, EDR-061, EDR-063.
- **Source_Conversation_or_Document:** Conversa de 2026-10-22 (projeto T11) e de 2026-10-23 (plano do incremento 5, decisões 1 e 2; "Aprovo o plano e as autorizações 1 a 5 como recomendadas.").

### EDR-063 — Viva da equipe no Drive: conferência, retrato por nome e troca a cada versão

- **Date:** 2026-10-23
- **Status:** APPROVED (2026-10-23)
- **Context:** Desde 2026-10-22 a planilha viva da equipe é a cópia da V4.1 no Google Drive da equipe (`T11 - Tupã\2. Projeto\Mecanica\Suspensao\Documentacao\Planilha DDS`), e o responsável pela planilha e pelos retratos `dados:` é o usuário (EDR-058, nota de 2026-10-22). O EDR-051 (item 2) tratava a V3.0 de `excel/` como a viva, e o EDR-058 (item 6) previa o retrato como arquivo. Nenhuma das duas coisas vale mais. O usuário deu a diretriz em 2026-10-23: a cada versão terminada, o arquivo do Drive passa a ser o da versão mais recente e os dados preenchidos se mantêm.
- **Question:** Como o repositório confere, registra e migra a viva sem gravar no Drive e sem que a suíte dependa de um arquivo que muda sem commit?
- **Alternatives:** (a) conferência informativa fora do resumo da suíte, retrato em JSON por nome e migração por ferramenta; (b) a viva dentro da suíte como critério de aprovação; (c) retrato como cópia do .xlsx.
- **Decision:** (a). Revê o EDR-051 item 2 e o EDR-058 item 6.
  1. **CA-07 "viva × referência" da suíte:** deixa de olhar `excel/FSAE_EV_Suspension_Fase1_V3_0.xlsx` como viva e passa a verificar que esse arquivo é igual (SHA-256) ao arquivo da tag `v3.0`, no resumo.
  2. **A viva do Drive é uma seção informativa do log**, fora do resumo: a suíte verifica o repositório, e a viva muda sem commit (o mesmo commit daria resultados diferentes). Ela é conferida contra a referência da **versão dela**, lida na 00_README A3 (V4.1: tag `v4.1`; V4.2: tag `v4.2` ou, antes da tag, `excel/`). Sem o Drive montado, a seção diz "NÃO EXECUTÁVEL", sem falha.
  3. **`tools/conferir_viva.py`** dá o mesmo veredito com código de saída (0 viva fiel, 1 diverge, 3 não lida) e roda antes de todo retrato e de toda troca. Desde a V4.2, todo EDR citado nas fichas de meta tem de existir e estar num dos estados de `viva.EDR_ACEITOS` (APPROVED, IMPLEMENTED ou VERIFIED) no registro. Rodar a conferência antes da troca é procedimento da Task 8; a `migrar_viva` não a chama. Arquivo ausente, de 0 byte (placeholder "só online" do Drive), bloqueado ou Drive desmontado dão código 3: nunca PASS.
  4. **Retrato `dados:`** é `data/viva/retrato-viva.json` (dados por nome, valores com tipo, SHA-256 e versão da viva), e não o .xlsx. Com a conferência dando 0, viva = referência da tag + entradas, então o JSON e a tag reconstroem a viva; o .xlsx (3,2 MB) inflaria o Git a cada retrato, e o Drive já guarda o histórico do arquivo. `tools/retrato_viva.py` só grava se a conferência der 0 e recusa saída em `excel/`, no Drive e por cima da própria viva (código 2).
  5. **Troca por versão:** `tools/migrar_viva.py` leva os dados da viva para uma cópia da versão nova pelo nome, com o mapa de rótulos (V4.1 para V4.2: `origens.MAPA_DADO_V41_V42`, EDR-062). Dado da equipe é o valor da viva diferente da referência da versão dela, depois de mapear os rótulos nos dois lados. Se a versão nova também mudou a célula, é conflito: listado, nunca sobrescrito. Célula alterada fora dos nomes de dado, ou objeto não migrável (comentário, hiperlink, imagem, gráfico), é erro (código 2). Viva mais nova que o destino: recusada, código 2 (migrar para trás perderia dados). Destino (`--para`) dentro da pasta do Drive: recusado, código 2. A troca no Drive é um passo à parte, feito depois do merge e da tag (Task 8 do plano), com a conferência antes.
  6. **Regras gerais das ferramentas:** só leitura do original (sempre uma cópia em pasta temporária); nunca salvam nem recalculam a viva ou a referência; nunca pelo LibreOffice (remove as aspas das abas iniciadas por dígito); nada é gravado no Drive.
  7. **Medição do recálculo da V4.1** (`tools/medir_recalculo.py`, relatório `docs/v4-2/medicao-recalculo-v4-1.md`): dois cenários no Excel, cada um numa cópia nova e numa instância nova: A) arquivo da tag (sem valores em cache, com `fullCalcOnLoad`), mediana 10,98 s (Abrir 8,10 s); B) arquivo já salvo pelo Excel, como a viva, mediana 2,64 s. A ferramenta confere que não sobra processo do Excel.
- **Rationale:** A suíte precisa dar o mesmo resultado para o mesmo commit; por isso a viva fica de fora do resumo. O JSON por nome é o formato menor que reconstrói a viva, e a migração por nome com mapa de rótulos cumpre a diretriz sem sobrescrever dado da equipe.
- **Evidence:** Plano do incremento 5 (decisão 3); `tests/test_v4_2.py` TC-WB42-004 (4/4 do script) e relatórios das tarefas 5 e 6 (`.superpowers/sdd/2026-10-23-v4-2-inc5-metas-e-coerencia/`, fora do Git); `conferir_viva` real com código 0 sobre a viva do Drive (SHA do Drive inalterado, tarefa 5); `docs/v4-2/medicao-recalculo-v4-1.md`. Registrada a suíte inteira de 2026-10-27 sobre o commit 9cb19cf (cópia da V4.2 para `excel/`; `build/verificacao-ultima.md`): todos os itens PASS no Excel. O primeiro retrato `dados:` e a troca da viva são passos de depois do merge.
- **Assumptions:** O Drive monta como `H:` e o arquivo é lido por cópia; o responsável pela planilha é o usuário. A medição é de uma máquina e de três execuções por cenário e varia entre execuções.
- **Consequences:** A suíte deixa de depender da viva. A cada versão, o ciclo é: conferir a viva, retratar, migrar para a versão nova, o usuário troca o arquivo no Drive. Pendência (ledger da tarefa 5): a `Referencia("V4.3")` precisa nascer com `confere_edr=True`, senão a viva da V4.3 deixa de ter os EDRs conferidos.
- **Affected_Artifacts:** `python/viva.py`; `tools/conferir_viva.py`; `tools/retrato_viva.py`; `tools/migrar_viva.py`; `tools/medir_recalculo.py`; `tools/comparar_planilhas.py`; `tools/rodar_testes.py`; `data/viva/retrato-viva.json` (gerado no primeiro retrato); `docs/v4-2/medicao-recalculo-v4-1.md`; CLAUDE.md.
- **Affected_Tests:** TC-WB42-004; CA-07 (viva × referência) e a seção informativa da viva em `tools/rodar_testes.py`.
- **Dependencies:** EDR-044, EDR-051, EDR-058, EDR-062.
- **Approval_Conditions:** —
- **Reopening_Criteria:** O Drive muda de local ou de formato; a equipe passa a editar a viva fora do Excel; conflito de migração que a regra não resolve.
- **Related_Decisions:** EDR-044, EDR-051, EDR-058, EDR-061, EDR-062.
- **Source_Conversation_or_Document:** Conversa de 2026-10-23 (diretriz "a cada versão que terminarmos, o arquivo no drive precisa ser alterado para a mais recente e os dados preenchidos devem se manter"; plano do incremento 5, decisão 3 e autorização 2); nota do EDR-058 de 2026-10-22.

### EDR-064 — Método do MMM em raio fixo e da escada de hipóteses no Python (incremento 6)

- **Date:** 2026-10-28
- **Status:** VERIFIED (2026-11-11, suíte única do incremento 8: `docs/migracao/verificacao-inc8-excel.md` e `verificacao-inc8-excel-v43.md` (Excel) e `verificacao-inc8-libreoffice.md` e `verificacao-inc8-libreoffice-v43.md` (LibreOffice)). APPROVED pelo usuário em 2026-10-28 (revisão no item 5, com três decisões revistas: 1.3, 2.3 e 2.6). VERIFIED ≠ validado fisicamente.
- **Context:** A spec base (§7.5) pede uma escada de modelos: o Python na configuração da planilha, depois uma hipótese por vez, para medir quanto cada simplificação da planilha pesa. O usuário decidiu em 2026-10-27 que o incremento 6 é só Python: não sai planilha nova e nenhuma fórmula muda. O método está no adendo `docs/superpowers/specs/2026-10-27-inc6-mmm-escada-design.md`. As decisões abaixo foram tomadas pelo controlador durante o plano e a execução, onde uma opção dominava, e **aguardam a revisão do usuário no PR**; não são aprovação do usuário.
- **Question:** Como medir, só em Python e sem número de carro, o efeito de cada hipótese da planilha sobre a saturação por eixo, o push/loose, o C_N e o K?
- **Alternatives:** (a) MMM em raio fixo parametrizado por A_Y, com a escada de hipóteses e sensibilidades por unidade; (b) grade β × δ como núcleo (spec base §8.1); (c) chaves 1/0 na planilha já neste incremento.
- **Decision:** (a). Os desvios do adendo A1 a A5 valem, com A1 corrigido pela decisão 1.
  1. **Decisões do plano (controlador):**
     1. As chaves da planilha já existem na V4.1 (h2, h3, h7, h8, h9). A variante "planilha" de cada hipótese é o `CasoEquilibrio` como a planilha o monta (campo `None` = hipótese desligada). `Hipoteses.planilha()` só escolhe as fórmulas da planilha. A variante Python de uma hipótese cuja chave está desligada no caso não liga nada, devolve o mesmo resultado e traz `motivo = "hipótese desligada no caso (<campo>)"`. Corrige o desvio A1 do adendo.
     2. O MMM exige `raio_m`. Sem ele, `trim`, `limite`, `ponto` e `sensibilidade` lançam `ValueError`. Os testes usam R = 8,5 m, rotulado "sintético de teste". O relatório usa o R da planilha; se estiver vazio, sai com código 3 e a mensagem "informe --raio", e com `--raio` escreve o valor e a origem dada (`--origem-raio`). Nenhum R é escolhido pelo código.
     3. Saturação por eixo nas variantes acopladas: além de T não existe trim, então o a_y de saturação do eixo que não satura não tem definição física. Nas desacopladas, os dois `ay_sat_*` saem por bisseção por eixo. Nas acopladas, o eixo que satura tem `ay_sat = T` e o outro sai `None`, com `motivo_sat = "acoplado: além de T não há trim"`. É NEUTRO quando a folga do outro eixo em T é ≤ (força exigida dele por m/s²) × `resolucao_ms2`, o equivalente em força de |S_r − S_f| ≤ R do `analise_par`.
     4. Hipótese 12 (jacking): o Python não tem modelo de jacking (o EDR-053 só existe em texto) e o jacking não muda a soma das Fz, só a altura e o camber. A sensibilidade passa a ser por 10 mm de altura do CG (`cfg.cg_height`); o camber já é coberto pela hipótese 4. Corrige o §4.3 do adendo.
     5. h_cp só por sensibilidade: `Hipoteses.h_cp_m` é `None` por padrão e deixa a parcela D·h_cp/L fora (sem dado). Só `sensibilidade(..., "h_cp", passo)` a liga, e só com `transf_long="regime"`.
     6. Tolerância dos oráculos numéricos: cada teste usa a que ele mesmo justifica (resíduo do solver 1e-6 N; K relativo 1e-2, pelo passo finito). Oráculo que falha para o implementador, que reporta; a tolerância nunca é afrouxada nem o resultado ajustado.
  2. **Decisões da execução (controlador, uma por linha do ledger):**
     1. TC-MMM-001 roda o oráculo de ângulo pequeno com R = 1e6 m, não com 8,5 m: na cinemática exata o oráculo só vale com R → ∞ (a roda interna difere em ≈ L·t/R², maior que 0,01 rad a 8,5 m). O efeito de R finito fica com o TC-MMM-008.
     2. O pneu de brinquedo do TC-MMM-002 é uma lei com patamar; a tanh fica no TC-MMM-007 como caso de "pico na borda" (a tanh não tem pico dentro da grade de α, e o `capacidade_eixo` devolve N/A). O oráculo T = μ·g com NEUTRO usa R grande, porque o cos δ_ref da hipótese 3 faz PUSH a 8,5 m.
     3. TC-MMM-004 mantém o caso do plano em 0,05 g (relativo 1e-2; medido 7,7e-3). O segundo caso (rolagem mais rígida na frente) é afirmado só em 0,0125 g; em 0,05 g (5,8 %) fica informativo. A tolerância não mudou.
     4. As comparações MMM × `analise_par` (TC-MMM-006 e o degrau 1) usam a mesma grade de α (`n_alfa=401`) e `passo_g=0.01`, porque com `n_alfa=25` a diferença de ≈ 3e-3 m/s² é da grade e o degrau 1 quer isolar o método. A diferença de grade fica fora da escada.
     5. O veredito desacoplado usa |S_r − S_f| ≤ `resolucao` (a regra do `analise_par`); a regra da folga da decisão 3 vale só nas acopladas.
     6. (Revisto na revisão final, 2026-10-28.) No caminho acoplado, a_y = A·cos β e a_x = −A·sen β valem SEMPRE; o desacoplado (a planilha) usa a_y = A. Antes, a rotação só entrava com `fx_exigido="balanco"` com tração ativa ou `transf_long="regime"`, o que fazia os degraus mudarem de física conforme a hipótese e misturava o efeito da hipótese com o da rotação. Parâmetro do trim: A = V²/R (o `A_Y` do trim, o que a aero e a resistência usam, V² = A·R); a aceleração lateral do carro é a_y = A·cos β, e a transferência lateral de carga e o camber seguem a_y (a downforce segue A; `equilibrio.cargas_rotacionadas`, função acrescentada). Para o efeito ser o da hipótese e não o do método, o degrau 2 ganhou a linha de controle `planilha (acoplado)`: as hipóteses da planilha resolvidas pelo mesmo Newton 2-D com a mesma rotação. O Δ das linhas acopladas é contra ela; o Δ da linha de controle é contra a `planilha` e mede o viés do método e da rotação. Medido no caso `base` do TC-ESC-002 (sintético de teste): T da planilha 14,418327 m/s² e da linha de controle 14,419715 m/s² (Δ = +1,39e-3 m/s², ≈ 1e-4 em termos relativos); sem a rotação o viés do método era de +1e-5 a +4,5e-5 m/s². O arrasto D entra inteiro no eixo x do carro; a componente lateral D·sen β, que ele teria no eixo y porque a velocidade faz o ângulo β com o carro, fica fora (2ª ordem em β, e D é uma fração pequena de m·A).
     7. O TC-MMM-007 estendido usa pneu com LMUY = 0,6 (sintético de teste): com o pneu cheio o carro-base não satura até 2 g, e com 0,5 o travado falha.
     8. A parcela ΔFz de `transf_long="regime"` não tinha check: o TC-MMM-007 confere, no teste, ΔFz_traseira = (m·a_x·h + D·h_cp)/L (com `h_cp_m` `None` e não `None`) e a conservação de ΣFz.
     9. (Justificativa corrigida na revisão final, 2026-10-28.) O TC-ESC-001 compara |ay_sat − S| ≤ 2·`resolucao_ms2`. A justificativa anterior ("soma das incertezas declaradas") era falsa: a bisseção do MMM tem tolerância `resolucao·1e-4`, e não uma incerteza igual à resolução. O que se sabe: os dois lados usam a mesma grade de α, que some na diferença; sobra o erro de A_Y. O `analise_par` interpola linearmente a folga m(a) entre linhas de passo h, e a raiz interpolada erra por no máximo |m''|/(8·|m'|)·h² (erro da interpolação linear); a curvatura m'' depende da carga e do pneu e não é conhecida, então não há cota rigorosa em função da resolução. **Achado sobre o `analise_par`:** a `resolucao_ms2` dele é |S_h − S_h/2| (grade refinada) e, num erro assintótico c·h², vale 3/4 do erro de S_h; o erro real de S_h é cerca de 4/3 da resolução que ele declara, isto é, a resolução declarada subestima o erro dele. Estimativa: (4/3 + 1e-4)·res. Adota-se 2·res (1,5 vez a estimativa) como cota empírica, não provada. Medido no TC-ESC-001, a razão |d_ay_sat|/res nos cinco casos e nos dois sentidos vai de 0,01 a 1,14, sempre abaixo de 4/3. O veredito e o C_N continuam exigidos iguais (o C_N com a folga equivalente em força, 2·res·|c_n|/Δsat). **A ciência do usuário é pedida no PR.**
     10. No TC-ESC-003 o sinal da sensibilidade de `cg_lateral` é comparado no referencial do carro (a do caso espelhado é negada), porque +10 mm no caso espelhado é −10 mm no carro.
     11. A linha `todas` também roda os dois sentidos e preenche `pior_sentido`, porque inclui a hipótese 7.
     12. O `test_escada` leva cerca de 6 min (o `analise_par` com `n_alfa=401` e passo de 0,01 g domina), aceito.
     13. O mutante 3 da mutação do MMM sobreviveu porque o sinal do C_N estabilizante estava duplicado em `mmm.py`. O arquivo passou a ter uma fonte só (commit 78ecf55). O mutante não foi enfraquecido nem os testes mudaram.
     14. O rótulo de origem e a marca "geometria sintética" ficam no relatório (`tools/relatorio_escada.py`), não nos `dataclass`. O `mmm.py` e o `escada.py` não conhecem a origem dos dados. Corrige o §3.3 do adendo.
  3. **Record_Status:** EDR-064 APPROVED (item 5); EDR-065 APPROVED em parte (regra do NEUTRO; a tolerância segue AWAITING_DECISION); EDR-066 APPROVED em princípio (troca no incremento 7, célula a célula com aprovação).
  4. **Limitações conhecidas:**
     - O K do trim é a tangente da curva de trim; o `parcelas_k` usa C_α em α_0. Os dois só coincidem com A_Y → 0. Com K grande, a comparação é afirmada perto de zero (decisão 2.3).
     - A varredura do `ponto` tem resolução de 0,05·G, então `n_raizes` é "pelo menos", e uma raiz colada ao descolamento pode escapar.
     - A rotação a_y = A·cos β, a_x = −A·sen β vale só no caminho acoplado (decisão 2.6); a planilha usa a_y = A. Desde a revisão do usuário (item 5.4), o efeito dela tem degrau próprio na escada (`planilha (acoplado)` contra `planilha (acoplado, sem rotação)`), separado do viés do método.
     - A cota do degrau 1 (2 × `resolucao_ms2`) é empírica, não provada, e a resolução que o `analise_par` declara subestima o erro dele (decisão 2.9). Não é uma tolerância física.
     - Precisão de T nas variantes acopladas: T é a última raiz da bisseção sobre "existe trim", e a dobra do Newton pode cair até ~`resolucao_ms2` antes do pico do eixo (medido no TC-ESC-002: margem de 0,46 N na linha 3, ≈ 0,004 m/s²). A precisão declarada de T acoplado é da ordem de `resolucao_ms2` (0,01 m/s²), e não a tolerância da bisseção (`resolucao·1e-4`). O limite acoplado só declara um eixo saturado se a margem dele em T for ≤ (força do eixo por m/s²) × `resolucao_ms2`; senão o resultado é N/A com motivo. A causa da falha do trim é estruturada (`Trim.causa`: "dominio", "dobra" ou None), e não depende do texto do motivo.
     - Com `--raio` num caso cuja planilha tem R vazio, a base `planilha` do relatório passa a ter a hipótese 3 (cos δ_ref) ligada, porque no Python o raio liga o cos δ_ref; a planilha de hoje, com R vazio, a tem desligada. O relatório avisa, e o Δ da linha `3` mede então só o cos δ do trim contra esse cos δ_ref.
     - O stability index tem o sinal do C_N estabilizante (positivo = estabilizante, carro estável); o Milliken usa o C_N do ISO, de sinal oposto.
     - O arrasto D entra inteiro no eixo x do carro; a componente lateral D·sen β fica fora do balanço lateral (2ª ordem em β).
     - Com `h_cp_m = None`, a hipótese 11 equivale a h_cp = 0; a sensibilidade de h_cp é "em torno de h_cp = 0" (o relatório diz isso).
     - Linha 10 (travado) com tração: o motivo "eixo R saiu do ramo ascendente" podia enganar; com o diferencial travado e tração ativa, o motivo passou a incluir o Fx e o κ por roda traseira no ponto da falha (o travado reparte o Fx pela cinemática e o Fx de cada roda reduz a Fy dela, pela elipse de atrito na linha `10` e pelo pneu combinado PAC2002 na `10+9b`; esse Fx pode tirar o eixo do ramo antes do pico, mas a causa não foi isolada: não se mediu o mesmo ponto sem o Fx). Medido no TC-ESC-002 com tração (sintético de teste): Fx de +2091 N (RL) e −2029 N (RR) em 0,05 g.
     - A faixa de busca da saturação (`ay_max_g`, padrão 2,0 g) é parâmetro de `degrau_1`, `degrau_2` e `sensibilidades` e do relatório (`--ay-max-g`), rotulada como varredura e não como dado do carro.
     - Os coeficientes combinados do `.tir` (deslizamento combinado) estão "não determinado": a linha `10+9b` usa o PAC2002 combinado como o `tire_model` o tem, sem validação física.
     - A sensibilidade de h_cp com `h_cp_m = None` usa −10 mm; o termo é linear em h_cp e a derivada não muda, mas vale "em torno de 0".
     - Com o caso da V4.2 e R = 8,5 m (sintético de teste do implementador), nenhum eixo satura até 2 g, então toda linha da escada sai N/A. Foi medido só nesse R. O relatório só tem números quando o usuário informa o raio (R) e o caso satura.
  5. **Revisão do usuário (2026-10-28, conversa de fechamento do incremento 6):**
     1. Aprovadas em bloco: 1.1, 1.2, 1.4 a 1.6, 2.1, 2.2, 2.4, 2.5, 2.7, 2.8 e 2.10 a 2.14.
     2. 2.9 (cota empírica 2·res no TC-ESC-001): aceita com ciência. O achado de que a `resolucao_ms2` do `analise_par` subestima o erro em cerca de 4/3 segue para o EDR-065 (faixa do NEUTRO).
     3. 2.3 revista: o TC-MMM-004 passa a um oráculo de convergência no 2º caso: a diferença relativa entre o K do trim (tangente) e o do `parcelas_k` (secante) é medida em 0,05, 0,025 e 0,0125 g, tem de cair com A_Y, e a extrapolação para A_Y → 0 tem de ficar dentro de 1e-2. Medido antes da troca: 5,83e-2 em 0,05 g e 4,58e-3 em 0,0125 g (queda de 12,7 vezes para A_Y quatro vezes menor, perto de O(A²)). Nenhuma tolerância é afrouxada.
     4. 2.6 revista: a rotação β passa a degrau próprio da escada. Medido: sem a rotação, o viés do método é de 1e-5 a 4,5e-5 m/s²; com ela, a linha de controle se afasta 1,39e-3 m/s² da `planilha`. Quase todo o "viés da linha de controle" era a simplificação a_y = A da planilha, e não o método. A escada passa a ser: `planilha` → linha acoplada sem rotação (viés só do método) → linha acoplada com rotação (efeito da simplificação a_y = A) → cada hipótese contra a linha com rotação. A rotação continua sem número de hipótese próprio.
     5. 1.3 revista: nas variantes acopladas, o `ay_sat` do eixo que não satura continua `None` (acima de T não existe trim, e um número ali seria a hipótese desacoplada da planilha, que já está na linha `planilha`), e o `Limite` ganha a folga desse eixo em T, em N e em fração da capacidade dele. A regra do NEUTRO das acopladas é decidida junto da do EDR-065.
     6. **Implementação da revisão (2026-10-28, por subagentes; diffs e testes conferidos pelo controlador):**
        - 2.3: TC-MMM-004, 2º caso, mede a diferença relativa d(A) em 0,05, 0,025 e 0,0125 g (o `k_trim` exige A > 0,01 g, passo da diferença central), exige queda monotônica e |d(0)| ≤ 1e-2, com d(0) do polinômio de 2º grau pelos três pontos. Richardson com a ordem observada foi descartado: com três pontos e a ordem tirada deles, o valor extrapolado é zero por construção e o oráculo não testaria nada. Medido: 5,83e-2; 1,51e-2; 4,58e-3; ordem observada 1,72; d(0) = 1,47e-3.
        - 2.6: `Hipoteses.rotacao_beta` (bool, padrão True; fora de `VARIANTES`, em `mmm.FORA_DE_VARIANTES` com `h_cp_m`, porque não é hipótese numerada). Só age no caminho acoplado; False dá a_y = A e a_x = 0 em todos os termos (cargas, camber, a parcela m·a_x·h de `transf_long="regime"`, o balanço do Fx exigido, agora escrito `+ m·a_x`, idêntico ao −m·A·sen β com a rotação, e o fator a_y do ponto P do limite). `mmm.planilha_acoplada(rotacao)`. A escada tem 12 linhas: `planilha`; `planilha (acoplado, sem rotação)` (Δ contra `planilha` = viés só do método); `planilha (acoplado)` (Δ contra a sem rotação = efeito da simplificação a_y = A); as linhas acopladas (Δ contra `planilha (acoplado)`); `7` (Δ contra `planilha`). Medido no caso `base` do TC-ESC-002 (sintético de teste): T = 14,418327 (planilha), 14,418372 (sem rotação, Δ = +4,49e-5 m/s²) e 14,419715 m/s² (com rotação, Δ = +1,343e-3 m/s²); ΔK da sem rotação = 0. Cota nova do TC-ESC-002: |ΔT da sem rotação| ≤ 1e-4 m/s² (**empírica**: 2,2 vezes o maior medido, de 1,0e-5 a 4,5e-5 nos casos base, toe, Ackermann e tração, e 1/13 do efeito da rotação; a diferença vem do pico da grade de α do desacoplado contra o pico contínuo do Newton) e |ΔK| ≤ 1e-9. O relatório mostra ΔT com 6 casas em g.
        - 1.3: `Limite.folga_outro_N` e `folga_outro_fracao`, só nas acopladas com T: a capacidade acoplada do eixo que não satura em T menos a força exigida dele, nos eixos do carro (a mesma margem da regra do NEUTRO e do Q; Q = folga·b/(W·L)); `None` nas desacopladas e sem T. Conferida à mão no TC-MMM-007 com o pneu de brinquedo: 154,3587 N contra 154,3542 N (dentro da tolerância do Q convertida em força, 0,053 N). No caso `base`, `planilha (acoplado)`: 7,904 N (0,474 % da capacidade da frente). Coluna nova no relatório.
        - **Achado na mutação:** o mutante 2 do `mutation_mmm` (b/R no lugar de a/R) sobrevivia desde a onda de correção da revisão final, que não rodou a mutação completa: sob ele o limite acoplado do brinquedo fica sem T e o f-string do detalhe do TC-MMM-007 lançava `TypeError` ao formatar `None`, então o teste morria sem imprimir `[FAIL]`. Corrigido só o detalhe (helper que formata `None`); nenhum oráculo nem tolerância mudou. O texto-alvo do mutante 4 foi ajustado para a nova escrita do balanço (`+ m * ax_car`), o mesmo mutante semântico.
- **Rationale:** O MMM em raio fixo, parametrizado por A_Y, é mais robusto perto do pico do que uma grade β × δ e responde à pergunta da escada (quanto vale cada hipótese). Manter o `equilibrio.py` só com adições preserva os 28 e 18 checks existentes. Nada do Python vai para a planilha.
- **Evidence:** `tests/test_mmm.py` 11/11, `tests/test_escada.py` 3/3, `tests/mutation_mmm.py` 5/5 (rodados pelos implementadores por tarefa; a suíte inteira fica para o controlador). Onda de correção da revisão final (2026-10-28): `test_mmm` 11/11, `test_escada` 3/3, `test_equilibrio` 28/28 e `test_equilibrio_linear` 18/18; os cinco textos da mutação continuam aplicando uma vez cada (a mutação completa fica para a suíte). Revisão do usuário (2026-10-28, item 5.6): `test_mmm` 11/11, `test_escada` 3/3, `test_equilibrio` 28/28, `test_equilibrio_linear` 18/18 e `mutation_mmm` 5/5 (896 s, rodada pelo subagente). Plano e ledger em `.superpowers/sdd/2026-10-27-inc6-mmm-escada/` (fora do Git). Suíte única do incremento 8 (2026-11-10 e 2026-11-11): no Excel, sobre 01930ef, todos os itens PASS menos o CA-09 `test_workbook_v4_3`, que estourou o limite padrão de 1800 s sem conferência falha; refeito sozinho sobre 44341e8 (limite de 7200 s), 3/3 em 2595,4 s (só esse item, por decisão do usuário). No LibreOffice, sobre e3dc12b, todos os itens PASS menos o mesmo `test_workbook_v4_3`, que sai com código 3 porque o TC-WB43-005 só roda no Excel (COM); o 003 e o 004 refeitos no LibreOffice, 2/2 (decisão do usuário: registrar; a correção do teste e do executor é pendência do PR). Logs: `docs/migracao/verificacao-inc8-excel.md` e `verificacao-inc8-excel-v43.md` (Excel) e `verificacao-inc8-libreoffice.md` e `verificacao-inc8-libreoffice-v43.md` (LibreOffice).
- **Assumptions:** O raio do skidpad é dado pelo usuário. A geometria é sintética e os dados são demonstrativos (T09/E03 e TX/E05), então nada é resultado do carro.
- **Consequences:** Existe a escada medida em Python, sem veredito de tolerância. O relatório `docs/inc6/escada-hipoteses.md` ficou pendente do raio R do usuário na 6; a 7a o gerou com os dois R do skidpad (EDR-069). O incremento 7 pode levar as chaves 1/0 à planilha, depois do EDR-065 e da resposta ao EDR-066.
- **Affected_Artifacts:** `python/mmm.py`; `python/escada.py`; `tools/relatorio_escada.py`; `tools/rodar_testes.py`; `tests/mutation_mmm.py`; `docs/superpowers/specs/2026-10-27-inc6-mmm-escada-design.md`; `docs/superpowers/specs/2026-10-20-v4-0-metas-equilibrio-design.md` (§7.5, nota); CLAUDE.md; MAPA.md.
- **Affected_Tests:** TC-MMM-001..011; TC-ESC-001..003; mutação do MMM (5).
- **Dependencies:** EDR-010, EDR-053, EDR-055, EDR-056, EDR-057, EDR-060.
- **Approval_Conditions:** —
- **Reopening_Criteria:** O usuário rejeitar uma das decisões do plano ou da execução; a suíte inteira falhar; uma hipótese ganhar modelo no Python (jacking, EDR-053); o EDR-066 mudar uma fórmula da planilha.
- **Related_Decisions:** EDR-053, EDR-056, EDR-057, EDR-060, EDR-065, EDR-066.
- **Source_Conversation_or_Document:** Conversa de 2026-10-27 (incremento 6 só em Python; escopo das variantes 1, 2, 3, 7, 9, 10 e 11); adendo `2026-10-27-inc6-mmm-escada-design.md`; plano e ledger do incremento 6.

### EDR-065 — Tolerância da escada e regra do NEUTRO

- **Date:** 2026-10-28
- **Status:** APPROVED (usuário, 2026-10-28: regra do NEUTRO (a); 2026-11-02: faixa do NEUTRO, item 2; 2026-11-09: item 3, só o critério de não inverter, com os valores de tolerância a confirmar com dados do T11).
- **Context:** A spec base (§7.5 item 3) pede um critério para a planilha completa em relação ao Python completo: dentro de uma tolerância e nunca inverter push e loose. A tolerância é decisão de engenharia do usuário, e o incremento 6 entrega a tabela sem veredito.
- **Question:** Qual a tolerância de a_y de saturação, de C_N e de K entre a planilha e o Python completo, e uma variante que leva NEUTRO para PUSH ou LOOSE conta como inversão?
- **Alternatives:** Tolerância: **sem valor proposto**, o usuário decide a partir da tabela do relatório. Regra do NEUTRO: (a) NEUTRO ↔ PUSH/LOOSE conta como inversão, pela mesma regra estrita da robustez ao pneu (EDR-060 item 8); (b) não conta, porque NEUTRO é uma faixa em torno de zero.
- **Decision:** (usuário, 2026-10-28)
  1. **Regra do NEUTRO: (a).** NEUTRO ↔ PUSH/LOOSE conta como inversão.
  2. **Faixa do NEUTRO:** a `resolucao_ms2` do `analise_par` subestima o erro em cerca de 4/3 (EDR-064, 2.9). A faixa passa a usar o erro estimado, e não a resolução declarada, no incremento 7: na planilha (EDR-056 item 2) é mudança de fórmula e entra no plano com aprovação por célula; nas variantes acopladas, a regra da folga (EDR-064, 1.3) é revista junto.
     **Decisão (usuário, 2026-11-02), a partir de `docs/inc7/estudo-neutro.md`:** alternativa 1 com fator fixo, `FATOR_NEUTRO` aplicado ao |S − S2| de cada eixo (o d1 de Richardson que o estudo mostrou subestimado; o passo, usado quando o eixo satura numa grade e não na outra, fica sem o fator: leitura confirmada pelo usuário em 2026-11-02, depois do conselho sobre o catálogo), com a constante nomeada `FATOR_NEUTRO = 4/3` (uma fonte só para o Python e a célula da planilha). Foi a única das alternativas estudadas com margem faixa − erro de Δ positiva nos 7 casos sintéticos perto do neutro (2,90e-04 a 3,63e-04 g); a regra de hoje, a alternativa 1 com p medido e a alternativa 2 ficaram com margem negativa (medida contra a grade h/8, que não convergiu). O ramo em que só um eixo satura mantém a `_resolucao` (como o código faz; o texto da spec §4.3, "continua com o passo", é corrigido), lendo o mesmo `dif` do eixo que satura (com o fator só no |S − S2|), para haver uma regra só. O TC-WB43-003 exclui B137 a B139 e o que depende delas (a faixa nova é correção deliberada, coberta pelo TC-WB43-004 e pelo TC-NEU-002). Implementação: Task 9 (TC-NEU-002) e família F12 do catálogo da V4.3.
     **Implementado (2026-11-03, 7b):** `equilibrio.FATOR_NEUTRO = 4/3` (`python/equilibrio.py`) e o argumento só de palavra-chave `fator_neutro` em `analise_par`, `analise_par_dois_sentidos` e `_resolucao`, com padrão `FATOR_NEUTRO` (commits 0f4df96 e 2bfb07c). Quem compara com a V4.1 ou a V4.2, que são imutáveis e não têm o fator, passa `fator_neutro=1.0` (testes e mutação dessas versões; `python/estudo_neutro.py` calcula a coluna "atual" assim, para o `docs/inc7/estudo-neutro.md` continuar válido). Na V4.3, a constante fica numa célula só, `24_CURVA!B34` (`=4/3`), lida pelas B137 e B138 da 16_EQUILIBRIO e pelas mesmas linhas da 20_EQ_TROCA (F12). A cota do `escada._julga` passou a 1,5·res, numericamente igual ao 2·|S − S2| de antes, para o TC-ESC não afrouxar. Testes: TC-NEU-002 (`tests/test_neutro.py`), o `test_v4_3` confere `B34 == "=4/3"` e `FATOR_NEUTRO == 4/3`, e o TC-WB43-004 confere a faixa no Excel.
  3. **Tolerância de a_y de saturação, C_N e K:** (usuário, 2026-11-02) decidida a partir de um caso sintético rotulado, com Ackermann e tração ligados e um eixo que sature, rodado como última tarefa da 7b (Task 15 do plano do inc. 7), porque a V4.3 não depende dela. Antes disso, pendente até o relatório `docs/inc6/escada-hipoteses.md` rodar com o raio R informado pelo usuário e o caso saturar. Com R = 8,5 m (sintético) a tabela é quase toda N/A e não sustenta um valor.
     **Decisão (usuário, 2026-11-09), a partir de `docs/inc6/escada-caso-sintetico.md` (Task 15, commits 7b7db2e e c5b3dfc):** o critério da planilha completa contra o Python completo é, por ora, **só não inverter** PUSH/LOOSE (com a regra do NEUTRO do item 1). Os valores de tolerância de a_y de saturação, C_N e K ficam **a confirmar com dados do T11**, sem número. Motivo: o caso sintético (500 kg, Ackermann 100 %, h9 ligada, R = 9,125 m, todos sem fonte) satura com o pneu nos limites do `.tir` (camber até ±16 a 22° contra 4°, Fz no FZMAX) e com folga de 0,79 % no outro eixo na linha `todas`. Na tabela, a V4.3 fica a +0,011 g (0,7 %) da `todas` em T e a −0,019 em C_N, e não inverte. Já o K diverge em +1,57 °/g, quase todo vindo das hipóteses 10 e 9b, que a planilha não modela. Esse achado fica registrado e nenhum número é tirado dele. Consequência: a escada continua sem campo de veredito de tolerância (TC-ESC-002 sem mudança), e a coluna "Inverte" é o critério.
- **Rationale:** A mesma regra estrita já vale para a robustez ao pneu; usar outra na escada daria dois critérios para a mesma pergunta.
- **Evidence:** Adendo §5.3; EDR-060 item 8. A tabela da escada marca esses casos como "NEUTRO ↔ PUSH" ou "NEUTRO ↔ LOOSE", sem classificá-los. Como evidência do item 2 (sem decidi-lo): `docs/inc7/estudo-neutro.md` e o TC-NEU-001 (`tests/test_neutro.py`), do incremento 7. A rodada da 7a do relatório `docs/inc6/escada-hipoteses.md` (R = 9,125 e 8,385 m) dá N/A em todas as linhas: nenhum eixo satura até 2 g, e o Ackermann e a h9 estão desligados no caso. Por isso ela não dá base para a tolerância do item 3, que precisa de outro caso (Ackermann e tração ligados e um eixo que sature) ou de uma decisão sem ele.
- **Assumptions:** A tabela do relatório (com raio informado) é a base da decisão.
- **Consequences:** A escada não tem campo de veredito de tolerância (testado no TC-ESC-002): o item 3 foi decidido em 2026-11-09 como só não inverter PUSH/LOOSE, com os valores a confirmar com dados do T11, e a coluna "Inverte" é o critério. O item 2 (`FATOR_NEUTRO`) está implementado na V4.3.
- **Affected_Artifacts:** `python/escada.py`; `tools/relatorio_escada.py`; `docs/inc6/escada-hipoteses.md`; item 2: `python/equilibrio.py` (`FATOR_NEUTRO`, `fator_neutro`), `python/estudo_neutro.py`, `docs/inc7/estudo-neutro.md`, planilha V4.3 (24_CURVA B34; 16_EQUILIBRIO B137 e B138; 20_EQ_TROCA, F12).
- **Affected_Tests:** TC-ESC-002; item 2: TC-NEU-001, TC-NEU-002, TC-WB43-004.
- **Dependencies:** EDR-060, EDR-064.
- **Approval_Conditions:** —
- **Reopening_Criteria:** —
- **Related_Decisions:** EDR-060, EDR-064.
- **Source_Conversation_or_Document:** Adendo `2026-10-27-inc6-mmm-escada-design.md` §5.3; spec base §7.5 item 3.

### EDR-066 — Achados da escada sobre fórmulas da planilha

- **Date:** 2026-10-28
- **Status:** APPROVED (usuário, 2026-10-28: alternativa (b), em princípio; 2026-11-03: catálogo da V4.3 aprovado célula a célula, e a C-B11). IMPLEMENTED na V4.3 (7b).
- **Context:** A revisão do conselho do adendo (§7) achou duas simplificações físicas nas fórmulas da planilha, conferidas no código. O incremento 6 não mexe nelas: elas aparecem só como efeito no degrau 2.
- **Question:** A planilha deve mudar essas duas fórmulas (no incremento 7 ou depois), ou as simplificações ficam documentadas?
- **Alternatives:** (a) manter as fórmulas e documentar o efeito medido pela escada; (b) trocar as fórmulas por versões sem a simplificação, com EDR próprio e aprovação, numa planilha nova.
- **Decision:** (b), aprovada em princípio pelo usuário em 2026-10-28: as duas fórmulas trocam no incremento 7, numa planilha nova. As duas simplificações erram na forma, não só no tamanho: com 0 % de Ackermann a planilha dá zero e o real não, e o termo de Fx vai a zero em raio grande enquanto o arrasto induzido continua. A escada mede o efeito antes e depois da troca. Nenhuma fórmula da planilha muda no incremento 6.
  1. **Ackermann (hipótese 2, SUS-414).** A deriva de Ackermann da planilha supõe velocidades paralelas nas duas rodas dianteiras. Na cinemática real as direções diferem de ≈ L·t/R², que é justamente a diferença do Ackermann ideal. Com 100 % de Ackermann o α real das duas rodas é igual e a planilha dá ±L·t/(2R²); com 0 % (paralelo) a planilha dá zero e o real não. A variante `alfa` mede o efeito.
  2. **Fx exigido na traseira (hipótese 9, EDR-057).** `fx_exigido_traseira` usa |F_yf|·tan(L/R) ≈ m·A·b/R, que depende de R. O balanço completo é F_yf·sen δ − m·A·sen β (a forma do adendo §7.2, F_yf·|α_F| + F_yr·|α_R|, é o arrasto induzido equivalente a esta, em primeira ordem). Os dois têm ordem parecida perto de R ≈ 8 m e divergem em raio grande, onde o arrasto induzido continua existindo e o termo da planilha vai a zero. A variante `fx_exigido="balanco"` mede a diferença.
  3. Reabre parcialmente o EDR-057 e o SUS-414 sem alterá-los: ficam como estão até a decisão do usuário.
  4. **Planilha V4.3 (7b; usuário, 2026-11-03).** O usuário aprovou o catálogo da V4.3 célula a célula (plano do inc. 7, seção "Catálogo das células da V4.3"; C-A a C-M) e as duas formas entram na planilha atrás das chaves `h2v` (Ackermann) e `h9v` (Fx exigido), na aba nova `24_CURVA`, com padrão 1. A V4.3 sai da tag `v4.2` por `python/gerar_v4_3.py`. Três registros do caminho:
     - **C-B11** (usuário, 2026-11-03, "Aprovo a inclusão"; catálogo no commit 2bd0aa5, gerador em 84a6b9f): o `status` das linhas extras das 20a a 20d (bloco "cálculo por linha") passa a ler também a situação da 24_CURVA (`{sit24}`), como as linhas principais. Achada na implementação, fora do catálogo aprovado antes; por isso a aprovação própria.
     - **C-B1, barra de fórmulas** (spec do inc. 7 §7): não reproduzida. Nada no arquivo esconde a fórmula (sem proteção de aba ou de pasta, sem `FormulaHidden`, sem matriz; `docs/inc7/recalculo-e-barra-de-formulas.md` §3). O usuário informou em 2026-11-03 que abriu a planilha no Excel da área de trabalho, direto do H: (Drive para desktop), o que descarta o Modo de Exibição Protegido e o navegador. Resta a barra desligada no Excel local, não verificada. O gerador não muda; o LEIA-ME do Drive ensina a reativar a barra (§3.1 do mesmo documento).
     - **C-M1, `incluir_formulas`:** `dados_planilha._destinos` tira dos destinos um nome de dado (`ent_`, `org_`, `fte_`) cuja célula é fórmula (na V4.3, 16_EQUILIBRIO B9 e E9, que viraram fórmula e mantêm o nome por D4 do EDR-069). O catálogo previa só essa regra; a implementação (commit 6fb8aa4) acrescentou o parâmetro `incluir_formulas=False` em `_destinos` e `ler_por_nome`, que o `tools/migrar_viva.py` usa com True na leitura da viva e da referência antiga, para que uma fórmula digitada numa célula de dado continue dando erro na migração (`injetar` recusa valor com fórmula), em vez de sumir calada. É um parâmetro a mais, não uma regra nova; testado no TC-WB43-006.
  5. **Limitação do K na planilha (V4.4; usuário, 2026-11-09, opção (B): declarar, sem física nova).** O K do gradiente de subesterço da planilha (16_EQUILIBRIO B188, lido pelo 14_DASHBOARD B41) não representa as hipóteses 10 (arrasto e resistência ao rolamento) e 9b (Fx exigido pelo balanço completo) da escada. No caso sintético da escada (`docs/inc6/escada-caso-sintetico.md`), sem dado do carro, ΔK = +1,57 °/g, derivado (a coluna Δ K da tabela não traz esse número): em `docs/inc6/escada-caso-sintetico.md`, K da linha `planilha V4.3` (−0,235 °/g) menos K da linha `todas` (−1,803 °/g) = +1,568 ≈ +1,57 °/g (planilha menos Python completo); nele, o pneu sai da faixa do `.tir` em algumas linhas. O valor é a confirmar com dados do T11. A declaração está na 16_EQUILIBRIO F188 da V4.4 (texto, fora de qualquer conta; exceção X2 do EDR-070) e no registro de versões da V4.4. A física nova é escopo da V5.0. Na mesma V4.4, o aviso do R na 14_DASHBOARD B48 passou a citar os diâmetros da 24_CURVA B5 e B6 (exceção X3; antes dizia sempre "diâmetros do regulamento FSAE 2026 D.10.1.1", mesmo com B5 e B6 editados).
- **Rationale:** Mudar fórmula da planilha exige aprovação explícita (CLAUDE.md), e o efeito só é conhecido depois que o usuário informa o raio e o relatório roda.
- **Evidence:** Adendo §7; `python/equilibrio.py` (`deriva_ackermann`, `fx_exigido_traseira`).
- **Assumptions:** Os achados valem para a cinemática de curva em regime com raio fixo.
- **Consequences:** Se aprovada a troca, entra numa planilha nova com aba, célula, fórmula anterior e nova, dependências, justificativa e teste.
- **Affected_Artifacts:** a 7a do incremento 7 implementa as formas v43 (Ackermann com centro único e Fx exigido por arrasto induzido) só no Python: `python/equilibrio.py`, `python/mmm.py` e `python/escada.py` (commits ae7d8bb, a41f0e0, 50018f8 e b8d622d). A 7b levou as duas formas à planilha V4.3 (24_CURVA e chaves `h2v` e `h9v`; item 4), por `python/gerar_v4_3.py`, `python/aba_curva.py` e `python/aba_equilibrio.py`; `excel/FSAE_EV_Suspension_Fase1_V4_3.xlsx` é a referência. O item 5 (V4.4) toca a 16_EQUILIBRIO F188 e a 14_DASHBOARD B48 por `python/gerar_v4_4.py`.
- **Affected_Tests:** TC-ACK-001, TC-ACK-002, TC-FXI-001 e TC-FXI-002 (`tests/test_formas_v43.py`); efeito medido no degrau 2: TC-ESC-002; planilha V4.3: TC-WB43-001 a 006 (`tests/test_v4_3.py`, `tests/test_workbook_v4_3.py`) e a mutação da planilha V4.3; item 5: TC-WB44-001 e 002 (`tests/test_v4_4.py`), que aceitam o texto novo da F188 e do B48 só porque estão na lista de exceções do EDR-070.
- **Dependencies:** EDR-052, EDR-057, EDR-064.
- **Approval_Conditions:** —
- **Reopening_Criteria:** —
- **Related_Decisions:** EDR-052, EDR-057, EDR-064.
- **Source_Conversation_or_Document:** Adendo `2026-10-27-inc6-mmm-escada-design.md` §7 (revisão do conselho).

### EDR-067 — Modelo estático de pneu (família de pressões e momentos PAC2002): correções de Mx e Mz

- **Date:** 2026-11-02
- **Status:** APPROVED_WITH_CONDITIONS (2026-11-02; condição em Approval_Conditions). O item 3 da decisão está PENDING_CONFIRMATION até a comparação com o OptimumTire (usuário, 2026-11-02); o status do registro não muda por isso.
- **Context:** Os commits e5de218 e 4035935 (2026-10-31) trouxeram uma camada estática sobre o `tire_model.py`: lê os quatro `.tir` PAC2002 do TTC Round 6 (Hoosier R25B 20.5x7-13, 8, 10, 12 e 14 psi, eixo ISO_TYDEX, EDR-039), calcula Fx/Fy pelo núcleo existente e acrescenta Mx, My e Mz, com revisões de coeficientes em overlays JSON presos ao SHA-256 do `.tir`. O perfil de 12 psi tem o mesmo conteúdo do `data/Hoosier_R25B_13x7_TTC_provisional.tir` (diferem só fins de linha e espaços). A análise de 2026-11-02, feita contra as imagens das equações do help do Adams PAC2002 (`references/pdf/Adams_2024_1_PAC2002_help.pdf`), achou erros nos momentos: o Mx do código chegava a 240 N·m em γ = 0 e Fz nominal, contra −1,2 N·m pela equação.
- **Question:** O que corrigir na camada estática, e com qual regra para Vx, nome do módulo e o Fy do termo de trilha do Mz?
- **Alternatives:** Mz, termo de trilha: (a) Fy com a cambagem real, F'y = Fy − SVyκ (Pacejka, eq. 4.E71 a 4.E73); (b) Fy calculado em γ = 0, como sugere o índice da eq. 103 do Adams. Vx: (c) recusar Vx > LONGVL; (d) aceitar e avisar.
- **Decision:**
  1. **Mx, eq. 109 (p. 48):** `atan((QSX6·Fz/F'z0)²)` (faltava o quadrado) e `[QSX10·atan(QSX11·Fz/F'z0) − QSX2]·γ` (o termo do QSX10 não multiplicava γ).
  2. **Mz, eq. 100 (p. 47):** `Mz = −t·F'y + Mzr + s·Fx`; o código subtraía s·Fx. O Pacejka (eq. 4.E71) traz o mesmo sinal.
  3. **Mz, Fy da trilha: PENDING_CONFIRMATION até a comparação com o OptimumTire** (usuário, 2026-11-02: "Pendente até OptimumTire"). Enquanto isso o código usa (a), sem mudança de equação; (a) não está decidida. A favor de (a): o Pacejka só usa o Fy em γ = 0 na adaptação para motocicleta (seção 11.6), descrita como diferente do modelo original. A favor de (b): é a forma escrita na eq. 103 do Adams, e o `.tir` é `PAC2002 2018`/Adams Tire 2018 (Stackpole), provavelmente ajustado com ela (inferência, não confirmada). A diferença entre (a) e (b) não é pequena em todo o domínio. Conferido na conversa de 2026-11-02 (perfil de 12 psi, κ = 0, grade Fz 500/1054/1500 N, α de 0,5° a 8°, γ até ±3,9°): o máximo fica em α = +1° e Fz = 1500 N, com a cambagem se opondo ao escorregamento, 10,9 N·m em γ = −2° e 17,9 N·m em γ = −3,9°, cerca de 28 % do Mz. Só do revisor especialista do conselho (não reconferido): com α = −1° (cambagem e escorregamento somam) 5,9 a 8,9 N·m, e com |α| ≥ 2° no máximo ~1,6 N·m. O valor antes registrado aqui (46,9 contra 48,3 N·m em Fz = 1054 N, α = 4°, γ = −2°, κ = −0,10) é de um ponto só e não representa o pior caso.
  4. **Vx:** (d). LONGVL é a velocidade de medição do TTC (11,18 m/s), não um limite; Fx/Fy do PAC2002 não dependem de Vx. Acima dela o resultado ganha um aviso em `limitations`. Vx < 0 continua recusado.
  5. **Nome:** `tire_model_static_v4.py` passa a `tire_model_static.py` (EDR-043); a versão fica em `__version__ = "4.1.0-static"`. Overlays da 4.0.1 são recusados de propósito, porque as equações mudaram.
  6. **Sem mudança:** pressão só nos perfis nominais, sem interpolar coeficientes (os PP* são zero; emendado pelo EDR-071, 2026-11-03: saídas interpoladas só pela rota rotulada `tire_pressure.evaluate_interpolated`); My zero porque QSY1..QSY8 = 0 (falta de parametrização, não resistência ao rolamento nula); fatores de escala do Dr (eq. 58) como estão, com efeito nulo enquanto valem 1.
- **Rationale:** As correções 1 e 2 seguem a equação publicada pela REFERENCE do formato (EDR-004) e, no caso do Mz, também o Pacejka. A escolha 3 fica pendente porque as duas fontes divergem e a diferença chega a cerca de 28 % do Mz em ângulos pequenos com cambagem; quem decide é a comparação com a REFERENCE (EDR-004), não a preferência por uma das fontes. Recusar Vx acima de LONGVL bloqueava as velocidades de FSAE sem base física.
- **Evidence:** `tests/test_tire_static.py` 87/87, registrado em `tools/rodar_testes.py` (sem os `.tir` do TTC sai NÃO EXECUTÁVEL, nunca aprovado): Mx contra transcrição da eq. 109 (−38,65, −1,25 e −83,04 N·m); Mz com s·Fx isolado (7,55 e 46,92 N·m); fatores de escala ≠ 1, teto de Et, sensibilidades de QSX2 e do quadrado do QSX6; perfis, overlays (inclusive malformados), Vx, faixas e caminhos de erro. Mutações temporárias (QSX6 sem o quadrado, QSX10 sem γ, −s·Fx, LMX ignorado) foram pegas. As transcrições do teste seguem a mesma leitura do help que o código: pegam regressão, não erro de leitura da equação (daí a condição de aprovação). `tests/test_tire_model.py` 43/43 e `tests/test_tire_oracles.py` 5/5 (o `_sgn` do e5de218 não muda Fx/Fy); notebook executado de ponta a ponta numa cópia. Revisão do PR com o pr-review-toolkit (código, testes, comentários, falhas silenciosas), sem achado crítico; os achados confirmados foram aplicados (chaves do núcleo sem default, LMUY > 0, parâmetros obrigatórios, overlays malformados, aviso de My acima de LONGVL, fatores de escala ausentes avisados).
- **Assumptions:** R25B do TTC como substituto do R60A da equipe (sem dado do R60A); Validation = NOT_VALIDATED; os perfis são ajustes independentes em cada pressão.
- **Consequences:** Mx cai de centenas de N·m para dezenas; Mz muda com κ ≠ 0. Resultados de Mx e Mz tirados antes destas correções (gráficos do notebook de 2026-10-31) não valem. Com o item 3 pendente, o Mz com γ ≠ 0 e |α| pequeno pode mudar até ~18 N·m quando ele for decidido; Mx e Mz seguem NOT_VALIDATED e não entram em planilha nem em equilíbrio antes da comparação com o OptimumTire.
- **Affected_Artifacts:** `python/tire_model_static.py`; `notebooks/tire_static_exploration.ipynb`; `tests/test_tire_static.py`; `tools/rodar_testes.py`; `docs/superpowers/plans/2026-10-31-static-tire-model-v4.md` e `docs/superpowers/handoffs/2026-10-31-static-tire-model-v4.md` (só o nome do módulo).
- **Affected_Tests:** `tests/test_tire_static.py` (sem ID TC; IDs não foram autorizados).
- **Dependencies:** EDR-004, EDR-039, EDR-043.
- **Approval_Conditions:** Comparar Mx e Mz com o OptimumTire (REFERENCE, EDR-004) para o mesmo `.tir` antes de qualquer uso de projeto.
- **Reopening_Criteria:** Item 3: decidido pela comparação com o OptimumTire para o mesmo `.tir` (γ = ±2° e ±3,9°, α = ±1° e ±2°, Fz de 1054 a 1500 N, κ = ±0,08, um canto esquerdo para o espelhamento do EDR-039); fica a forma, (a) ou (b), cujo Mz difere do OptimumTire em no máximo 5 % do |Mz| da referência ou 1 N·m, o que for maior, em todos os pontos; se nenhuma das duas atender, o item volta ao usuário com a tabela da comparação. Demais itens: chegar um `.tir` do R60A; `.tir` com PP* não nulos ou QSY preenchidos.
- **Related_Decisions:** EDR-037 a EDR-042 (núcleo do pneu), EDR-049, EDR-071.
- **Source_Conversation_or_Document:** Conversa de 2026-11-02 (análise dos commits e5de218 e 4035935; "Sim, corrija"; "Sim, EDR-067"; item 3: conselho de 4 assentos e "Pendente até OptimumTire").

### EDR-068 — Executor dos testes: tempo-limite que encerra a árvore de processos

- **Date:** 2026-10-29
- **Status:** IMPLEMENTED
- **Context:** Uma rodada da suíte travou 5 h, apesar de cada item ter tempo-limite. `subprocess.run(capture_output=True, timeout=T)` mata só o filho no tempo-limite e depois espera o pipe de saída fechar; um neto (o Excel via COM, por exemplo) que herdou o pipe o mantém aberto, e a chamada não volta.
- **Question:** Como garantir que um item travado da suíte (ou uma rodada da mutação da planilha) volte no tempo-limite, sem deixar processos órfãos?
- **Alternatives:** (a) manter `subprocess.run` e aumentar ou reduzir os tempos-limite (não resolve: o tempo-limite não é o que falha); (b) `subprocess.run` com saída em arquivo e `taskkill` por conta de cada chamador (repete a lógica em cinco scripts); (c) um módulo único, `python/executor_testes.py`, que usa arquivos temporários no lugar de pipes e encerra a árvore pelo PID.
- **Decision:** (c). `executar(cmd, *, cwd, env, timeout_s) -> Execucao` roda o processo com stdout e stderr em `tempfile.TemporaryFile` (nunca pipe) e, no tempo-limite, encerra a árvore com `taskkill /PID <pid> /T /F` (em POSIX, `os.killpg`), espera até 10 s e devolve o código 124 (`CODIGO_TEMPO`) com `estourou=True`. A hora de início e de fim de cada execução vai no `stderr` devolvido. `Orcamento` e `orcamento_do_ambiente` (variável `DDS_ORCAMENTO_S`) limitam o total de um script com várias execuções. Adotado em `tools/rodar_testes.py` (`rodar`, que passa `DDS_ORCAMENTO_S = timeout − 200` ao item, para a soma interna ficar abaixo do limite externo) e nos quatro scripts de mutação. Na mutação da planilha: orçamento total de 7000 s, cada rodada com `min(TIMEOUT, restante)`, 2ª tentativa só se couber um `TIMEOUT` inteiro, tempo esgotado = mutante "NÃO DETECTADO (tempo)" (FAIL) e, na pré-checagem, código de saída 2.
- **Rationale:** O diagnóstico reproduziu a causa: um filho Python que lança um neto herdando a saída e dorme 60 s, chamado com `subprocess.run(capture_output=True, timeout=3)`, voltou em 60,5 s (esperado, se o timeout valesse: ≈ 3 s). Com arquivos no lugar de pipes, nenhum neto prende a leitura; o encerramento por PID (nunca por nome de programa) não atinge o Excel de outras pessoas. O Excel do teste da planilha já está num Job Object (`tests/recalculo_planilha.py`) e morre junto.
- **Evidence:** Medição de 2026-10-29 (Windows 11, Python 3.13): `subprocess.run(..., capture_output=True, timeout=3)` com neto dormindo 60 s voltou em 60,5 s. Com o executor, o mesmo filho com `timeout_s=3` volta em 3,5 s e o neto não existe mais (`tasklist /FI "PID eq <neto>"`). TC-RUN-001.
- **Assumptions:** O processo-filho é Python ou um programa cujos descendentes pertençam à árvore do PID (o `taskkill /T` segue a ligação pai-filho; um neto que perdeu o pai não é alcançado).
- **Consequences:** A saída agora é lida de arquivo depois que o processo termina, não em fluxo. Os testes de mutação não mudam de lógica. Um item que estoura o tempo aparece no log com código 124 e a linha `[executor] ... TIMEOUT depois de N s`. Limitação: o tempo-limite usa a espera do Windows, que não conta o tempo em espera moderna (tampa fechada), e o orçamento usa o relógio de parede. Numa rodada de 2026-11-02, o notebook ficou em espera de cerca de 07:20 a 13:15, e uma rodada da mutação da planilha "durou" 20785 s pelo relógio sem disparar o limite de 1500 s, até esgotar o orçamento. Repetida com a máquina acordada, deu 5/5, com rodadas de 330 a 462 s. A suíte deve rodar com a máquina sem espera.
- **Affected_Artifacts:** `python/executor_testes.py`; `tools/rodar_testes.py` (`rodar`, `TESTES`, `MODULOS`); `tests/mutation_planilha_equilibrio.py`; `tests/mutation_mmm.py`; `tests/mutation_equilibrio.py`; `tests/mutation_tire.py`.
- **Affected_Tests:** TC-RUN-001 (`tests/test_executor.py`).
- **Dependencies:** nenhuma.
- **Approval_Conditions:** —
- **Reopening_Criteria:** Um item da suíte voltar a travar além do tempo-limite; o encerramento por PID deixar processos órfãos; o `taskkill` passar a falhar no ambiente.
- **Related_Decisions:** EDR-044 (recálculo de cópias pelo Excel via COM).
- **Source_Conversation_or_Document:** Plano do incremento 7, Task 1 (incremento 7), diagnóstico de 2026-10-29.

### EDR-069 — Centro de curva único, raio do skidpad e decomposição do incremento 7

- **Date:** 2026-10-29
- **Status:** APPROVED (usuário, 2026-11-02: D4, D5 e D6 aprovadas no passo entre a 7a e a 7b; as demais vêm do plano revisado pelo usuário em 2026-10-29).
- **Context:** O conselho achou, no adendo do incremento 6, que a fórmula de Ackermann da planilha (β = 0, centro na linha lateral do CG) e o termo traseiro ±b·t/2R² são artefatos dessa escolha, e que o R da planilha (vazio hoje) precisa de um método e de uma fonte. O incremento 7 troca as fórmulas de Ackermann e de Fx exigido (EDR-066, aprovado em princípio) e traz o R para a planilha.
- **Question:** Qual geometria de curva e qual método de R o Python e a planilha usam, e como se divide o incremento 7?
- **Alternatives:** (a) manter β = 0 (centro na linha lateral do CG) e o R digitado; (b) centro da curva único, na linha do eixo traseiro, com R pelos modos linha central, rente aos cones e manual; (c) β real do MMM (centro deslocado pelo α_R), sem geometria fechada.
- **Decision:** (b), pela decisão U8 do usuário. (1) **Centro de curva único** C = (0, R_c) na linha do eixo traseiro (ISO 8855, curva à esquerda, origem no meio do eixo traseiro, CG em (b, 0)); R = √(b² + R_c²); θ_i = atan(X_i/(R_c − Y_i)); vale para R, Ackermann e Fx. (2) **Raio do skidpad** em `python/skidpad.py` (SUS-1009), por dois métodos e o modo manual: linha central R = (D_int + D_ext)/4 = 9,125 m (raio do CG); rente aos cones, com R_in' = D_int/2 + meia largura do pneu, R_c = máx(R_in' + t_r/2, t_f/2 + √(R_in'² − L²)) (o termo dianteiro só se R_in' > L) e R = √(b² + R_c²); manual (R digitado, origem própria). Eixo que manda (SUS-1010): "traseiro", "dianteiro" ou "empate" (diferença dos limites ≤ 1e-9 m). Meia largura do pneu (SUS-1011): WIDTH/2 do `.tir` em uso = 0,0889 m, origem "◐ Provisório (.tir TTC)"; vazia, entra 0 e o resultado fica rotulado "a confirmar". Bitola traseira vazia: R "a confirmar", sem supor a dianteira. Os diâmetros do círculo interno (15,25 m) e do externo (21,25 m) e a fonte "Formula SAE Rules 2026 v1.0 (10/09/2025), D.10.1.1" entram como entradas com fonte. (3) **Decomposição:** 7a (Python: Formas, Fx novo, raio, escada com V4.3) e 7b (planilha V4.3, com catálogo de células e aprovação célula a célula); o regulamento da FSAE Brasil fica para o inc. 9. (4) **Decisões do plano D1 a D10:**
  - D1: `equilibrio.Formas` (ackermann e fx, "v42" ou "v43"), `FORMAS_V42` por padrão, argumento só de palavra-chave nas funções que usam as fórmulas.
  - D2: duas réplicas do Fx novo numa função (`n_alfa` inteiro = réplica de grade; None = réplica contínua, bisseção de 200 iterações, usada como física); `equilibrio` não importa `mmm`.
  - D3: sem curva dianteira válida, sem Fx na forma v43 (`MSG_FX_SEM_FRENTE`); conservador, como a planilha.
  - D4 ★: o R continua em `16_EQUILIBRIO!B9` (nome `ent_16_raio_do_skidpad_r`), que passa de entrada a fórmula que escolhe o R pelo modo; sem apelido (o usuário, em 2026-11-02, seguiu o conselho: o apelido `res_16_raio_do_skidpad_usado` quebraria o invariante um nome por célula; o R usado tem nome próprio na 24_CURVA); o R digitado vira a entrada "R manual" da `24_CURVA`; a E9 vira a fórmula da pior origem do R; `migrar_viva` leva o B9 da viva V4.2 ao R manual com o modo "Manual". Aprovada pelo usuário em 2026-11-02.
  - D5 ★: modo padrão "Linha central" (9,125 m com a fonte do regulamento); só entra no resultado com h2, h3, h8 ou h9 ligada (padrão 0). A alternativa, "Manual" com R vazio, mantém a V4.2. Aprovada pelo usuário em 2026-11-02.
  - D6 ★: origem dos diâmetros do skidpad `● Dado do T11`, com a Fonte do regulamento (sem rótulo novo na lista Origens); alternativa: tirar os diâmetros da pior origem. Aprovada pelo usuário em 2026-11-02.
  - D7: as bitolas já existem (`05_VEHICLE` B7 e B8); os 1300 mm do T11 entram por commit `dados:`.
  - D8: aba nova `24_CURVA` depois da `23_LISTAS`.
  - D9: avisos da V4.3 na `14_DASHBOARD` A48:B48.
  - D10: `escada.degrau_2(caso, ay_max_g=2.0, incluir_v43=False)`; com True entra a linha "planilha V4.3" depois da "planilha".
- **Rationale:** Um centro único dá o par de ângulos de Ackermann ideal (cot θ_FR − cot θ_FL = t_f/L) e elimina o resíduo b·t/R² da escolha β = 0. O modo rente aos cones usa o círculo interno como limite (a base do cone fica, no máximo, encostada nele: lado seguro); a figura do regulamento não foi vista e os textos da FSAE e da FSG divergem sobre o lado da linha marcada. Passar o R de entrada a fórmula (D4) preserva o texto das milhares de fórmulas que citam o nome.
- **Evidence:** Spec `docs/superpowers/specs/2026-10-29-inc7-fisica-planilha-design.md` §3; Formula SAE Rules 2026 v1.0 D.10.1.1 e D.10.1.2 e Formula Student Rules 2026 v1.1 D 4.1.3 e 4.1.4 (só pelo texto, conferido em 2026-10-29); `.tir` com WIDTH = 0,1778 m; `tests/test_skidpad.py` (TC-SKP-001 e 002).
- **Assumptions:** CG com y nulo; o skidpad tem R único; o R rente aos cones é o limite de ocupação, não a trajetória. Os valores de L, b e bitolas dos testes são sintéticos. Os diâmetros valem para a competição do T11 até a conferência da FSAE Brasil (inc. 9).
- **Consequences:** O α_R real desloca o centro para a frente da linha do eixo traseiro; a diferença contra o β real do MMM é medida pela escada, não corrigida. Novos IDs de equilíbrio, por autorização do usuário em 2026-10-29, ao lado dos SUS-1001 a SUS-1008 do EDR-059: SUS-1009 (raio do skidpad R), SUS-1010 (eixo que manda) e SUS-1011 (meia largura do pneu). Nenhum outro ID.
- **Affected_Artifacts:** `python/skidpad.py`; `tools/rodar_testes.py` (`TESTES`, `MODULOS`); `python/equilibrio.py`; `python/escada.py`; candidatos da 7b: `python/aba_equilibrio.py`, planilha V4.3.
- **Affected_Tests:** TC-SKP-001, TC-SKP-002 (`tests/test_skidpad.py`).
- **Dependencies:** EDR-052, EDR-057, EDR-059, EDR-064, EDR-066.
- **Approval_Conditions:** D4, D5 e D6 aprovadas (usuário, 2026-11-02); falta conferir o regulamento da FSAE Brasil no inc. 9.
- **Reopening_Criteria:** O regulamento da FSAE Brasil ou a figura do D.10.1 divergirem dos diâmetros ou do lado dos cones; o usuário rejeitar D4, D5 ou D6; a escada mostrar diferença relevante entre o centro único e o β real.
- **Related_Decisions:** EDR-057, EDR-059, EDR-064, EDR-065, EDR-066, EDR-068.
- **Source_Conversation_or_Document:** Spec do inc. 7 §3 e plano do inc. 7 (decisões D1 a D10), usuário, 2026-10-29 ("lista enxuta" de IDs; decisão U8).


### EDR-070 — Fundação parte 2: V4.4 com as fórmulas das abas 03 a 14 por nome

- **Date:** 2026-11-09
- **Status:** VERIFIED (2026-11-11, suíte única do incremento 8: `docs/migracao/verificacao-inc8-excel.md` e `verificacao-inc8-excel-v43.md` (Excel) e `verificacao-inc8-libreoffice.md` e `verificacao-inc8-libreoffice-v43.md` (LibreOffice)). Implementado com aprovação do usuário (usuário, 2026-11-09: itens A1 a A5 aprovados; decisões D1 a D6 do controlador não revertidas; lista de 72 ramos não cobertos aprovada como está; `LIMITE_S` de 120 s por caso aprovado). VERIFIED ≠ validado fisicamente.
- **Context:** A decisão D13 da spec da V4.0 pede que as fórmulas leiam as entradas por nome antes de a equipe preencher a planilha. A V4.3 já lê por nome a maior parte das abas 16 a 24, mas nas abas 03 a 14 sobram operandos por endereço. A viva V4.3 do Drive ainda não tem dados da equipe (`migrar_viva` com 0 dados, 2026-11-09). Depois que a equipe preencher, cada troca de versão passa a levar dados, e a reescrita fica mais cara de provar.
- **Question:** Como levar as fórmulas das abas 03 a 14 para nomes sem mudar nenhum valor, e como provar isso no lugar do CA-07 por texto contra a versão anterior?
- **Alternatives:** (a) cobertura total de nomes, com intervalos e listas; (b) aprovação célula a célula das trocas; (c) equivalência só no caso nominal; (d) reescrever também as abas 16 a 20d; (e) a escolhida: regra única de troca, nomes só para células únicas soltas, exceções aprovadas uma a uma, invariante dos nomes e equivalência por valor com cobertura de ramos.
- **Decision:** (e). (1) **Versão.** A V4.4, gerada da tag `v4.3` por `python/gerar_v4_4.py` em `build/`; a cópia para `excel/` é um commit próprio. A V5.0 continua reservada ao incremento 9. (2) **Regra da troca** (spec §3.3), aprovada uma vez: nas abas 03 a 14, cada operando que é referência a uma única célula (com ou sem aba, com ou sem `$`) e destino exato de um nome definido é trocado por esse nome; nada mais muda no texto. Texto entre aspas, funções e operadores não mudam; destino ambíguo (dois nomes na mesma célula) para o gerador com erro. (3) **Cobertura de nomes** (spec §3.2, reduzida): intervalos, colunas inteiras e a linha própria da ficha da 03_TARGETS que não tem nome ficam por endereço. (4) **Exceções** aprovadas uma a uma (`gerar_v4_4.alteracoes()`): X2 (16_EQUILIBRIO F188, limitação do K, EDR-066 item 5), X3 (14_DASHBOARD B48, diâmetros do aviso do R), X4 (00_README A3, versão) e X5 (15_CHANGELOG A24:C24, com "24 nomes novos"). (5) **Invariante** (spec §3.5): nas abas 03 a 14 da V4.4, toda referência a célula única é por nome; sobram por endereço só intervalo, coluna inteira e, na 03_TARGETS, a linha própria da ficha sem nome. (6) **Verificação no lugar do CA-07 por texto:** TC-WB44-001 (regeneração por conteúdo), TC-WB44-002 (regra da troca com as exceções), TC-WB44-003 (invariante), TC-WB44-004 (migração por nome), TC-WB44-005 (equivalência por valor, tolerância zero, 61 casos) e TC-WB44-006 (cobertura de ramos), mais a mutação 4/4. A V3.0 a V4.3 não mudam; a V4.5 volta ao CA-07 por texto, contra a V4.4. (7) **Suíte única** no fim do incremento 8, sem `--pular-recentes`, no Excel e no LibreOffice (spec §7).
  - **Achado dos 24 nomes (A1; aprovado em 2026-11-09).** A medição refeita (Task 11) mostrou que as "9 células soltas" da spec eram 9 referências a 6 células, e que as referências da 10_TIRE apontam para 18 células únicas sem nome (13_VALIDATION B37:B39 e 16_EQUILIBRIO E188:E190 completam as 24). Pelo invariante, a V4.4 dá nome às 24 (`data/nomes_V4_4.csv`); a alternativa recusada era só 6 nomes e a 10_TIRE inteira como exceção, o que deixaria referências por endereço justamente na aba do pneu. O plano dizia 23 por erro de soma: o total correto é 24 nomes novos e 1290 nomes na V4.4 (1266 + 24). A X5 foi corrigida para "24 nomes novos" antes da cópia para `excel/`.
  - **Linha própria da 03 que já tem nome (ruling do Task 11).** A frase "a linha própria da 03_TARGETS não é tocada" da spec §3.3 é ambígua. A regra principal e a medição aprovada contam essas trocas: referência de linha própria cuja célula **já tem nome** é trocada pelo nome como qualquer célula (77 referências, 42 nomes; sem isso, as 2664 trocas cairiam para 2587). Só a linha própria sem nome fica por endereço, o que a spec §3.5 permite. Efeito sobre valor: nenhum.
  - **Medição.** Abas 03 a 14: 454 fórmulas e 3274 operandos; 412 já são nome, 2664 trocáveis, 35 linha própria sem nome, 36 intervalos, 4 colunas inteiras e 123 referências a 24 células soltas; 462 `IF`, 350 `IFERROR`, nenhuma função volátil. Resultado: 422 fórmulas reescritas e 6 células de exceção (428 células diferentes), 2787 trocas de operando, 146373 fórmulas, 1290 nomes.
  - **Equivalência por valor.** Tolerância zero (números, textos, booleanos e erros idênticos em todas as células de todas as abas), no mesmo motor, em cópias. Casos: nominal, 30 perturbados (semente `20261109`, ±20 %, sinal mantido, inteiro continua inteiro, vazio continua vazio, lista só com opção válida), 4 dirigidos do D3 e 26 dirigidos da cobertura: 61 casos, 0 diferença no Excel. Os perturbados são sintéticos de teste e nunca dado do carro. O `DIR_ESQUERDA` do D3 foi trocado por `DIR_DIREITA`, porque "Esquerda" já é o valor nominal. `LIMITE_S` por caso: 120 s, aprovado pelo usuário em 2026-11-09 (medido: média 66,1 s, máximo 89,0 s; a previsão da A4 era de 30 s por caso).
  - **Cobertura de ramos.** 1624 lados em 812 ramos, 1552 cobertos, 72 não cobertos aprovados pelo usuário em 2026-11-09 (motivos A 14, B 4, C 36, D 16, E 2; texto de cada motivo em `tests/test_workbook_v4_4.py`). Com `DDS_CASOS44` definido (subconjunto de casos), o TC-WB44-006 sai **PULADO**, nunca PASS, porque a cobertura com subconjunto não fecha; a rodada completa o exige inteiro.
- **Rationale:** A prova de que a troca não muda nada é o teste de texto (TC-WB44-002); a equivalência por valor mostra igualdade nos pontos testados. As duas juntas são o critério, e nenhuma substitui a outra. A ausência de funções voláteis (conferida de novo pelo teste) é o que permite tolerância zero sem exceções. Aprovar a regra uma vez, com as exceções listadas, evita 422 aprovações por célula sem perder rastreio: o catálogo gerado lista antes e depois de cada célula.
- **Evidence:** Spec `docs/superpowers/specs/2026-11-09-inc8-fundacao-nomes-design.md`; `docs/registro-de-versoes-V4_4.md` e `docs/registro-de-versoes-V4_4-celulas.md`; `tests/test_v4_4.py`; `tests/test_workbook_v4_4.py` (Excel: 5 PASS de 5; 61 casos, 0 diferença); `tests/mutation_planilha_v44.py` (4/4). Suíte única do incremento 8 (2026-11-10 e 2026-11-11): no Excel, sobre 01930ef, todos os itens PASS menos o CA-09 `test_workbook_v4_3`, que estourou o limite padrão de 1800 s sem conferência falha; refeito sozinho sobre 44341e8 (limite de 7200 s), 3/3 em 2595,4 s (só esse item, por decisão do usuário). No LibreOffice, sobre e3dc12b, todos os itens PASS menos o mesmo `test_workbook_v4_3`, que sai com código 3 porque o TC-WB43-005 só roda no Excel (COM); o 003 e o 004 refeitos no LibreOffice, 2/2 (decisão do usuário: registrar; a correção do teste e do executor é pendência do PR). Logs: `docs/migracao/verificacao-inc8-excel.md` e `verificacao-inc8-excel-v43.md` (Excel) e `verificacao-inc8-libreoffice.md` e `verificacao-inc8-libreoffice-v43.md` (LibreOffice).
- **Assumptions:** O Excel recalcula igual as duas cópias; a V4.3 e a V4.4 não têm função volátil; a viva do Drive nunca é gravada, recalculada nem salva por ferramenta. "Passou" é a V4.4 reproduzir a V4.3, não validação física.
- **Consequences:** Cada nome de entrada continua apontando para a mesma célula (TC-WB44-004), então os dados que a equipe preencher na V4.3 migram por nome para a V4.4. Copiar uma fórmula à mão para outra célula fica mais arriscado com nome absoluto, mas a regra do projeto já proíbe mudar fórmula fora do gerador. A V4.4 muda 428 células em relação à V4.3, sem mudar valor. A suíte única do Task 19 (2026-11-11) confirmou a V4.4 e promoveu o EDR-064 e este registro a VERIFIED.
- **Affected_Artifacts:** `excel/FSAE_EV_Suspension_Fase1_V4_4.xlsx`; `python/reescrita_nomes.py`; `python/nomes_v4_4.py`; `python/gerar_v4_4.py`; `python/viva.py` (`REFERENCIAS["V4.4"]`); `data/nomes_V4_4.csv`; `tools/comparar_planilhas.py`; `tools/rodar_testes.py`; `docs/registro-de-versoes-V4_4.md`; `docs/registro-de-versoes-V4_4-celulas.md`; CLAUDE.md.
- **Affected_Tests:** TC-WB44-001 a 004 (`tests/test_v4_4.py`); TC-WB44-005 e 006 (`tests/test_workbook_v4_4.py`); mutação da planilha V4.4 (`tests/mutation_planilha_v44.py`, 4).
- **Dependencies:** EDR-058, EDR-059, EDR-060, EDR-066, EDR-069.
- **Approval_Conditions:** O fechamento (troca da viva do Drive, PR, merge e tag `v4.4`) depende de nova confirmação do usuário; o VERIFIED depende da suíte única.
- **Reopening_Criteria:** O TC-WB44-005 ou o TC-WB44-006 falhar na suíte única; um nome da V4.3 mudar de destino; o usuário rejeitar uma das exceções X2 a X5 ou a lista de ramos não cobertos.
- **Related_Decisions:** EDR-058, EDR-059, EDR-060, EDR-064, EDR-066, EDR-069.
- **Source_Conversation_or_Document:** Spec e plano do incremento 8 (`docs/superpowers/specs/2026-11-09-inc8-fundacao-nomes-design.md`, `docs/superpowers/plans/2026-11-09-inc8-fundacao-nomes.md`); aprovações A1 a A5 do usuário, 2026-11-09.

### EDR-071 — Pneu com variação de pressão: interpolação rotulada de saídas, comparação e escolha com banda heurística

- **Date:** 2026-11-03
- **Status:** VERIFIED (2026-11-11; implementado e verificado; não implica validação física). Aprovado em 2026-11-03 (spec aprovada sem mudanças e ID autorizado: "Autorizo").
- **Context:** O usuário dividiu a "parte dinâmica" do pneu em três subprojetos (A. pneu com variação de estado, B. transiente, C. dinâmica do veículo). O A vem primeiro porque é o único com dado real: os quatro `.tir` PAC2002 do TTC Round 6, Hoosier R25B 20.5x7-13 em aro de 7 in, a 8, 10, 12 e 14 psi. Os perfis são ajustes independentes e os coeficientes não são monotônicos com a pressão (PDX1 2,85/2,67/2,81/2,39; PKY1 −42/−53/−58/−58; FNOMIN e FZMAX também diferem). Nos quatro, todos os termos de pressão do PAC2002 (PPX*, PPY*, QPZ1-2, QPX1) valem zero, e o `tire_model` recusa PP* ≠ 0 e IP ≠ IP_NOM. Só as saídas (forças, μ, Cα) se comparam entre perfis. R25B substitui o R60A da equipe, e a pressão do `.tir` é a de ensaio, não a pressão fria de box (a confirmar). Spec: `docs/superpowers/specs/2026-11-02-pneu-estado-design.md`.
- **Question:** Como comparar os quatro perfis de pressão no pneu e no carro, apoiar a escolha da pressão e expor a pressão contínua entre 8 e 14 psi, sem estimar parâmetro e sem tratar diferença menor que a incerteza como vantagem?
- **Alternatives:** (1) família discreta de perfis mais interpolação linear das saídas; (2) PP*/QPZ ajustados no OptimumTire, ou seja, um ajuste de ajustes, sem medição, que exigiria rever o EDR-015; (3) só a comparação discreta (A1), sem pressão contínua.
- **Decision:**
  1. **Abordagem 1:** família discreta de quatro perfis e interpolação linear das saídas. A abordagem 2 fica como degrau futuro; a 3 fica contida na 1 (A1 é a primeira etapa).
  2. **A2:** interpolação linear das saídas Fx, Fy, Mx, My e Mz no mesmo ponto (Fz, α, γ, κ, vx), com w = (p − p_lo)/(p_hi − p_lo), μ_eff recalculado de Fx e Fy e nenhum parâmetro estimado (compatível com o EDR-015). O pico da curva interpolada é reportado como o intervalo [max(mistura), mistura(max)]. **Emenda o item 6 do EDR-067:** "sem interpolar" passa a "sem interpolar coeficientes; saídas só pela rota rotulada `tire_pressure.evaluate_interpolated`". Na pressão exata, o resultado é bit a bit igual ao `evaluate_static`; recusa fora de [8, 14] psi, fora da interseção das faixas dos vizinhos e vizinhos com `revision_id` diferentes.
  3. **Métricas e indicadores da spec §6:** Cα e Cα/Fz como métrica principal; Cγ, Cκ, μy e μx de pico com o α e o κ do pico, penalidade de transferência, rigidez vertical e, em anexo, a trilha t0; indicadores de incerteza ao lado de cada métrica (|LOO|, assimetria ±α, monotonicidade). Tabelas sem ranking.
  4. **Regra da banda e regra simétrica (spec §8, com as divergências do item 9):** banda é faixa heurística, não intervalo de confiança. Pneu: max(|LOO| da métrica, assimetria ±α, piso numérico). Carro: max(|LOO| do carro, `resolucao_ms2`), com o LOO do carro obtido interpolando as **saídas** do carro (a_y_lim, K) de 10 psi a partir de 8 e 12, e de 12 a partir de 10 e 14. A assimetria fica fora (já está no "sentido pior"). 8 e 14 psi: banda não medida; usa-se a maior banda interna (inclui resolução ou piso, não o maior |LOO| cru), rotulada "limite inferior", e essas pressões nunca são declaradas melhor sozinhas. Regra simétrica: A e B indistinguíveis se |X_A − X_B| ≤ max(banda_A, banda_B). Borda: pressão cujo critério é afetado vira "não decidível" (não é excluída). a_y_lim é afetado quando alguma roda no limite chega a ALPMAX naquele perfil; Cα nunca. Saída: a melhor (se houver), o conjunto indistinguível, as não decidíveis, critério, variante de KT (roda as duas e diz se o veredito muda), bandas e rótulos. "Todas indistinguíveis" é desfecho válido e esperado com estes dados.
  5. **Critérios de lista fechada:** `a_y_lim` (máximo) e `C_alpha_operacao` (máximo, na Fz estática por eixo). `K`, `TARGET-006` e `TARGET-007` são recusados ("meta TBD") enquanto a meta for TBD; só entram com alvo definido na ficha. Sem ranking que misture critérios.
  6. **Guarda no loader:** `tire_model_static` passa a recusar QPZ1, QPZ2 e QPX1 ≠ 0 (o `tire_model` e a camada estática não os implementam), e a mensagem do `at_pressure` cita a rota interpolada, mantendo a palavra "Interpolação".
  7. **Carro:** `comparar_carro` roda o caso da V4.1 com o `ds` de cada perfil (`perfil_ajustado`: λ ≠ 1 do caso copiados; FZMAX reescrito para o teto comum de 1521 N, rotulado; diferença de coeficiente que não é λ listada nos rótulos). Variantes de rigidez vertical: (a) KTF/KTR do caso, fixos (só aderência); (b) KT = `VERTICAL_STIFFNESS` do perfil nas quatro rodas (efeito no K_φ). Recusa receber um `.tir`. Nome de coeficiente ausente no perfil é erro (nunca preenchido em silêncio). A robustez à perda TTC→pista usa a varredura de λ (`eq.varredura_pneu`) só no sentido esquerdo, com a hipótese de que a perda é a mesma em todas as pressões.
  8. **A3 e B só registrados** (spec §12). Degraus futuros: A2 no carro; ajuste PP*/QPZ (rever o EDR-015 e a recusa de PP* do loader); `ds` por eixo para pressão diferente entre frente e trás.
  9. **Divergências da spec §8 (decisões do controlador, confirmadas pelo usuário em 2026-11-11 no PR #41, depois da análise do conselho):**
     1. **Sinal do Cκ:** Cκ = +∂Fx/∂κ, não −∂Fx/∂κ da spec §6. No `.tir` Fx > 0 para κ > 0 (TC-TIRE-004b) e a Kx do PAC2002 é positiva; o sinal da spec copia a forma do Cα. Está em `tire_pressure.metricas_pneu` e no check 018h (contra uma diferença central independente).
     2. **Banda dos extremos (8 e 14 psi):** a maior banda interna, incluindo resolução ou piso, e não o maior |LOO| cru da spec. Uma banda menor que a resolução não faria sentido. Está em `comparacao_pressao._bandas_com_extremos`.
     3. **Banda do Cα sem termo de assimetria:** a assimetria da spec é adimensional (pico de μy) ou em N (Fy em α = 0), e não há conversão com fonte para N/rad. O termo de assimetria da spec fica sem uso em critério real (`banda_pneu(vals, None)` no critério `C_alpha_operacao`); ele continua sendo apresentado como indicador. Consequência: a banda do Cα fica mais estreita que a da spec, o que é MENOS conservador (pesa a favor de declarar diferença).
     4. **Regra 3 do `decidir`:** o veredito fica suspenso quando existe pressão não decidível. Com pico na borda o valor é limitante inferior e a pressão não decidível pode superar a candidata; declarar uma melhor excluiria na prática o que a spec manda não excluir. Está em `comparacao_pressao.decidir`.
     5. **Piso numérico da banda do pneu:** `PISO_NUMERICO_REL = 1e-6`, relativo ao valor. A spec não dá valor; é escolha heurística declarada, sem fonte, dominada pelo LOO, e deve ser tratada como "a confirmar" (heurístico, sem fonte).
     6. **Valor de borda no LOO dos vizinhos:** um valor que é limitante inferior (pico na borda) entra no LOO dos nós vizinhos como se fosse valor pleno; o efeito fica registrado aqui e não é corrigido.
     7. **Caso 020b demonstrativo:** LMUX = LMUY = 0,5 e o LKY = 1,1 do λ do caso; é fixture de teste, nunca dado do carro.
     8. **`diferencas_fora_de_lambda`:** compara contra o perfil de 12 psi (a 10_TIRE do caso), uma vez.
     9. **Complemento do `test_workbook_v4_1`:** log em `docs/migracao/verificacao-pneu-pressao-excel-v41.md`.
     10. **Extremos não resolvidos (ajuste depois da análise do conselho, 2026-11-11):** uma pressão decidível q ≠ x* com banda não medida (8 e 14 psi, banda = maior banda interna, rotulada "limite inferior") e |x* − x_q| > max(banda_x*, banda_q) é **não resolvida**, nem indistinguível nem excluída. Porque um limite inferior da incerteza não prova que a pressão seja pior: a regra anterior ("fora do conjunto") inferia no sentido errado (no relatório real do eixo F, 8 e 14 psi saíam "fora do conjunto" com 3,21 e 4,59 > 2,25 kN/rad). Desfecho: "; {ps} psi não resolvidos: banda só limite inferior (a diferença não prova que sejam piores)"; se x* ficaria sozinha, "veredito suspenso: {ps} psi não resolvido(s) (banda só limite inferior)", combinado com a mensagem dos não decidíveis quando há ambos. Está em `comparacao_pressao.decidir` (regra 4) e no check TC-TIRE-022m.
     Se o usuário rejeitar algum ponto, o EDR é reaberto (Reopening_Criteria).
- **Rationale:** Ajustar o modelo de pressão do PAC2002 seria um ajuste de ajustes, sem medição, e o erro de interpolação deixando um perfil de fora (μy −4 %, Cα −6,5 %, μx −10 a −11 %) é da ordem do efeito da pressão. Interpolar só saídas, rotuladas, não estima parâmetro e mantém o EDR-015. A banda e a regra simétrica impedem declarar vantagem menor que a incerteza; "todas indistinguíveis" é resultado, não falha. Cα é o sinal mais consistente com a pressão (Milliken, RCVD §2.6, p. 54-55), por isso é a métrica principal; o μ de pico a 14 psi cai na borda ALPMAX e é só limitante inferior.
- **Evidence:** `tests/test_tire_pressure.py` 109 PASS, 0 FAIL, de 109 testes na suíte única no Excel sobre o commit 0b421df, 2026-11-11 (`docs/migracao/verificacao-pneu-pressao-excel.md`; nessa suíte todos os itens deram PASS menos o CA-09 `tests/test_workbook_v4_1.py`, que estourou o limite de 1800 s sem nenhuma conferência falhar e foi refeito sozinho no mesmo commit, 5 PASS, 0 FAIL, de 5 testes: `docs/migracao/verificacao-pneu-pressao-excel-v41.md`). `tests/test_tire_static.py` 87/87 na mesma suíte. Números reproduzidos do TC-TIRE-018e (erro relativo da interpolação de saídas, deixando de fora o perfil): μy a 10 psi −0,04712; Cα a 10 psi −0,06469; μx de tração a 12 psi −0,09594; μx de frenagem a 12 psi −0,10564; Cα a 8/10/12/14 psi = 46560,4 / 53204,7 / 52965,1 / 49609,1 N/rad. Borda a 14 psi (TC-TIRE-016a): em Fz 300/700/1054/1500 N com γ = 0, `mu_y_pos.borda` e `mu_y_neg.borda` são verdadeiros e o rótulo "limitante inferior, sem pico interior" está em `rotulos`. Os números do 018e e da 016a foram conferidos rodando `tests/test_tire_pressure.py` de novo em 2026-11-11 (109/109). Reverificação depois do ajuste do conselho (item 9.10), sobre o commit 3b643b8 (log `docs/migracao/verificacao-pneu-pressao-ajuste-conselho.md`): `tests/test_tire_pressure.py` 110 PASS, 0 FAIL, de 110 testes (o N passou de 109 para 110 com o check novo TC-TIRE-022m) e `tests/test_tire_static.py` 87/87; a suíte inteira não foi repetida por decisão do usuário (2026-11-11), porque nenhum outro item importa os módulos tocados. Status segue VERIFIED.
- **Assumptions:** Os rótulos da spec §5 valem em toda saída (R25B ≠ R60A, nem a tendência se transfere com certeza; μ absoluto do TTC não transferível; pressão de ensaio ≠ pressão fria, a confirmar; Validation = NOT_VALIDATED; INTERPOLADO quando for o caso; caso demonstrativo T09/E03 com coeficientes de 12 psi como linha de base, não o T11). A perda TTC→pista é a mesma em todas as pressões.
- **Consequences:** Existe a comparação por pressão no pneu e no carro, com veredito que pode ser "não decidível" ou "indistinguíveis". Nada entra na planilha, e a pressão contínua não chega ao carro (degrau futuro). O ID TC-TIRE-011 em diante é autorizado para os testes.
- **Affected_Artifacts:** `python/tire_pressure.py` (novo); `python/comparacao_pressao.py` (novo); `python/tire_model_static.py`; `tools/relatorio_pressao.py` (novo); `tools/rodar_testes.py`; `docs/superpowers/specs/2026-11-02-pneu-estado-design.md`.
- **Affected_Tests:** TC-TIRE-011 a TC-TIRE-023 (`tests/test_tire_pressure.py`); `tests/test_tire_static.py` continua 87/87 e `tests/test_tire_model.py` 43/43.
- **Dependencies:** EDR-004, EDR-015, EDR-039, EDR-067.
- **Approval_Conditions:** Nenhuma além dos rótulos obrigatórios; a pressão de ensaio ≠ pressão fria segue a confirmar com a equipe.
- **Reopening_Criteria:** Chegar `.tir` do R60A ou dado de pressão e temperatura em pista; dado bruto do TTC; o usuário rejeitar a regra da banda; a comparação com o OptimumTire alterar o Mx ou o Mz do EDR-067 de modo que mude o veredito.
- **Related_Decisions:** EDR-015, EDR-039, EDR-067 (o item 6 é emendado por este registro).
- **Source_Conversation_or_Document:** Spec `docs/superpowers/specs/2026-11-02-pneu-estado-design.md`, commits b889db9 e 9aa73d3; conversa de 2026-11-02 a 2026-11-03 com dois conselhos (padrão, 4 assentos; leve, 3 assentos); "Autorizo" (2026-11-03). O número 071 foi autorizado pelo usuário em 2026-11-09 (o 070 previsto passou ao incremento 8).

### EDR-072 — Física do K: parcela de tração e escolha do estudo

- **Date:** 2026-11-30
- **Status:** APPROVED (2026-12-01; usuário, 2026-12-01: "Approve as recommended" (passo do usuário, `docs/inc9/passo-usuario.md`); forma (ii); Validation = NOT_VALIDATED).
- **Context:** O K da planilha (gradiente de subesterço, 16_EQUILIBRIO) sai sem compliance, sem torque de alinhamento e sem a força de tração. A escada do inc. 6 mostra o tamanho do que falta: a linha "planilha V4.3" difere da linha `todas` em ΔK = +1,57 °/g (`docs/inc6/escada-caso-sintetico.md`). O usuário decidiu, em 2026-11-11 (D3 da spec do inc. 9), seguir pelo caminho A: a parcela de força de tração do Gillespie (p. 223-224, eq. 6-62 em diante), com o Fx do arrasto e da resistência ao rolamento e a perda de rigidez lateral do pneu em forma fechada. A forma da perda de rigidez fica para um estudo.
- **Question:** Que forma da parcela de tração entra no oráculo do K (e, no passo seguinte, na planilha V5.0): só a componente direta do Fx, ou a direta mais a perda de rigidez lateral do pneu traseiro com o Fx?
- **Alternatives:** (i) só a parcela direta (componente lateral do Fx, eq. 6-67 do Gillespie: subesterço quando Fx_r > 0 num RWD); (ii) direta mais a perda de rigidez lateral pelo peso combinado do próprio PAC2002 (G_yκ, com os coeficientes do `.tir` em uso; só vale se esses coeficientes existirem no arquivo, porque a p. 299 do Gillespie é qualitativa e não dá equação. A parcela de perda de rigidez é a do efeito de sobresterço; a parcela direta, da eq. 6-67, é de subesterço com Fx_r > 0 num RWD); (iii) manter o K sem tração, o que o D3 do usuário já afastou. Cada alternativa mantém o rótulo do K honesto sobre o que ficou de fora.
- **Decision:** PENDENTE do usuário. **Recomendação do estudo (2026-12-01): forma (ii), `"direta+rigidez"`**, a mais próxima do Python completo (MMM acoplado, pac2002) em todo a_y ≥ 0,5 g, nos dois casos e nos dois R; nenhuma das formas inverte o veredito, porque o veredito vem da saturação dos eixos e não do K. Implementada no oráculo como `k_com_tracao(caso, ay, forma=...)` (commit d2896d4, TC-KTR-001 a 003). Achados do estudo que vão junto: (1) a parcela direta **traseira** da eq. 6-63 do Gillespie não existe no balanço de corpo rígido do projeto (`mmm._avalia`: o Fx_r fica fora do resíduo lateral e do momento); a decisão do caminho A a mantém, e a alternativa sem ela (direta dianteira + rigidez traseira) ficaria mais perto do MMM, mas não está na spec; (2) perto do limite nenhuma forma acompanha o MMM (1,61 g: MMM −0,33 °/g, forma (ii) −0,02 °/g), porque o C_r' é avaliado em α_0 e não no α real; (3) a parcela fica abaixo de 0,03 °/g em módulo até 1,61 g no caso sintético que satura (cerca de 10 % do K) e não explica os −1,57 °/g entre as linhas `todas` e `planilha V4.3` da escada; (4) o Fx da forma v43 coincide com a 1ª ordem do arrasto induzido do pneu-1, exceto com o Ackermann em a_y baixo (a v43 corta o α em 0); (5) os coeficientes RBY*/RCY1 existem nos dois .tir do TTC usados. Já fixado pela spec (§4.2, C2) e pelo plano (D1): função nova (`k_com_tracao`) em `python/equilibrio_linear.py`, sem mexer em `ParcelasK` e `parcelas_k` (os 18 checks do equilíbrio linear não mudam); o Fx traseiro vem de `equilibrio.fx_exigido_traseira` na forma v43, nunca de uma conta reescrita; o Fx dianteiro é −Crr·W_f; tração na traseira (RWD, a confirmar para o T11); CdA e Crr vazios por padrão dão o resultado da V4.4; o K com a parcela é secante no a_y do skidpad (o Fx cresce com a_y), não derivada em a_y → 0, e o rótulo diz isso; o rótulo novo é "sem compliance e torque de alinhamento; tração por aproximação (Gillespie p. 223-224)". **Critério de escolha do estudo (spec §4.2):** a forma não inverte o veredito (EDR-065, item 3) e, entre as que passam, a mais próxima do Python completo, com a mais simples em caso de empate. Se nenhum eixo satura no caso, o critério do veredito sai "sem sinal" e a escolha é a forma (i). O ΔK restante é informação, sem tolerância. Se a parcela for desprezível perante a incerteza das entradas, o estudo diz isso, e ela entra assim mesmo.
- **Decisão do usuário (2026-12-01):** forma (ii), `"direta+rigidez"`, no oráculo e na planilha V5.0 (bloco B-K-TRACAO), com o caminho A como está (a parcela direta traseira fica); a parcela é avaliada no a_y limite da 16_EQUILIBRIO, o do veredito (P1 e P2 do passo do usuário). SUS-1012 aprovado para a parcela.
- **Ajuste da revisão do PR #47 (2026-12-01, controlador):** a parcela de rigidez passa a ser −W_r·(1/C_r'(Fx) − 1/C_r'(Fx = 0))/G, com a base na rigidez do κ que dá Fx = 0, e não na de κ = 0. Os offsets do PAC2002 (SHx, SVx) dão Fx ≠ 0 em κ = 0, e a base antiga deixava a parcela em +4,5e-6 rad/(m/s²) com Fx = 0 (sinal oposto ao documentado). O TC-KTR-001 passou a conferir a continuidade (Fx = 0 dá k_rigidez = 0), o valor da parcela direta refeito à parte e o K None com Fx acima do atrito. Os dados do estudo foram regerados; a escolha da forma (ii) não mudou, e os números do estudo foram atualizados (em 1,608 g, (ii) = −0,0201 °/g).
- **Rationale:** A tração é a maior parcela física que o K da planilha ignora, e o Python completo (o MMM) já a contém. Uma função à parte preserva os testes existentes e deixa a comparação com o Python completo como regressão. O estudo existe para não escolher a forma pela intuição: as duas parcelas têm sinais opostos (a direta subesterça, a perda de rigidez sobresterça), de modo que a soma pode ficar menor do que cada uma.
- **Evidence:** Spec `docs/superpowers/specs/2026-11-11-inc9-v5-0-coerencia-design.md` §4.2 e C2 (seção 11); plano `docs/superpowers/plans/2026-11-11-inc9-v5-0-coerencia.md` (D1); `docs/inc6/escada-caso-sintetico.md` (ΔK = +1,57 °/g da linha "planilha V4.3"); `docs/pneu/sensibilidade-e-arrasto.md` (arrasto induzido, EDR-075); Gillespie, p. 223-225 (eq. 6-62 a 6-67, conferidas na imagem do PDF; o sinal do 3º termo da 6-65 é ilegível na imagem e o estudo usa a 6-67) e p. 299 (só qualitativa); estudo `docs/inc9/estudo-k-tracao.md` e dados `docs/inc9/estudo-k-tracao-dados.md` (caso sintético, rotulado), gerados por `tools/estudo_k_tracao.py`; `docs/inc9/escada-v5.md`.
- **Assumptions:** RWD com o motor no chassi, atrás (a confirmar para o T11); CdA e Crr sem fonte do T11 ficam "a confirmar", com Origem; os coeficientes combinados do `.tir` existem (conferido no estudo: RBY*/RCY1 nos dois .tir) e valem para o pneu do caso (o .tir é do TTC, não do pneu do T11). Nota do controlador (2026-11-30): CdA (16_EQUILIBRIO B13) e Crr (B14) **já existem na V4.4** como entradas, usadas pela chave h9; a C8 da spec, que os chama de "entradas novas", precisa ser revista no passo do usuário (Task 15). Só o "valor real do setup" (EDR-073) é entrada nova de fato.
- **Consequences:** Se aprovada, a V5.0 ganha o K com tração por aproximação no bloco de física (`passe_fisica`), com SUS novos propostos só no passo do usuário (por volta de SUS-1012 a 1015). O relatório da escada da V5.0 (`docs/inc9/escada-v5.md`) mostra a diferença restante contra o Python completo. Se o usuário recusar a parcela, o K fica como na V4.4 e o rótulo não muda.
- **Affected_Artifacts:** `python/equilibrio_linear.py` (função nova); `docs/inc9/estudo-k-tracao.md` (e -dados.md); `tools/estudo_k_tracao.py`; `docs/inc9/escada-v5.md`; planilha V5.0 (16_EQUILIBRIO, passe_fisica).
- **Affected_Tests:** TC-KTR-001 a 003 (`tests/test_k_tracao.py`, 3/3 em 2026-12-01: sinais das parcelas, vazio = V4.4, ponto de avaliação); TC-WB50 na 9c.
- **Dependencies:** EDR-057, EDR-060, EDR-064, EDR-065, EDR-066, EDR-069, EDR-075.
- **Approval_Conditions:** Estudo do K concluído e revisado; o usuário escolhe a forma no passo do usuário (Task 15), com a revisão da C8 (CdA e Crr já existem na V4.4); SUS autorizados nesse passo.
- **Reopening_Criteria:** O estudo mostrar que a parcela inverte o veredito nas duas formas; a forma (ii) depender de coeficientes que o `.tir` não tem; chegar um caso do T11 com o eixo saturando (o estudo deve ser refeito); o T11 não ser RWD.
- **Related_Decisions:** EDR-057, EDR-060, EDR-064, EDR-065, EDR-066, EDR-073.
- **Source_Conversation_or_Document:** Spec do inc. 9 (§4.2, D3, C2 e C8) e plano (D1), usuário e controlador, 2026-11-11; ajuste de 2026-11-30 (numeração dos EDRs).


### EDR-073 — Coerência completa: malha fechada, custo, efeito no objetivo e motivos do NÃO AVALIÁVEL

- **Date:** 2026-11-30
- **Status:** APPROVED (2026-12-01; usuário, 2026-12-01: "Approve as recommended" (passo do usuário, `docs/inc9/passo-usuario.md`); Validation = NOT_VALIDATED).
- **Context:** O estado de coerência de cada ficha de meta (`metas.estado_coerencia`, EDR-061) tem hoje três regras: vocabulário, sobredeterminação e TBD. A spec da V4.0 (§4.4 e §5, itens 1c, 4, 5, 6 e 9) previu três regras que ficaram para depois: malha fechada, custo do comportamento e efeito no objetivo. O inc. 9 as traz.
- **Question:** Como o estado de coerência passa a usar o valor real do setup, o custo do comportamento e o efeito no objetivo, sem inventar tolerância nem pontuação?
- **Alternatives:** (a) só a malha fechada, deixando custo e efeito para depois; (b) as três regras, na ordem de precedência abaixo das existentes; (c) efeito no objetivo em pontos do skidpad no lugar de segundos (recusada na D6: a fórmula de pontos usa o T_min da prova, que a planilha não tem; ver a pergunta registrada no EDR-074).
- **Decision:** Proposta (b), pela spec §4.3 e C4 a C6:
  1. **Malha fechada (item 6).** Campo novo na ficha, "valor real do setup" (mola de catálogo, barra disponível). Preenchido: o valor volta ao modelo direto e a ficha mostra o resíduo (grandeza resultante com o valor real menos o target). Resíduo fora da tolerância numérica é CONFLITO, com o motivo "resíduo da malha fechada". Campo vazio é NÃO AVALIÁVEL ("sem valor real do setup"). COERENTE só com o resíduo dentro da tolerância.
  2. **Custo (itens 1c, 4 e 5).** O custo do comportamento já calculado na 20_EQ_TROCA entra no estado das fichas de equilíbrio. Custo positivo sem EDR é CONFLITO ("custo sem justificativa"); com EDR aprovado, COMPROMISSO DECLARADO. O limiar continua só por EDR ("limiar não definido").
  3. **Efeito no objetivo (D6).** Cada ficha de equilíbrio mostra o Δt do skidpad do acerto atual contra o acerto neutro, em segundos, com o R da 24_CURVA. Informativo: não muda o estado.
  4. **Dois motivos de NÃO AVALIÁVEL (C4).** O vocabulário continua fechado; o motivo distingue "meta sem valor ou papel (TBD)" de "sem valor real do setup", e a 14_DASHBOARD mostra a contagem por motivo, para o painel não ficar igual em toda ficha.
  5. **Δt rotulado (C5).** A célula do efeito leva "DEMONSTRATIVO (R provisório da 24_CURVA)" na própria célula e mostra também o Δt em %. "Acerto neutro" é o cruzamento das saturações na tabela de troca (spec da V4.0 §5, item 4), não K = 0.
  6. **Tolerância do resíduo (C6).** Fixada por método, não escolhida: a resolução numérica do modelo, medida por refinamento da grade, como no EDR-056. O plano diz qual grade e qual caso.
  7. **Ficha-exemplo.** `docs/metas/ficha-exemplo.md`, didática e rotulada DEMONSTRATIVA, preenchida com a TARGET-003 (λ_f), mostrando os quatro estados.
- **Decisão do usuário (2026-12-01):** alternativa (b), bloco B-COERENCIA; tolerância numérica medida (`TOL_RESIDUO`) mais uma tolerância de projeto opcional por ficha, vazia por padrão, que exige EDR citado (P3); ficha com target e sem setup passa a NÃO AVALIÁVEL, e o estado entra no catálogo de dependentes por valor (P10). SUS-1013 a 1015 aprovados (resíduo, efeito no objetivo, contagem por Origem).
- **Ajuste da revisão do PR #47 (2026-12-01, controlador):** (1) setup preenchido sem resultado utilizável do modelo (vazio, N/A, texto de erro com target numérico) passa a NÃO AVALIÁVEL com o motivo "sem resultado do modelo com o setup" (`MOTIVO_SEM_RESULTADO`), em vez de "CONFLITO: resíduo da malha fechada", que dizia que o setup errava o target quando o modelo nem calculou; (2) custo preenchido e não numérico (o N/A da 20_EQ_TROCA) continua sem mudar o estado (TC-COE-002), mas o motivo do COERENTE passa a dizer "custo sem número" (`MOTIVO_COERENTE_SEM_CUSTO`) e não que o custo foi avaliado. Os dois estão no TC-COE-001 e no TC-COE-002.
- **Rationale:** Sem a malha fechada, uma meta "coerente" só diz que os números da meta combinam entre si, não que o setup físico a cumpre. O custo e o efeito no objetivo ligam o painel de metas ao que a 20_EQ_TROCA e a 24_CURVA já calculam, sem criar modelo novo. Segundos (e não pontos) mantêm o resultado livre de qualquer T_min ou T_max sem fonte.
- **Evidence:** Spec do inc. 9 §4.3, C4, C5 e C6 (seção 11); spec da V4.0 `docs/superpowers/specs/2026-10-20-v4-0-metas-equilibrio-design.md` §4.4 e §5; EDR-061 (processo de metas); EDR-056 (método de refinamento da grade). Nenhum teste rodado: ainda não há código.
- **Assumptions:** O custo da 20_EQ_TROCA e o R da 24_CURVA existem e valem como estão na V4.4; o R é provisório e o efeito é DEMONSTRATIVO até haver o traçado do T11. O valor real do setup chega da equipe (mola e barra de catálogo); célula nova vazia não é conflito na migração (C8).
- **Consequences:** Se aprovada, `metas.estado_coerencia` ganha as três regras no bloco de coerência da V5.0 (`passe_estrutura` para a estrutura sem valor novo e `passe_fisica` para o que muda valor, C1), a ficha ganha o campo "valor real do setup" como entrada com nome em `data/nomes_V5_0.csv`, e a 14_DASHBOARD ganha a contagem por motivo. SUS novos só no passo do usuário.
- **Affected_Artifacts:** `python/metas.py`; `python/aba_metas.py`; `docs/metas/ficha-exemplo.md`; planilha V5.0 (03_TARGETS, 14_DASHBOARD, 20_EQ_TROCA, 24_CURVA); `data/nomes_V5_0.csv`.
- **Affected_Tests:** TC-COE-001 a 004 (propostos: malha fechada, custo, motivos, efeito no objetivo); a criar no plano.
- **Dependencies:** EDR-056, EDR-060, EDR-061, EDR-065, EDR-069, EDR-072, EDR-074.
- **Approval_Conditions:** O usuário aprova no passo do usuário (Task 15); a resposta à pergunta do D6 (segundos ou também pontos) fica registrada no EDR-074.
- **Reopening_Criteria:** A medida da tolerância do resíduo não separar o resíduo numérico do físico; a equipe pedir pontos no lugar de segundos; o EDR-065 mudar a regra do NEUTRO (muda o "acerto neutro"); o T11 trazer o traçado real do enduro ou do skidpad.
- **Related_Decisions:** EDR-056, EDR-061, EDR-065, EDR-069, EDR-072, EDR-074.
- **Source_Conversation_or_Document:** Spec do inc. 9 (§4.3, D6, C4 a C6, C8), usuário e controlador, 2026-11-11; ajuste de 2026-11-30 (numeração dos EDRs).


### EDR-074 — Regulamento 2027 como dado; fecha a condição do EDR-069

- **Date:** 2026-11-30
- **Status:** APPROVED (2026-12-01; usuário, 2026-12-01: "Approve as recommended" (passo do usuário, `docs/inc9/passo-usuario.md`); Validation = NOT_VALIDATED). Fecha a condição do EDR-069.
- **Context:** O T11 compete na Formula SAE Brasil 2027 (D2 do usuário, 2026-11-11). A FSAE Brasil não tem regulamento próprio: usa as FSAE Rules da SAE International e publica um Addendum, um Handbook e um Dynamic Events Procedures, com o Addendum prevalecendo onde muda a regra base (D5). A spec previa o rascunho das Rules 2027 como fonte provisória. Em 2026-11-30, antes do download, a versão final já estava publicada. O EDR-069 deixou uma condição pendente: "falta conferir o regulamento da FSAE Brasil no inc. 9".
- **Question:** Que documentos valem como fonte do regulamento, como seus valores entram no código e na planilha, e a conferência do skidpad fecha a condição do EDR-069?
- **Alternatives:** (a) continuar com as Rules 2026 e os valores digitados na planilha; (b) usar o rascunho das Rules 2027; (c) usar a versão final das Rules 2027 mais os documentos FSAEB 2026 como provisórios, com os valores em `data/regulamento.csv` lidos por nome (C7), citando o nome e não o valor nos textos. Escolhida a (c).
- **Decision:** Proposta (c).
  1. **Documentos** (`docs/regulamento/fontes-2027.md`, com URL, versão, data, tamanho e SHA-256): Formula SAE Rules 2027, Version 1.0 (1 Sept 2026), **FINAL**, que substituiu o rascunho (condição 2 da A3 do plano); FSAEB 2026 Rules Addendum V1.3, Handbook V2.1 e Dynamic Events Procedures 2026, **PROVISÓRIOS** até a FSAEB publicar a edição 2027 de cada um. Os PDFs ficam em `references/regulamento/`, fora do Git.
  2. **Dado, não texto (C7).** Os valores usados vão a `data/regulamento.csv` (valor, unidade, documento, edição, regra, página, PROVISÓRIO ou FINAL), lidos por nome. A troca pela edição 2027 da FSAEB vira edição do CSV e regeneração. TC-REG-001 e 002 (`tests/test_regulamento.py`) conferem o CSV contra a nota de fontes e a leitura por nome.
  3. **Conferência da D.10 (`docs/regulamento/conferencia-d10.md`).** Os diâmetros de 15,25 m e 21,25 m e a faixa de 3,0 m não diferem da 24_CURVA (B5 e B6) nem do `python/skidpad.py`. O texto de 2027 confirma o lado dos cones que o EDR-069 supôs: os cones ficam por dentro do círculo interno, e a faixa começa nele. Nada foi corrigido; cada diferença de texto virou bloco candidato para o passo do usuário (B-REGULAMENTO).
  4. **Condição do EDR-069.** A conferência atende "falta conferir o regulamento da FSAE Brasil no inc. 9". A condição pode ser fechada quando o usuário aprovar este EDR; **o status do EDR-069 não muda aqui.**
  5. **Pontos máximos.** O Addendum (BR.2.3, p. 5) substitui a D.1.1 das Rules: dá 90, 75, 120, 100 e 230 para as cinco provas dinâmicas (soma 615) no lugar de 100, 75, 125, 100 e 275 (soma 675); os 1000 pontos do Addendum são o total geral, que inclui as provas estáticas. O skidpad vale 75 de 1000 no total geral nas duas tabelas. As chaves `pontos_max_*` vêm do Addendum e ficam PROVISÓRIAS.
- **Decisão do usuário (2026-12-01):** alternativa (c), bloco B-REGULAMENTO. D6: segundos como resultado principal; pontos só com Tmin digitado como entrada "a confirmar", vazia por padrão (P4). B5 e B6 da 24_CURVA continuam entradas, com o valor do CSV como padrão (P5). Rules 2027 V1.0 FINAL; FSAEB 2026 PROVISÓRIO (P9). Penalidade 0,125 s "a confirmar" contra a FSAEB 2027 (P8). 02_REQUIREMENTS fica fora da V5.0 (P6).
- **Rationale:** Valor de regulamento sem fonte rastreável é o que a regra "nada de valor sem fonte" proíbe. Num CSV com documento, edição, regra e página, a troca de edição deixa de exigir caça de números nos textos da planilha, e o teste acusa chave sem fonte ou fonte sem chave.
- **Evidence:** `docs/regulamento/fontes-2027.md`; `docs/regulamento/conferencia-d10.md`; `data/regulamento.csv`; `tests/test_regulamento.py` (TC-REG-001 e 002); Rules 2027 V1.0, D.10.1.1 (p. 137-138), D.10.1.2 (p. 138), D.10.3.1 e D.10.4.1 (p. 139); Addendum V1.3, BR.1.3 e BR.2.3. Citação curta: "Tmax - 125% of Tmin" (D.10.4.1).
- **Assumptions:** O Addendum de 2026 vale como proxy do de 2027 até sair o novo. A figura do diagrama da D.10.1 não foi vista; a posição dos cones vem só do texto. As Rules 2026 não foram baixadas. A tabela de coeficientes A ajustados do Addendum é figura no PDF e não foi lida.
- **Consequences:** Pendências abertas, todas para o usuário ou para a FSAEB: (1) **penalidade por cone**: 0,125 s nas Rules 2027 (D.10.3.1, usada no CSV) contra 0,25 s no Dynamic Events Procedures 2026; a confirmar quando sair o documento de 2027; (2) **pergunta do D6**: como o Tmax é 125 % do Tmin, os pontos dependem só de Tyour/Tmin e podem sair sem Tmax inventado, mas o Tmin é o melhor tempo dos concorrentes, que a planilha não tem; o efeito no objetivo continua em segundos, ou passa a mostrar pontos com um Tmin de referência digitado e rotulado como estimativa (recomendação do controlador no arquivo da conferência); (3) a 02_REQUIREMENTS cita "FSAE Rules 2026 V1.0" e não foi conferida contra as Rules 2027 (candidato a `B-TEXTOS`); (4) a nota sobre o tempo da prova (média dos dois sentidos, D.10.4.1) e a leitura de B5 e B6 por nome são blocos candidatos, sem valor novo.
- **Affected_Artifacts:** `data/regulamento.csv`; `docs/regulamento/fontes-2027.md`; `docs/regulamento/conferencia-d10.md`; `tests/test_regulamento.py`; planilha V5.0 (24_CURVA B5, B6, F5, F6, e a observação do tempo da prova); `docs/inc9/passo-usuario.md`.
- **Affected_Tests:** TC-REG-001 e 002 (`tests/test_regulamento.py`).
- **Dependencies:** EDR-062, EDR-069.
- **Approval_Conditions:** O usuário aprova este EDR e responde à pergunta do D6 no passo do usuário (Task 15); a penalidade por cone fica "a confirmar" até haver o documento de 2027 da FSAEB.
- **Reopening_Criteria:** A FSAEB publicar o Addendum, o Handbook ou o Dynamic Events Procedures de 2027; as Rules 2027 receberem uma errata na D.10 ou na D.1.1; a figura da D.10.1 mostrar a posição dos cones de outro modo; o T11 mudar de competição.
- **Related_Decisions:** EDR-062, EDR-069, EDR-073.
- **Source_Conversation_or_Document:** Spec do inc. 9 (§4.1, D2, D5, D6 e C7); plano (A3, aprovação prévia de 2026-11-11); conferência da D.10 e nota de fontes, 2026-11-30 (Tasks 5 e 6).


### EDR-075 — pneu-1: estudo de sensibilidade do pneu e arrasto induzido

- **Date:** 2026-11-12
- **Status:** IMPLEMENTED (2026-11-12; a spec `docs/superpowers/specs/2026-11-12-pneu-1-sensibilidade-arrasto-design.md` foi aprovada pelo usuário em 2026-11-12, com os IDs EDR-075 e TC-SEN-001 em diante autorizados; as decisões D7 revista, λ e KT são do controlador, tomadas durante a execução e registradas aqui; Record_Status APPROVED e IMPLEMENTED; Validation = NOT_VALIDATED; VERIFIED não é validado). Verificação: `tests/test_sensibilidade_pneu.py`, 22 PASS, 0 FAIL, de 22 testes. Não mexe na planilha nem nos módulos `equilibrio`, `escada`, `equilibrio_linear`, `comparacao_pressao` e `tire_pressure`, que só são importados.
- **Context:** O roteiro do modelo de pneu (`docs/pneu/roteiro-modelo-de-pneu.md`) lista dezoito degraus e pergunta, no item 16, quais deles mudam alguma decisão do T11. O item 15 pergunta quanto pesa o arrasto induzido pela deriva (Milliken & Milliken, RCVD, §2.9). O pneu-1 responde as duas perguntas só em Python, sobre um caso em arquivo (`data/casos/caso_pneu1_demonstrativo.json`), capturado uma vez da V4.4 e editável. O caso é demonstrativo: dados de outro carro (T09/E03 e TX/E05), o `.tir` do R25B do TTC no lugar do R60A, e `R_m` é o único campo "● Dado do T11". Spec: `docs/superpowers/specs/2026-11-12-pneu-1-sensibilidade-arrasto-design.md`. Plano: `docs/superpowers/plans/2026-11-12-pneu-1-sensibilidade-arrasto.md`.
- **Question:** Como medir, sem número novo e sem inventar fonte, quais fatores do pneu mudam uma decisão do carro, e quanto vale o arrasto induzido pela deriva na grade de acelerações laterais?
- **Alternatives:** (1) um módulo só, como previa a spec §8; (2) ler o caso direto da planilha a cada rodada, o que exige Excel; (3) incluir o termo Fx·κ no arrasto, sem fonte conferida; (4) decidir a energia do enduro com um Crr de catálogo. Escolhidas: o caso em JSON, a divisão em dois módulos (D8), e Fx·κ e Crr fora por falta de fonte.
- **Decision:**
  1. **Regra de "muda decisão" (spec §6.3).** Um fator muda decisão se, na faixa dele, (1) o veredito não fica com um sinal só, ou (2) a_y_lim ou Cα sai da banda heurística do EDR-071. Como cada fator aplica a regra: λ (LMUY, LFZO, LKY) pelo critério 1, com a robustez da combinação 3×3×3 em cada pressão; pressão pelos critérios 1 e 2 (`decidir` da escolha de pressão); KT pelo critério 1 entre as variantes a e b e pelo critério 2 contra a banda da pressão. Banda `None` é "não avaliado", nunca "não muda". "Não muda" quer dizer "não muda neste caso demonstrativo, nesta faixa exploratória", não "não importa para o T11".
  2. **D6, estado de cada decisão.** "sim" se algum critério dá sim; "não" se todos foram avaliados e dão não; "não avaliado" se nenhum dá sim e algum ficou sem avaliação; "não medido aqui" para os degraus da spec §6.1 fora do estudo. Os degraus 7 e 15 ficam "não avaliado": não há Crr com fonte nem regra de decisão para energia, e o arrasto sai como tamanho de efeito.
  3. **D7, revista pelo controlador.** No critério 2 da pressão, só conta como "distingue" a pressão decidível que fica fora de `indistinguiveis` e tem banda medida. A pressão não resolvida (banda só como limite inferior, EDR-071 item 9.10) dá "não avaliado". Com menos de 2 pressões decidíveis, também "não avaliado".
  4. **λ, critério 1 (controlador).** NÃO CONCLUSIVO com "o sinal depende do pneu" dá "sim". NÃO CONCLUSIVO com "N/A em parte da varredura (sem inversão de sinal)" dá "não avaliado" naquela pressão. `veredito_robusto` dá "o sinal depende do pneu" também quando todos os vereditos são NEUTRO; pela letra da §6.3 isso conta como "sim".
  5. **KT (controlador).** N/A nas duas variantes dá "não avaliado" no critério 1.
  6. **Arrasto, D3.** D = Σ −F_y,i·sen α_i, roda a roda, em N (= J/m). O sinal segue a ISO do projeto (α > 0 = velocidade para a esquerda, `tire_model.wheel_forces`). É a projeção do Milliken §2.9, p. 64 e 65 (D = F_x·cos α − F_y·sen α), com a bicicleta da Fig. 2.36, p. 67. No caso normal coincide com F_y·sen|α| da spec §7.2; com empuxo de camber ou toe mantém o sinal certo. Com toe ≠ 0, D(0) > 0 (arrasto do toe), e isso é físico. **Generalizar a bicicleta (2 rodas) para a soma roda a roda é escolha do Claude, não do livro.**
  7. **Fx·κ fora.** O Milliken não separa o termo de escorregamento longitudinal (p. 65). Sem fonte conferida, ele fica fora e aparece como "a confirmar".
  8. **Caso em JSON (D1 e D2).** `caso_de_dados` monta o dicionário que `caso_planilha._caso_de_valores` espera, com as verificações e mensagens da planilha. Os `res_` são recalculados pela regra da célula da V4.4: `m` = `m_sem_piloto_kg + m_piloto_kg` (05_VEHICLE B4); `a` = `L_m·(1 − f_dianteira)` (B9); `b` = `L_m·f_dianteira` (B10); `huF` = `d_pneu_F_pol·0,0254/2·razao_hns_F` (B16); `huR`, o análogo traseiro (B17). `R_m` é entrada primária. `fator_neutro` é entrada, igual a 4/3 (24_CURVA B34 na V4.4), e difere do 1,0 do `relatorio_pressao`; o relatório diz isso. `ackermann_pct` entra com `null` e origem "? A confirmar".
  9. **Grade do arrasto (D4).** De 0 até o a_y_lim do caso (variante a, 12 psi) em passos de 0,1 g; sem a_y_lim, vai até `ay_max_g` e para no último a_y em que `angulos_necessarios` resolve, com o rótulo "sem saturação até X g: grade até o último a_y resolvido". C_f e C_r (D5) usam a mesma rigidez que o K usa (`equilibrio_linear._rigidez_eixo`), isolada numa função.
  10. **Constantes do estudo.** Amplitudes de λ: 0,8, 1,0 e 1,2, só as de `data/varredura_pneu_exploratoria.json` (EDR-055). Pressões: 8, 10, 12 e 14 psi, as da família do TTC. Grade do equilíbrio: `ay_max_g = 2,0`, `passo_g = 0,05`, `n_alfa = 25`.
  11. **Valores de teste que não são do carro.** O toe-in de teste de −0,2° nas duas rodas dianteiras e a tolerância D_i ≥ −0,05 N valem só para o teste (TC-SEN-011). Não são valores do carro.
  12. **D8, divisão de arquivos.** O caso vai para `python/caso_pneu1.py`; `python/sensibilidade_pneu.py` reexporta `ler_caso`, `editar`, `salvar_caso`, `familia_ttc` e `caso_de_dados` para a API da spec §5.3 ficar num lugar só.
  13. **IDs.** TC-SEN-001 a 008, 010 a 022 e 012b em `tests/test_sensibilidade_pneu.py` (22 verificações), e TC-SEN-009 em `tests/test_caso_pneu1_equivalencia.py` (só roda com `DDS_COPIA_V44_RECALC`; sem ela sai com código 3, NÃO EXECUTÁVEL, que nunca conta como PASS). A 012b é a parada da grade do arrasto. `tests/test_caso_pneu1_equivalencia.py` confere a equivalência com uma cópia recalculada da V4.4.
- **Rationale:** Com o caso demonstrativo, o a_y_lim sai N/A em quase todas as corridas (motivo medido: "não satura até 2 g" a 8, 10 e 12 psi e "pico na borda da grade de α em a_y = 0 g" a 14 psi). Sem a_y_lim não há veredito, e sem veredito os critérios 1 e 2 não têm onde se apoiar. Por isso a regra separa "não muda" (avaliado, sem efeito) de "não avaliado" (sem base para dizer). O relatório não afirma que nenhum degrau importa: afirma que, neste caso, nenhum pôde ser avaliado, e diz o que falta (um caso do T11 em que algum eixo sature). A soma roda a roda do arrasto usa a mesma projeção do livro e a mesma F_y que o equilíbrio usa; o TC-SEN-010 confere que a soma das rodas de cada eixo iguala a F_y do eixo.
- **Evidence:** `tests/test_sensibilidade_pneu.py`: 22 PASS, 0 FAIL, de 22 testes (rodado em 2026-11-12, depois da revisão final, com os `.tir` do TTC Round 6 em `DDS_TTC_DIR`). Relatório completo, modo completo, com 39,0 s no total (execução de 42 s): `docs/pneu/sensibilidade-e-arrasto.md`. No caso demonstrativo, o arrasto vai de 0,000 N a 0 g a 392,338 N a 2,00 g (D/(m·g) = 0,12636). A suíte inteira não foi rodada: o estudo só adiciona arquivos e não altera os módulos protegidos (`git diff --stat` contra a main, vazio nesses arquivos e em `excel/`).
- **Assumptions:** Os rótulos da spec §9 valem em toda saída (caso de outro carro, R25B no lugar do R60A, pressão de ensaio, λ exploratório, banda heurística, NOT_VALIDATED, Fx·κ fora, traçado a confirmar). A perda TTC→pista é a mesma em todas as pressões (EDR-071).
- **Consequences:** Existe `tools/relatorio_pneu1.py`, que gera `relatorio.md` e `resultados.json` para qualquer caso editado. Nada entra na planilha. Os itens 15 e 16 do roteiro passam a "feito, com ressalvas" até haver um caso do T11.
- **Affected_Artifacts:** `python/caso_pneu1.py`; `python/sensibilidade_pneu.py`; `tools/relatorio_pneu1.py`; `tools/capturar_caso_pneu1.py`; `data/casos/caso_pneu1_demonstrativo.json`; `tests/test_sensibilidade_pneu.py`; `tests/test_caso_pneu1_equivalencia.py`; `docs/pneu/sensibilidade-e-arrasto.md`; `docs/pneu/roteiro-modelo-de-pneu.md`; `CLAUDE.md`.
- **Affected_Tests:** TC-SEN-001 a 008, 010 a 022 e 012b em `tests/test_sensibilidade_pneu.py` (22 verificações), e TC-SEN-009 em `tests/test_caso_pneu1_equivalencia.py` (só roda com `DDS_COPIA_V44_RECALC`; sem ela sai com código 3, NÃO EXECUTÁVEL, que nunca conta como PASS).
- **Dependencies:** EDR-004, EDR-055, EDR-066, EDR-071.
- **Approval_Conditions:** Nenhuma além dos rótulos obrigatórios. Pendências com a equipe: traçado do enduro, Crr com fonte, fonte do termo Fx·κ, conferência da §5.4 da spec com uma cópia recalculada da V4.4 e confirmação da origem dos campos capturados.
- **Reopening_Criteria:** Chegar um caso do T11 em que algum eixo sature (o estudo deve ser refeito); aparecer fonte conferida para o Fx·κ ou para o Crr; o usuário rejeitar a regra do "muda decisão" ou o sinal do arrasto; a conferência da §5.4 divergir da planilha.
- **Related_Decisions:** EDR-055, EDR-065, EDR-066, EDR-071.
- **Source_Conversation_or_Document:** Spec e plano do pneu-1 (`docs/superpowers/specs/2026-11-12-pneu-1-sensibilidade-arrasto-design.md`, `docs/superpowers/plans/2026-11-12-pneu-1-sensibilidade-arrasto.md`); decisões do controlador na execução do plano, 2026-11-12. O número 075 foi proposto na spec §11 (os EDR-072 a EDR-074 estão reservados ao incremento 9).


## 6. Tabela de rastreabilidade

| Decisão | Parâmetros / requisitos | Artefatos afetados | Testes |
|---|---|---|---|
| EDR-001 | SUS-000, SUS-401..406 | arquitetura §4/§17.1; Standard; Data Contract; hardpoints_V2_0.py (lotus_to_iso8855); planilha 00_README. | TC-HP-010, TC-HP-011a/b, TC-HP-101a-e |
| EDR-002 | SUS-404, SUS-405, SUS-407, SUS-408 | arquitetura §17.2; Standard SUS-404/405/407/408; kinematics_model_V2_0.py. | TC-KIN-106a, TC-KIN-106b |
| EDR-003 | SUS-201, SUS-202, SUS-409 | Standard SUS-201/202/409; suspension_model; planilha 06_SUSPENSION. | TC-009, TC-SUS-V21-001..005 |
| EDR-004 | SUS-401..406 | Todos. | — |
| EDR-005 | todos | arquitetura; Standard; Data Contract; planilha. | — |
| EDR-006 | todos | arquitetura; Standard. | — |
| EDR-007 | todos | arquitetura; Standard; Data Contract §2.1. | — |
| EDR-008 | — | Data Contract; hardpoints_V2_0.py; planilha. | TC-HP-003 |
| EDR-009 | SUS-103, SUS-401 | Standard SUS-103/401/402; planilha 06_SUSPENSION. | TC-007 |
| EDR-010 | SUS-102, SUS-301, SUS-302 | Standard SUS-102/301/302. | TC-002, TC-003 |
| EDR-011 | SUS-103, SUS-104 | Standard SUS-103; suspension_model; planilha 09_LOADS. | TC-001, TC-005..008 |
| EDR-012 | SUS-201, SUS-203, SUS-206, SUS-207, SUS-401 | planilha 06_SUSPENSION; mapa de dependências. | — |
| EDR-013 | SUS-701, SUS-702 | Standard SUS-701/702. | TC-004 |
| EDR-014 | SUS-202, SUS-205, SUS-208 | Standard SUS-202/205/208; planilha 11_DESIGN. | TC-010 |
| EDR-015 | SUS-501..503 | Standard; planilha 10_TIRE. | — |
| EDR-016 | — | arquitetura; Standard; Data Contract; testes. | todos |
| EDR-017 | — | Todos. | — |
| EDR-018 | — | planilha 04_DECISION_REGISTER; registro de versões. | — |
| EDR-019 | — | Guide (fora de escopo). | — |
| EDR-020 | SUS-407..413 | kinematics_model_V2_0.py; Standard V2.0 Bloco E.2; planilha 07_KINEMATICS/04. | TC-KIN-001..006, 101..117 |
| EDR-021 | SUS-104, SUS-001..005, SUS-702 | suspension_model_V2_0.py (V2_1 mantém); Data Contract §5. | TC-SUS-V2-001..004 |
| EDR-022 | — | testes; hardpoints sintéticos. | — |
| EDR-023 | SUS-407..413 | Standard V2.0 Bloco E.2; arquitetura adendo; Data Contract §6; Geometry Brief; testes. | TC-KIN-101..117 |
| EDR-024 | hardpoints.csv/.meta.json | hardpoint-schema; hardpoints_V2_0.py; Data Contract §6. | TC-HP-001..018, TC-HP-101..104 |
| EDR-025 | SUS-205, SUS-301, SUS-302, SUS-104, REQ-004 | planilha 06, 09, 11, 13, 14; testes de planilha. | TC-WB30-010..012 |
| EDR-026 | SUS-301, SUS-302, SUS-406, SUS-412 | Standard SUS-301/302/406; kinematics_model; Data Contract; planilha 06/07. | TC-KIN-110, TC-KIN-118 |
| EDR-027 | SUS-201, SUS-202, SUS-409 | suspension_model_V2_1.py; Standard; Data Contract. | TC-SUS-V2-002, TC-SUS-V21-001..005 |
| EDR-028 | SUS-406, SUS-412 | Standard SUS-406/412; kinematics_model; documento exploratório. | TC-KIN-107, 110, 111, 114 |
| EDR-029 | SUS-401, SUS-402, SUS-412 | Standard SUS-401/402/412; documento exploratório. | TC-KIN-107b, 113 |
| EDR-030 | camber/toe estáticos; SUS-407, SUS-408 | hardpoint-schema-V2.1; Standard V2.1 (SUS-407); Data Contract; Geometry Brief. | TC-HP-104a-d |
| EDR-031 | REQ-001, REQ-002, REQ-003, SUS-003, SUS-004, SUS-005 | planilha V2.1 13_VALIDATION, 15_CHANGELOG. | TC-WB-001..005 |
| EDR-032 | REQ-001..006, TARGET-001..005 | geometry-brief-V2.1.md; (futuro) planilha. | Verificação estrutural manual |
| EDR-033 | SUS-013, SUS-014, SUS-301, SUS-302 | Standard SUS-301/302/013/014 (futuro). | — |
| EDR-034 | — | documento exploratório; Standard; planilha V4.2 (03_TARGETS J, 23_LISTAS); python/metas.py; docs/metas/README.md. | TC-WB42-001, 003, 006 |
| EDR-035 | — | Standard; Data Contract; planilha V3.0 (colunas de origem). | TC-WB-004a/b, TC-WB30-010..012 |
| EDR-036 | SUS-4XX proposto | Standard; Data Contract; Geometry Brief. | — |
| EDR-037 | SUS-501, SUS-502, SUS-503 | planilha V2.2 (10_TIRE, 13, 14, 04, 01, 00, 15); tire_model_V2_2.py. | TC-TIRE-001..009, TC-WB22-001..007 |
| EDR-038 | SUS-501..503 | 10_TIRE; 01_SETUP B11; meta.json. | TC-WB22-006 |
| EDR-039 | SUS-501, SUS-502, SUS-404 | 10_TIRE; tire_model; meta.json do dataset; data-contract-V2_4; planilha V3.0 (10_TIRE B10/B11, 13_VALIDATION B37:B39). | TC-TIRE-004/005/010, TC-WB22-007, TC-WB24-004c..f |
| EDR-040 | SUS-501..503 | tire_model_V2_2.py; Data Contract §7. | TC-TIRE-008f |
| EDR-041 | SUS-501, SUS-502 | 10_TIRE; 14_DASHBOARD. | TC-WB22-005 |
| EDR-042 | SUS-501, SUS-502 | test_tire_oracles_V2_2.py; planilha V2.3; grade CSV. | TC-TIRE-ORC-001..005 |
| EDR-043 | — | python/*.py; tests/; data/; tools/; pyproject.toml; CLAUDE.md. | Todos os da fase A (mesmo resultado) |
| EDR-044 | SUS-501..503 | tests/test_workbook.py; tests/recalculo_planilha.py; pyproject.toml; tools/rodar_testes.py. | TC-WB24-001..007 |
| EDR-045 | SUS-205..208, SUS-211, SUS-212 | suspension_model; planilha V3.0 (06, 11); Standard. | TC-010, TC-SUS-V30-001..006, TC-WB30 |
| EDR-046 | SUS-103 | suspension_model; planilha V3.0 (09, 13); Standard. | TC-005, TC-SUS-V30-009..011, TC-WB30 |
| EDR-047 | SUS-006, SUS-009, SUS-103 | suspension_model; planilha V3.0 (05, 06, 09); Standard. | TC-SUS-V30-007..009, TC-WB30 |
| EDR-048 | SUS-301, SUS-302, SUS-406 | kinematics_model; planilha V3.0 (06, 07); Standard. | TC-KIN-119, TC-WB30-009 |
| EDR-049 | SUS-501 | tire_model; planilha V3.0 (10_TIRE). | TC-TIRE-009, TC-TIRE-ORC-004, mutação |
| EDR-050 | SUS-001, SUS-006, SUS-010, SUS-011, SUS-406 | planilha V3.0 (05, 07, 08); atualizar_planilha. | TC-WB30-005, TC-WB30-013, CA-07 |
| EDR-051 | — | planilha V3.0 (00_README, 15_CHANGELOG); comparar_planilhas (comparar_viva); rodar_testes; atualizar_planilha (celulas_de_entrada, trava da viva); extrato_entradas; CLAUDE.md. | CA-07 (regeneração e viva), CA-09 na referência, autoteste 11-15 |
| EDR-052 | SUS-408, SUS-410, SUS-413, SUS-414, SUS-415, SUS-416, SUS-601 | kinematics_model; planilha V3.0 (07 l. 71-85); Standard. | TC-KIN-121..127, TC-WB30-015 |
| EDR-053 | SUS-301, SUS-302, SUS-412 | kinematics_model; Standard; planilha V3.0 (07 F10:F13). | TC-KIN-120, TC-KIN-128 |
| EDR-054 | — | docs/arquitetura-planejada.md; especificação da V4.0. | — |
| EDR-055 | — | python/equilibrio.py (varredura_pneu); data/varredura_pneu_exploratoria.json. | TC-EQ-016..018 |
| EDR-056 | — | python/equilibrio.py (capacidade_eixo, analise_par); tools/relatorio_inc1.py; especificação da V4.0. | TC-EQ-007, TC-EQ-010..014 |
| EDR-057 | SUS-414, SUS-415 | python/equilibrio.py; python/equilibrio_linear.py; python/tire_model.py; python/kinematics_model.py; python/suspension_model.py; especificação da V4.0 (§6, §7.4). | TC-EQ-021..048 |
| EDR-058 | — | python/gerar_v4_0.py; python/nomes_v4_0.py; python/dados_planilha.py; tools/migrar_dados_v3_v4.py; tools/comparar_planilhas.py; tools/rodar_testes.py; data/nomes_V4_0.csv; excel/FSAE_EV_Suspension_Fase1_V4_0.xlsx; CLAUDE.md. | TC-WB40-001..006 |
| EDR-059 | SUS-1001 a SUS-1008 | EDR-005 (nota); planilha V4.1 (16_EQUILIBRIO, 20_EQ_TROCA, 14_DASHBOARD); python/aba_equilibrio.py; data/nomes_V4_1.csv; especificação da V4.0 (§11). | TC-WB41-001 |
| EDR-060 | SUS-1001 a SUS-1008, SUS-103, SUS-104, SUS-414, SUS-415 | excel/FSAE_EV_Suspension_Fase1_V4_1.xlsx; python/aba_equilibrio.py; python/gerar_v4_1.py; python/caso_planilha.py; python/equilibrio_linear.py; tools/comparar_planilhas.py; tools/rodar_testes.py; tools/relatorio_inc4.py; docs/v4-1/; docs/registro-de-versoes-V4_1.md; especificação da V4.0; CLAUDE.md. | TC-WB41-001..006, TC-EQ-034 (h8), mutação da planilha (5) |
| EDR-061 | SUS-1001, SUS-1004, SUS-205, SUS-208, SUS-301, SUS-302; TARGET-001 a TARGET-007 | python/metas.py; python/aba_metas.py; python/gerar_v4_2.py; data/nomes_V4_2.csv; docs/metas/; docs/registro-de-versoes-V4_2.md; planilha V4.2 (03_TARGETS, 23_LISTAS, 14_DASHBOARD); CLAUDE.md. | TC-WB42-001, 002, 003, 006 |
| EDR-062 | — | python/origens.py; python/gerar_v4_2.py; python/equilibrio.py; python/equilibrio_linear.py; python/raizes.py; python/aba_equilibrio.py; planilha V4.2 (00_README, 05, 06, 14, 16, 20, 21, 22); docs/registro-de-versoes-V4_2-celulas.md. | TC-WB42-001, 002, 005 |
| EDR-063 | — | python/viva.py; tools/conferir_viva.py; tools/retrato_viva.py; tools/migrar_viva.py; tools/medir_recalculo.py; tools/comparar_planilhas.py; tools/rodar_testes.py; data/viva/; docs/v4-2/; CLAUDE.md. | TC-WB42-004; CA-07 |
| EDR-064 | — | python/mmm.py; python/escada.py; tools/relatorio_escada.py; tools/rodar_testes.py; adendo e spec base (§7.5); docs/inc6/; CLAUDE.md. | TC-MMM-001..011, TC-ESC-001..003, mutação do MMM (5) |
| EDR-065 | — | python/escada.py; tools/relatorio_escada.py; docs/inc6/escada-hipoteses.md; python/equilibrio.py (FATOR_NEUTRO); planilha V4.3 (24_CURVA B34, F12). | TC-ESC-002, TC-NEU-001, TC-NEU-002 |
| EDR-066 | SUS-414, SUS-415 | 7a: formas v43 no Python (python/equilibrio.py; python/mmm.py; python/escada.py); 7b: planilha V4.3 (python/aba_curva.py; python/aba_equilibrio.py; python/gerar_v4_3.py; python/dados_planilha.py; tools/migrar_viva.py). | TC-ESC-002, TC-ACK-001/002, TC-FXI-001/002, TC-WB43-001..006 |
| EDR-067 | — | python/tire_model_static.py; notebooks/tire_static_exploration.ipynb; tests/test_tire_static.py; tools/rodar_testes.py. | tests/test_tire_static.py (87 verificações, sem ID TC) |
| EDR-068 | — | python/executor_testes.py; tools/rodar_testes.py; tests/mutation_planilha_equilibrio.py; tests/mutation_mmm.py; tests/mutation_equilibrio.py; tests/mutation_tire.py. | TC-RUN-001 |
| EDR-069 | SUS-1009, SUS-1010, SUS-1011 | python/skidpad.py; python/equilibrio.py; python/escada.py; tools/rodar_testes.py; spec e plano do inc. 7. | TC-SKP-001, 002 |
| EDR-070 | — | excel/FSAE_EV_Suspension_Fase1_V4_4.xlsx; python/reescrita_nomes.py; python/nomes_v4_4.py; python/gerar_v4_4.py; python/viva.py; data/nomes_V4_4.csv; tools/comparar_planilhas.py; tools/rodar_testes.py; docs/registro-de-versoes-V4_4.md; docs/registro-de-versoes-V4_4-celulas.md; CLAUDE.md. | TC-WB44-001..006, mutação da planilha V4.4 (4) |
| EDR-071 | — | python/tire_pressure.py; python/comparacao_pressao.py; python/tire_model_static.py; tools/relatorio_pressao.py; tools/rodar_testes.py. | TC-TIRE-011 a TC-TIRE-023 (tests/test_tire_pressure.py) |
| EDR-072 | — | python/equilibrio_linear.py (função nova da parcela de tração); docs/inc9/estudo-k-tracao.md; tools/estudo_k_tracao.py; planilha V5.0 (passe_fisica); spec e plano do inc. 9. | TC-KTR-001 a 003 (tests/test_k_tracao.py) |
| EDR-073 | — | python/metas.py (estado_coerencia); docs/metas/ficha-exemplo.md; planilha V5.0 (03_TARGETS, 14_DASHBOARD, 20_EQ_TROCA, 24_CURVA); spec e plano do inc. 9. | TC-COE-001 a 004 (propostos) |
| EDR-074 | — | data/regulamento.csv; docs/regulamento/fontes-2027.md; docs/regulamento/conferencia-d10.md; tests/test_regulamento.py; planilha 24_CURVA (B5, B6, F5, F6, candidatos). | TC-REG-001, 002 (tests/test_regulamento.py) |
| EDR-075 | — | python/caso_pneu1.py; python/sensibilidade_pneu.py; tools/relatorio_pneu1.py; tools/capturar_caso_pneu1.py; data/casos/caso_pneu1_demonstrativo.json; docs/pneu/sensibilidade-e-arrasto.md; CLAUDE.md. | TC-SEN-001 a 008, 010 a 022 e 012b (tests/test_sensibilidade_pneu.py); TC-SEN-009 (tests/test_caso_pneu1_equivalencia.py) |

## 7. Mapa EDR ↔ DR (planilha) ↔ DEC (arquitetura)

| EDR | DR (planilha) | DEC citado na arquitetura |
|---|---|---|
| EDR-001, 002 | DR-001 | DEC-001 |
| EDR-003 | DR-002 | — |
| EDR-004 | — | DEC-002, DEC-003 |
| EDR-005, 006, 007 | — | DEC-010 (estados) |
| EDR-008 | DR-008 | DEC-015, DEC-016 |
| EDR-009 | DR-005 | DEC-006 |
| EDR-010 | DR-006 | — |
| EDR-011 | DR-003 | — |
| EDR-012 | DR-004 | — |
| EDR-013 | DR-007 | — |
| EDR-014 | DR-010 | — |
| EDR-015 | DR-011 | DEC-007 |
| EDR-020 | DR-009, DR-012 | DEC-003 |
| EDR-037..041 | DR-013 (EDR-037); DR-011 (contexto) | DEC-007 (nível 1 ou 2) |
