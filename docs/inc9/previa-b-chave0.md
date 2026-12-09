# Prévia do bloco B-CHAVE0 da V5.0 (gerada, não editar à mão)

Gerada por `tools/previa_v5_0.py` a partir de `excel/FSAE_EV_Suspension_Fase1_V4_4.xlsx` (SHA-256 `a1c03cabca3c49308c6cf2e2131fd158caca230e751c57cbe91c7081c16ed711`, só lida). Nenhuma planilha foi gerada; o passe de estrutura da 9c aplica estas mesmas funções.

- Fórmulas da V4.4 que citam as chaves: 26892 (mais a B37 da 24_CURVA, que lê as verificações). Citações das chaves: 27512.
- Usos de cada regra (cada citação da chave cai em exatamente uma):
  - AND de um só OR desfeito: 613
  - AND sem o termo da chave: 26887
  - B48: texto fixo no lugar do IF das chaves: 4
  - IF da chave pelo ramo 1: 615
  - célula esvaziada (verificação): 6
- Nomes que saem (8): `ent_24_chave_h2v_forma_do_ackermann`, `org_24_chave_h2v_forma_do_ackermann`, `fte_24_chave_h2v_forma_do_ackermann`, `ent_24_chave_h9v_forma_do_fx_exigido`, `org_24_chave_h9v_forma_do_fx_exigido`, `fte_24_chave_h9v_forma_do_fx_exigido`, `res_24_verificacao_chave_h2v_deve_ser_0_ou_1`, `res_24_verificacao_chave_h9v_deve_ser_0_ou_1`
- Nomes que deixam de ser lidos por alguma fórmula: `res_16_tan_delta_ref_arrasto_do_pneu_dianteiro` (lido por 613 fórmulas na V4.4)
- 14_DASHBOARD A48 (rótulo): `Formas da V4.3 (24_CURVA)` → `Formas de Ackermann e Fx (24_CURVA)`

## Células feitas à mão (texto anterior e novo completos)

### 14_DASHBOARD!B48

Anterior:

```text
=IF(res_24_situacao_da_24_curva<>"-","24_CURVA: "&res_24_situacao_da_24_curva,IF(AND(ent_24_chave_h2v_forma_do_ackermann=1,ent_24_chave_h9v_forma_do_fx_exigido=1),"V4.3: Ackermann com o centro da curva no eixo traseiro e Fx por arrasto induzido (mudou em relação à V4.2; para voltar à V4.2, h2v = 0 e h9v = 0 em 24_CURVA B9 e B10)","forma da V4.2 em uso (h2v = "&ent_24_chave_h2v_forma_do_ackermann&", h9v = "&ent_24_chave_h9v_forma_do_fx_exigido&"): resultado não comparável com a V4.3 padrão"))&". R = "&IF(ISNUMBER(res_24_r_usado),SUBSTITUTE(FIXED(res_24_r_usado,3,TRUE),".",",")&" m ("&IF(EXACT(ent_24_modo_do_raio_r,"Manual"),"manual",LOWER(ent_24_modo_do_raio_r)&", diâmetros da 24_CURVA B5 e B6")&")",res_24_motivo_do_r)
```

Nova:

```text
=IF(res_24_situacao_da_24_curva<>"-","24_CURVA: "&res_24_situacao_da_24_curva,"Ackermann com o centro da curva no eixo traseiro e Fx por arrasto induzido (forma única desde a V5.0, EDR-076; as chaves h2v e h9v da V4.3 saíram)")&". R = "&IF(ISNUMBER(res_24_r_usado),SUBSTITUTE(FIXED(res_24_r_usado,3,TRUE),".",",")&" m ("&IF(EXACT(ent_24_modo_do_raio_r,"Manual"),"manual",LOWER(ent_24_modo_do_raio_r)&", diâmetros da 24_CURVA B5 e B6")&")",res_24_motivo_do_r)
```

### 16_EQUILIBRIO!B114

Anterior:

```text
=IF(res_16_caso_valido_situacao_ok=1,IF(ent_16_chave_h2_ackermann_sus_414=1,-res_16_toe_fl_da_analise+(-(res_16_delta_da_roda_interna_fl_da_analise-res_16_delta_ref_l_r))+IF(ent_24_chave_h2v_forma_do_ackermann=1,res_24_theta_fl-res_24_theta_f,0),-res_16_toe_fl_da_analise),"N/A")
```

Nova:

```text
=IF(res_16_caso_valido_situacao_ok=1,IF(ent_16_chave_h2_ackermann_sus_414=1,-res_16_toe_fl_da_analise+(-(res_16_delta_da_roda_interna_fl_da_analise-res_16_delta_ref_l_r))+(res_24_theta_fl-res_24_theta_f),-res_16_toe_fl_da_analise),"N/A")
```

### 16_EQUILIBRIO!B115

Anterior:

```text
=IF(res_16_caso_valido_situacao_ok=1,IF(ent_16_chave_h2_ackermann_sus_414=1,res_16_toe_fr_da_analise+(-(res_16_delta_da_roda_externa_fr_da_analise-res_16_delta_ref_l_r))+IF(ent_24_chave_h2v_forma_do_ackermann=1,res_24_theta_fr-res_24_theta_f,0),res_16_toe_fr_da_analise),"N/A")
```

Nova:

```text
=IF(res_16_caso_valido_situacao_ok=1,IF(ent_16_chave_h2_ackermann_sus_414=1,res_16_toe_fr_da_analise+(-(res_16_delta_da_roda_externa_fr_da_analise-res_16_delta_ref_l_r))+(res_24_theta_fr-res_24_theta_f),res_16_toe_fr_da_analise),"N/A")
```

### 24_CURVA!A9

Anterior:

```text
Chave h2v: forma do Ackermann
```

Nova: (vazia)

### 24_CURVA!A10

Anterior:

```text
Chave h9v: forma do Fx exigido
```

Nova: (vazia)

### 24_CURVA!A11

Anterior:

```text
Verificação: chave h2v deve ser 0 ou 1
```

Nova: (vazia)

### 24_CURVA!A12

Anterior:

```text
Verificação: chave h9v deve ser 0 ou 1
```

Nova: (vazia)

### 24_CURVA!B9

Anterior:

```text
1
```

Nova: (vazia)

### 24_CURVA!B10

Anterior:

```text
1
```

Nova: (vazia)

### 24_CURVA!B11

Anterior:

```text
=IF(ISNUMBER(ent_24_chave_h2v_forma_do_ackermann),IF(OR(ent_24_chave_h2v_forma_do_ackermann=0,ent_24_chave_h2v_forma_do_ackermann=1),"-","chave h2v deve ser 0 ou 1"),"chave h2v deve ser 0 ou 1")
```

Nova: (vazia)

### 24_CURVA!B12

Anterior:

```text
=IF(ISNUMBER(ent_24_chave_h9v_forma_do_fx_exigido),IF(OR(ent_24_chave_h9v_forma_do_fx_exigido=0,ent_24_chave_h9v_forma_do_fx_exigido=1),"-","chave h9v deve ser 0 ou 1"),"chave h9v deve ser 0 ou 1")
```

Nova: (vazia)

### 24_CURVA!B25

Anterior:

```text
=IF(AND(ent_24_chave_h2v_forma_do_ackermann=1,ISNUMBER(res_24_r_c_do_centro_da_curva),ISNUMBER(ent_05_wheelbase_l),ISNUMBER(ent_05_front_track_t_f)),IF(res_24_r_c_do_centro_da_curva>ent_05_front_track_t_f/2,ATAN(ent_05_wheelbase_l/(res_24_r_c_do_centro_da_curva-ent_05_front_track_t_f/2)),"-"),"-")
```

Nova:

```text
=IF(AND(ISNUMBER(res_24_r_c_do_centro_da_curva),ISNUMBER(ent_05_wheelbase_l),ISNUMBER(ent_05_front_track_t_f)),IF(res_24_r_c_do_centro_da_curva>ent_05_front_track_t_f/2,ATAN(ent_05_wheelbase_l/(res_24_r_c_do_centro_da_curva-ent_05_front_track_t_f/2)),"-"),"-")
```

### 24_CURVA!B26

Anterior:

```text
=IF(AND(ent_24_chave_h2v_forma_do_ackermann=1,ISNUMBER(res_24_r_c_do_centro_da_curva),ISNUMBER(ent_05_wheelbase_l),ISNUMBER(ent_05_front_track_t_f)),IF(res_24_r_c_do_centro_da_curva>ent_05_front_track_t_f/2,ATAN(ent_05_wheelbase_l/(res_24_r_c_do_centro_da_curva+ent_05_front_track_t_f/2)),"-"),"-")
```

Nova:

```text
=IF(AND(ISNUMBER(res_24_r_c_do_centro_da_curva),ISNUMBER(ent_05_wheelbase_l),ISNUMBER(ent_05_front_track_t_f)),IF(res_24_r_c_do_centro_da_curva>ent_05_front_track_t_f/2,ATAN(ent_05_wheelbase_l/(res_24_r_c_do_centro_da_curva+ent_05_front_track_t_f/2)),"-"),"-")
```

### 24_CURVA!B28

Anterior:

```text
=IF(AND(ent_16_chave_h2_ackermann_sus_414=1,ent_24_chave_h2v_forma_do_ackermann=1,ISNUMBER(ent_16_raio_do_skidpad_r),ISNUMBER(res_05_cg_eixo_traseiro_b),ISNUMBER(ent_05_front_track_t_f)),IF(ent_16_raio_do_skidpad_r<=res_05_cg_eixo_traseiro_b,"geometria do centro da curva inválida (R ≤ b ou R_c ≤ t_f/2)",IF(SQRT(ent_16_raio_do_skidpad_r^2-res_05_cg_eixo_traseiro_b^2)<=ent_05_front_track_t_f/2,"geometria do centro da curva inválida (R ≤ b ou R_c ≤ t_f/2)","-")),"-")
```

Nova:

```text
=IF(AND(ent_16_chave_h2_ackermann_sus_414=1,ISNUMBER(ent_16_raio_do_skidpad_r),ISNUMBER(res_05_cg_eixo_traseiro_b),ISNUMBER(ent_05_front_track_t_f)),IF(ent_16_raio_do_skidpad_r<=res_05_cg_eixo_traseiro_b,"geometria do centro da curva inválida (R ≤ b ou R_c ≤ t_f/2)",IF(SQRT(ent_16_raio_do_skidpad_r^2-res_05_cg_eixo_traseiro_b^2)<=ent_05_front_track_t_f/2,"geometria do centro da curva inválida (R ≤ b ou R_c ≤ t_f/2)","-")),"-")
```

### 24_CURVA!B37

Anterior:

```text
=IF(res_24_verificacao_chave_h2v_deve_ser_0_ou_1<>"-",res_24_verificacao_chave_h2v_deve_ser_0_ou_1,IF(res_24_verificacao_chave_h9v_deve_ser_0_ou_1<>"-",res_24_verificacao_chave_h9v_deve_ser_0_ou_1,IF(res_24_verificacao_fator_da_faixa_do_neutro<>"-",res_24_verificacao_fator_da_faixa_do_neutro,res_24_verificacao_geometria_do_centro_da_curva)))
```

Nova:

```text
=IF(res_24_verificacao_fator_da_faixa_do_neutro<>"-",res_24_verificacao_fator_da_faixa_do_neutro,res_24_verificacao_geometria_do_centro_da_curva)
```

### 24_CURVA!C9

Anterior:

```text
0/1
```

Nova: (vazia)

### 24_CURVA!C10

Anterior:

```text
0/1
```

Nova: (vazia)

### 24_CURVA!C11

Anterior:

```text
-
```

Nova: (vazia)

### 24_CURVA!C12

Anterior:

```text
-
```

Nova: (vazia)

### 24_CURVA!D9

Anterior:

```text
EDR-066; spec §4.1
```

Nova: (vazia)

### 24_CURVA!D10

Anterior:

```text
EDR-066; spec §4.2
```

Nova: (vazia)

### 24_CURVA!D11

Anterior:

```text
EDR-066
```

Nova: (vazia)

### 24_CURVA!D12

Anterior:

```text
EDR-066
```

Nova: (vazia)

### 24_CURVA!E9

Anterior:

```text
? A confirmar
```

Nova: (vazia)

### 24_CURVA!E10

Anterior:

```text
? A confirmar
```

Nova: (vazia)

### 24_CURVA!F9

Anterior:

```text
1 = centro da curva no eixo traseiro (V4.3, EDR-066); 0 = velocidades paralelas (V4.2)
```

Nova: (vazia)

### 24_CURVA!F10

Anterior:

```text
1 = arrasto induzido (V4.3, EDR-066); 0 = F_yf·tan(L/R) (V4.2)
```

Nova: (vazia)

## Grades (17_EQ_PAR, 18_EQ_PAR_FINA, 19_EQ_LINEAR, 20a a 20d_TROCA)

Uma linha por coluna: as células da coluna seguem o mesmo modelo (o número da linha muda). O exemplo completo vem logo abaixo da tabela, um por modelo de reescrita.

| Aba | Coluna | Células | Linhas | Citações da chave por célula |
|---|---|---|---|---|
| 17_EQ_PAR | BP | 41 | 24 a 64 | 2 (41) |
| 17_EQ_PAR | FI | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | FJ | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | FK | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | FL | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | FM | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | FN | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | FO | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | FP | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | FQ | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | FR | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | FS | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | FT | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | FU | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | FV | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | FW | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | FX | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | FY | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | FZ | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | GA | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | GB | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | GC | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | GD | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | GE | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | GF | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | GG | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | GL | 41 | 24 a 64 | 1 (41) |
| 17_EQ_PAR | GM | 41 | 24 a 64 | 1 (41) |
| 18_EQ_PAR_FINA | BP | 81 | 24 a 104 | 2 (81) |
| 18_EQ_PAR_FINA | GO | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | GP | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | GQ | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | GR | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | GS | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | GT | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | GU | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | GV | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | GW | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | GX | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | GY | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | GZ | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HA | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HB | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HC | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HD | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HE | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HF | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HG | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HH | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HI | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HJ | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HK | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HL | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HM | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HN | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HO | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HP | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HQ | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HR | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HS | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HT | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HU | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HV | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HW | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HX | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HY | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | HZ | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | IA | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | IB | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | IC | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | ID | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | IE | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | IF | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | IG | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | IH | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | II | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | IJ | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | IK | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | IP | 81 | 24 a 104 | 1 (81) |
| 18_EQ_PAR_FINA | IQ | 81 | 24 a 104 | 1 (81) |
| 19_EQ_LINEAR | BP | 3 | 39 a 41 | 2 (3) |
| 19_EQ_LINEAR | ES | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | ET | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | EU | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | EV | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | EW | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | EX | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | EY | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | EZ | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | FA | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | FB | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | FC | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | FD | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | FE | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | FF | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | FG | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | FH | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | FI | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | FJ | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | FK | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | FL | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | FM | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | FN | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | FO | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | FP | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | FQ | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | FV | 3 | 39 a 41 | 1 (3) |
| 19_EQ_LINEAR | FW | 3 | 39 a 41 | 1 (3) |
| 20a_TROCA | BP | 122 | 24 a 174 | 2 (122) |
| 20a_TROCA | ES | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | ET | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | EU | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | EV | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | EW | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | EX | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | EY | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | EZ | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | FA | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | FB | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | FC | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | FD | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | FE | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | FF | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | FG | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | FH | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | FI | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | FJ | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | FK | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | FL | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | FM | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | FN | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | FO | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | FP | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | FQ | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | FV | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | FW | 41 | 24 a 64 | 1 (41) |
| 20a_TROCA | GO | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | GP | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | GQ | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | GR | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | GS | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | GT | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | GU | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | GV | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | GW | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | GX | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | GY | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | GZ | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HA | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HB | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HC | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HD | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HE | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HF | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HG | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HH | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HI | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HJ | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HK | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HL | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HM | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HN | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HO | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HP | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HQ | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HR | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HS | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HT | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HU | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HV | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HW | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HX | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HY | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | HZ | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | IA | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | IB | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | IC | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | ID | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | IE | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | IF | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | IG | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | IH | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | II | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | IJ | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | IK | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | IP | 81 | 94 a 174 | 1 (81) |
| 20a_TROCA | IQ | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | BP | 122 | 24 a 174 | 2 (122) |
| 20b_TROCA | ES | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | ET | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | EU | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | EV | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | EW | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | EX | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | EY | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | EZ | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | FA | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | FB | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | FC | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | FD | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | FE | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | FF | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | FG | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | FH | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | FI | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | FJ | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | FK | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | FL | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | FM | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | FN | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | FO | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | FP | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | FQ | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | FV | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | FW | 41 | 24 a 64 | 1 (41) |
| 20b_TROCA | GO | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | GP | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | GQ | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | GR | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | GS | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | GT | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | GU | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | GV | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | GW | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | GX | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | GY | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | GZ | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HA | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HB | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HC | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HD | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HE | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HF | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HG | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HH | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HI | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HJ | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HK | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HL | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HM | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HN | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HO | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HP | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HQ | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HR | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HS | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HT | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HU | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HV | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HW | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HX | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HY | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | HZ | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | IA | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | IB | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | IC | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | ID | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | IE | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | IF | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | IG | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | IH | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | II | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | IJ | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | IK | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | IP | 81 | 94 a 174 | 1 (81) |
| 20b_TROCA | IQ | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | BP | 122 | 24 a 174 | 2 (122) |
| 20c_TROCA | ES | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | ET | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | EU | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | EV | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | EW | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | EX | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | EY | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | EZ | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | FA | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | FB | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | FC | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | FD | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | FE | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | FF | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | FG | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | FH | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | FI | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | FJ | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | FK | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | FL | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | FM | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | FN | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | FO | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | FP | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | FQ | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | FV | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | FW | 41 | 24 a 64 | 1 (41) |
| 20c_TROCA | GO | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | GP | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | GQ | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | GR | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | GS | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | GT | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | GU | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | GV | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | GW | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | GX | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | GY | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | GZ | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HA | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HB | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HC | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HD | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HE | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HF | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HG | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HH | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HI | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HJ | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HK | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HL | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HM | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HN | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HO | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HP | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HQ | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HR | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HS | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HT | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HU | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HV | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HW | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HX | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HY | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | HZ | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | IA | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | IB | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | IC | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | ID | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | IE | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | IF | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | IG | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | IH | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | II | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | IJ | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | IK | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | IP | 81 | 94 a 174 | 1 (81) |
| 20c_TROCA | IQ | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | BP | 122 | 24 a 174 | 2 (122) |
| 20d_TROCA | ES | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | ET | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | EU | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | EV | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | EW | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | EX | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | EY | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | EZ | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | FA | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | FB | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | FC | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | FD | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | FE | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | FF | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | FG | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | FH | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | FI | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | FJ | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | FK | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | FL | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | FM | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | FN | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | FO | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | FP | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | FQ | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | FV | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | FW | 41 | 24 a 64 | 1 (41) |
| 20d_TROCA | GO | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | GP | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | GQ | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | GR | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | GS | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | GT | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | GU | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | GV | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | GW | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | GX | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | GY | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | GZ | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HA | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HB | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HC | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HD | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HE | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HF | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HG | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HH | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HI | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HJ | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HK | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HL | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HM | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HN | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HO | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HP | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HQ | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HR | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HS | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HT | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HU | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HV | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HW | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HX | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HY | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | HZ | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | IA | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | IB | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | IC | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | ID | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | IE | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | IF | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | IG | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | IH | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | II | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | IJ | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | IK | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | IP | 81 | 94 a 174 | 1 (81) |
| 20d_TROCA | IQ | 81 | 94 a 174 | 1 (81) |

### Exemplo: 17_EQ_PAR!BP24

```text
Anterior: =IF(AND(ISNUMBER(D24),ent_16_chave_h9_tracao_na_traseira=1),IF(AND(ent_24_chave_h9v_forma_do_fx_exigido=1,OR(GL24="semF",GM24="semF")),"semF",0.5*ent_16_rho_densidade_do_ar*ent_16_cda*ABS(C24)*ent_16_raio_do_skidpad_r+ent_16_crr_resistencia_ao_rolamento*res_05_massa_total_com_piloto*9.81+IF(ent_24_chave_h9v_forma_do_fx_exigido=1,DH24*GL24+EO24*GM24,ABS(DH24)*res_16_tan_delta_ref_arrasto_do_pneu_dianteiro)),0)
Nova:     =IF(AND(ISNUMBER(D24),ent_16_chave_h9_tracao_na_traseira=1),IF(OR(GL24="semF",GM24="semF"),"semF",0.5*ent_16_rho_densidade_do_ar*ent_16_cda*ABS(C24)*ent_16_raio_do_skidpad_r+ent_16_crr_resistencia_ao_rolamento*res_05_massa_total_com_piloto*9.81+(DH24*GL24+EO24*GM24)),0)
```

### Exemplo: 17_EQ_PAR!FI24

```text
Anterior: =IF(AND(ent_16_chave_h9_tracao_na_traseira=1,ent_24_chave_h9v_forma_do_fx_exigido=1,ISNUMBER(J24),J24>0,ISNUMBER(K24),K24>0,ISNUMBER(res_16_amplitude_da_grade_de_alfa_a_min_alpmin),res_16_amplitude_da_grade_de_alfa_a_min_alpmin>0),-(res_10_s_fy_fy_iso_s_fy_fy_arquivo*(AY24*SIN(res_16_cy_pcy1lcy*ATAN(AZ24*($B$20+AW24)-CHOOSE(SIGN(($B$20+AW24))+2,BB24,BC24,BD24)*(AZ24*($B$20+AW24)-ATAN(AZ24*($B$20+AW24)))))+BA24))+res_10_s_fy_fy_iso_s_fy_fy_arquivo*(BJ24*SIN(res_16_cy_pcy1lcy*ATAN(BK24*($B$21+BH24)-CHOOSE(SIGN(($B$21+BH24))+2,BM24,BN24,BO24)*(BK24*($B$21+BH24)-ATAN(BK24*($B$21+BH24)))))+BL24),"-")
Nova:     =IF(AND(ent_16_chave_h9_tracao_na_traseira=1,ISNUMBER(J24),J24>0,ISNUMBER(K24),K24>0,ISNUMBER(res_16_amplitude_da_grade_de_alfa_a_min_alpmin),res_16_amplitude_da_grade_de_alfa_a_min_alpmin>0),-(res_10_s_fy_fy_iso_s_fy_fy_arquivo*(AY24*SIN(res_16_cy_pcy1lcy*ATAN(AZ24*($B$20+AW24)-CHOOSE(SIGN(($B$20+AW24))+2,BB24,BC24,BD24)*(AZ24*($B$20+AW24)-ATAN(AZ24*($B$20+AW24)))))+BA24))+res_10_s_fy_fy_iso_s_fy_fy_arquivo*(BJ24*SIN(res_16_cy_pcy1lcy*ATAN(BK24*($B$21+BH24)-CHOOSE(SIGN(($B$21+BH24))+2,BM24,BN24,BO24)*(BK24*($B$21+BH24)-ATAN(BK24*($B$21+BH24)))))+BL24),"-")
```

