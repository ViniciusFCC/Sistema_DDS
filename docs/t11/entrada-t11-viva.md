# Entrada dos dados do T11 na viva (proposta de 2026-12-15)

Tabela para o usuário digitar os dados do T11 na planilha viva do Drive (hoje a V4.4). Fonte: a planilha de parâmetros
da equipe de 15/11 (extrato em `docs/t11/fonte-T11-parametros-2026-11-15.md`). As ferramentas nunca gravam a viva: o
usuário digita, depois roda `tools/conferir_viva.py` e `tools/retrato_viva.py` (commit `dados:`), e o `migrar_viva` leva
os valores para a V5.0 pelo nome quando ela fechar.

**Antes de gerar a viva com estes valores (a entrada será automática, diretriz 7 da passagem de 2026-12-15):**

1. Resolver as três divergências da seção 2 (vão livre, camber e toe).
2. Testar numa cópia local da V4.4 que a barra = 0 (sem barra no T11) não quebra nenhuma fórmula. Não foi testado. A
   11_DESIGN calcula um "K_ARB necessário com o pneu em série" e a 06 combina barra e molas; um zero pode gerar `#DIV/0!`.
3. Conferir com o usuário a coluna "Origem proposta". O vocabulário da lista `Origens` não tem "proposta": os valores
   em proposta no T11 entram como `● Dado do T11`, com "proposta" escrito na fonte. Se preferir, use `? A confirmar`.

## 1. Valores (unidades da viva: SI, exceto o diâmetro do pneu, em polegadas)

| Célula (valor) | Nome | Atual | T11 | Célula (origem) | Origem proposta | Situação no T11 e fonte |
|---|---|---|---|---|---|---|
| 05_VEHICLE!B5 | `ent_05_altura_do_cg_total` | 0,315 m | **0,302** m | E5 | ● Dado do T11 | estimativa; Bellon 310 mm com vão livre de 75 mm, corrigido para o chassi a 65 mm |
| 05_VEHICLE!B6 | `ent_05_wheelbase_l` | 1,594 m | **1,570** m | E6 | ● Dado do T11 | decidido |
| 05_VEHICLE!B7 | `ent_05_front_track_t_f` | 1,277 m | **1,300** m | E7 | ● Dado do T11 | decidido |
| 05_VEHICLE!B8 | `ent_05_rear_track_t_r` | 1,271 m | **1,300** m | E8 | ● Dado do T11 | decidido |
| 05_VEHICLE!B14 | `ent_05_massa_nao_suspensa_dianteira` | 15 kg | **30** kg | E14 | ○ Estimativa | por eixo (SUS-007 é do eixo); Bellon; medir com balança |
| 05_VEHICLE!B15 | `ent_05_massa_nao_suspensa_traseira` | 18 kg | **36** kg | E15 | ○ Estimativa | idem |
| 05_VEHICLE!B30 | `ent_05_massa_medida_sem_piloto` | 248,5 kg | **230** kg | E30 | ● Dado do T11 | "Equipe" (não é pesagem; se for meta de massa, usar ○ Estimativa) |
| 05_VEHICLE!B31 | `ent_05_massa_do_piloto` | 68 kg | **75** kg | E31 | ○ Estimativa | estimativa |
| 05_VEHICLE!B32 | `ent_05_fracao_de_peso_no_eixo_dianteiro_f` | 0,4843 | **0,495** | E32 | ○ Estimativa | Bellon (o carro do Bellon tem 48% sem piloto) |
| 05_VEHICLE!B33 | `ent_05_diametro_do_pneu_dianteiro` | 20 in | **20,5** in | E33 | ● Dado do T11 | R60A 20,5×7,0-13, decidido |
| 05_VEHICLE!B34 | `ent_05_diametro_do_pneu_traseiro` | 20 in | **20,5** in | E34 | ● Dado do T11 | idem |
| 06_SUSPENSION!B4 | `ent_06_spring_rate_dianteiro` | 49 909,24 N/m | **43 781,7** N/m | E4 | ● Dado do T11 | 250 lb/in, decidido |
| 06_SUSPENSION!B5 | `ent_06_spring_rate_traseiro` | 57 052,22 N/m | **39 403,5** N/m | E5 | ● Dado do T11 | 225 lb/in, decidido |
| 06_SUSPENSION!B6 | `ent_06_motion_ratio_dianteiro_wheel_spring` | 1,76 | **1,4** | E6 | ● Dado do T11 | decidido (Bellon); convenção roda/mola conferida pelas frequências |
| 06_SUSPENSION!B7 | `ent_06_motion_ratio_traseiro_wheel_spring` | 1,76 | **1,4** | E7 | ● Dado do T11 | idem |
| 06_SUSPENSION!B10 | `ent_06_k_arb_dianteiro` | 5012,32 N·m/rad | **0** | E10 | ● Dado do T11 | sem barra, decidido em 14/11 (testar o zero antes) |
| 06_SUSPENSION!B11 | `ent_06_k_arb_traseiro` | 10,78 N·m/rad | **0** | E11 | ● Dado do T11 | idem |
| 06_SUSPENSION!B14 | `ent_06_roll_center_dianteiro_rh_estatico` | 0,0675 m | **0,062** m | E14 | ● Dado do T11 | proposta (Bellon: RC_D = 0,65 × RC_T) |
| 06_SUSPENSION!B15 | `ent_06_roll_center_traseiro_rh_estatico` | 0,110 m | **0,096** m | E15 | ● Dado do T11 | proposta |
| 06_SUSPENSION!B36 | `ent_06_front_brake_force_fraction_fb_f` | 0,60 | **0,65** | E36 | ● Dado do T11 | aba Carro, sem fonte declarada |
| 06_SUSPENSION!B47 | `ent_06_rigidez_vertical_do_pneu_dianteiro_k_t` | 120 312 N/m | **120 000** N/m | E47 | ? A confirmar | Hoosier, "igual entre compostos"; confirmar com o R60A |
| 06_SUSPENSION!B48 | `ent_06_rigidez_vertical_do_pneu_traseiro_k_t` | 120 312 N/m | **120 000** N/m | E48 | ? A confirmar | idem |
| 08_VEHICLE_STATE!B8 | `ent_08_downforce_total` | 400 N | **0** N | E8 | ? A confirmar | aero pendente ("pedir à aero") |
| 16_EQUILIBRIO!B5 e B6 | `ent_16_toe_fl`, `ent_16_toe_fr` | 0° | **0°** | E5, E6 | ● Dado do T11 | proposta; ajuste em pista |
| 16_EQUILIBRIO!B7 e B8 | `ent_16_toe_rl`, `ent_16_toe_rr` | 0° | **−0,1°** ou 0° | E7, E8 | ? A confirmar | divergência (seção 2); toe + = toe-out (EDR-002), então 0,1° de convergência = −0,1° |

Conversão das molas: 1 lbf/in = 175,1268 N/m. O pneu do modelo continua o R25B do TTC (`.tir` provisório), porque o R60A
não tem dados no TTC; isso está na planilha do T11 e é o assunto da issue #31.

## 2. Divergências dentro da planilha do T11 (decisão do usuário)

| Item | Aba Decisões | Aba Carro | Onde pesa na DDS |
|---|---|---|---|
| Vão livre | 65 mm (chassi, decidido) | 75 mm "estático com piloto", fonte "Aero" | não é entrada da viva; entra na altura do CG (a nota da aba Carro já desconta 10 mm) |
| Camber estático D / T | −1,5° / −2,0° (proposta) | −1,75° / −1,75° ("a definir") | não é entrada da viva hoje |
| Toe traseiro | 0,1° de convergência por roda | 0° | 16_EQUILIBRIO!B7 e B8 |

## 3. Conferência das contas do T11 (à mão, 2026-12-15)

Contas refeitas com as equações da DDS (Milliken, duas molas; antis pelo SVIC). Todas batem com os valores da planilha
do T11. Não foram rodadas na planilha DDS nem no Python.

| Grandeza | T11 | Conta | Resultado |
|---|---|---|---|
| Frequência de ride D | 2,81 Hz | K_roda = 43 782/1,4² = 22 338 N/m; em série com 120 000 → 18 832 N/m; 60,5 kg por canto | 2,81 Hz |
| Frequência de ride T | 2,72 Hz | 39 404/1,96 = 20 104 N/m; em série → 17 219 N/m; 59,0 kg por canto | 2,72 Hz |
| TLLTD | 48,5% | K_φ = K_ride·t²/2 (D 15 913, T 14 550 N·m/rad); m_s 239 kg; h_s 316 mm; eixo de rolagem 79 mm no CG | 48,5% |
| Anti-dive | 20% | linha do contato ao SVIC D: 118/2000 × 1570/302 × 0,65 | 19,9% (freio na roda) |
| Anti-squat | 20% | linha do centro da roda (Z 250 mm) ao SVIC T: 77/2000 × 1570/302 | 20,0% (motor no chassi) |
| Anti-lift | ≈ 30% | linha do contato ao SVIC T: 327/2000 × 1570/302 × 0,35 | 29,8% |

As coordenadas do SVIC só fecham com X para a frente e origem no eixo dianteiro (o mesmo sentido do ISO 8855).

## 4. O que a planilha do T11 tem e a DDS não tem lugar

Amortecimento (70% do crítico, bump e rebound), droop e comprimento estático, KPI, caster, trail e scrub, ganho de camber
e bump steer como metas, Ackermann e esterço no batente, c-factor e curso da caixa de direção, vão livre, SVIC e antis
como metas. Entram na discussão do incremento de uso (passagem de 2026-12-15).
