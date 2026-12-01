# Fontes do regulamento (FSAE Brasil 2027)

Nota de fontes de `data/regulamento.csv` (EDR-074, spec do inc. 9 §4.1 e C7). Os PDFs e as conversões para `.md` ficam
em `references/regulamento/`, fora do Git. Aqui entram só o documento, a versão, a regra, a página e citações de até 15
palavras.

## Documentos baixados (2026-11-30)

| Documento | URL | Versão e data | Tamanho (bytes) | SHA-256 | Status |
|---|---|---|---|---|---|
| Formula SAE Rules 2027 (`FSAE_Rules_2027_V1.pdf`) | https://www.fsaeonline.com/cdsweb/gen/DownloadDocument.aspx?DocumentID=da79bcb4-0935-4f7b-83d7-0dbb8ce68d38 | Version 1.0, 1 Sept 2026 | 1 383 659 | `f71df5552e341dab1b58f1ff47212e7281953d66b9c41833de8347560913ed0e` | FINAL |
| FSAEB 2026 Rules Addendum (`FSAEB_2026_Rules_Addendum_V1.3.pdf`) | https://arquivos.saebrasil.org.br/2026/Formula/FSAEB_2026_Rules_Addendum_V1.3.pdf | V1.3, 01/Apr/2026 | 926 640 | `ae1403fbd6c24104fdced5d06a836200924cf0f3082c78bbdaf3fc21bb7c01d4` | PROVISÓRIO |
| FSAEB 2026 Competition Handbook (`FSAEB_2026_Handbook_V2.1.pdf`) | https://arquivos.saebrasil.org.br/2026/Formula/FSAEB_2026_Handbook_V2.1.pdf | V2.1, 29/Jul/2026 | 3 200 497 | `48c191613c37da1c4e4bed6deb223c7bf3e37aee1bba9bde3898312fd95f6779` | PROVISÓRIO |
| FSAEB 2026 Dynamic Events Procedures (`B11FSAEB2026DynamicEventsProcedures.pdf`) | https://arquivos.saebrasil.org.br/2026/Formula/B11FSAEB2026DynamicEventsProcedures.pdf | briefing de 16/07/2026 (sem número de versão) | 3 143 137 | `637b3d288809c9669b3ebe2300c6a1a6fe68249e1bfcb391f34551a9d9c1668f` | PROVISÓRIO |

Os documentos da FSAEB 2026 são PROVISÓRIOS até a FSAEB publicar a edição 2027 de cada um.

## Como as versões foram escolhidas

O ponto de partida foi a página oficial da competição (`saebrasil.org.br/eventos/formula-sae-brasil/`, já da 23ª
edição, 28/07 a 01/08/2027). A aba "Regras e relatórios" devolvia 404 em 2026-11-30; os documentos estão listados na aba
"Mensagens e informativos".

- **FSAE Rules 2027: a versão final substitui o rascunho.** A página de documentos do `fsaeonline.com` lista "2027
  Formula SAE Rules", V1. O rascunho para comentários citado na spec (DocumentID 9574fa97-...) foi trocado por ela,
  como manda a condição 2 da A3. É a própria FSAE Brasil que aponta o `fsaeonline.com`: o Addendum 2026 (BR.1.2, p. 4)
  indica as Rules 2026 nesse endereço, e o BR.1.5 manda buscar os modelos lá.
- **Addendum: V1.3 no lugar da V1.0.** A página lista a V1.3. O histórico de versões do próprio documento vai da V1
  (09/Oct/2025) à V1.3 (01/Apr/2026), e a V1.4 não existe no servidor.
- **Handbook: V2.1.** A página da FSAEB aponta para `FSAEB_2026_Handbook_V1.pdf` (17/Jul/2026), mas o mesmo servidor tem a
  V2.1, mais nova (o histórico do documento traz V1 em 17/Jul, V2 em 27/Jul e V2.1 em 29/Jul/2026). Ficou a V2.1, a mais
  recente completa. Nenhuma chave do CSV sai do Handbook; ele trata de cronograma, boxes e juízes.
- **Dynamic Events Procedures 2026:** é o `B11` da página. O `B10 Dynamic Events` é um arquivo menor (220 kB) e não foi
  baixado.
- **Documentos FSAEB de 2027:** em 2026-11-30 a página trazia só dois (A01 Registration e B01 Harness Specification).
  Não há Addendum, Handbook nem Dynamic Events Procedures de 2027; os nomes óbvios devolvem 404 em
  `arquivos.saebrasil.org.br/2027/Formula/`.

## Chaves

Toda chave de `data/regulamento.csv` aparece nesta tabela, e só elas (TC-REG-001).

| Chave | Valor | Documento | Regra | Página |
|---|---|---|---|---|
| `skidpad_diametro_interno_m` | 15,25 m | Rules 2027 V1.0 | D.10.1.1 | 137 |
| `skidpad_diametro_externo_m` | 21,25 m | Rules 2027 V1.0 | D.10.1.1 | 138 |
| `skidpad_largura_faixa_m` | 3,0 m | Rules 2027 V1.0 | D.10.1.1 | 138 |
| `skidpad_posicao_cones` | texto | Rules 2027 V1.0 | D.10.1.2 a | 138 |
| `skidpad_penalidade_cone_s` | 0,125 s | Rules 2027 V1.0 | D.10.3.1 | 139 |
| `skidpad_tempo` | texto | Rules 2027 V1.0 | D.10.2.3 e D.10.4.1 | 139 |
| `skidpad_tmax_regra` | texto | Rules 2027 V1.0 | D.10.4.1 | 139 |
| `skidpad_tmax_fator` | 1,25 | Rules 2027 V1.0 | D.10.4.1 | 139 |
| `skidpad_pontos_coef_a` | 71,5 (PROVISÓRIO: a FSAEB ajusta o A) | Rules 2027 V1.0 | D.10.4.1 | 139 |
| `skidpad_pontos_coef_b` | 3,5 | Rules 2027 V1.0 | D.10.4.1 | 139 |
| `pontos_max_aceleracao` | 90 | Addendum FSAEB 2026 V1.3 | BR.2.3 | 5 |
| `pontos_max_skidpad` | 75 | Addendum FSAEB 2026 V1.3 | BR.2.3 | 5 |
| `pontos_max_autocross` | 120 | Addendum FSAEB 2026 V1.3 | BR.2.3 | 5 |
| `pontos_max_eficiencia` | 100 | Addendum FSAEB 2026 V1.3 | BR.2.3 | 5 |
| `pontos_max_enduro` | 230 | Addendum FSAEB 2026 V1.3 | BR.2.3 | 5 |
| `pontos_max_total` | 1000 | Addendum FSAEB 2026 V1.3 | BR.2.3 | 5 |

As páginas são as do rodapé de cada PDF ("Page N of 147" nas Rules; "N | 25" no Addendum).

## Citações curtas

- D.10.1.1: "Inner circles 15.25 m in diameter" e "Outer circles 21.25 m in diameter".
- D.10.1.1: "Driving path the 3.0 m wide path between the inner and outer circles".
- D.10.1.2: "The Skidpad layout diagram shows the circles for cone placement, not for course marking."
- D.10.3.1: "A 0.125 second penalty for each DOO".
- D.10.4.1: "Tmax - 125% of Tmin".
- Addendum BR.1.3: "the rules established in this document prevail."

## Onde o Addendum muda a regra base

O Addendum 2026 anula a D.1.1 das Rules (BR.1.4, p. 4: "Specific FSAEB scoring") e põe no lugar a tabela do BR.2.3
(p. 5), com total de 1000 pontos. Para as provas dinâmicas, as Rules 2027 (D.1.1, p. 132) dão 100, 75, 125, 100 e 275
(total 675); o Addendum dá 90, 75, 120, 100 e 230. Vale o Addendum (D5 da spec): as chaves `pontos_max_*` vêm dele e
ficam PROVISÓRIAS até a edição 2027. O skidpad vale 75 nas duas tabelas.

O Addendum explica que, nas provas dinâmicas, a FSAEB corrige o coeficiente A de "Score = A·f(t) + B" e mantém o B. A
tabela de A ajustados está numa figura que a conversão para texto não leu; esses coeficientes não entram no CSV.

## Divergência a confirmar: penalidade por cone

O Dynamic Events Procedures 2026 (slide 33, Skidpad) aplicou 0,25 s por cone, enquanto as Rules 2027 (D.10.3.1) dizem
0,125 s. O briefing de 2026 seguia as Rules 2026, que não foram baixadas. O CSV usa 0,125 s (Rules 2027, FINAL), e o valor
da FSAEB 2027 fica a confirmar quando sair o Dynamic Events Procedures de 2027. À parte, o Addendum (BR.7.4.6, p. 23)
dá DNF a quem derrubar os cones que protegem o sensor de tempo.

## Pontuação do skidpad (V5.0: só com o Tmin da prova digitado, P4)

D.10.4 (p. 139): tempo corrigido = (volta direita + volta esquerda)/2 + 0,125 s por cone; Tmax = 1,25·Tmin; para
Tyour < Tmax, Score = 71,5·[(Tmax/Tyour)² − 1]/[(Tmax/Tmin)² − 1] + 3,5; acima de Tmax, 3,5. Como o Tmax é um múltiplo
fixo do Tmin, o efeito em pontos de um Δt depende só do Tmin da prova, e não de um Tmax inventado. Pela C7 da spec, o D6
voltou ao usuário (pergunta em `docs/regulamento/conferencia-d10.md`), e a resposta (P4, 2026-12-01) foi: segundos como
resultado principal e uma linha de pontos com o Tmin digitado, vazio por padrão. As chaves `skidpad_tmax_fator`,
`skidpad_pontos_coef_a` e `skidpad_pontos_coef_b` alimentam essa linha na 24_CURVA. Na FSAEB o coeficiente 71,5 pode ser
outro (BR.2.3), por isso ele fica PROVISÓRIO; o skidpad mantém 75 pontos no total.
