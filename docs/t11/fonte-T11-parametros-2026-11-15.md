# Planilha de parâmetros do T11 (extrato, 15/11 16h)

Extrato das abas preenchidas de `T11_parametros_suspensao_15.11.16h.xlsx`, recebida do usuário em 2026-12-15 (planilha de
trabalho da equipe, fora do Git). As outras sete abas (LEIA-ME, Metas, Molas e amortecedor, Rolagem e RC, Direção,
Cinemática (pontos novos) e Literatura) estavam vazias no arquivo recebido. Fórmulas da aba Carro aparecem como texto.
Conteúdo copiado sem edição; as conferências e divergências estão em `docs/t11/entrada-t11-viva.md`.

## Aba Decisões

> Situação de cada parâmetro antes de fazer os pontos. Os pontos externos definem a manga nova (Flavio desenha a peça).

| Linha | Grupo | Parâmetro | Valor | Situação | Origem / observação |
|---|---|---|---|---|---|
| 5 | Geral | Entre-eixos / bitola | 1570 / 1300 mm | decidido |  |
| 6 | Geral | Pneu / pressão | R60A 20,5×7,0-13 / 12 psi | decidido | Modelo: R25B "Teste - 12psi equilibrado teste" (RMS ≈ 94 N) como aproximação, porque o R60A não tem dados no TTC. Mesmo tamanho: geometria não muda. Rigidez do pneu (120 N/mm) e massa não suspensa a confirmar com o R60A |
| 7 | Geral | Barra estabilizadora | não | decidido | 14/11 |
| 8 | Molas | Motion ratio | 1,4 constante (D e T) | decidido | Bellon |
| 9 | Molas | Frequências / molas | 2,81 / 2,72 Hz (ride) → 250 / 225 lb/in | decidido | TLLTD 48,5%, no meio da faixa do Bellon (47–50%); 275 / 225 daria 49,8%, no limite. D +3% em frequência (Seward p.108 pede ≥ 10%; não dá para ter os dois com RC_T 99 mm). Sem ARB as molas definem frequência e rigidez de rolagem: D mais dura põe a rolagem na D (Milliken p.589 e Tab. 16.5 p.605; Seward p.108). Seward p.108: diferença ≥ 10% contra arfagem. Olley/flat ride (Gillespie p.176) é critério de conforto para < 1,3 Hz |
| 10 | Molas | Amortecimento | 70% do crítico; bump 47% / rebound 105% (2/3 e 3/2 de 0,7); metade acima de ~0,05 m/s | proposta | Seward p.105–107; Florida FSAE p.8–9. RCP2S: rebound só por agulha (sem lâminas), força tende a crescer com ~v²; faixa de regulagem a confirmar em teste |
| 11 | Molas | Droop / comprimento estático | D 23 / T 25 mm; ≈194 / 192 mm | decidido | Pré-carga ≥ 2 mm (anel do DNM). Teste 2,3× ok: margem +20 / +11 mm na roda; RCP2S não tem batente na haste (fim de curso metal-metal) |
| 12 | Rolagem | Roll center D / T | 62 / 96 mm (CG 302) | proposta | Bellon: 25% geométrico e RC_D = 0,65 × RC_T. Com as molas 250 / 225: TLLTD 48,5% (Bellon: 47–50%) |
| 13 | Rolagem | Migração do RC | secundário | decidido | Só conferir |
| 14 | Arfagem | Antis | AD 20% / AS 20% / AL ≈ 30% → pitch center a ≈ 68 mm | decidido | Bellon: 15–20%, pitch center 60–70 mm; Seward p.70: até 20–30%; Smith/Adams: ~0–20% em fórmula leve. Conferir se não somem no curso (Milliken p.620) |
| 15 | Arfagem | SVIC (X, Y, Z) | D (−2000; ±650; 118) mm, SVSA 2,0 m; T (430; ±650; 327) mm, SVSA 2,0 m | decidido (testar) | D a 2 m: ganho de caster ≈ 0,029 °/mm (+0,45° na frenagem de 1,5 g) com a bandeja superior a ~6° (a 1,5 m seriam ~9°, alerta do Bellon sobre chassi/empacotamento). T: anti-lift > anti-squat para o SVIC não ficar longe; pitch center ≈ 70 mm (Bellon 60–70). Carro do Bellon: SVSA 1,3 / 1,6 m. Frenagem regenerativa usa a linha do anti-squat |
| 16 | Manga (pontos externos) | KPI | 9° | decidido | Bellon 9–11°; Milliken p.626: < 8° em RWD; Balkwill p.219: 4–10° |
| 17 | Manga (pontos externos) | Caster | 5° | proposta | Bellon: 4–6° |
| 18 | Manga (pontos externos) | Trail mecânico | 12 mm | decidido | Meio-termo: Bellon < 10 mm (volante leve, sensação do trail pneumático); Seward p.157: ≥ ~15 mm contra folga na direção (problema do TX). ~4 mm por grau de caster |
| 19 | Manga (pontos externos) | Scrub (no chão, positivo) | ≈ 0,7 × trail ≈ 8 mm (< 40 mm) | proposta | Bellon 60–100% do trail; Seward p.156: < 40 mm |
| 20 | Manga (pontos externos) | Camber estático D / T | ≈ −1,5° / −2,0° | proposta | Método: Milliken p.764 (estático + compensação da geometria = ótimo do pneu em curva). Ótimo do pneu ≈ −1,45° (Bellon, a confirmar). Rolagem no limite tira ~0,5–0,8° da externa; na D o caster devolve −0,4° (curva rápida) a −1,2° (grampo). Regulagem: não muda os pontos |
| 21 | Manga (pontos externos) | Toe estático D / T | 0° / 0,1° de convergência por roda | proposta | Ajuste em pista |
| 22 | Cinemática | Ganho de camber em rolagem | 0,30–0,45 °/° (rel. ao chão) | proposta | Do modelo de pneu |
| 23 | Cinemática | Bump steer | ≤ 0,01 °/mm (≈ 0) | decidido |  |
| 24 | Direção | Ackermann | ≈ 0 (Δ no batente ≤ 2°) | decidido | Bellon + pneu (SA de pico 7–8° em todas as cargas) |
| 25 | Direção | Roda interna no batente | ≥ 26° (Ackermann ~0) | decidido | Grampo de 9 m: externa ~21–22°; com Ackermann ~0 a interna precisa de menos esterço (Seward p.163), o que ajuda a folga roda × LCA |
| 26 | Direção | Caixa T-03: c-factor / curso / posição | 114 mm/volta / ±27,5 mm / igual à v9 | decidido | Barra interna em X −70, Y 180, Z ≈189 mm |
| 27 | Entradas | Regiões do chassi (dianteira) | chassi da v9, sem tubo novo | decidido | LCA: pivôs no trilho inferior (front hoop X −202 → FBH); pivô traseiro vai para a frente no trilho (~X −150) para folga com o aro. UCA: pivô traseiro no front hoop. Folga bandeja × aro (curso + esterço 26°) entra como restrição |
| 28 | Entradas | Vão livre do chassi | 65 mm | decidido | V.1.4.2: ≤ 90 mm obrigatório, ≤ 75 mm recomendado. Teste 2,3× desce o chassi ~51 / 57 mm (D/T): sobra ~8–14 mm. Tubo do macaco ≥ 75 mm do chão (VE.2.1.2) |
| 29 | Entradas | Piloto, CG, massa não suspensa | 75 kg / 302 mm / 30–36 kg | estimativa | Medir (balança sob a roda com pushrod solto) / CAD |
| 30 | Entradas | Aero | 0 | pendente | Pedir à aero |

## Aba Carro

> Dados do carro

> Entradas gerais. Unidades SI/mm.

| Linha | Parâmetro | Dianteira | Traseira | Total / único | Unidade | Fonte / situação |
|---|---|---|---|---|---|---|
| 5 | Entre-eixos |  |  | 1570.0 | mm | Fixo |
| 6 | Bitola | 1300.0 | 1300.0 |  | mm | Fixo |
| 7 | Vão livre estático (com piloto) |  |  | 75.0 | mm | Aero |
| 8 | Massas |  |  |  |  |  |
| 9 | Massa do carro sem piloto |  |  | 230.0 | kg | Equipe |
| 10 | Massa do piloto |  |  | 75.0 | kg | Estimativa |
| 11 | Massa total com piloto |  |  | =D9+D10 | kg |  |
| 12 | Distribuição de peso na dianteira (com piloto) |  |  | 0.495 | — | Bellon (Jujuba: 48% sem piloto) |
| 13 | Altura do CG total (com piloto) |  |  | 302.0 | mm | Bellon 310 com vão livre de 75 mm; chassi a 65 mm: −10 mm × massa suspensa / total ≈ −8 mm |
| 14 | Massa não suspensa por EIXO (2 rodas) | 30.0 | 36.0 |  | kg | Bellon |
| 15 | Altura do CG não suspenso |  |  | 250.0 | mm | ≈ raio do pneu |
| 16 | Massa suspensa total |  |  | =D11-B14-C14 | kg |  |
| 17 | Altura do CG suspenso |  |  | =(D11*D13-(B14+C14)*D15)/D16 | mm |  |
| 18 | Massa suspensa por eixo | =D11*D12-B14 | =D11*(1-D12)-C14 |  | kg |  |
| 19 | Massa suspensa por canto | =B18/2 | =C18/2 |  | kg |  |
| 20 | Carga estática por roda | =D11*D12/2*9.81 | =D11*(1-D12)/2*9.81 |  | N | massa total do canto |
| 21 | Posição do CG suspenso (fração do entre-eixos a partir da dianteira) |  |  | =C18/D16 | — |  |
| 22 | Pneu |  |  |  |  |  |
| 23 | Pneu |  |  | Hoosier R60A 20,5×7,0-13 | — | Modelo de pneu: dados do R25B (TTC); o R60A não tem dados no TTC |
| 24 | Pressão |  |  | 12.0 | psi | Voltou para 12 psi (14/11, Bellon) |
| 25 | Rigidez vertical do pneu |  |  | 120.0 | N/mm | Hoosier: igual entre compostos |
| 26 | Camber estático | -1.75 | -1.75 |  | ° | A definir |
| 27 | Toe estático | 0.0 | 0.0 |  | ° | A definir |
| 28 | Freio, tração, aero |  |  |  |  |  |
| 29 | Balanço de freio (fração na dianteira) |  |  | 0.65 | — |  |
| 30 | Tração |  |  | Motor elétrico traseiro | — |  |
| 31 | Downforce a 60 km/h (a pedir à aero) | 0.0 | 0.0 |  | N | Não incluído ainda |
