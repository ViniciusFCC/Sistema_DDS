# Avaliação do DDS: Solver Cinemático e Possível Overengineering

**Objetivo:** consolidar a avaliação técnica do DDS para revisão pelo
agente responsável pelo projeto.

> **Nota de escopo:** esta avaliação se baseia nas informações e nos
> resultados de desenvolvimento discutidos até aqui. Ela não substitui
> uma auditoria atualizada do repositório, a execução dos testes ou a
> inspeção dos módulos. Situações descritas como implementadas devem ser
> confirmadas no estado atual do código.

------------------------------------------------------------------------

## 1. Solver cinemático: escopo e função

O solver cinemático é o módulo responsável por receber a geometria da
suspensão e calcular como ela se movimenta.

No DDS, o foco é uma suspensão do tipo *double wishbone*.

### 1.1 Entradas

-   Coordenadas dos hardpoints: pivôs das bandejas, terminais, pontos da
    manga de eixo e demais pontos geométricos relevantes.
-   Dimensões e restrições geométricas dos componentes.
-   Movimento imposto à suspensão, como *bump*, *rebound* e
    esterçamento.

### 1.2 Processamento

O solver:

1.  Verifica se a geometria recebida é consistente.
2.  Resolve a posição e a orientação da manga de eixo.
3.  Repete o cálculo para diferentes posições da suspensão.
4.  Extrai características cinemáticas ao longo do movimento.

A implementação descrita utiliza seis incógnitas para determinar a pose
da manga: três rotações e três translações. A solução é obtida por um
método iterativo de Newton, com continuação para acompanhar o movimento.

### 1.3 Resultados esperados

-   **Camber gain:** variação da cambagem ao longo do curso.
-   **Bump steer:** variação de convergência/divergência com o curso da
    suspensão.
-   **Motion ratio:** relação entre o deslocamento da roda e o
    deslocamento da mola.
-   **Roll center:** posição do centro de rolagem.
-   **Instant centers:** centros instantâneos de rotação.
-   **Variações geométricas:** comportamento dos parâmetros cinemáticos
    durante o curso e o esterçamento.

------------------------------------------------------------------------

## 2. Estado de desenvolvimento do solver

É necessário separar três coisas: implementação matemática, testes
computacionais e validação de engenharia.

  -----------------------------------------------------------------------
  Etapa                               Situação conhecida na avaliação
                                      anterior
  ----------------------------------- -----------------------------------
  Estrutura do modelo 3D              Implementada

  Formulação com seis incógnitas      Implementada

  Solver iterativo                    Implementado

  Extração de parâmetros cinemáticos  Parcialmente implementada

  Testes automatizados                Implementados

  Geometria real do protótipo         Ainda não incorporada à avaliação
                                      anterior

  Comparação completa com             Não demonstrada
  OptimumKinematics                   

  Validação experimental              Não demonstrada
  -----------------------------------------------------------------------

Na avaliação anterior do projeto, foram registrados:

-   76 testes cinemáticos aprovados.
-   54 testes de suspensão aprovados.
-   35 testes de hardpoints aprovados.
-   15 testes de comparação com a planilha aprovados.

Esses números devem ser tratados como resultados relatados anteriormente
e precisam ser confirmados no estado atual do repositório.

### 2.1 Interpretação

Os testes demonstram consistência computacional em vários aspectos.
Entretanto, não provam, isoladamente, que o solver reproduz corretamente
o comportamento de uma suspensão real.

**Avaliação:** o solver já ultrapassou a fase de uma simples prova de
conceito matemática, mas ainda não deve ser tratado como ferramenta de
referência para dimensionamento.

O principal gargalo não parece ser adicionar mais algoritmos. É validar
o modelo com a geometria real do protótipo e compará-lo com referências
confiáveis.

### 2.2 Próximos passos técnicos recomendados

1.  Incorporar uma geometria real e revisada da suspensão do protótipo.
2.  Definir casos de teste representativos para diferentes posições de
    curso e esterçamento.
3.  Comparar os resultados com uma referência independente, como o
    OptimumKinematics, documentando as condições de comparação.
4.  Investigar e explicar diferenças, em vez de apenas verificar se os
    números coincidem.
5.  Quando possível, comparar previsões com medições físicas.
6.  Documentar domínio de validade, hipóteses, tolerâncias e limitações
    do modelo.

------------------------------------------------------------------------

## 3. Avaliação de overengineering no DDS

**Diagnóstico:** há sinais de overengineering, principalmente na
estrutura e na abrangência do projeto. Isso não significa que os modelos
matemáticos sejam, por si só, excessivamente complexos.

  -----------------------------------------------------------------------
  Elemento                            Avaliação
  ----------------------------------- -----------------------------------
  Excel com 27 abas e aproximadamente Estrutura muito extensa. É
  117 mil fórmulas                    necessário avaliar quantas abas são
                                      efetivamente utilizadas pela equipe
                                      e quais justificam sua manutenção.

  Sistemas de rastreabilidade,        São úteis, mas podem estar mais
  contratos e registros de decisão    elaborados do que a operação atual
                                      exige. O custo de manutenção
                                      precisa ser proporcional ao
                                      benefício.

  Vários modelos em Python            Fazem sentido quando respondem a
                                      necessidades reais. O risco é
                                      desenvolver modelos sem aplicação
                                      imediata na equipe.

  Arquitetura preparada para uma      É prematuro investir pesadamente
  plataforma independente             nisso antes de validar a utilidade
                                      do DDS na equipe FSAE EV.
  -----------------------------------------------------------------------

### 3.1 O que deve ser mantido

-   **Testes automatizados:** ajudam a detectar regressões e
    inconsistências quando o código muda.
-   **Rastreabilidade de parâmetros e equações:** permite identificar
    origem, unidade, hipótese e validade dos dados e modelos.
-   **Separação entre interface e modelos computacionais:** evita
    concentrar toda a lógica de engenharia dentro do Excel e facilita
    manutenção e evolução.
-   **Modelos de suspensão e dinâmica com aplicação no protótipo:**
    devem ser priorizados quando apoiam decisões reais de projeto.
-   **Comparação entre Excel e Python:** ajuda a identificar
    divergências entre implementações, desde que as duas não
    compartilhem exatamente o mesmo erro de formulação.

Esses elementos não devem ser classificados automaticamente como
burocracia ou complexidade desnecessária. São fundamentos importantes de
confiabilidade. O nível de formalização, porém, deve ser proporcional ao
uso real.

### 3.2 O que deve ser questionado

-   **Quantidade de abas e complexidade da interface:** verificar quais
    abas são utilizadas, por quem e para quais decisões. Abas sem uso ou
    com funções redundantes podem ser removidas, consolidadas ou
    adiadas.
-   **Documentação e sistemas de registro:** avaliar se o processo de
    manutenção desses registros está consumindo mais esforço do que o
    benefício que oferece.
-   **Modelos sem aplicação imediata:** identificar módulos que não
    influenciam nenhuma decisão atual de engenharia e que não são
    necessários para validar outros componentes.
-   **Infraestrutura exclusiva da futura plataforma:** evitar
    desenvolver agora recursos cuja única finalidade seja atender a uma
    expansão ainda não validada.

------------------------------------------------------------------------

## 4. Relação entre as duas fases do projeto

O DDS possui duas fases planejadas:

### Fase 1 --- Uso pela equipe FSAE EV

Objetivo: melhorar o processo de engenharia da equipe.

Prioridades:

-   Resolver necessidades reais de dimensionamento.
-   Reduzir trabalho manual e erros.
-   Integrar Excel, Python e softwares comerciais.
-   Validar os resultados com referências confiáveis.
-   Tornar a ferramenta utilizável e sustentável pela equipe.

### Fase 2 --- Plataforma independente

Objetivo: permitir que outras equipes e projetos utilizem o sistema.

Essa fase poderá exigir:

-   Configuração para diferentes veículos.
-   Interface independente do Excel.
-   Arquitetura modular e extensível.
-   Documentação e validação reproduzíveis.
-   Instalação, distribuição e suporte para terceiros.

### 4.1 Recomendação de arquitetura e prioridade

**Não desenvolver a Fase 1 como se a Fase 2 já estivesse em execução.**

A base técnica deve permitir expansão futura, mas o desenvolvimento
atual precisa priorizar o que resolve problemas da equipe.

Caso contrário, existe o risco de construir uma plataforma sofisticada
antes de comprovar sua utilidade operacional.

------------------------------------------------------------------------

## 5. Critério para decidir se uma funcionalidade deve permanecer

Toda funcionalidade deve justificar seu custo de desenvolvimento e
manutenção por pelo menos uma destas razões:

1.  Resolve uma necessidade concreta da equipe.
2.  Melhora a qualidade, a confiabilidade ou a rastreabilidade dos
    resultados.
3.  Reduz trabalho manual ou erros recorrentes.
4.  Viabiliza uma capacidade necessária para outra funcionalidade
    prioritária.
5.  É um investimento técnico de baixo custo e alto valor para a futura
    expansão, sem prejudicar a Fase 1.

Se não atender a nenhum desses critérios, provavelmente não é prioridade
neste momento.

### Síntese do diagnóstico

O DDS parece ter sido desenvolvido, em alguns aspectos, com a ambição da
Fase 2, enquanto ainda precisa consolidar sua utilidade na Fase 1.

A recomendação não é reduzir o rigor matemático nem eliminar testes. É
reduzir a complexidade operacional e controlar o escopo funcional.

**O DDS não precisa ser um software capaz de fazer tudo. Precisa ser uma
ferramenta que faça muito bem aquilo de que a equipe realmente
precisa.**
