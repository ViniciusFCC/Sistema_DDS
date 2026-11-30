# Conferência da D.10 (skidpad) contra a 24_CURVA e o `skidpad.py`

Incremento 9, parte 9b, Task 6 (spec §4.1, conferência 1, e C7). Fonte: Formula SAE Rules 2027, Version 1.0 (1 Sept
2026), com o Addendum FSAEB 2026 V1.3 e o Dynamic Events Procedures FSAEB 2026. Documentos, páginas e SHA-256 em
`docs/regulamento/fontes-2027.md`; valores em `data/regulamento.csv`. A planilha conferida é a V4.4 de `excel/`, só
lida (openpyxl, sem recálculo).

Nada foi corrigido aqui. Cada diferença virou um bloco candidato para o passo do usuário (Task 15).

## Resultado

| Grandeza | Regulamento | Planilha V4.4 / `skidpad.py` | Diferença |
|---|---|---|---|
| Diâmetro do círculo interno | 15,25 m (D.10.1.1, p. 137; `skidpad_diametro_interno_m`) | 24_CURVA B5 = 15,25 m; `D_INTERNO_M = 15.25` | Nenhuma no valor. A fonte em F5 cita as Rules 2026 e diz "FSAE Brasil a conferir no inc. 9" |
| Diâmetro do círculo externo | 21,25 m (D.10.1.1, p. 138; `skidpad_diametro_externo_m`) | 24_CURVA B6 = 21,25 m; `D_EXTERNO_M = 21.25` | Nenhuma no valor. F6 igual à F5 |
| Largura da faixa | 3,0 m (D.10.1.1, p. 138; `skidpad_largura_faixa_m`) | Sem célula; sai de (D_ext − D_int)/2 = 3,0 m | Nenhuma: as três medidas do regulamento são coerentes entre si |
| Posição dos cones | Cones por dentro do círculo interno (16 ou 17) e por fora do externo (13); o diagrama mostra os círculos onde ficam os cones, e a linha de giz fica do outro lado dos cones, fora da faixa (D.10.1.2, p. 138) | Método "Rente aos cones": R_in' = D_int/2 + meia largura do pneu, ou seja, a borda do pneu interno encosta no círculo interno (EDR-069) | Nenhuma. O texto de 2027 confirma o lado que o EDR-069 supôs: a faixa começa no círculo de 15,25 m, e os cones ficam para dentro dele |
| Penalidade por cone | 0,125 s por cone derrubado (D.10.3.1, p. 139) | Não modelada | Sem célula a mudar. A conta abaixo mostra que o R rente aos cones continua com sentido |
| Como o tempo é tomado | Tempo corrigido = média da 2ª volta (direita) e da 4ª (esquerda) + 0,125 s por cone (D.10.2.3 e D.10.4.1, p. 139) | Um só R e um só sentido de curva (16_EQUILIBRIO B4) | Diferença de texto: a planilha não diz que a prova pesa os dois sentidos por igual |
| Largura de pista (bitola) do T11 | — | Bitolas do caso são demonstrativas | **A confirmar**: o T11 não tem bitola medida |

## A penalidade e o R rente aos cones

Com a mesma aceleração lateral nos dois raios, o tempo de volta vale t = 2π·√(R/a), proporcional a √R. Trocar a linha
central (R = 9,125 m) pelo rente aos cones (R = 8,385 m, no caso demonstrativo da escada do inc. 6) dá
√(8,385/9,125) = 0,9586, ou 4,1 % a menos no tempo de volta. Esse ganho passa de um cone (0,125 s) se a volta durar mais
de 0,125/0,0414 = 3,0 s. Com os 0,25 s que o briefing da FSAEB 2026 aplicou, o limite sobe para 6,0 s.

A conta é uma estimativa: supõe a mesma aceleração lateral nos dois raios e não usa nenhum tempo do T11, que não existe.
O que ela mostra é que a penalidade é pequena perto do ganho de raio, de modo que o piloto tende a andar perto dos cones.
O R rente aos cones continua sendo o limite que interessa, e o EDR-069 não precisa reabrir por causa dela.

Cabe também conferir que o carro cabe na faixa. O ponto do carro mais distante do centro da curva é a roda dianteira externa, e não a traseira externa,
porque ela está adiantada do eixo traseiro (que passa pelo ponto a R_c do centro) pela distância entre eixos L. No caso
demonstrativo da V4.4, com o centro em (0; R_c), R_c = 8,3494 m, a roda dianteira em x = L = 1,594 m, t_f = 1,277 m e
meia largura de pneu 0,0889 m, a distância do centro ao eixo da roda dianteira externa é
√(L² + (R_c + t_f/2)²) = √(1,594² + (8,3494 + 0,6385)²) = √(2,5408 + 80,7823) = 9,128 m. Somando a meia largura do pneu,
a borda externa fica a 9,128 + 0,089 = 9,217 m do centro. O círculo externo tem 10,625 m de raio, então sobra
10,625 − 9,217 ≈ 1,41 m, e a conclusão de que o carro cabe na faixa não muda. L e as bitolas desta conta são
demonstrativos, não do T11; a conta tem de ser refeita com os valores do carro.

## Blocos candidatos para o Task 15

Nenhum muda valor numérico. Todos entram no bloco `B-REGULAMENTO`.

1. **24_CURVA B5 e B6 lidos do regulamento por nome (C7).** O que muda para a equipe: os diâmetros passam a vir da tabela
   do regulamento, e a troca de edição vira só a troca do CSV e uma regeneração. Hoje B5 e B6 são entradas digitadas
   (15,25 e 21,25), com origem "● Dado do T11" (EDR-069, D6). Proposta: B5 e B6 recebem os valores de
   `skidpad_diametro_interno_m` e `skidpad_diametro_externo_m`, gravados pelo gerador a partir de `data/regulamento.csv`.
   Fica para o passo do usuário escolher entre (a) continuar entrada, com o valor do CSV como padrão e a migração
   preservando um valor diferente da viva, ou (b) virar constante, sem entrada. Resultado igual ao da V4.4 nos dois
   casos, porque os valores não mudam.
2. **24_CURVA F5 e F6 (texto da fonte).** Texto anterior: "Formula SAE Rules 2026 v1.0 (10/09/2025), D.10.1.1 (o
   regulamento da competição do T11; FSAE Brasil a conferir no inc. 9)". Texto novo proposto: citar a chave e a regra,
   sem o valor: "data/regulamento.csv: skidpad_diametro_interno_m (FSAE Rules 2027 V1.0, D.10.1.1, p. 137; conferido na
   FSAE Brasil, inc. 9)", e o análogo para o externo (p. 138).
3. **Nota sobre o tempo da prova.** O que muda para a equipe: a planilha passa a dizer que a prova usa a média dos dois
   sentidos. Proposta: uma linha de texto na 24_CURVA (observação junto do R usado) com a regra D.10.4.1 e a chave
   `skidpad_tempo`. Sem fórmula nova.
4. **Fora da D.10, achado no caminho:** a 02_REQUIREMENTS (A3, A12 e H5 a H10) cita "FSAE Rules 2026 V1.0". Trocar a
   edição exige conferir cada regra listada lá contra as Rules 2027; isso não foi feito nesta conferência. Fica como
   candidato a `B-TEXTOS`, sujeito a essa conferência.

## Pergunta do D6 ao usuário (spec C7)

A D.10.4.1 define Tmax como 125 % do Tmin, e a pontuação é 71,5·[(Tmax/Tyour)² − 1]/[(Tmax/Tmin)² − 1] + 3,5 (p. 139).
Com Tmax múltiplo fixo do Tmin, os pontos dependem só de Tyour/Tmin, e o efeito em pontos de um Δt pode sair sem Tmax
inventado: basta um Tmin de referência. Mesmo assim, o Tmin é o melhor tempo dos concorrentes, que a planilha não tem.

**Pergunta:** o efeito no objetivo continua só em segundos (Δt, D6), ou passa a mostrar também os pontos, com um Tmin de
referência digitado pela equipe e rotulado como estimativa? Recomendação do controlador: manter segundos como resultado
principal e, se a equipe quiser pontos, acrescentar uma linha com o Tmin como entrada "a confirmar", vazia por padrão
(vazia dá N/A). Uma ressalva: na FSAEB o coeficiente A da fórmula é ajustado (Addendum BR.2.3), e a tabela dos A não foi
lida (é figura no PDF). Os pontos da FSAEB ficariam a confirmar até essa leitura.

## Limitações

- O diagrama do D.10.1 é figura e não foi visto; a conferência da posição dos cones usa só o texto da D.10.1.2.
- As Rules 2026 não foram baixadas. A diferença entre os 0,25 s do briefing de 2026 e os 0,125 s das Rules 2027 pode vir
  de mudança de regra ou de regra própria da FSAEB; fica a confirmar com o Dynamic Events Procedures de 2027.
- A FSAEB ainda não publicou o Addendum de 2027. Os pontos máximos são os de 2026 (PROVISÓRIOS).
